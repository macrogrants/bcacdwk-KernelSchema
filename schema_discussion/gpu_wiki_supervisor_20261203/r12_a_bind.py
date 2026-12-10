"""R12 发布覆盖层，主键始终含来源表和实际物理行，允许一行连多个命题。"""
import collections
import re
from r12_a_common import *

DEC={r["id"]:r for _,r in table("r12_a_decisions.tsv")}
records=[]
def emit(file,line,key,ids,evidence,rule,wording="",grade=""):
    ds=ids.split()
    assert ds and all(d in DEC for d in ds),(file,line,ids)
    assert rule and evidence,(file,line)
    records.append([file,line,key,"|".join(ds),grade or "|".join(dict.fromkeys(DEC[d]["status"] for d in ds)),rule,evidence,wording])

def ref(f,i):
    return f+":"+str(i)

GROUP=[
 "SKU-NAMES SKU-CASE SM-COUNT","FP32-FP64 FP4 OTHER-PEAK ATH-PEAK MORAL-CAMPAIGN",
 "CAPACITY HBM-BW SYS-MEM LINK P2P TMA-LOCAL","ASM ASM-BLOCK","ASHIFT","TMEM-OWNER","READBACK",
 "TMA-CONTRACT TMA-LOCAL","TMA-ISSUE TMA-WINDOWS MMA-WINDOW TMEM-LD CYCLE-K96 ATH-AXIS",
 "CREDUX ASM-BLOCK CYCLE-MODEL","DFMA REG-SMEM","CYCLE-MEMLAT CACHE-OTHER MORAL-CAMPAIGN",
 "MX-ABI K96","CASE-COUNTERS MORAL-REPORT CYCLE-REF PC"]
CONFLICT=["SKU-NAMES SKU-CASE","SM-COUNT","CAPACITY","HBM-BW","SYS-MEM","FP32-FP64","FP4 ATH-PEAK","OTHER-PEAK ATH-PEAK","BUS-L2","POWER","ENV","REG-SMEM DFMA","LINK P2P","CLUSTER TMEM-OWNER","LEGACY-ISA ASM-BLOCK","HISTORY-MI308","HISTORY-RIDGE","PAPER"]
CORRECTION="MMA-WINDOW TMA-LOCAL ASHIFT TMEM-OWNER TMA-ISSUE DFMA DFMA TMEM-LD".split()
WINDOWS=["CYCLE-MEMLAT","CYCLE-MEMLAT","CYCLE-MEMLAT","TMA-WINDOWS","TMA-CONTRACT TMA-WINDOWS","TMA-ISSUE","CYCLE-MODEL ASHIFT","CYCLE-K96","TMEM-OWNER","READBACK"]
PENDING11=["PC CASE-COUNTERS","CASE-COUNTERS","SKU-CASE","K96","MX-ABI","TMEM-OWNER","ASHIFT","READBACK","PC","LIB-MARKER","RIGHTS","ATH-UID"]
PRIM={
 "sku":"SKU-NAMES SKU-CASE","sm":"SM-COUNT","fp32":"FP32-FP64","fp4":"FP4 ATH-PEAK","bf16":"OTHER-PEAK ATH-PEAK MORAL-CAMPAIGN",
 "hbm":"CAPACITY HBM-BW SYS-MEM","ports":"LINK","p2p-copy":"P2P LINK","p2p-lat":"P2P","ath-p2p":"TMA-LOCAL",
 "asm":"ASM","i8-redux":"ASM-BLOCK","ashift":"ASHIFT","tmem":"TMEM-OWNER","readback":"READBACK","tma":"TMA-CONTRACT TMA-WINDOWS",
 "issue":"TMA-ISSUE","mma-window":"MMA-WINDOW MORAL-CAMPAIGN","model":"CYCLE-K96 CYCLE-MODEL","redux":"CREDUX","other-issue":"CYCLE-MODEL ATH-SCALAR",
 "dfma":"DFMA","latency":"CACHE-OTHER CYCLE-MEMLAT","copy":"MORAL-CAMPAIGN","mx-case":"MX-ABI","cute":"K96 MX-ABI","dsl":"K96 MX-ABI",
 "ncu-case":"CASE-COUNTERS","ncu-public":"MORAL-REPORT","ncu-ref":"CYCLE-REF","external-visible":"CAPACITY",
 "alu-windows":"DFMA CYCLE-MODEL","external-capture":"CYCLE-REF"}
