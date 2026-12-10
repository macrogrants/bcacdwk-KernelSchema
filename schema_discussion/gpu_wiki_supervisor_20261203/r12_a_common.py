"""R12A 的证据均从固定原件或已授权接口读取。"""
import csv
import gzip
import hashlib
import io
import json
import subprocess
import urllib.request
from pathlib import Path

D = Path(__file__).resolve().parent
COL = Path.home() / "gpu_wiki_collect_20261203"
AKA_SHA = "e09aea9a1c888171d188559398e9d9ebe5b9eadf"
AKA = COL / "h1/aka" / AKA_SHA
PRIVATE = "448ab852500e244b07dff024418c27e6d097f320"
CASE = "kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm"
ATH_SHA = "4b36474c3b9525e96d13427d5a241792c306bb60"
KB = Path.home() / "athanor/b300kb"
MORAL_SHA = "b6d72b970142dbed778212e25b1e73cb0abf3a38"
MORAL = COL / "h3/Antoniomv7/gb300-microbench" / MORAL_SHA
STUDY = MORAL / "runs/study-20261021T202311Z"
CYCLE_SHA = "8cc965b1593e5e050b178bb62fbbdc9be0d184e8"
CYCLE = COL / "h3/CycleScope-project/CycleScope" / CYCLE_SHA
NAP = COL / "h3/gpu004/napkin-math-gpu/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7"
LOCAL = COL / "h3/local/r8-sm103"
HARD = "hardware/nvidia/B300_hardware_datasheet.md#"
MEM = "microbench/nvidia/B300/memory.md#"
INS = "microbench/nvidia/B300/instructions.md#"
PTX = "programming/ptx/b300-blockscaled-mma.md#"
PROF = "profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#"
PUBLIC = "profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#"

def table(file):
    p = D / file
    with (gzip.open(p, "rt") if p.suffix == ".gz" else p.open()) as f:
        r = csv.DictReader(f, delimiter="\t")
        _ = r.fieldnames
        result = []
        while True:
            line = r.line_num + 1
            try:
                row = next(r)
            except StopIteration:
                return result
            result.append((line, row))

def write(stem, columns, records):
    p = D / ("r12_a_" + stem + ".tsv")
    with p.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(columns.split() if isinstance(columns, str) else columns)
        for row in records:
            w.writerow(row)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def git(repo, revision, path):
    return subprocess.check_output(["git", "-C", repo, "show", revision + ":" + path])

def case_csv():
    return list(csv.reader(io.StringIO(git(D.parent.parent, PRIVATE, CASE + "/performance/ncu/0.csv").decode())))

def pointer(item, path):
    if not path:
        return item
    assert path.startswith("/")
    for part in path[1:].split("/"):
        key = part.replace("~1", "/").replace("~0", "~")
        item = item[int(key)] if isinstance(item, list) else item[key]
    return item

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent":"GPU-reference-recheck", "Accept-Encoding":"identity"})
    with urllib.request.urlopen(req, timeout=28) as response:
        return response.read()

def read_json(p):
    return json.loads(p.read_bytes())
