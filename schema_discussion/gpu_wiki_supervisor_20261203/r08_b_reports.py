"""Import the entire public B300 study, verifying all raw fields and report settings."""
import csv
import gzip
import hashlib
import io
import json
import shlex
import subprocess
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal as D
from pathlib import Path
from r07_b_fetch import BASE, DEST, DISC, MORAL, table

ROOT=DEST/MORAL[0]/MORAL[1]/BASE
NCU="/opt/nvidia/nsight-compute/2025.4.1/ncu"
READ="dram__bytes_read.sum"
WRITE="dram__bytes_write.sum"
DUR="gpu__time_duration.sum"
TMA="l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.sum"
HZ="sm__cycles_elapsed.avg.per_second"
FOCUS=[READ,WRITE,DUR,TMA,HZ,"sm__throughput.avg.pct_of_peak_sustained_elapsed","smsp__issue_active.avg.pct_of_peak_sustained_active","smsp__warps_eligible.avg.per_cycle_active","dram__throughput.avg.pct_of_peak_sustained_elapsed","dram__bytes_read.sum.per_second","sm__cycles_active.max","sm__warps_active.avg.pct_of_peak_sustained_active","sm__maximum_warps_per_active_cycle_pct","launch__registers_per_thread","launch__shared_mem_per_block_allocated","profiler__replayer_passes"]
def readj(p): return json.loads(p.read_bytes())
def cli(*args):return subprocess.run([NCU,*args],check=True,capture_output=True,text=True).stdout
def sha(b):return hashlib.sha256(b).hexdigest()
def compact(d):return json.dumps(d,ensure_ascii=False,separators=(",",":"))
def writegz(name,headers,rows):
    with gzip.open(DISC/name,"wt",newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n");w.writerow(headers);w.writerows(rows)

def audit(p):
    rel=p.relative_to(ROOT)
    src=p.with_suffix(".csv")
    s=cli("--import",str(p),"--page","session","--csv")
    fields={k:v for rec in csv.reader(io.StringIO(s)) if len(rec)==2 for k,v in [rec]}
    cmd=shlex.split(fields["Profiler Command Line"])
    opts=cmd[:cmd.index("--")]
    arg=cmd[cmd.index("--")+1:]
    def opt(k,default=""):
        return opts[opts.index(k)+1] if k in opts else default
    replay,cc,cache,boost=map(opt,["--replay-mode","--clock-control","--cache-control","--pipeline-boost-state"])
    target=fields["Nsight Compute Target"]
    assert fields["display_name"]=="NVIDIA B300 SXM6 AC" and fields["multiprocessor_count"]=="148" and target.startswith("2025.4.0.0 (build 36690805)")
    out=cli("--import",str(p),"--csv","--page","raw","--print-units","base","--print-fp","--print-kernel-base","function")
    raw=list(csv.reader(io.StringIO(out)))
    with src.open() as f: orig=list(csv.reader(f))
    assert raw==orig, (rel,[(i,k,a,b) for i,(k,a,b) in enumerate(zip(orig[0],orig[2],raw[2])) if a!=b][:10])
    assert len(raw)==3 and len(raw[0])==len(set(raw[0]))
    unit=dict(zip(raw[0],raw[1])); val=dict(zip(raw[0],raw[2]))
    assert val["ID"]=="0" and val["device__attribute_display_name"]==fields["display_name"] and val["CC"]=="10.3"
    assert cc==cache=="none" and boost=="dynamic"
    curr=ROOT/rel.parts[0]; metadata=readj(curr/"metadata.json")
    assert metadata["git_commit"]=="5f6902c536a2d35183d2d2cbe0ec2561364f4884" and metadata["gpu"]["name"]==fields["display_name"]
    req=opt("--metrics").split(",")
    kernel=val["Kernel Name"]
    shape=variant=population=worker=join=warm=cal=""
    if rel.parts[0].startswith("campaign"):
        idx=readj(curr/"ncu/index.json")["cases"]
        i,x=next((i,x) for i,x in enumerate(idx) if x["report"]==p.name)
        assert x["kernel_name"]==kernel and x["csv"]==src.name and replay=="kernel" and opt("--launch-count")=="1"
        assert set(req)==set(x["metrics"])
        for k,v in x["metrics"].items():
            assert D(str(v))==D(val[k]) and unit[k]==x["units"][k]
        variant=x["method"]; population=x["section"];shape=compact({k:v for k,v in x.items() if k in ["stages","bytes_in_flight_kib","depth","n"]})
        join=f"{rel.parts[0]}/ncu/index.json#/cases/{i}"
        warm="0 ms" if population=="memory_paths" else "0 warmup iterations"
    elif p.stem=="calibration_tma_stream":
        x=metadata["l2_read_metric"];assert set(req)==set(x["metrics"])
        for k,v in x["metrics"].items():assert D(str(v))==D(val[k]) and unit[k]==x["units"][k]
        shape=compact(x["benchmark"]);population="TMA calibration"; variant="tma"
        assert kernel==x["benchmark"]["kernel_name"];join="gemm-profile-hot/metadata.json#/l2_read_metric"
        assert arg[arg.index("--warmup-ms")+1]=="0"
        warm="0 ms";cal=str(x["useful_bytes"])
    else:
        w=readj(p.with_suffix(".worker.json"));worker=rel.with_suffix(".worker.json").as_posix()
        assert w["validation"]["first_launch"]==w["validation"]["after_profiled_launch"]=="PASS"
        shape,variant=w["label"].split("/")
        assert variant==w["variant"] and p.stem in metadata["captures"] and int(metadata["warmup_launches"])==5
        assert replay=="application" and opt("--nvtx-include")==metadata["nvtx_range"]+"/"
        assert set(req)==set(metadata["metrics"])
        with (ROOT/"analysis/gemm_profile.csv").open() as f: z=list(enumerate(csv.DictReader(f),2))
        i,x=next((i,x) for i,x in z if x["shape_id"]==shape and x["variant"]==variant)
        assert x["kernel_name"]==kernel and x["validation"]=="PASS"
        for k,col,factor in [(READ,"dram_read_bytes",1),(WRITE,"dram_write_bytes",1),(TMA,"l2_tma_read_bytes",1),(DUR,"profiled_duration_us",1000),(HZ,"profiled_sm_clock_mhz",1000000)]:
            assert abs(D(val[k])-D(x[col])*factor)<D(".01")
        population="BF16 GEMM";join=f"analysis/gemm_profile.csv:{i}";warm="5 ordinary launches after first validation";cal=""
    sensitive={"Host Name"}
    cells=[[rel.as_posix(),i+1,k,u,"[原值已核，部署字段仅回原件]" if k in sensitive or ("uuid" in k.lower()) else v,
            "explicit metric" if k in req else "reported field", "exact"] for i,(k,u,v) in enumerate(zip(*raw))]
    presence=[[rel.as_posix(),k,"present" if k in val else "absent",unit.get(k,""),val.get(k,""),"requested" if k in req else ("reported" if k in val else "")] for k in FOCUS]
    gbps=(D(val[READ])+D(val[WRITE]))/D(val[DUR]) if all(k in val for k in (READ,WRITE,DUR)) else ""
    smem=val.get("launch__shared_mem_per_block_allocated","")
    info=[rel.as_posix(),sha(p.read_bytes()),rel.with_suffix(".csv").as_posix(),sha(src.read_bytes()),len(cells),population,join,worker,shape,variant,kernel,val["ID"],val["Device"],val["Context"],val["Stream"],val["Grid Size"],val["Block Size"],val["CC"],fields["display_name"],fields["multiprocessor_count"],fields["total_memory"],fields["Created"],fields["CUDA Version"],metadata["gpu"]["driver_version"],target,"2025.4.1.0 build 37053803",replay,cc,cache,boost,warm,opt("--nvtx-include"),opt("--launch-count")," ".join(arg).replace("/workspace/",""),",".join(req),val.get("profiler__replayer_passes",""),val.get(READ,""),val.get(WRITE,""),val.get(DUR,""),val.get(TMA,""),val.get(HZ,""),str(round(gbps,6)) if gbps!="" else "",val.get("launch__registers_per_thread",""),smem,cal]
    return info,cells,presence

def tile_pairs():
    with (DISC/"r08_b_launches.tsv").open() as f:
        data=list(csv.DictReader(f,delimiter="\t"))
    groups={}
    for launch in data:
        if launch["family"]=="BF16 GEMM":
            groups.setdefault(launch["shape_or_config"],{})[launch["method"]]=launch
    pair_rows=[]
    for shape,variants in groups.items():
        assert set(variants)=={"persistent_2cta","persistent_2cta_256x256","heuristic_first_supported"}
        workers=[readj(ROOT/item["passed_worker"]) for item in variants.values()]
        hashes={tuple(sorted(w["operands_sha256"].items())) for w in workers}
        assert len(hashes)==1
        left=variants["persistent_2cta"];right=variants["persistent_2cta_256x256"]
        for item in (left,right):
            m,n,k,_=map(int,shape.split("x"))
            wide=256 if item is right else 128
            predicted=(2*m*n*k)//256+(2*m*n*k)//wide
            assert D(item["tma_byte"])==predicted
        fields=["tma_byte","dram_read_byte","dram_write_byte","gpu_ns","derived_dram_GBps","sm_hz"]
        for field in fields:
            a=D(left[field]);b=D(right[field])
            pair_rows.append([shape,field,dict(next(iter(hashes)))["a"],dict(next(iter(hashes)))["b"],left["report"],left["joined_author_row"],left[field],right["report"],right["joined_author_row"],right[field],str((b-a)/a*100),"one report per tile; all 3 workers identical input digests, first+after PASS"])
    table("r08_b_gemm_pairs.tsv","shape field a_sha256 b_sha256 tile128_report tile128_analysis_row tile128_value tile256_report tile256_analysis_row tile256_value relative_change_percent population_and_join".split(),pair_rows)

def main():
    assert "2025.4.1.0 (build 37053803)" in cli("--version")
    reports=sorted(ROOT.rglob("*.ncu-rep"))
    with ThreadPoolExecutor(max_workers=3) as pool: all_results=list(pool.map(audit,reports))
    rows,cells,keys=[],[],[]
    for row,cs,ks in all_results:rows.append(row);cells.extend(cs);keys.extend(ks)
    assert len(rows)==len({r[1] for r in rows})==34
    table("r08_b_launches.tsv","report sha256 author_csv csv_sha256 checked_columns family joined_author_row passed_worker shape_or_config method kernel launch_id device context stream grid block cc gpu sm_count device_visible_bytes session_created session_cuda driver collector importer replay clock_control cache_control pipeline_boost preprofile_warmup nvtx_range launch_count_filter application_argv requested_keys passes dram_read_byte dram_write_byte gpu_ns tma_byte sm_hz derived_dram_GBps registers_per_thread shared_alloc_B calibration_useful_B".split(),rows)
    writegz("r08_b_report_fields.tsv.gz",["report","csv_column_1based","field","reported_base_unit","author_and_import_value","origin","author_vs_import"],cells)
    table("r08_b_presence.tsv",["report","metric","presence","report_unit","report_value","explicit_or_reported"],keys)
    tile_pairs()
    print(len(rows),len(cells),len(keys))
if __name__=="__main__":main()