pmap={};r9g={}
for file in ("r09_a_matrix.tsv","r09_b_gaps.tsv","r08_b_gaps.tsv","r08_a_gap_matrix.tsv"):
    for (line,r),ids in zip(table(file),GROUP,strict=True):
        k=next(iter(r.values()))
        emit(file,line,k,ids,"r09_a_matrix.tsv:"+str(line),"绑定到相应独立命题；组有已定字段与未解因果时逐命题发布")
for idx,(line,r) in enumerate(table("r09_a_gaps.tsv")):
    ids=(GROUP+["ATH-UID","ATH-CSV ATH-PENDING","RIGHTS FLASH"])[idx]
    r9g[line]=(ids,r)
    emit("r09_a_gaps.tsv",line,r["group"],ids,ref("r09_a_gaps.tsv",line),"缺口到证据与持有人",r["minimum_evidence_to_close"])
for line,r in table("r09_a_primary.tsv"):
    emit("r09_a_primary.tsv",line,r["primary_id"],PRIM[r["primary_id"]],r["主证据"],"同原件、同窗口才合并；保留异源主行")
for file,ls,key,label in [("r06_b_corrections.tsv",CORRECTION,"主键","复核入口"),("r08_a_windows.tsv",WINDOWS,"id","fixed_implementation_or_original_table"),("r11_a_pending.tsv",PENDING11,"question","evidence_now")]:
    for (line,r),ids in zip(table(file),ls,strict=True):
        emit(file,line,r[key],ids,r[label],"采用 R12 裁决与本行具体条件")
for (line,r),ids in zip(table("r10_a_conflicts.tsv"),CONFLICT,strict=True):
    emit("r10_a_conflicts.tsv",line,r["issue"],ids,r["evidence_ids"],"替换冲突判词；字段保留各自来源和原单位")
    for k in r["evidence_ids"].split():pmap.setdefault(k,[]).extend(ids.split())

# Old and migrated hardware rows have distinct rights and product scopes.
for file in ["r10_a_b300.tsv","r10_a_ath.tsv","r10_a_historical.tsv","r10_a_arch_sections.tsv","r10_a_paper_hardware.tsv"]:
    for line,r in table(file):
        if r["id"] in pmap:
            ids=" ".join(dict.fromkeys(pmap[r["id"]]))
            emit(file,line,r["id"],ids,r["source_coordinate"],"字段跨引；采用当前命题表的限定，保留原产品与原列")
for line,r in table("r12_a_migration.tsv"):
    k=r["r10_record"]; i,old=next((j,x) for j,x in table("r10_a_records.tsv") if x["id"]==k)
    ids="HISTORY-RIDGE" if k in ["AKA-325","AKA-326"] else "HISTORY-MI308"
    emit("r10_a_records.tsv",i,k,ids,ref("r12_a_migration.tsv",line),"撤销迁移字段；原 Markdown 以原卡和实际列继续使用",r["error_origin"])
for line,r in table("r12_a_h1_limits.tsv"):
    file=r["source_table"];j=int(r["source_line"])
    emit(file,j,r["key"],r["decision"],ref("r12_a_h1_limits.tsv",line),"保留原文件级权利、证据层与适用对象",r["use"])
for line,r in table("r10_a_paper_routes.tsv"):
    elem=r["element"]; action=r["action"]
    if elem=="S5.T6" and r["version"].startswith("2507"): ids="PAPER-WATTS"
    elif r["version"].startswith("2507") and elem in ("S3.T1","S3.T2","S5.T4") or r["version"].startswith("2512") and elem=="S6.T6": ids="PAPER"
    elif action.startswith("待核"):ids="PAPER-LIMIT"
    else:continue
    emit("r10_a_paper_routes.tsv",line,r["row"],ids,r["version"]+"#"+elem+" "+r["original_cell"],"按具体表格/图/原位复读，正格、无值、图示和原表矛盾各自保留",action)

