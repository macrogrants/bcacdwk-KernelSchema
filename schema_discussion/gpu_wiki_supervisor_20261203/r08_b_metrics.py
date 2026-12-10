"""Query the installed GB110 definitions and inspect the bounded private case in place."""
import csv
import hashlib
import io
import json
import re
import subprocess
from pathlib import Path
from decimal import Decimal
from collections import Counter
from r07_b_fetch import DISC, table
from r08_b_reports import FOCUS, cli, NCU, DUR

REV="448ab852500e244b07dff024418c27e6d097f320"
BASE="kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/"
PK=DISC.parents[1]
def git(*args):return subprocess.check_output(["git","-C",str(PK),*args])
def body(p):return git("show",REV+":"+BASE+p)
def case():
    paths=git("ls-tree","-r","--name-only",REV,"--",BASE).decode().splitlines()
    exports=sorted(f for f in paths if f.startswith(BASE+"performance/ncu/"))
    expected=[BASE+f"performance/ncu/{i}.csv" for i in range(10)]+[BASE+"performance/ncu/result.json"]
    assert set(exports)==set(expected) and not any(p.endswith((".ncu-rep",".ncu-repz")) for p in paths)
    j=json.loads(body("performance/ncu/result.json")); c=json.loads(body("performance/CERTIFIED_BEST.json"))
    assert c["tree"]==j["formal_candidate_tree"] and all(c[k]["full_pass"] for k in ("domain","fixed"))
    for k,d in [("candidate",j["source_files"]),("problem",j["contract_sha256"])]:
        for f,v in d.items():
            assert hashlib.sha256(body(k+"/"+f)).hexdigest()==v
    assert j["environment"]["name"]=="NVIDIA L20D" and "2025.4.1.0" in j["environment"]["ncu"]
    results=[]; main=None; case_units=None
    for num in range(10):
        file=f"performance/ncu/{num}.csv"
        rows=list(csv.reader(io.StringIO(body(file).decode())))
        hidx=next(i for i,r in enumerate(rows) if "Kernel Name" in r and DUR in r);h=rows[hidx];units=rows[hidx+1];rdata=rows[hidx+2:]
        valid=j["shapes"][str(num)]
        native=valid["kernels"]
        assert len(native)==5 and sum(map(len,native))==len(rdata)
        if num==0:assert all(len(a)==1 and "mxf4_gemm_kernel" in a[0]["name"] for a in native)
        pos=0
        for i,launched in enumerate(native):
            total=Decimal(0)
            for launch in launched:
                r=rdata[pos];pos+=1
                assert r[h.index("Kernel Name")]==launch["name"] and units[h.index(DUR)]=="ns"
                micro=Decimal(r[h.index(DUR)])/1000
                assert abs(micro-Decimal(str(launch["duration_us"])))<Decimal("1e-9")
                assert r[h.index("device__attribute_display_name")]=="NVIDIA L20D" and r[h.index("CC")]=="10.3"
                total+=micro
            assert abs(total-Decimal(str(valid["samples_us"][i])))<Decimal("1e-9")
        if num==0:main=h;case_units=units
        results.append([REV,BASE+file,hashlib.sha256(body(file)).hexdigest(),num,hidx+1,hidx+2,f"{hidx+3}..{hidx+2+len(rdata)}",len(native),len(rdata),"kernel names, each duration, capture sum / JSON match","case 0" if num==0 else "other input; distinct launches",";".join(k for k in FOCUS if k in h),"原报告权利未明；只登记表头、行号、单位和核对状态"])
    table("r08_b_case_scope.tsv","private_revision original_file sha256 shape header_line unit_line data_lines captures kernel_rows matched decision relevant_keys rights".split(),results)
    return main,case_units

