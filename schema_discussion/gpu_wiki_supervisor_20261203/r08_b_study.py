"""Map every CSV row, JSON leaf, figure and protocol log in the verified study."""
import csv
import json
import math
import statistics as st
from collections import defaultdict
from pathlib import Path
from r08_b_reports import ROOT, DISC, compact, readj, table, writegz

MROOT=ROOT.parent.parent
LOC="profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md"
RUNTIME="microbench/nvidia/B300"
def allcsv(p):
    with p.open(newline="") as f:return list(csv.DictReader(f))
def leaves(obj,prefix=""):
    if isinstance(obj,(dict,list)) and len(obj):
        for k,v in (obj.items() if isinstance(obj,dict) else enumerate(obj)):
            yield from leaves(v,prefix+"/"+str(k).replace("~","~0").replace("/","~1"))
    else:yield prefix,obj

def csvtopic(name):
    if "memory_paths" in name:return RUNTIME+"/memory.md#ldgsts-tma"
    if "umma_throughput" in name:return RUNTIME+"/instructions.md#tcgen05-mma"
    if "scaling" in name:return "hardware/nvidia/B300_hardware_datasheet.md#tensor-core"
    if "telemetry" in name or "sustained" in name or "stdout" in name or "umma_power" in name:return "hardware/nvidia/B300_hardware_datasheet.md#clock-power"
    if "precision" in name or name in ("operands","repetitions","validation"):return "programming/cute-dsl/b300-blockscaled-gemm.md#precision-comparison"
    if name=="gemm_profile":return LOC+"#bf16-gemm"
    return "hardware/nvidia/B300_hardware_datasheet.md#tensor-core"

def mapstudy():
    rows=[];vals=[];members=[];js=[];logrows=[];tables=[]
    for p in sorted(MROOT.joinpath("runs").rglob("*"))+[MROOT/"study-20261021T202311Z.log"]:
        if not p.is_file():continue
        rel=str(p.relative_to(MROOT)); name=p.name;stem=p.stem
        units=0; count=0
        if p.suffix==".csv":
            if p.with_suffix(".ncu-rep").is_file():
                target="r08_b_report_fields.tsv.gz";kind="author NCU raw CSV";section=LOC+"#one-launch"
                with p.open() as f: data=list(csv.reader(f))
                count=len(data)-2;units=len(data[0]);cols=data[0]
            else:
                data=allcsv(p);kind="derived author analysis" if p.parent.name=="analysis" else "raw acquisition"
                section=csvtopic(stem);count=len(data);target="r08_b_study_rows.tsv.gz"
                cols=list(data[0]) if data else next(csv.reader(p.open()));units=len(cols)
                for i,row in enumerate(data,2):
                    assert None not in row and None not in row.values()
                    key={k:row[k] for k in ["experiment","method","scale","implementation","shape_id","variant","stage","stages","n","depth","bytes_in_flight_kib","bytes_in_flight_per_sm","precision","operand_set","repetition","sample_index","block","smid"] if k in row}
                    rows.append([rel,i,compact(key),compact(row),kind,section])
            tables.append([rel,kind,count,units,compact(cols),section,target])
        elif p.suffix==".json":
            kind="author provenance, controls, measurements or validation";section=LOC+"#capture-provenance";target="r08_b_study_json.tsv.gz"
            for path,v in leaves(readj(p)):
                redact=any(tok in path.lower() for tok in ("uuid","pci_bus_id"))
                js.append([rel,path,"[已核；部署标识回原件]" if redact else compact(v),section]);count+=1
        elif p.suffix==".ncu-rep":
            kind="binary capture";count=1;section=LOC+"#one-launch";target="r08_b_launches.tsv"
        elif p.suffix==".svg":
            kind="author rendering of corresponding analysis CSV";target=rel.removesuffix(".svg")+".csv";assert (MROOT/target).is_file();section=csvtopic(stem);count=1
        elif p.suffix==".log":
            kind="acquisition log";target="r08_b_study_logs.tsv.gz";section=LOC+"#controls"
            for i,line in enumerate(p.read_text().splitlines(),1):
                if line.startswith("==WARNING=="):role="profiler warning"
                elif line.startswith("==PROF=="):role="profiler progress"
                elif any(s in line.lower() for s in ("error","failed")):role="diagnostic wording; inspect original line"
                elif any(s in line.lower() for s in ("pass","valid","profile","calib","commit","ncu")):role="protocol/validation"
                elif not line.strip():role="blank"
                else:role="acquisition log context"
                logrows.append([rel,i,role,section]);count+=1
            if not count:kind="empty author stderr log"
        else:raise ValueError(p)
        members.append([rel,kind,count,units,section,target])
    table("r08_b_study_routes.tsv",["member","disposition","source_records_in_this_format","csv_columns","proposed_topic","row_table_or_primary"],members)
    table("r08_b_csv_tables.tsv",["member","stratum","data_rows","source_columns","column_order_json","proposed_topic","keys"],tables)
    writegz("r08_b_study_rows.tsv.gz",["member","original_line","group_and_locator","fields_as_original_strings","stratum","proposed_topic"],rows)
    writegz("r08_b_study_json.tsv.gz",["member","json_pointer","source_value","proposed_topic"],js)
    writegz("r08_b_study_logs.tsv.gz",["member","line","role","proposed_topic"],logrows)
    return len(members),len(rows),len(js),len(logrows)