# Exact UID lookups. Each pending receipt retains a native key and its own missing evidence.
ath={r["id"]:(i,r) for i,r in table("r12_a_ath.tsv")}
cases34={r["H2_variant"]:(i,r) for i,r in table("r09_a_partial34.tsv")}
curves={r["R5开放投影"]:(i,r) for i,r in table("r06_b_curves.tsv")}
quant={r["atom_id"]:(i,r) for i,r in table("r05_a_quantities.tsv")}
pending={r["id"]:(i,r) for i,r in table("r05_a_support.tsv")}
vmap={r["ATH_key"]:(i,r) for i,r in table("r09_a_variants.tsv")}
rawcsv={r["source_row"]:(i,r) for i,r in table("r06_a_csv_replay.tsv")}
for line,r in table("r10_b_pending.tsv"):
    key=r["identity_or_group"]; grp=r["status"];src=r["source"]; prevfile,pos=src.rsplit(":",1);pos=int(pos)
    evidence=src;grade="";use=""
    if key.startswith(("i:","q:","pr:")):
        ai,ar=ath[key];evidence+=" | "+ref("r12_a_ath.tsv",ai)
    if key.startswith("i:"):
        vi,v=vmap[key];evidence+=" | "+ref("r09_a_variants.tsv",vi)
        if "受阻" in grp:
            ids="ASM-BLOCK"; grade="已解";use="仅述该版所载的精确拒绝及相异正控。"+v["H4_decision"]
        else:
            k=key[2:-7];j,ex=cases34[k];ids="ASM";grade="未取得";use=ex["independent_evidence_and_remaining_gap"]
            evidence+=" | "+ref("r09_a_partial34.tsv",j)+" | "+v["R8_34_source"]
            if k=="tcgen05.mma.ashift":ids+=" ASHIFT"
            if k=="tcgen05.mma.cta_group::2":ids+=" TMEM-OWNER"
            emit("r09_a_partial34.tsv",j,k,ids,evidence,"仅支持本行操作数与独立观察；原 ATH 计时仍缺",use,grade)
        emit("r09_a_variants.tsv",vi,key,ids,evidence,"保留同物件的实际编码、实际 source/target、判词和运行时缺项",use,grade)
    elif key in curves:
        j,z=curves[key]; ids="ATH-AXIS";evidence+=" | "+ref("r06_b_curves.tsv",j)
        state=z["判定"];grade={"原投影待核":"未取得","具名工况互证":"已解","具名镜像":"已解","同值成对":"有条件并存"}[state]
        use=" / ".join([z["核得值"],z["具名工况"],z["可写单位与分母"],state,z["事实主键"]])
        if "tmem_ld." in key:ids+=" TMEM-LD"
        emit("r06_b_curves.tsv",j,key,ids,evidence,"按精确投影是否能定位原轴分级",use,grade)
    elif key.startswith("q:"):
        j,z=quant[key];ids="ATH-SCALAR";grade="未取得";evidence+=" | "+ref("r05_a_quantities.tsv",j)
        use=z["physical_quantity"]+"。"+z["method_conditions"]+" 原键值="+z["value"]+"。"
    elif key.startswith("pr:"):
        j,z=pending[key]; ids="ATH-PENDING";grade="未取得";evidence+=" | "+ref("r05_a_support.tsv",j); use=z["selfwritten"]+" "+z["state"]+"；上报所列关联 "+z["source_related_ids"]
        if key.split("/")[-1] in ["PR017","PR018","PR027","PR028","PR029","PR030","PR038"]:ids+=" READBACK"
        if key.endswith("/PR004"):ids+=" ASM-BLOCK"
        if key.endswith("/PR001"):ids+=" TMA-CONTRACT"
    elif key in rawcsv:
        j,z=rawcsv[key];ids="ATH-CSV";grade="未取得";evidence+=" | "+ref("r06_a_csv_replay.tsv",j);use=z["state"]+"；"+(z["atom"] or "未见行首；不得指派 UID")
    elif prevfile=="r06_a_open.tsv":
        ids="ATH-UID";grade="未取得";use="接口本 topic/kind 缺额："+key+"；只有分母，未返回该组缺失 UID。"; evidence+=" | r06_a_topic_coverage.tsv"
    else:
        ids,z=r9g[pos];use=z["material_gap"]+"。"+z["minimum_evidence_to_close"]; evidence+=" | "+ref("r09_a_gaps.tsv",pos)
    emit("r10_b_pending.tsv",line,key,ids,evidence,"逐 UID 或逐源行更新证据等级；外援原单位不移植",use,grade)
    if prevfile=="r06_a_open.tsv":
        emit(prevfile,pos,key,ids,evidence,"R10 的旧队列原行，与其同一缺口",use,grade)