M={
"dram__bytes_read.sum":("所有 DRAM 单元实例读字节之和","物理 DRAM 读量","metrics-entities"),
"dram__bytes_write.sum":("所有 DRAM 单元实例写字节之和","物理 DRAM 写量","metrics-entities"),
"gpu__time_duration.sum":("报告中匹配 launch 的 GPU 时长；按单位行读时基","same-launch elapsed time","metrics-entities"),
"l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.sum":("global TMA load 从 L2 进入 L1TEX M-stage 的累计字节","计数位置为 L2→L1TEX，跨实例求和","metrics-naming-conventions"),
"sm__cycles_elapsed.avg.per_second":("平均 SM elapsed 周期换算到每秒；用 SM 时钟域","跨 SM 取平均，再转 Hz","cycle-metrics"),
"sm__throughput.avg.pct_of_peak_sustained_elapsed":("SM 吞吐综合量取构成它的管线计数器利用率最大值，定义假设 SMSP 负载理想均衡","按 elapsed 周期的 sustained peak，跨实例平均；需要定位时可查 breakdown","metrics-overview"),
"smsp__issue_active.avg.pct_of_peak_sustained_active":("SMSP 发出指令的周期数，以活跃时持续峰值表示","SMSP active 周期窗口及 sustained peak","metrics-entities"),
"smsp__warps_eligible.avg.per_cycle_active":("每 SMSP 的可发射 warp 数按活跃周期归一","每 active cycle，跨 SMSP 平均","metrics-entities"),
"dram__throughput.avg.pct_of_peak_sustained_elapsed":("DRAM 吞吐所达持续峰值百分比","elapsed 时段，按工具 GB110 的持续峰值","metrics-entities"),
"dram__bytes_read.sum.per_second":("DRAM 读取字节总量换算为速率","原目录为 byte/s；总字节与持续时间另读原键","metrics-entities"),
"sm__cycles_active.max":("至少有一个 warp 在途的 SM 周期，在所有 SM 中取最大","active cycles，以 SM 自身时钟计","cycle-metrics"),
"sm__warps_active.avg.pct_of_peak_sustained_active":("SM 实际活跃 warp 相对可持续峰值的比例，供 achieved occupancy","每个 SM 的 active 时段","metrics-entities"),
"sm__maximum_warps_per_active_cycle_pct":("launch 配置允许的理论 occupancy","理论 active warps / 最大值；核 launch 资源门禁","occupancy-metrics"),
"launch__registers_per_thread":("被报告 kernel 每线程分配的寄存器数","register/thread；配套查 block 分配及 occupancy limit","launch-metrics"),
"launch__shared_mem_per_block_allocated":("每 block 分配的共享内存","byte/block；区分 static、dynamic、driver 各项","launch-metrics"),
"profiler__replayer_passes":("NCU 为该结果执行的 profiling pass 总数","pass；与 benchmark 的预热或统计重复各自计量","profiler-metrics")}
GUIDE="https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#"
def mainrun():
    h,units=case();rows=[]; summary={}
    with (DISC/"r08_b_presence.tsv").open() as f:ps=list(csv.DictReader(f,delimiter="\t"))
    assert "gb110" in cli("--list-chips").strip().split(", ")
    for k in FOCUS:
        base=k.split(".")[0];args=["--query-metrics-mode","suffix","--chip","gb110","--metrics",base]
        out=cli(*args)
        res=next((line for line in out.splitlines() if line.startswith(k+" ")),None)
        scope="GB110 suffix catalog"
        if res:_,t,u,_=re.split(r"\s{2,}",res.strip(),maxsplit=3)
        else:
            assert k in FOCUS[-4:] and "don't have suffixes" in out
            t="launch/occupancy/profiler field"
            u=next(r["report_unit"] for r in ps if r["metric"]==k and r["presence"]=="present")
            scope="本次 suffix 查询无项；版本手册 + 实际 raw 表头及单位"
        access=[r for r in ps if r["metric"]==k and r["presence"]=="present"]
        if access:assert len({r["report_unit"] for r in access})==1
        m=M[k]; private=h.index(k) if k in h else None
        rows.append([k,t,u,scope,m[0],m[1],GUIDE+m[2],len(access),sum(r["explicit_or_reported"]=="requested" for r in access),len(ps)//len(FOCUS)-len(access),("present" if private is not None else "absent"),private+1 if private is not None else "",units[private] if private is not None else "",NCU+" "+" ".join(args),hashlib.sha256(out.encode()).hexdigest()])
    table("r08_b_metrics.tsv","full_key catalog_or_field_type original_unit availability_basis self_authored_definition denominator_or_scope official_chapter B300_reports_present B300_explicitly_requested B300_reports_absent L20D_case0_presence L20D_csv_column L20D_unit offline_catalog_command response_sha256".split(),rows)
if __name__=="__main__":mainrun()
