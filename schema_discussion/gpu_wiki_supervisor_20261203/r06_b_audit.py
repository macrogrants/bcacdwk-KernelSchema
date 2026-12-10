"""H2/R6 B. Read the KB through a single documented verb per request."""
import csv
import json
import os
import re
import subprocess
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
KB = Path.home() / "athanor/b300kb"
ENV = {**os.environ, "PATH": "/opt/venv/python3.13.12/bin:/usr/bin:/bin"}


@lru_cache(maxsize=None)
def query(*args):
    assert args[0] in {"instr", "get", "cells", "derive", "search", "page", "recipe"}
    result = subprocess.run(["bash", "tools/query.sh", *args], cwd=KB, env=ENV,
                            text=True, capture_output=True, check=True)
    return json.loads(result.stdout)


def get(key):
    response = query("get", key)
    assert response.get("id") == key
    return response


def table(stem):
    with (HERE / (stem + ".tsv")).open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def out(stem, headers, records):
    with (HERE / (stem + ".tsv")).open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(headers)
        writer.writerows(records)


def pointer(obj, path):
    for step in path.lstrip("/").split("/"):
        name = step.replace("~1", "/").replace("~0", "~")
        obj = obj[int(name) if isinstance(obj, list) else name]
    return obj


def visible_pairs(text):
    """Only accept complete top-level values followed by a JSON delimiter."""
    decoder = json.JSONDecoder()
    pos = 1
    values = {}
    while pos < len(text):
        pos += len(text[pos:]) - len(text[pos:].lstrip())
        try:
            key, end = decoder.raw_decode(text, pos)
            pos = text.index(":", end) + 1
            pos += len(text[pos:]) - len(text[pos:].lstrip())
            value, end = decoder.raw_decode(text, pos)
        except (ValueError, IndexError):
            break
        tail = text[end:].lstrip()
        if not tail or tail[0] not in ",}":
            break
        values[key] = value
        if tail[0] == "}":
            break
        pos = len(text) - len(tail) + 1
    return values


def cell(key):
    response = get(key)
    claim = response["claim"]
    if claim.startswith("{"):
        return json.loads(claim), "claim", False
    if " || {" in claim:
        return json.loads(claim.split(" || ", 1)[1]), "claim after ||", False
    s = response["source_text"]
    try:
        return json.loads(s["text"]), "source_text.text", bool(s.get("excerpt"))
    except json.JSONDecodeError:
        assert s.get("excerpt") and s["text"].rstrip().endswith("...")
        return visible_pairs(s["text"]), "source_text.text/complete visible fields only", True


