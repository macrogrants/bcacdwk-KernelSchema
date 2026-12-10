"""Check all R7/B asset, source, issue and report links offline."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from r07_b_fetch import BASE, DEST, DISC, GEMM, MORAL

def read(name):
    with (DISC/name).open() as stream:
        records = list(csv.DictReader(stream,delimiter="\t"))
    assert all(None not in r and None not in r.values() for r in records),name
    return records

a=read("r07_b_assets.tsv")
for row in a:
    obj=(DEST / row["local_relative_to_h3"]).read_bytes()
    assert hashlib.sha256(obj).hexdigest()==row["sha256"] and len(obj)==int(row["bytes"])
assert len(a)==len({r["local_relative_to_h3"] for r in a})==34
members=read("r07_b_study_members.tsv")
assert len(members)==155 and sum(r["retention"]=="sample" for r in members)==13
reports=[r for r in members if r["member_in_verified_archive"].endswith(".ncu-rep")]
assert len(reports)==len({r["sha256"] for r in reports})==34
assert sum("/gemm-profile-hot/" in r["member_in_verified_archive"] for r in reports)==10
assert sum("/campaign-" in r["member_in_verified_archive"] for r in reports)==24
for m in members:
    if m["retention"]=="sample":
        assert any(r["fixed_origin"].endswith("!"+m["member_in_verified_archive"]) and r["sha256"]==m["sha256"] for r in a)
facts=read("r07_b_source_rows.tsv")
assert len(facts)==len({r["id"] for r in facts})==56
assert len([r for r in facts if r["id"].startswith("NV-")])==20
assert Counter(x["fixed_source"].split("/")[3] for x in facts)=={"Antoniomv7":21,"gpu004":25,"CycleScope-project":10}
assert all(re.search(r"/blob/[0-9a-f]{40}/", r["fixed_source"]) for r in facts)
assert [x["r6_question_group"] for x in read("r07_b_gaps.tsv")]==[x["question_group"] for x in read("r06_a_r7.tsv")]
assert len(read("r07_b_candidates.tsv"))==19 and len(read("r07_b_r8_queue.tsv"))==7
metrics=read("r07_b_ncu_metrics.tsv")
assert len(metrics)==8 and sum(r["H1_case_0_status"]=="present" for r in metrics)==1
assert sum(r["Moral_BF16_report"]=="present" for r in metrics)==5
replay=read("r07_b_ncu_replay.tsv")
assert len(replay)==11
vals={r["field"]:r["local_offline_import"] for r in replay}
assert abs((float(vals["dram__bytes_read.sum"])+float(vals["dram__bytes_write.sum"]))/float(vals["gpu__time_duration.sum"])-1307.5837104072398)<1e-8
metadata=json.loads((DEST/MORAL[0]/MORAL[1]/BASE/"gemm-profile-hot/metadata.json").read_text())
assert metadata["warmup_launches"]==5 and GEMM.split("/")[-1] in metadata["captures"]
assert metadata["gpu"]["name"]=="NVIDIA B300 SXM6 AC"
print("14 R6 groups; 19 candidates; 56 experimental/metadata facts; 34 local files; 155 archive files/34 reports; 8 catalog queries; 11 verified fields.")
