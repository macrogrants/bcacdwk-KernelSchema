"""Recheck the frozen R06B answers, fixed API receipts, H1 joins and reader links."""
import csv
import gzip
import hashlib
import json
import os
import re
import subprocess
from collections import Counter
from functools import cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import mistune

D = Path(__file__).resolve().parent
W = D.parents[1] / "gpu_wiki"
P = Path.home() / "gpu_wiki_gap_collect_20261204/gap06_b"


def read(path):
    with (gzip.open(path, "rt") if path.suffix == ".gz" else path.open()) as fp:
        return list(csv.DictReader(fp, delimiter="\t"))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def uids(item):
    if isinstance(item, list):
        return set().union(*(uids(x) for x in item))
    if not isinstance(item, dict):
        return set()
    out = set()
    for key, value in item.items():
        if key in ("id", "uid") and isinstance(value, str) and ":" in value:
            out.add(value)
        elif key != "query":
            out.update(uids(value))
    return out


old = {r["uid"] for r in read(D.parent / "gpu_wiki_supervisor_20261203/r18_fix_a_ath_union.tsv.gz")}
assert len(old) == 4909
for f, count in [("gap01_b_new_ids.tsv", 4918), ("gap03_b_new_ids.tsv", 4930), ("gap04_b_new_ids.tsv", 4932)]:
    old.update(next(iter(r.values())) for r in read(D / f))
    assert len(old) == count
seen = set()
gets = {}
verbs = Counter()
for r in read(D / "gap06_b_receipts.tsv"):
    raw = (P / (r["短名"] + ".json")).read_bytes()
    assert sha(raw) == r["stdout_sha256"]
    obj = json.loads(raw)
    verbs[r["verb"]] += 1
    seen.update(uids(obj))
    if r["verb"] == "get":
        assert obj["found"]
        gets[obj["id"]] = obj
    if r["短名"] == "verify_complete":
        assert obj["ok"] and obj["n_pass"] == obj["n_checks"] == 8
        assert (obj["atoms"], obj["atoms_probe_harness"], obj["atoms_pending_review"]) == (6219, 6177, 42)
new = read(D / "gap06_b_new_ids.tsv")
assert seen - old == {r["UID"] for r in new} <= set(gets)
assert len(old | seen) == 4941
assert Counter(r["topic"] for r in new) == {"compute": 6, "sync": 3}
assert Counter(r["有效等级"] for r in new) == {"measured": 8, "blocked": 1}
for r in new:
    j = gets[r["UID"]]
    assert j["citation"] == r["正式源行"] and re.search(r":\d+$", j["citation"])
slices = read(D / "gap06_b_h2.tsv")
assert len(slices) == 35
assert sum(int(r["仍未具名"]) for r in slices) == 1278
assert len(seen) == 245
print("H2", dict(verbs), f"{len(seen)} distinct returned UIDs; 4932→4941, 1278 unnamed")

hist = read(D / "gap06_b_history.tsv")
oldhist = {r["source_ledger"] + ":" + r["row"]: r for r in read(D / "gap05_b_old_tool_scope.tsv") if r["R5B_review"] == "保留原处置"}
a = read(D / "gap06_a_history.tsv")
mounts = {r["mount"]: Path(r["read_from"]).expanduser() for r in read(D / "gap01_a_mounts.tsv")}


@cache
def content(repo, oid):
    args = ["git", "--no-optional-locks", "-C", str(repo), "cat-file", "blob", oid]
    return subprocess.check_output(args).decode().splitlines()


for r in hist:
    orig = oldhist[r["旧投影坐标"]]
    ar = a[int(r["R06A同一来源原区间"].split(":")[1]) - 2]
    assert (orig["blob"], orig["interval"]) == (ar["blob"], ar["interval"]) == (r["固定 blob"], r["原区间"])
    lines = content(mounts.get(r["父来源"], mounts["."]), r["固定 blob"])
    picked = []
    for token in r["原区间"].replace("(full object)", "").split(","):
        seg = list(map(int, token.split("-")))
        picked.extend(lines[n - 1].strip() for n in range(seg[0], seg[-1] + 1))
    assert len(picked) == int(r["区间行数"])
    assert sha("\n".join(picked).encode()) == r["摘取各行strip并LF拼接 SHA256"]
assert len({r['旧投影坐标'] for r in hist}) == len(hist) == len(oldhist) == 629
print("629/629 exact H1–H2 interval joins; 119 fixed blobs;", dict(Counter(r['本轮针对工具问题的结论'] for r in hist)))

class Nav(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links = []
        self.ids = set()
        self.feed(mistune.create_markdown(escape=False, plugins=["table"])(text))

    def handle_starttag(self, tag, attrs):
        att = dict(attrs)
        if tag == "a" and att.get("href"):
            self.links.append(att["href"])
        if att.get("id"):
            self.ids.add(att["id"])


@cache
def render(p):
    return Nav(p.read_text())


checks = read(D / "gap06_b_answers.tsv")
for a in [r["Wiki独立锚"] for r in checks] + [r["正式落点（只签所核字段）"] for r in hist if r["正式落点（只签所核字段）"]]:
    path, anc = a.split("#")
    assert anc in render(W / path).ids, a
files = read(D / "gap06_b_files.tsv")
count = 0
for r in files:
    f = W / r["正式相对路径"]
    for link in render(f).links:
        u = urlsplit(link)
        if u.scheme or u.netloc:
            continue
        target = (f.parent / unquote(u.path)).resolve() if u.path else f
        assert target.is_file() and target.is_relative_to(W), (f, link)
        assert not u.fragment or unquote(u.fragment) in render(target).ids, (f, link)
        count += 1
print(f"{len(checks)} answer anchors, {len(files)} edited files, {count} rendered local links")
def page_text(id):
    return next(W.rglob(id + "-*.md")).read_text()
def record(u):
    j = gets[u]
    raw = j["claim"]
    return json.loads(raw[raw.index("{"):] if "{" in raw else j["source_text"]["text"])

fp = record("c:compute_units_ext/7760738a")
assert fp["m8_sass"]["target_opcode_in_backedge"] == 1 and fp["m8_sass"]["expected"] == 32
assert fp["m2_latency_cyc"] is None and round(135210/131072,4) == 1.0316
for u in (r["UID"] for r in new if "grid_sched" in r["UID"]):
    v = record(u)
    text = page_text("E20016")
    for key in ("m_wall_us", "m_wall_us_med", "m_idle_frac"):
        assert str(v[key]) in text or f"{v[key]:.3f}" in text, (u,key)
tma = gets["q:arch/issue_cost.tma_load.default.resource_occupancy_cyc"]["source_text"]["text"]
for token in ("69.6", "6.21", "1.10", "40", "6937", "57.0", "941", "65536"):
    assert token in tma and token in page_text("E20027")
assert round(65536/941,1) == 69.6
assert round(100*(1-331802/396314),2) == 16.28 and round(100*(45411/39493-1),2) == 14.98
assert 233472//(115712+1024) == 2 and 233472//(114*1024+1024) == 1
assert round(100*880/(880+110),2) == 88.89
assert round(152.45/.56509,2) == 269.78 and round(100*383.456/504.256,2) == 76.04
assert round(100*(34.83/24.61-1),2) == 41.53
for q in ["G1","G2","G3","G4","G5","G6"]:
    assert sum(r["题"] == q for r in read(D/"gap06_b_r7.tsv")) == 1
print("Formal TMA sweep, FP4 failure, grid windows, bank/clock/SMEM/cache ratios, G1–G6 confirmed")