for line,r in table("r08_a_34.tsv"):
    k=r["native_key"];vi,v=vmap[k]
    emit("r08_a_34.tsv",line,k,"ASM",r["local_103a_directory"]+"；"+v["original_citation"],"离线 103a 对象，逐键区分原 probe 性能有无",v["independent_observation_and_qualification_if_any"] if "independent_observation_and_qualification_if_any" in v else cases34[k[2:-7]][1]["independent_evidence_and_remaining_gap"])

# Transitive repairs. R9B and R11A retained display labels reused in two 16-KiB rows.
tmas=collections.defaultdict(list); tptr={}
for line,r in table("r09_a_tma.tsv"):
    tmas[r["prior_row"]].append((line,r)); tptr[r["model_coordinate"]]=r
    emit("r09_a_tma.tsv",line,r["unique_window"],"TMA-WINDOWS",r["exact_model_pointer"],"模型 pointer 是唯一键；按接收数和窗口入行",r["operation_and_observer"]+" / "+r["value"]+" "+r["unit"]+" / "+r["status"])
for line,r in table("r08_a_observations.tsv"):
    source=ref("r08_a_observations.tsv",line);k=r["fact_id"]
    if source in tmas:
        i,correct=tmas[source][0];ids="TMA-WINDOWS";evidence=ref("r09_a_tma.tsv",i)+" "+correct["exact_model_pointer"];use=correct["unique_window"]+"；"+correct["U_sweep"]+"；"+correct["operation_and_observer"]
    else:
        ids="TMA-ISSUE" if k.startswith("tile-one-") else "CYCLE-MODEL";evidence=r["original_line"]+" "+r["published_coordinate_id"];use=r["boundary"]
    emit("r08_a_observations.tsv",line,k,ids,evidence,"按实际原坐标，旧 fact_id 仅作显示",use)
H=["SKU-NAMES","SKU-NAMES","SKU-NAMES SKU-CASE","SYS-MEM LINK","FP32-FP64","FP32-FP64","FP4","FP4 OTHER-PEAK","OTHER-PEAK","OTHER-PEAK","OTHER-PEAK","FP32-FP64 OTHER-PEAK","CAPACITY HBM-BW POWER","SYS-MEM CAPACITY","SYS-MEM POWER LINK","CAPACITY","SM-COUNT CAPACITY","LINK","LINK","LINK POWER","LINK","CAPACITY SM-COUNT","REG-SMEM FP32-FP64","REG-SMEM","DFMA","DFMA","DFMA"]
P=["ASM","ASM","ENV","ASM","ASM","K96","ASM-BLOCK","ASM-BLOCK","ASM-BLOCK","ASHIFT","ASHIFT","TMEM-OWNER","TMEM-OWNER","READBACK","READBACK","K96 MX-ABI","MX-ABI","TMA-CONTRACT","TMA-CONTRACT","TMA-CONTRACT","LEGACY-ISA","LIB-MARKER MX-ABI","MX-ABI","LIB-MARKER K96","MX-ABI","MX-ABI","K96","TMEM-OWNER ASHIFT ASM-BLOCK","ASM","ASM","ASM"]
P8=["K96","K96","K96","K96","ASM-BLOCK","K96","K96","K96","MX-ABI","MX-ABI","MX-ABI","MX-ABI","MX-ABI","READBACK","TMEM-OWNER"]
def external(k):
    if re.fullmatch(r"H\d+",k):return H[int(k[1:])-1]
    if re.fullmatch(r"P\d+",k):return P[int(k[1:])-1]
    if k.startswith("P8-"):return P8[int(k[3:])-1]
    if k.startswith("GEM-"):return "MORAL-REPORT"
    if k.startswith("CAL-"):return "TMA-CONTRACT MORAL-REPORT"
    if k.startswith("ENV-"):return "ENV"
    if k.startswith(("MEM-","AVG-","UMMA-")):return "MORAL-CAMPAIGN"
    if k.startswith("PWR-"):return "POWER"
    if k.startswith("NVF4-"):return "MX-ABI"
    if k.startswith("NV-"):return "P2P"
    if k=="CARD-memory_bytes":return "CAPACITY"
    if k=="CARD-sm_count":return "SM-COUNT"
    if k.startswith("CARD-"):return "SKU-NAMES"
    if k=="TOPO":return "LINK"
    if k.startswith("CUF-"):return "CYCLE-REF"
    if k in ["C-L1","C-L2","C-DRAM"]:return "CYCLE-MEMLAT"
    if k in ["C-TMA-S","C-TMA-C","C-MULT"]:return "TMA-WINDOWS TMA-CONTRACT"
    if k in ["C-ALLOC"]:return "TMEM-OWNER"
    if k.startswith("tile-one"):return "TMA-ISSUE"
    if k.startswith("linear-one"):return "TMA-WINDOWS"
    if k=="C-RCP":return "CYCLE-MODEL ATH-SCALAR"
    return "CYCLE-MODEL"
