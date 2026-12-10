"""Verify every displayed campaign and G-group value against its own report. Requires the NCU SDK."""
import csv, hashlib, re, sys
from pathlib import Path
from collections import Counter,defaultdict
import ncu_report

folder=Path(sys.argv[1])
study=Path(sys.argv[2])
table=next(folder.glob("E40006*.md")).read_text().splitlines()
tsv=list(csv.DictReader((folder/"E40006-campaign-actions.tsv").open(),delimiter="\t"))
actions={}
documents=[]
for r in tsv:
    p=study/r["campaign"]/"ncu"/r["report"]
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r["sha256"]
    assert r["key"] not in actions
    documents.append(ncu_report.load_report(str(p))); report=documents[-1]
    assert report.num_ranges()==1 and report.range_by_idx(0).num_actions()==1
    a=report.range_by_idx(int(r["range"])).action_by_idx(int(r["action"]))
    actions[r["key"]]=a
    reg=a["launch__registers_per_thread"]
    assert r["reg_instance_id_value"]==str([(reg.correlation_ids().value(i),reg.value(i)) for i in range(reg.num_instances())])
    assert r["kernel"]==a.name()
    for k in list(r)[8:]:
        if k not in a.metric_names():assert r[k]=="NA" 
        else:assert r[k]!="NA" and float(r[k])==a[k].value(),(p,k,r[k])
assert len(tsv)==24 and len({r["sha256"] for r in tsv})==24
assert list(sorted(Counter((r["campaign"],r["report"][:2]) for r in tsv).values()))==[1]*12+[2]*6
for p in (study/"gemm-profile-hot").rglob("*.ncu-rep"):
    documents.append(ncu_report.load_report(str(p)))
    key="G-"+("cal" if p.stem.startswith("calibration") else p.stem[:2])
    assert key not in actions
    actions[key]=documents[-1].range_by_idx(0).action_by_idx(0)
assert len(actions)==34
def fields(p,*labels):return [p+s for s in labels]
launch="launch__"
resource=fields(launch,"registers_per_thread","registers_per_thread_allocated","shared_mem_per_block_dynamic","shared_mem_per_block_static","shared_mem_per_block_driver","shared_mem_per_block_allocated")
limits=fields(launch+"occupancy_limit_","barriers","blocks","registers","shared_mem","warps")+[launch+"waves_per_multiprocessor","sm__maximum_warps_avg_per_active_cycle","smsp__maximum_warps_avg_per_active_cycle","sm__maximum_warps_per_active_cycle_pct"]
grid=[launch+axis+"_dim_"+dim for axis in ("grid","block","cluster") for dim in "xyz"]+fields(launch,"cluster_max_active","cluster_max_potential_size","occupancy_cluster_gpu_pct","occupancy_cluster_pct")
clock=["sm__cycles_elapsed."+s+".per_second" for s in ("min","avg","max","sum")]
distribution=[f"{m}.{s}" for m in ("dram__bytes_read","dram__bytes_write","sm__sass_data_bytes_mem_global_op_ldgsts") for s in ("min","avg","max")]
# Use the metric of the table (TMA bytes across SM instances).
a=actions["G-cal"]
tma,=[k[:-4] for k in a.metric_names() if ("bytes" in k and "tma" in k and "global" in k and k.endswith(".min") and "ld" in k)]
distribution[-3:]=[tma+"."+s for s in ("min","avg","max")]
checks=Counter(); seen=defaultdict(set)
key_re=r'C[123]-(?:copy|umma)\d\d|G-(?:cal|\d\d)'
def check(key,metric,x,domain,scale=1):
    a=actions[key]
    if x=="未采":assert metric not in a.metric_names(),(key,metric,x)
    else:
        actual=a[metric].value()/scale
        tol=.5/(10**len(x.split(".")[1])) if "." in x else .5
        assert abs(actual-float(x))<=tol+1e-7,(key,metric,x,actual,tol)
    checks[domain]+=1
for line in table:
    if m:=re.match(r'<a id="([^"]+)',line):
        section=m[1]
    if not line.startswith("| "):continue
    cells=[x.strip() for x in line.strip().strip("|").split("|")]
    keys=re.findall(key_re,cells[0])
    group={"detail-6":resource,"detail-8":limits,"detail-10":grid,"detail-14":clock,"distribution":distribution}
    if section in group and keys:
        vals=[]
        for cell in cells[1:]:
            if cell=="未采":vals.extend(["未采"]*3)
            else:vals.extend(re.findall(r"\d+(?:\.\d+)?",cell))
        assert len(vals)==len(group[section]),(section,cells)
        for key in keys:
            assert key not in seen[section]
            seen[section].add(key)
            for field,x in zip(group[section],vals):check(key,field,x,section,1e9 if section=="detail-14" else 1)
    elif section=="detail-19" and cells[0].startswith("`"):
        field=cells[0].strip("`")
        for value,ids in re.findall(r'`(\d+)`：([^；]+)',cells[1]):
            for key in re.findall(key_re,ids):
                assert key not in seen[field],(key,field)
                seen[field].add(key);check(key,field,value,field)
    elif section=="detail-12" and re.match(r'[248] /',cells[0]):
        stage,bif,kind=cells[0].split(" / ")
        for i,cell in enumerate(cells[1:],1):
            row,=[r for r in tsv if r["campaign"]==f"campaign-{i}" and r["report"].endswith(f"{kind}_s{stage}_bif{bif}.ncu-rep")]
            for field,x in zip(("dram__bytes_read.sum","dram__bytes_write.sum","gpu__time_duration.sum"),re.findall(r'\d+',cell.replace(",",""))):
                check(row["key"],field,x,"copy traffic")
assert all(len(seen[s])==34 for s in ("detail-6","detail-8","detail-10","launch__barrier_count","launch__shared_mem_config_size","launch__shared_mem_per_block"))
assert len(seen["detail-14"])==15 and len(seen["distribution"])==28 and checks["copy traffic"]==54
print("24 unique hashes, 6 repeated prefix groups, 34 independent action identities")
print("cells verified",dict(checks),"sum",sum(checks.values()))