def fmt(s):
    if isinstance(s, (list, dict)):
        return json.dumps(s, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return str(s)


fields = []
def check(group, row, field, old, source, coord):
    # Only retain mismatches. Locators and field names suffice to replay successful checks.
    ok = fmt(old) == fmt(source)
    fields.append((group, row, field, "一致" if ok else "更正",
                   "" if ok else fmt(old), "" if ok else fmt(source), coord))


def audit_instr():
    tests = {
        "mma.sync": ["mma.sync.m16n8k16.f16", "mma.sync.m16n8k16", "mma.sync.m16n8k256.b1"],
        "redux.sync": ["redux.sync.add.f32", "redux.sync.add.u32", "redux.sync.max.abs.f32"],
        "ldmatrix": ["ldmatrix.x2.trans", "ldmatrix.x4"], "elect.sync": ["elect.sync"],
        "fma.rn": ["fma.rn.f32", "fma.rn.f16x2"], "tcgen05.st": ["tcgen05.st.32x32b.x8"],
        "tcgen05.mma.kind::i8": ["tcgen05.mma.kind::i8"],
        "mbarrier": ["mbarrier.arrive.expect_tx", "mbarrier.arrive.shared::cluster"],
        "cp.async.bulk.tensor": ["cp.async.bulk.tensor.tile::gather4"],
        "shfl.sync": ["shfl.sync.bfly.b32"], "ashift": ["tcgen05.mma.ashift"],
    }
    variants = {r["atom_id"]: r for r in table("r05_a_variants")}
    projections = {(r["atom_id"], r["container"], r["metric"]): r for r in table("r05_a_fields")}
    csv_rows = {r["source_line_key"]: r for r in table("r05_a_csv_facts")}
    for question, targets in tests.items():
        hits = {x["id"] for x in query("instr", question)["results"]}
        for name in targets:
            key = "i:" + name + "/merged"
            assert key in hits
            response = get(key)
            old = variants[key]
            ref = response["citation"]
            group = "指令投影"
            check(group, key, "citation", old["get_citation"], ref, ref)
            category = "blocked" if response.get("blocked") else (
                "measured" if response.get("measured") else "correctness_only")
            check(group, key, "classification", json.loads(old["classification"])[0], category, ref)
            for container, col in [("measured", "measured_metrics"), ("verdict", "verdict_keys")]:
                cur = response.get(container, {})
                check(group, key, container + " keys", sorted(json.loads(old[col])), sorted(cur), ref)
                for metric, value in cur.items():
                    item = projections[key, container, metric]
                    check(group, key, item["pointer"], item["projected_value_as_returned"], value, ref)
            # Select complete, compact spans; broad merged spans enter the separate boundary audit.
            span = response["source_text"]
            start, end = [int(s) for s in span["lines"].split("-")]
            if end - start > 3:
                continue
            raw = span["text"]
            assert not raw.endswith("...")
            matches = list(re.finditer(r"(?:^|\s)([a-z][a-z0-9_]*)," + re.escape(name) + ",", raw))
            assert len(matches) == end - start + 1
            for offset, match in enumerate(matches):
                stop = matches[offset + 1].start() if offset + 1 < len(matches) else len(raw)
                row = next(csv.reader([raw[match.start():stop].strip()]))
                coord = f'{span["page"]}:{start + offset}'
                oldrow = csv_rows[coord]
                cols = dict(row_family=row[0], op=row[1])
                filename = Path(span["page"]).name
                first = {"instruction_measured.csv": 3, "tensorcore.csv": 4}.get(filename, 2)
                if first == 3:
                    cols.update(sass=row[2], source_method=row[first+3], evidence_status=row[first+4])
                else:
                    cols["evidence_status"] = row[first+3]
                if first == 4:
                    cols.update(operand_kind=row[2], sass=row[3])
                cols.update(metric=row[first], original_value=row[first+1], original_unit=row[first+2])
                for col, value in cols.items():
                    check("四张历史表", coord, col, oldrow[col], value, f"get {key} /source_text {start}-{end}")


def audit_cells():
    selected = {
        "latency": ["0427abf3", "0e365d67", "0ee2ba97"], "cp_async": ["0ff7f3af", "25652efd"],
        "nvlink_p2p": ["105a39bd", "1f82b46f", "a7903131"],
        "decompression_engine": ["06fa1556", "1cd2c5cb"], "v8_align": ["10ff58c7"],
        "tma_gather4": ["00191866"], "tma_bulk": ["087fdc2c"],
        "grid_sched": ["001cbe72", "1ea43c40", "20a4fb75", "37922e8a"],
        "mma_shape_ext": ["7ec47b5c", "35988d47"], "async_occupancy": ["426c88c0", "ab956bd3"],
    }
    dimensions = dict(endpoints="D1_pair", instruction="D2_instr", format="D3_fmt", working_set_tile="D4_shape",
                      access_pattern="D5_pattern", alignment="D6_align", cache_hint="D7_hint", residency="D8_resid",
                      concurrency="D9_conc", direction="D10_dir", execution_unit="D11_unit", sparsity="D12_sparse")
    transfer = {r["id"]: r for r in table("r05_b_transfer")}
    contexts = {r["id"]: r for r in table("r05_b_cell_context")}
    measures = defaultdict(list)
    for r in table("r05_b_measurements"):
        measures[r["id"]].append(r)
    for fam, ids in selected.items():
        # Family queries are capped. Three excerpt keys came from the R5 exception ledger.
        query("cells", fam)
        for suffix in ids:
            key = f"c:{fam}/{suffix}"
            response = get(key)
            data, carrier, excerpt = cell(key)
            ref = response["citation"]
            ctx = contexts[key]
            check("格与测量", key, "carrier", ctx["carrier"], carrier, ref)
            check("格与测量", key, "source_excerpt", ctx["source_excerpt"], excerpt, ref)
            check("格与测量", key, "citation", ctx["citation"], ref, ref)
            for row in measures[key]:
                path = row["field"]
                check("格与测量", key, path, float(row["value"]), float(pointer(data, path)), ref)
            if key in transfer:
                tr = transfer[key]
                for name, attr in dimensions.items():
                    old = tr[name]
                    if isinstance(data[attr], (dict, list)):
                        old = json.loads(old)
                    check("格与测量", key, "D轴/" + name, old, data[attr], ref)
            if fam == "grid_sched":
                for name, val in json.loads(ctx["conditions_by_field"]).items():
                    if name.startswith(("G1_", "G2_", "G3_", "G4_")):
                        check("格与测量", key, name, val, data[name], ref)
            if fam == "mma_shape_ext" and "m_slope_points" in data:
                assert len(data["m_slope_points"]) == 3 and "R=1..4" in data["provenance"]
                for row in measures[key]:
                    if row["field"].startswith("/m_slope_points/"):
                        check("物理口径", key, row["field"]+" 单位", row["original_unit_or_field_semantics"],
                              "cyc/新增一条 MMA", ref)
            if key == "c:nvlink_p2p/105a39bd":
                assert "mode=tmalocal" in data["provenance"]["clean_raw"] and "peer=0" in data["provenance"]["clean_raw"]
                assert data["D1_pair"] == "localDRAM->SMEM"
                check("物理口径", key, "TMA 输入实际位置", transfer[key]["residency"],
                      "本地 DRAM（D1 与 mode=tmalocal, peer=0）", ref)
            # Compare explicit field units on representative true-measured outcomes as well.
            for row in measures[key]:
                unit = {"/m2_bw_gbps": "GB/s", "/m1_txn_bytes": "B", "/m5_latency_cyc": "cyc",
                        "/m5_latency_ms": "ms", "/m3_sector_util_pct": "%", "/m_wall_us": "µs",
                        "/m_eff_pct_perSM": "%", "/m_flop_per_mma":"FLOP/mma",
                        "/m6_issue_per_op_cyc":"cyc/op", "/m7_completion_window_cyc":"cyc"}.get(row["field"])
                if unit:
                    check("物理口径", key, row["field"]+" 单位", row["original_unit_or_field_semantics"], unit, ref)


def audit_derive():
    b_derived = {r["query"]: r for r in table("r05_b_derived")}
    a_derived = {tuple(json.loads(r["argv"])):r for r in table("r05_a_derived")}
    for level in ["hbm", "smem", "tmem", "smem2tmem"]:
        args = ("derive","peak_bandwidth","--level",level)
        key = " ".join(args)
        a = query(*args)
        b = b_derived[key]
        info = a["per_level"][level]
        for n, old, val in [("value",float(b["value"]),info["tb_per_s"]), ("unit",b["unit"],a["unit"]),
                            ("inputs",json.loads(b["inputs_and_source"]),info["inputs"]),
                            ("formula",b["formula"],info["formula"]), ("refs",json.loads(b["atoms_cited"]),a["atoms_cited"])]:
            check("正式派生",key,n,old,val,key)
    for form in ["ss","ts"]:
        args = ("derive","peak_tflops","--precision","bf16","--operand-form",form)
        key = " ".join(args)
        a = query(*args)
        b = a_derived[args]
        projected = json.loads(b["result_and_input_pointers"])
        for p in ("/gemm_peak_by_operand_form/selected_peak_tflops/bf16", "/per_precision/bf16/unit",
                  "/gemm_peak_by_operand_form/cadences/mma_pipe_occupancy_cyc/value",
                  "/gemm_peak_by_operand_form/cadences/tcgen05_cp_cyc_per_cp/value","/inputs/sm_count/value",
                  "/inputs/tensor_ghz/value"):
            check("正式派生",key,p,projected[p],pointer(a,p),key)
        check("正式派生",key,"引文",json.loads(b["input_atom_ids"]),a["atoms_cited"],key)


def audit_statements():
    a = {r["atom_id"]:r for r in table("r05_a_findings")}
    b = {r["id"]:r for r in table("r05_b_findings")}
    for key, checklist in [
        ("f:mma_sync_ldmatrix/M029", [("39.9","39.9"), ("9.6","9.6"), ("八个独立","8 independent")]),
        ("f:elect_sync/M021", [("约 1","~1"), ("约 9","~9"), ("无分歧","no-divergence")]),
        ("f:tcgen05_mma/M006",[("sm_103a","sm_103a"),("sm_100a","sm_100a"),("110a","110a"),("UTCIMMA","UTCIMMA")]),
    ]:
        source = get(key)
        assert all(t in source["claim"] for _, t in checklist)
        check("文字适用条件",key,"实测输入与测法",all(t in a[key]["condition_result"] for t,_ in checklist),True,source["citation"])
    key="f:tcgen05_shift/M034"
    positive=get(key)
    negative=get("f:tcgen05_mma/M105")
    assert "16384/16384" in positive["claim"] and "ptxas" in negative["claim"]
    row=b[key]
    assert "读取 A" in row["engineering_result"] and "M105" not in (row["engineering_result"]+row["related_ids"])
    check("文字适用条件",key,"逐行入口可见相反报告","只列通过的测法","同时列 M105 与 M034 的方法差异",
          positive["citation"]+" | "+negative["citation"])
    key="p:data/gap_spec_v2.md"
    page=get(key)
    text=page.get("claim") or Path(page["claim_file"]).read_text()
    span="\n".join(text.splitlines()[851:880])
    assert "MODE 0" in span and "5/5" in span and "0/5" in span
    point=next(r for r in table("r05_b_page_sections") if r["id"]==key and r["claim_start"]=="852")
    check("文字适用条件",key,"T-5 的三种所有权组合",
          all(s in point["engineering_fact"] for s in ["leader","两 CTA","5 次","新进程"]),True,
          page["citation"]+" /claim lines 852-880")
    key="f:tcgen05_dealloc/M030"
    assert "两 CTA 各自有释放义务" in a[key]["condition_result"] and "leader-only dealloc" in span
    check("文字适用条件",key,"M030 的释放义务适用对象","双 CTA 普遍各自释放","由实际各自申请过该 TMEM 的 CTA 配对释放",
          get(key)["citation"]+" | p:data/gap_spec_v2.md /claim lines 852-880")
    dead = {r["id"]:r for r in table("r05_a_support")}
    for key in ("d:compute_units_ext/c440793a","d:compute_units_ext/f9baccad"):
        obj=get(key)
        record=json.loads(obj["source_text"]["text"])
        g=record["m6_occupancy_gate"]
        assert g["regs_per_thread"]*g["threads"] == g["regs_needed"] < g["regs_avail_per_sm"]
        check("文字适用条件",key,"R5已识别算术错误及缺因","算术矛盾" in dead[key]["selfwritten"], True, obj["citation"])
    key="q:arch/issue_cost.tma_load.default.issue_occupancy_cyc"
    older=get("q:arch/issue_cost.bulk_load.default.issue_occupancy_cyc")
    newer=get(key)
    old=next(r for r in table("r05_a_also_measured") if r["atom_id"] == key)
    assert "计时区内不等待" in older["provenance"] and "立刻等" in newer["source_text"]["text"]
    assert "混入 burst 末等待" in old["evidence_relation"]
    check("文字适用条件",key,"旧 linear 65.5 的计时边界","确定计入尾等完成","两份探针记录对 65.5 的计时窗解释不一致",
          older["citation"]+" | "+newer["citation"])


def main():
    audit_instr()
    audit_cells()
    audit_derive()
    audit_statements()
    out("r06_b_checks", ["分层","行键","独立核对字段","判定","R5需更正值","R6核对值","回查位置"], fields)
    records = []
    for group in sorted({r[0] for r in fields}) + ["合计（按行键去重）"]:
        subset = [r for r in fields if group.startswith("合计") or r[0] == group]
        ids = {r[1] for r in subset}
        bad = {r[1] for r in subset if r[3] != "一致"}
        records.append((group,len(ids)-len(bad),len(ids),sum(r[3]=="一致" for r in subset),len(subset)))
    out("r06_b_accuracy",["分层","R5整行通过","有抽核字段的行","R5通过字段","有实证的抽核字段"],records)
    print(records)


if __name__ == "__main__":
    main()
