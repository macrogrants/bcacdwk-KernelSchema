"""Rebuild the selected evidence facts. Read the R7 sample only."""
import csv
import json
from pathlib import Path

from r07_b_fetch import CYCLE, DEST, GEMM, MORAL, NAPKIN, STUDY, BASE, table

rows = []

def source(repo, path):
    return f"https://github.com/{repo[0]}/blob/{repo[1]}/{path}"

def root(repo):
    return DEST / repo[0] / repo[1]

def add(key, gap, url, coord, device, field, value, unit, conditions, relation, use):
    rows.append([key, gap, url, coord, device, field, value, unit, conditions, relation, use])

def json_file(path):
    return json.loads(path.read_text())

def data(path):
    with path.open() as f:
        return list(csv.DictReader(f))

sku = "NVIDIA B300 SXM6 AC"
study_root = root(MORAL) / BASE
archive_url = source(MORAL, f"data/{STUDY}.tar.gz")

def study(key, gap, member, coord, field, value, unit, conditions, relation, use):
    add(key, gap, archive_url, BASE + member + " " + coord, sku, field, value, unit, conditions, relation, use)

raw = GEMM + ".csv"
with (study_root / raw).open() as f:
    names, units, launch = list(csv.reader(f))
metric_context = "BF16/F32 output, 4096³×1, CuTe DSL persistent 2CTA 256×128; grid=(2,1,74) block=(192,1,1); 5 warmups; hot; application replay, cache/clock none, boost dynamic; target 2025.4.0.0 build 36690805; worker first+after PASS"
meta = json_file(study_root / "gemm-profile-hot/metadata.json")
for num, k in enumerate(meta["metrics"], 1):
    pos = names.index(k)
    study(f"GEM-{num}", "NCU case 0", raw, f"L2 units / L3 value; {k}; binary {GEMM}.ncu-rep",
          k, launch[pos], units[pos], metric_context, "H3独立原报告；H1 case 0 主行 r03_b_case.md", "profile/B300/2025.4.0.0#gemm-hot")
cal = meta["l2_read_metric"]
for i, (k, val) in enumerate(cal["metrics"].items(), 1):
    study(f"CAL-{i}", "TMA 和 multicast 合同", "gemm-profile-hot/metadata.json",
          "l2_read_metric.metrics." + k, k, val, cal["units"][k],
          "独立校准 tma_benchmark_kernel, 4 stages, 64 KiB/SM; useful 17226006528 B; 原机查询设备 NVIDIA B300 SXM6 AC (GB110); 单 TMA 路径", "同源校准，未测 multicast mask 或 peer 请求", "profile/B300/2025.4.0.0#tma-byte-calibration")

for i, field, unit in [(1,"name","text"),(2,"power_limit","W"),(3,"driver_version","version")]:
    study(f"ENV-{i}", "卡型与部署", "gemm-profile-hot/metadata.json","gpu."+field, field, meta["gpu"][field], unit,
          "同一采集指纹；2026-10-21；build nvcc 13.1.80，环境和 session 的 CUDA 各自引用", "独立 SKU 条件；不将 NVIDIA L20D 映射到此 SKU", "hardware/B300#identity")

for line,d in enumerate(data(study_root / "campaign-1/raw/memory_paths.csv"),2):
    if (d["sample_index"],d["stages"],d["bytes_in_flight_per_sm"]) == ("0","2","16384"):
        study("MEM-"+d["method"],"发射与完成计量","campaign-1/raw/memory_paths.csv",f"L{line} effective_gbps","effective_gbps",d["effective_gbps"],"GB/s",
              f"{d['method']} sample 0, 148 SM, 2 stages, 16 KiB/SM; useful {d['useful_bytes']} B = 32 passes × {d['working_set_bytes']} B; CUDA event whole kernel {d['kernel_time_ms']} ms; validation OK",
              "独立全核有效搬运；H2 的 TMA 发射斜率另列","microbench/B300#memory-paths")
for line,d in enumerate(data(study_root / "analysis/memory_paths.csv"),2):
    if d["stages"]=="2" and d["bytes_in_flight_kib"]=="16":
        study("AVG-"+d["method"],"存储工作集与时钟","analysis/memory_paths.csv",f"L{line} mean_gbps","mean_gbps",d["mean_gbps"],"GB/s",
              f"{d['method']}，3 个 campaign，各 30 launch 先取中位，再对三个中位取均值；16 KiB/SM, 2 stages; 512+ MiB 实际 538312704 B; TMA 256-B wide unswizzled box",
              "源汇总，与 MEM 行同实验、统计分母另列","microbench/B300#memory-paths")
