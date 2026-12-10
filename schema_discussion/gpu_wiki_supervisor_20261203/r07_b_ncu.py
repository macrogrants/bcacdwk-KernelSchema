"""Verify one shipped B300 report by import and query the installed chip definitions."""
import csv
import hashlib
import io
import json
import re
import subprocess
from decimal import Decimal
from pathlib import Path
from r07_b_fetch import BASE, DEST, GEMM, MORAL, table

NCU = "/opt/nvidia/nsight-compute/2025.4.1/ncu"
metrics = {
    "dram__bytes_read.sum": "所有 DRAM 分区累计读字节",
    "dram__bytes_write.sum": "所有 DRAM 分区累计写字节",
    "gpu__time_duration.sum": "本 launch 的 GPU 时长，须配套读单位",
    "sm__throughput.avg.pct_of_peak_sustained_elapsed": "SM 吞吐指标相对持续峰值；elapsed 作比较时间，假定 SMSP 理想均衡",
    "smsp__issue_active.avg.pct_of_peak_sustained_active": "至少发出一条指令的 cycle 计数转 active 时段持续峰值百分比",
    "smsp__warps_eligible.avg.per_cycle_active": "平均每个 active cycle 具备发射条件的 warp 数；利用此字段核查发射准备度",
    "l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.sum": "global TMA load 从 L2 读入 L1TEX M-stage 的字节",
    "sm__cycles_elapsed.avg.per_second": "平均 elapsed SM cycles 除以秒；本报告原单位 hz",
}

def cli(*args):
    return subprocess.run([NCU, *args], capture_output=True, text=True, check=True).stdout

root = DEST / MORAL[0] / MORAL[1] / BASE
report = root / (GEMM + ".ncu-rep")
meta = json.loads((root / "gemm-profile-hot/metadata.json").read_text())
worker = json.loads((root / (GEMM + ".worker.json")).read_text())
assert worker["validation"]["first_launch"] == worker["validation"]["after_profiled_launch"] == "PASS"
version = cli("--version")
assert "2025.4.1.0 (build 37053803)" in version
assert "gb110" in re.split(r",\s*", cli("--list-chips").strip())
session = cli("--import", str(report), "--page", "session")
assert "2025.4.0.0 (build 36690805)" in session
assert "NVIDIA B300 SXM6 AC" in session
imp = list(csv.reader(io.StringIO(cli("--import", str(report), "--page", "raw", "--csv", "--print-units", "base"))))
with (root / (GEMM + ".csv")).open() as f:
    ref = list(csv.reader(f))
assert len(imp) == len(ref) == 3
rows = []
for k in ["ID","Kernel Name","Grid Size","Block Size","CC","device__attribute_display_name",*meta["metrics"]]:
    a = ref[0].index(k)
    b = imp[0].index(k)
    assert ref[1][a] == imp[1][b]
    left, right = ref[2][a],imp[2][b]
    if k in meta["metrics"]:
        assert abs(Decimal(left)-Decimal(right)) <= Decimal("0.01")
    else:
        assert left == right
    rows.append([k,left,right,imp[1][b], "same launch field" if k not in meta["metrics"] else "match at source precision"])
table("r07_b_ncu_replay.tsv",["field","author_csv","local_offline_import","base_unit","check"],rows)
case_key = "448ab852500e244b07dff024418c27e6d097f320:kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/0.csv"
case_csv = subprocess.run(["git", "-C", str(Path(__file__).resolve().parents[2]), "show", case_key], capture_output=True, text=True, check=True).stdout
case_header = next(r for r in csv.reader(io.StringIO(case_csv)) if "gpu__time_duration.sum" in r and "Kernel Name" in r)
rows=[]
for k,note in metrics.items():
    base = k.split(".")[0]
    args = ["--query-metrics","--query-metrics-mode","suffix","--chip","gb110","--metrics",base]
    raw = cli(*args)
    record = next(s for s in raw.splitlines() if s.startswith(k+" "))
    name, typ, unit, _ = re.split(r"\s{2,}",record.strip(),maxsplit=3)
    assert name == k
    rows.append([name,typ,unit,note,"present" if k in imp[0] else "absent",
                 "present" if k in case_header else "absent",
                 NCU+" "+" ".join(args),hashlib.sha256(raw.encode()).hexdigest()])
table("r07_b_ncu_metrics.tsv",["full_name","collector_type","catalog_unit","self_authored_meaning","Moral_BF16_report","H1_case_0_status","offline_requery","stdout_sha256"],rows)