r9_index={}
for line,r in table("r09_b_h3_facts.tsv"):
    k=r["evidence_key"];src=r["evidence"];ids="CASE-COUNTERS MORAL-REPORT" if r["source"]=="E05" else external(k)
    ev=r["original_locator"]+" | "+src;use=r["condition_unit_or_limit"]
    if src in tmas:
        assoc=tmas[src];ev=" | ".join(ref("r09_a_tma.tsv",j)+" "+x["exact_model_pointer"] for j,x in assoc)
        use=" | ".join(x["unique_window"]+" "+x["value"]+" "+x["unit"]+" "+x["status"]+" "+x["operation_and_observer"] for _,x in assoc)
    r9_index[line]=(ids,ev,use)
    emit("r09_b_h3_facts.tsv",line,k,ids,ev,"按原行而非展示主键取证，转用更正后的来源条件",use)
for line,r in table("r11_a_h3.tsv"):
    ids,ev,use=r9_index[int(r["R9_row"])]
    emit("r11_a_h3.tsv",line,r["key"],ids,ev,"继承 R9 对应物理行的修订，保留原领域",use)
for line,r in table("r09_a_r7_cross.tsv"):
    k=r["key"]; src=r["prior_record"];ids=external(k);ev=r["original_coordinate"]+" | "+r["use_this_primary_for_same_claim"]
    emit("r09_a_r7_cross.tsv",line,k,ids,ev,"原来源与版本继续按 R9 保存；冲突从 R12 对应命题取判词",r["rule"])
for line,r in table("r08_b_nvbandwidth.tsv"):
    i,x=table("r12_a_p2p.tsv")[line-2];assert x["json_pointer"]==r["json_pointer"]
    msg=x["initiator"]+"；"+x["payload_or_request_target"]+"；"+x["statistic"]
    emit("r08_b_nvbandwidth.tsv",line,r["r7_cell"] or r["json_pointer"],"P2P",ref("r12_a_p2p.tsv",i),"按矩阵和实际载荷方向",msg)
for line,r in table("r09_a_candidates.tsv"):
    k=int(r["R7_ordinal"]);ids={1:"MORAL-REPORT MORAL-CAMPAIGN",2:"P2P CACHE-OTHER",3:"P2P",4:"CYCLE-MODEL CYCLE-REF",5:"CASE-COUNTERS",6:"QUACK-H100 CREDUX",11:"FLASH"}.get(k,"RIGHTS")
    if "RIGHTS" not in ids:ids+=" RIGHTS"
    emit("r09_a_candidates.tsv",line,r["candidate"],ids,ref("r12_a_source_rights.tsv",k+1),"按资产与许可证发布",r["scope"]+"；"+r["rights_and_retention"])