for line,d in enumerate(data(study_root / "campaign-1/raw/umma_throughput.csv"),2):
    if d["sample_index"]=="0" and d["n"]=="256" and d["depth"]=="256":
        study("UMMA-"+d["cta_group"],"发射与完成计量","campaign-1/raw/umma_throughput.csv",f"L{line} cycles_per_umma","cycles_per_umma",d["cycles_per_umma"],"cyc/UMMA",
              f"BF16, group {d['cta_group']}, M{d['m']}N256, depth=256, 1000 iterations; measured {d['elapsed_cycles']} cycles/{d['loop_elapsed_ns']} ns; issuing SM 142; readback OK; %clock64 bracketed by %globaltimer, not individual dependent latency",
              "独立计时窗；H2 旧 linear TMA 的 wait 位置仍待核","microbench/B300#mma-window")
for line,d in enumerate(data(study_root / "analysis/umma_power.csv"),2):
    study("PWR-"+d["method"],"存储工作集与时钟","analysis/umma_power.csv",f"L{line} mean_sm_clock_mhz","mean_sm_clock_mhz",d["mean_sm_clock_mhz"],"MHz",
          f"{d['method']}，三组板功耗遥测窗，10 s warm-up + 30 s; observed average board {d['mean_power_w']} W, {d['mean_temperature_c']} °C; limit 1100 W",
          "同实验板功率与 SM clock；访存探针没有热稳态匹配","hardware/B300#effective-clock")
for line,d in enumerate(data(study_root / "analysis/precision_cutedsl_vs_cublaslt.csv"),2):
    if d["shape_index"]=="0" and d["precision"]=="nvfp4":
        study("NVF4-"+d["implementation"],"MXFP4 输入与实现","analysis/precision_cutedsl_vs_cublaslt.csv",f"L{line} mean_kernel_time_us","mean_kernel_time_us",d["mean_kernel_time_us"],"us",
              f"{d['implementation']} NVFP4 4096³×1; scale {d['scale_dtype']} 16 elements; packed E2M1; FP32 output; same operands; alpha=1 beta=0; CUDA graph 5 warmups/20 samples, 3 repetitions; PASS",
              "独立 NVFP4 测量；H1 case 0 MXFP4/UE8M0 树和性能另列","programming/cute-dsl#block-scale-format")

nr = root(NAPKIN)
pf = "profiles/b300.measured.json"
np = json_file(nr / pf)
for k,unit in [("sm_count","SM"),("memory_bytes","byte"),("compute_capability","CC"),("device_name","text")]:
    add("CARD-"+k,"卡型与部署",source(NAPKIN,pf),"$."+k,sku,k,np[k],unit,
        "2×SXM6 AC, 2026-10-12T22:50:21Z; driver 610.57.04, CUDA 12.9; root fields; gemm_shapes has a different driver",
        "独立软件可见配置；同名 148 SM H1/H2 按各自设备","hardware/B300#identity")
folder = "profiles/nvbandwidth/b300x2/"
fp = folder+"nvbandwidth.json"
nv = json_file(nr/fp)["nvbandwidth"]
for item in nv["testcases"]:
    k=item["name"]
    for i,matrixrow in enumerate(item["bandwidth_matrix"]):
        for j,val in enumerate(matrixrow):
            if val=="N/A": continue
            latency = "latency" in k
            add(f"NV-{k}-{i}{j}", "内存与通信",source(NAPKIN,fp),
                f"nvbandwidth.testcases[name={k}].bandwidth_matrix[{i}][{j}]",sku,k,val,"ns" if latency else "GB/s",
                f"矩阵原轴 {item['bandwidth_description']}; row={i}, column={j}; nvbandwidth v0.10.0 82fc4e8; 2 GPUs, 512 MiB memcpy 参数, 7 samples median; driver 610.57.04; CUDA runtime 12090; --disableAffinity; " + ("pointer chase；延迟工作集按其代码" if latency else "每格单独测，两方向独立"),
                "独立双卡实测；历史 H2 本地/远端 TMA 与双向 P2P 另归原行","microbench/B300#p2p-matrix")
add("TOPO","内存与通信",source(NAPKIN,folder+"topo.txt"),"nvidia-smi topo -m / topo -p2p n / nvlink -s",sku,"P2P status","OK/OK","status",
    "GPU0→GPU1 和回程 OK, topo -m exit 255; 2×18 link status entries, 53.125 GB/s/link；状态不是复制实验的实传速率", "完整主机拓扑未知；本部署方向由矩阵给出","hardware/B300#topology")

