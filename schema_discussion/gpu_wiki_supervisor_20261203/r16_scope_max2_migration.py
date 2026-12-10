"""Read fixed Git objects and rerun only the historical builder's in-memory functions."""
import ast
import csv
import gzip
import hashlib
import json
import os
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent
AKA = Path.home() / "atrex-kernel-agent"
OLD = "ebce3d754c46287d8008352c0a012b12f4f0651c"
NOW = "e09aea9a1c888171d188559398e9d9ebe5b9eadf"
BUILD = "gpu-wiki/tools/build_kernel_records.py"


def git(*args):
    return subprocess.check_output(["git", "-C", str(AKA), *args])


def rows(name):
    path = D / name
    with (gzip.open(path, "rt") if name.endswith(".gz") else path.open()) as f:
        yield from csv.DictReader(f, delimiter="\t")


def put(name, columns, values):
    path = D / ("r16_scope_max2_" + name)
    with (gzip.open(path, "wt") if name.endswith(".gz") else path.open("w")) as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(columns.split())
        w.writerows(values)


def sha(raw):
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def json_sha(val):
    return sha(json.dumps(val, sort_keys=True, ensure_ascii=False, separators=(",", ":")))


def tree(commit, root):
    return {p.decode(): (mode.decode(), oid.decode()) for e in git("ls-tree", "-rz", commit, root).split(b"\0") if e
            for meta, p in [e.split(b"\t", 1)] for mode, typ, oid in [meta.split()]}


def compact(ids):
    ordered = sorted(set(int(i) for i in ids))
    blocks = []
    for i in ordered:
        if blocks and blocks[-1][1] + 1 == i:
            blocks[-1][1] = i
        else:
            blocks.append([i, i])
    return ",".join(str(a) if a == b else f"{a}-{b}" for a, b in blocks)


def build(tree_files, contents):
    text = git("show", NOW + ":" + BUILD).decode()
    assert git("rev-parse", NOW + ":" + BUILD).decode().strip() == "304401d6d4f0dfa65c57f3f97fd592d1b3944f4e"
    # Omit path-dependent assignments, all top-level executable statements and the CLI.
    src = ast.parse(text)
    chosen = [x for x in src.body if
              (isinstance(x, ast.FunctionDef) and x.lineno < 832 and x.name not in {"iter_docs", "read", "load_docs_manifest"})
              or (isinstance(x, ast.Assign) and 44 <= x.lineno < 785 and x.lineno != 225)]
    env = dict(os=os, re=re)
    mod = ast.Module(body=chosen, type_ignores=[])
    exec(compile(mod, BUILD, "exec"), env)
    manifest = json.loads(git("show", OLD + ":gpu-wiki/manifest.json"))["docs"]
    env.update(DOCS_DEFAULTS=manifest.get("defaults", []), DOCS_ENTRIES=manifest.get("entries", {}))
    env["read"] = lambda rel: contents["gpu-wiki/docs/" + rel]
    paths = sorted(p.removeprefix("gpu-wiki/docs/") for p in tree_files
                   if p.endswith(".md") and Path(p).name not in {"README.md", "RELATIONS.md"}
                   and not env["is_hardware_page"](p.removeprefix("gpu-wiki/docs/")))
    recs, _ = env["build_records"](paths)
    recs.extend(env["synthesize_symptom_cards"](recs))
    env["dedupe_ids"](recs)
    return env, {r["id"]: r for r in recs}


def h2_regions(text):
    lines = text.splitlines()
    fence = False
    regions = []
    for i, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and line.startswith("## "):
            regions.append((i, line[3:].strip()))
    return [(a, regions[idx + 1][0] - 1 if idx + 1 < len(regions) else len(lines), h)
            for idx, (a, h) in enumerate(regions)]


def fence_ranges(md, low, high):
    lines = md.splitlines()
    region = "\n".join(lines[low - 1:high])
    return [(low + region.count("\n", 0, m.start()), low + region.count("\n", 0, m.end()), sha(m.group()))
            for m in re.finditer(r"(```.*?```)", region, flags=re.S)]


def field_witness(z, val, doc, env, kind, md):
    key = z["original_field"]
    lines = md.splitlines()
    allregion = (1, len(lines))
    parts = h2_regions(md)
    if key.startswith("sections/"):
        n = int(key.split("/")[1])
        a, b, heading = parts[n]
        body = "\n".join(lines[a:b]).strip()
        assert val == dict(heading=heading, anchor=env["slugify"](heading),
                           gist=env["strip_page_refs"](env["section_gist"](body)) if body else "")
        return "H2 标题、锚及 gist 全对象重算", [(a, b, sha("\n".join(lines[a - 1:b])))]
    if kind == "technique-card":
        exact = [(a, b) for a, b, h in parts if h == doc["technique"]]
        if len(exact) != 1:
            return "该标题无唯一 H2 界；保留原账", []
        a, b = exact[0]
        body = "\n".join(lines[a:b]).strip()
        low = a + 1
    else:
        a, b = allregion
        body = md
        low = 1
    if key == "implementation":
        assert env["implementation_of"](body) == val
        hits = fence_ranges(md, low, b)
        assert hits
        return "完整 fenced 块序列及 format 字段重算", hits
    if key == "summary":
        h = env["first_h1"](md) or doc["title"]
        assert env["strip_page_refs"](env["doc_summary"](md) or env["table_summary"](md) or h) == val
        # Minimize the read window and verify with the builder again. Rank and goal are not facts.
        for end in range(1, len(lines) + 1):
            pre = "\n".join(lines[:end])
            p = env["doc_summary"](pre) or env["table_summary"](pre) or env["first_h1"](pre)
            if env["strip_page_refs"](p) == val:
                return "summary 对原文最早相等前缀复放", [(1, end, sha(pre))]
    return key + " 按同名 H2 整段执行原 builder 逐 JSON 值相等", [(a, b, sha("\n".join(lines[a - 1:b])))]


