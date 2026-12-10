"""Offline cross-check of R8/B's scope, original objects, source rows and joins."""
import csv
import gzip
import hashlib
import json
import statistics
import tarfile
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path
from r07_b_fetch import ARCHIVE, ARCHIVE_SHA, DEST, DISC, MORAL, NAPKIN
from r08_b_reports import ROOT, DUR, READ, WRITE, TMA, FOCUS

def read(name):
    p=DISC/name
    with (gzip.open(p,"rt") if p.suffix==".gz" else p.open()) as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    assert all(None not in row and None not in row.values() for row in rows),p
    return rows

def main():
    assets=set()
    for manifest in ["r08_b_assets.tsv","r08_b_cpu_assets.tsv","r08_b_flash_assets.tsv"]:
        for row in read(manifest):
            path=DEST/row["local_relative_to_h3"]; data=path.read_bytes()
            assert hashlib.sha256(data).hexdigest()==row["sha256"] and len(data)==int(row["bytes"])
            assert hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==row["git_blob"]
            assets.add(path)
    member_manifest=read("r08_b_members.tsv"); members={r["moral_tar_member"]:r for r in member_manifest}
    assert len(members)==len(member_manifest)==155
    archive=DEST/MORAL[0]/MORAL[1]/ARCHIVE
    assert hashlib.sha256(archive.read_bytes()).hexdigest()==ARCHIVE_SHA
    with tarfile.open(archive) as tf:
        assert len(tf.getmembers())==171
        assert {i.name for i in tf if i.isfile()}==set(members)
        for name,rec in members.items():
            data=(DEST/rec["local_relative_to_h3"]).read_bytes()
            assert data==tf.extractfile(name).read() and hashlib.sha256(data).hexdigest()==rec["sha256"]
    routes=read("r08_b_study_routes.tsv")
    assert {r["member"] for r in routes}==set(members)
    raw=read("r08_b_study_rows.tsv.gz"); cols=read("r08_b_csv_tables.tsv")
    by=defaultdict(list)
    for r in raw:by[r["member"]].append(r)
    for x in cols:
        count=int(x["data_rows"])
        if x["stratum"]=="author NCU raw CSV":continue
        assert len(by[x["member"]])==count
        src=DEST/members[x["member"]]["local_relative_to_h3"]
        with src.open() as f:
            for i,(a,b) in enumerate(zip(csv.DictReader(f),by[x["member"]],strict=True),2):
                assert i==int(b["original_line"]) and dict(a)==json.loads(b["fields_as_original_strings"])
    assert len(raw)==36541 and len(cols)==77
    variants=read("r08_b_launches.tsv"); fields=read("r08_b_report_fields.tsv.gz"); present=read("r08_b_presence.tsv")
    assert len(variants)==len({x["sha256"] for x in variants})==34
    assert Counter(x["family"] for x in variants)=={"BF16 GEMM":9,"TMA calibration":1,"memory_paths":18,"umma_throughput":6}
    assert len(fields)==sum(int(x["checked_columns"]) for x in variants)==9601
    assert len(present)==len(FOCUS)*len(variants)==544
    for r in variants:
        a=[x for x in fields if x["report"]==r["report"]];assert len(a)==int(r["checked_columns"])
        assert [int(x["csv_column_1based"]) for x in a]==list(range(1,1+len(a)))
        path=ROOT/r["author_csv"]
        with path.open() as f:hdr,units,vals=list(csv.reader(f))
        for key,u,v,x in zip(hdr,units,vals,a,strict=True):
            assert x["field"]==key and x["reported_base_unit"]==u and (x["author_and_import_value"]==v or x["author_and_import_value"].startswith("[原值已核"))
        assert r["passes"]=="1.00" and r["collector"].startswith("2025.4.0.0") and r["importer"].startswith("2025.4.1.0")
        if r["dram_read_byte"]:assert abs((Decimal(r["dram_read_byte"])+Decimal(r["dram_write_byte"]))/Decimal(r["gpu_ns"])-Decimal(r["derived_dram_GBps"]))<Decimal("1e-6")
    cases=read("r08_b_case_scope.tsv");assert len(cases)==10 and int(cases[0]["kernel_rows"])==5
    metrics=read("r08_b_metrics.tsv");assert {x["full_key"] for x in metrics}==set(FOCUS)
    assert sum(x["L20D_case0_presence"]=="present" for x in metrics)==5
    for r in metrics:assert int(r["B300_reports_present"])==sum(x["presence"]=="present" for x in present if x["metric"]==r["full_key"])
    assert len(read("r08_b_gemm_pairs.tsv"))==18
    assert len(read("r08_b_aggregate_audit.tsv"))==42
    assert len(read("r08_b_study_json.tsv.gz"))==1667 and len(read("r08_b_study_logs.tsv.gz"))==776
    cpu=read("r08_b_cpu_reproduction.tsv");assert len(cpu)==16 and all(x["author_sha256"]==x["replay_sha256"] and x["status"]=="identical bytes" for x in cpu)
    assert len(read("r08_b_napkin_runs.tsv"))==4 and len(read("r08_b_napkin_shapes.tsv"))==40
    assert len(read("r08_b_napkin_fields.tsv.gz"))==7495
    nv=read("r08_b_nvbandwidth.tsv")
    assert (len(nv),sum(x["original_value"]!="N/A" for x in nv),len({x["testcase"] for x in nv}))==(30,20,10)
    assert sum(x["original_value"]!="N/A" and x["unit"]=="ns/access" for x in nv)==4
    assert sum(bool(x["label_vs_payload"]) for x in nv)==8
    assert [x["payload_direction_or_load_endpoints"] for x in nv if x["testcase"]=="device_to_device_memcpy_read_ce" and x["row"]=="0" and x["col"]=="1"]==["GPU1 -> GPU0"]
    assert len(read("r08_b_flash_missing.tsv"))==6 and len(read("r08_b_flash_fields.tsv"))==677
    assert len(read("r08_b_official.tsv"))==19 and len(read("r08_b_nv_tool.tsv"))==20
    assert len(read("r08_b_h2_pairs.tsv"))==73 and len(read("r08_b_gaps.tsv"))==14 and len(read("r08_b_sources.tsv"))==20
    unique_local=assets|{DEST/x["local_relative_to_h3"] for x in member_manifest}
    print(f"{len(unique_local)} distinct original objects covered by R8/B manifests ({sum(p.stat().st_size for p in unique_local)} bytes). 155/155 members; 34/34 reports; 9601 fields; 36541 study rows; 16/16 regenerated products; 20/30 populated nvbandwidth cells; 14/14 issues.")
if __name__=="__main__":main()