for line,r in table("r10_b_h1.tsv.gz"):
    if r["disposition"]=="待原卡身份":
        idx=42 if ":64" in r["physical_source"] else 43
        emit("r10_b_h1.tsv.gz",line,r["id"],"QUACK-H100","r12_a_quack.tsv；原版 L"+str(idx),"将 unassigned 编入 H100 / SM90；保留原字段与单位",r["operation"]+" "+r["value"]+" "+r["unit"],"已解")
    elif r["disposition"]=="待原量定义":
        emit("r10_b_h1.tsv.gz",line,r["id"],"PAPER-WATTS","r12_a_paper.tsv；2507.10789v2#S5.SS3.p3.1；"+r["physical_source"],"数值格单位 W；n/a 原样保留",r["metric"]+" "+r["value"]+("" if r["value"].lower()=="n/a" else " W"),"已解")
for line,r in table("r10_b_h3_observations.tsv.gz"):
    if r["view"]=="tma_corrected":
        z=tptr[r["key"]];emit("r10_b_h3_observations.tsv.gz",line,r["id"],"TMA-WINDOWS",z["exact_model_pointer"],"最终微测行引用 pointer 和接收数",z["unique_window"])
for line,r in table("r11_b_reports.tsv"):
    emit("r11_b_reports.tsv",line,r["report"],"MORAL-REPORT PC",r["sha"],"以报告 SHA 及其内部地址作为静态关联边界")
for line,r in table("r11_b_h3.tsv.gz"):
    f=r["earlier_table"];k=r["source_key"]
    if f=="r09_b_h3_facts.tsv": ids,ev,use=r9_index[int(r["logical_line"])]
    elif "reference" in f or "capture" in f:ids,ev,use="CYCLE-REF",r["readback"],r["disposition_and_limit"]
    elif "flash" in f:ids,ev,use="FLASH",r["readback"],r["disposition_and_limit"]
    elif "h3_observations" in f:ids,ev,use="MORAL-REPORT",r["readback"],r["disposition_and_limit"]
    elif "official" in f:ids,ev,use="CASE-COUNTERS",r["readback"],r["disposition_and_limit"]
    else:ids,ev,use="RIGHTS",r["readback"],r["disposition_and_limit"]
    emit("r11_b_h3.tsv.gz",line,k,ids,ev or ref(f,r["logical_line"]),"R11 工具来源仍按原 case、载体和权限",use)
for line,r in table("r11_a_r10_resolution.tsv"):
    if r["id"] in {"CONST-"+str(n) for n in range(367,377)}:
        emit("r11_a_r10_resolution.tsv",line,r["id"],"LIB-MARKER RIGHTS",r["source"],"语言属性与来源准入分列","TileLang 自有/集成文件实际为 CuTe DSL；依既定排除范围，不据此写 Programming。")
from r12_a_old_rows import add as add_older_rows, enrich
add_older_rows(emit)
seen=set()
for f,i,key,ids,status,rule,ev,txt in records:
    assert (f,i) not in seen,(f,i)
    seen.add((f,i))
enrich(records,DEC)
write("bindings","source_table physical_line source_key decision_ids status operation evidence_or_replacement specific_statement target_anchors audience_or_disposition",records)
counts=collections.Counter(r[0] for r in records)
full={"r09_a_matrix.tsv","r09_b_gaps.tsv","r08_b_gaps.tsv","r08_a_gap_matrix.tsv","r09_a_gaps.tsv","r09_a_primary.tsv","r06_b_corrections.tsv","r08_a_windows.tsv","r11_a_pending.tsv","r10_a_conflicts.tsv","r10_b_pending.tsv","r06_a_open.tsv","r08_a_34.tsv","r09_a_partial34.tsv","r06_b_curves.tsv","r09_a_tma.tsv","r08_a_observations.tsv","r09_b_h3_facts.tsv","r11_a_h3.tsv","r09_a_r7_cross.tsv","r08_b_nvbandwidth.tsv","r09_a_candidates.tsv","r11_b_reports.tsv","r11_b_h3.tsv.gz"}
stats=[]
for f,n in sorted(counts.items()):
    total=len(table(f))
    if f in full:assert total==n,(f,n,total)
    stats.append([f,n,total,"全部逐行绑定" if f in full else "争议、旧判词或受更正影响的行"])
write("coverage","input bound_rows input_rows coverage",stats)