def main():
    files = tree(OLD, "gpu-wiki/docs")
    nowfiles = tree(NOW, "gpu-wiki/kernel_wiki/records")
    native = tree(NOW, "reference-projects")
    docs = {p: git("cat-file", "blob", oid).decode() for p, (mode, oid) in files.items() if p.endswith(".md")}
    env, regenerated = build(files, docs)
    byid = {r["record_id"]: r for r in rows("r03_b_records.tsv")}
    r851 = list(rows("r15_b_release_851.tsv.gz"))
    pfields = {(r["history_id"], r["field"]): r for r in rows("r15_b_release_payload_fields.tsv.gz")}
    oldrows = defaultdict(list)
    for r in rows("r16_b_old_dispositions.tsv.gz"):
        oldrows[r["path"]].append((int(r["start"]), int(r["end"]), r["r13_line"], r["status"]))
    evidence = []
    docmap = {}
    for r in r851:
        rid = r["record"]
        source = byid[rid]
        assert nowfiles[source["record_path"]][1] == r["record_blob"] == source["record_blob"]
        stored = json.loads(git("cat-file", "blob", r["record_blob"]))
        assert stored["id"] == rid
        origin = r["path"]
        actual = stored["payload"]
        computed = regenerated.get(rid, {}).get("payload", {})
        if origin in docs:
            assert files[origin][1] == source["old_blob"] and r["fixed_origin"] == OLD
            eq = "payload 完全相等" if actual == computed else "字段差异须单读"
        else:
            assert r["fixed_origin"] == NOW and native[origin] == ("160000", source["old_blob"])
            eq = "原挂载为 gitlink；独立二手记录"
        docmap[r["history_id"]] = (r, source, actual, computed)
        diff = sorted(k for k in actual.keys() | computed.keys() if actual.get(k) != computed.get(k))
        evidence.append((r["history_id"], rid, r["original_kind"], source["record_path"], r["record_blob"],
                         r["fixed_origin"], origin, source["old_blob"], eq, json_sha(actual), json_sha(computed) if computed else "", ",".join(diff),r["reader_primary"]))
    put("851.tsv.gz", "history_id record_id kind record_path record_blob origin_commit origin_path origin_object replay stored_payload_sha256 regenerated_payload_sha256 differing_fields prior_reader", evidence)
    fields = []
    blocks = []
    for z in rows("r16_b_payload_dispositions.tsv.gz"):
        if not z["status"].startswith("③"):
            continue
        h, field = z["history_id"], z["original_field"]
        r, source, actual, computed = docmap[h]
        q = pfields[h, field]
        assert q["original_blob"] == source["old_blob"] and z["record_blob"] == r["record_blob"]
        keys = field.split("/")
        val = actual[keys[0]]
        generated = computed.get(keys[0])
        if len(keys) == 2:
            val = val[int(keys[1])]
            generated = generated[int(keys[1])] if generated else None
        assert json_sha(val) == z["field_sha256"]
        p = r["path"]
        nature, segments = ("生成值有差异；人工复读", [])
        if val == generated:
            nature, segments = field_witness(z, val, actual, env, r["original_kind"], docs[p])
        joined_ids = set()
        joined_st = Counter()
        for idx, (lo, hi, digest) in enumerate(segments, 1):
            if field == "implementation":
                # Fences and blank lines are not required to have R13 positions.
                within = docs[p].splitlines()[lo - 1:hi]
                require = {lo + j for j, line in enumerate(within) if line.strip() and not line.strip().startswith(("```", "~~~"))}
            else:
                require = set()
            hits = [(a, b, rid, state) for a, b, rid, state in oldrows[p] if lo <= b and a <= hi]
            mapped = {n for a, b, _, _ in hits for n in range(max(a, lo), min(b, hi) + 1)}
            missing = sorted(require - mapped)
            for _, _, rid, state in hits:
                if rid not in joined_ids:
                    joined_st[state] += 1
                    joined_ids.add(rid)
            blocks.append((h, field, idx, r["fixed_origin"], p, source["old_blob"], lo, hi, digest, compact(v[2] for v in hits), compact(missing)))
        fields.append((h, field, z["record_blob"], z["field_sha256"], nature, p, len(segments), compact(joined_ids), json.dumps(joined_st, ensure_ascii=False, sort_keys=True),
                       "只关闭迁移表示；正文技义按旧区间和未编号原行独立核" if segments else "保持待核"))
    put("fields.tsv", "history_id field record_blob field_sha256 replay origin parts original_r13_ids old_states handling", fields)
    put("field_spans.tsv.gz", "history_id field part origin_commit origin_path origin_blob old_start old_end content_sha256 covered_r13_ids missing_nonblank_code_lines", blocks)
    print("records", len(evidence), Counter(x[8] for x in evidence))
    print("fields", len(fields), Counter(x[4] for x in fields), "parts", len(blocks), "with missing code lines", sum(bool(x[-1]) for x in blocks))
    print("differences", [(x[0], x[11]) for x in evidence if x[8] == "字段差异须单读"][:20])


if __name__ == "__main__":
    main()