cr = root(CYCLE)
refp = "suites/blackwell/full_gpu/reference.tsv"
with (cr/refp).open() as f:
    refs=list(csv.DictReader(f,delimiter="\t"))
shape={"CUF-DSL-BS-SM103-C04":"5120×5120×448×1, Float4E2M1FN, Float8E4M3FN / 16, Float16 output; tile128×128",
       "CUF-DSL-DENSE-F16-2CTA-C02":"1920×1920×832×1, Float16 A/B/output, Float32 accumulate, tile256×128"}
for line,d in enumerate(refs,2):
    case=d["case"]
    if case in shape:
        add(case,"NCU case 0",source(CYCLE,refp),f"L{line}; cases_cutlass.json id={case}; reference/ncu_runner.py:L171–182",sku,
            "sm__cycles_active.max; cycles_median",d["cycles_median"],"cycle",
            f"{shape[case]}; ordinal={d['launch_ordinal']}, grid={d['grid']} block={d['block']} cluster={d['cluster']}; 3 repeats min/max={d['cycles_min']}/{d['cycles_max']}, sm_clock={d['sm_clock_khz']} kHz; kernel replay/cache all/clock none; 2026.1.1.0 build 37634170",
            "原机 reference；同项目 sim 目录预测另立；未量 L20D case 0", "profile/B300/2026.1.1.0#active-cycles")
srcp="configs/mechanism_tree/blackwell/sources.json"
sc=[
("L1","存储工作集与时钟","memlat.b300.r2","L1","38.47","cyc/load","4 KiB warm; single-thread pointer chase, clock64; 32 samples per cell; spread 0"),
("L2","存储工作集与时钟","memlat.b300.r2.l2","L2","320.7","cyc/load","2 MiB warm; chain spread 1.7%; vs old single-load 305.4 = +5.02%; source sets experimental"),
("DRAM","存储工作集与时钟","memlat.b300.r2","DRAM","894.4","cyc/load","1 GiB random, pass 0, cache-control all; spread 6.2% exceeds 5% criterion; measured point retained, not installed"),
("RCP","独立链与依赖链","mechtree.w4.mufu_latency","MUFU.RCP/SIN paired slope","24","cyc/step","two GPUs, RCP/SIN + FADD/FMUL; author decomposes slope with consumer 6 cycles, isolated 18 inferred; pure RSQ/LG2/SQRT/TANH dependent chain slope 18"),
("TMA-S","发射与完成计量","tma_forms.b300.r5","UBLKCP.S.G service slope, 4 KiB dc0–1","68.93","cyc/op","orthogonal service slope over U vs completion; two-run mean; corrected one-process/family; dc0–1; old linear wait unknown"),
("TMA-C","发射与完成计量","tma_forms.b300.r5","UBLKCP.S.G completion, 4 KiB dc0–1","422.65","cycles","same run; tma_forms.b300.r5.experimental marks 4 KiB completion above 3% threshold"),
("MULT","TMA 和 multicast 合同","tma_forms.b300.r5","UBLKCP.S.G multicast completion_own 4 KiB","419.83","cycles","dc2+/cluster 2,4; rank0 own-destination; 4 KiB service 67.02 cyc/op flagged experimental (all multicast slopes over U∈{1,2,4}); no DRAM request count"),
("ALLOC","双 CTA TMEM 生命周期","mechtree.w1.tmem.alloc","UTCATOMSWS.2CTA alloc residual","114","cycles","two SXM6 AC, driver 580.159.03, nvcc 13.2.78; 1024/GPU; c128, median minus empty and wrapper-stall corrections; experimental; does not test subsequent alloc or dealloc ownership")]
for code,g,k,field,v,u,conditions in sc:
    source_lines=(cr/srcp).read_text().splitlines()
    ln=next(i for i,s in enumerate(source_lines,1) if '"'+k+'":' in s)
    add("C-"+code,g,source(CYCLE,srcp),f"L{ln} key={k} (.description,.evidence,.artifact)",sku,field,v,u,conditions,
        "作者来源记录；原 $A 本地样本未发布，相关 ATH 测量按原方法保留","microbench/B300#"+("pointer-chase" if code in {"L1","L2","DRAM"} else "instruction-windows"))
table("r07_b_source_rows.tsv",["id","r6_gap","fixed_source","original_coordinate","original_device","quantity","value","unit","method_and_boundary","link_to_prior_or_limits","intended_anchor"],rows)