def reaggregate():
    groups=defaultdict(list); results=[]
    for campaign in range(1,4):
        for fam in ["memory_paths","umma_throughput"]:
            p=ROOT/f"campaign-{campaign}/raw/{fam}.csv"
            for i,row in enumerate(allcsv(p),2):
                if fam=="memory_paths":
                    assert int(row["useful_bytes"])==int(row["working_set_bytes"])*int(row["passes"])
                    assert math.isclose(float(row["effective_gbps"]),int(row["useful_bytes"])/float(row["kernel_time_ms"])/1e6,rel_tol=2e-6)
                    k=(row["method"],row["stages"],str(int(row["bytes_in_flight_per_sm"])//1024))
                else:
                    cycles=int(row["elapsed_cycles"]);ops=int(row["iterations"])*int(row["depth"])
                    assert abs(cycles/ops-float(row["cycles_per_umma"]))<1e-6
                    assert int(row["timer_bracket_ns"])*100<int(row["loop_elapsed_ns"])
                    assert math.isclose(float(row["effective_sm_clock_mhz"]),cycles/int(row["loop_elapsed_ns"])*1000,rel_tol=2e-8)
                    assert int(row["total_flops"])==2*int(row["m"])*int(row["n"])*16*ops
                    k=(row["method"],row["n"],row["depth"])
                assert row["correctness"]=="OK"
                groups[(fam,*k,campaign)].append((i,row))
    for fam in ["memory_paths","umma_throughput"]:
        file=ROOT/f"analysis/{fam}.csv"
        for i,s in enumerate(allcsv(file),2):
            mem=fam=="memory_paths"
            key=(s["method"],s["stages"],s["bytes_in_flight_kib"]) if mem else (s["method"],s["n"],s["depth"])
            cols=("effective_gbps","gbps",1) if mem else ("flops_per_cycle","flops_cycle_sm",int(s["cta_group"]))
            measure,out,resources=cols; medians=[]; source=[]; cycles=[]
            for c in range(1,4):
                group=groups.pop((fam,*key,c));assert len(group)==30 and {int(r["sample_index"]) for _,r in group}==set(range(30))
                medians.append(st.median(float(r[measure]) for _,r in group)/resources)
                assert abs(medians[-1]-float(s[f"campaign_{c}_{out}"]))<1.1e-6
                source.append(f"campaign-{c}/raw/{fam}.csv:"+",".join(str(j) for j,_ in group))
                if not mem:cycles.append(st.median(float(r["cycles_per_umma"]) for _,r in group))
            mean=st.mean(medians);sd=st.stdev(medians)
            assert abs(mean-float(s["mean_"+out]))<1.1e-6 and abs(sd-float(s["stdev_"+out]))<1.1e-6
            results.append([f"analysis/{fam}.csv:{i}",*key,out,"GB/s" if mem else "FLOP/cycle/SM",resources,*medians,mean,sd,st.mean(cycles) if cycles else "",*source,s.get("dram_read_ratio",""),s.get("two_sm_to_one_sm_ratio","")])
    assert not groups
    table("r08_b_aggregate_audit.tsv","author_row method stages_or_N inflight_KiB_or_depth metric unit sm_divisor campaign1_median campaign2_median campaign3_median arithmetic_mean sample_sd mean_of_campaign_median_cycles_per_UMMA raw_group_1 raw_group_2 raw_group_3 author_selected_DRAM_to_useful_ratio author_twoSM_to_oneSM_total_work_rate_ratio".split(),results)
    return len(results)

if __name__=="__main__":print(mapstudy(),reaggregate())
