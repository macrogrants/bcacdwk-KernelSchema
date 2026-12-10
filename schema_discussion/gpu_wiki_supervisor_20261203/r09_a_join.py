"""Build cross-source indexes from fixed R3/R6/R7/R8 discussion artifacts.
Run with -B. Keys denoting a row use 1-based tabular records including the header.
"""
from pathlib import Path
from collections import Counter, defaultdict
import csv
import gzip
import json
import hashlib
import re

D = Path(__file__).resolve().parent
H3 = Path.home() / "gpu_wiki_collect_20261203/h3"
CYCLE = H3 / "CycleScope-project/CycleScope/8cc965b1593e5e050b178bb62fbbdc9be0d184e8"
PROBE = H3 / "local/r8-sm103"
def rows(t):
    p = D / t
    with (gzip.open if t.endswith("gz") else open)(p,"rt") as f:
        return list(csv.DictReader(f,delimiter="\t"))
def emit(name, header, data):
    with (D / ("r09_a_"+name+".tsv")).open("w",newline="") as f:
        w = csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(header.split("|"))
        w.writerows(data)
def index(file,key):
    return {r[key]:(n,r) for n,r in enumerate(rows(file),2)}
def index_many(file,key):
    found = defaultdict(list)
    for n,r in enumerate(rows(file),2):
        found[r[key]].append((n,r))
    return found
def loc(file,n):
    return file+":"+str(n)
def merged_indices(numbers):
    result = []
    for n in sorted(set(numbers)):
        if result and result[-1][-1] == n-1:
            result[-1].append(n)
        else:
            result.append([n])
    return ",".join(str(group[0]) if len(group)==1 else f"{group[0]}-{group[-1]}" for group in result)

def variants():
    ori="r05_a_variants.tsv"; r6route=index("r06_a_routes.tsv","atom")
    verdict=index("r08_a_34.tsv","native_key")
    builds=index_many("r08_a_builds.tsv","form")
    multi=index_many("r08_a_version_builds.tsv","form")
    fields=index_many("r05_a_fields.tsv","atom_id")
    neighbor=index("r09_a_partial34.tsv","H2_variant")
    spell=index_many("r03_b_cccl_ptx.tsv.gz","ptx_spelling")
    bench=rows("r03_a_device_and_microbench.tsv")
    result=[]
    for row,r in enumerate(rows(ori),2):
        key,op=r["atom_id"],r["formal_opcode_or_probe"]
        form={"tcgen05.mma.kind::i8":"mma-i8"}.get(op,op)
        static=builds.get(form,[])
        other=multi.get(form,[])
        v=verdict.get(key)
        if v:
            assert len(static)==3
            by_target={b["target"]:b for _,b in static}
            assert all(by_target[t]["ptxas_rc"]==v[1][rc] for t,rc in [("sm_103","rc_103"),("sm_103f","rc_103f"),("sm_103a","rc_103a")])
            assert v[1]["precise_static_instance"] == by_target["sm_103a"]["subject_ptx"]
        if static:
            for _,b in static:
                folder=PROBE / b["archive_relative_to_local_r8_sm103"]
                for f,k in [("probe.ptx","ptx_sha256"),("probe.cubin","cubin_sha256"),("probe.sass","disassembly_sha256")]:
                    if b[k]:
                        assert hashlib.sha256((folder / f).read_bytes()).hexdigest()==b[k]
        h1=merged_indices(n for n,_ in spell.get(op,[]))
        role="H2 原量及其工况"
        if "correctness_only" in r["classification"]:
            role="H2 判词按原行；性能字段仍缺。H3 只补一个参数实例的静态对象"
        if "blocked" in r["classification"]:
            role="H2 原工具拒绝；R8 另以四版本三个目标作负控；性能仍缺"
        result.append([key,r["family"],r["classification"],r["get_citation"],loc(ori,row),loc("r06_a_routes.tsv",r6route[key][0]),
                       merged_indices(n for n,_ in fields[key]),r["measured_metrics"],r["verdict_keys"],r["further_pending"],
                       (loc("r03_b_cccl_ptx.tsv.gz",h1)+"（仅同拼法，参数及 target 归各 wrapper）" if h1 else "")+
                       (" r03_a_device_and_microbench.tsv:7–8（独立链）" if op=="redux.sync.max.f32" else ""),
                       loc("r08_a_34.tsv",v[0]) if v else "",
                       v[1]["precise_static_instance"] if v else (static[0][1]["condition"] if static else ""),
                       "; ".join(b["target"]+"="+b["ptxas_rc"]+"@"+loc("r08_a_builds.tsv",n) for n,b in static),
                       loc("r08_a_version_builds.tsv",merged_indices(n for n,_ in other)) if other else "",
                       (v[1]["local_103a_selected_pcs"] if v else ""),
                       role, r6route[key][1]["main_evidence"],r6route[key][1]["target_page_anchor"],loc("r09_a_partial34.tsv",neighbor[op][0]) if v else ""])
    assert len(result)==144 and len(verdict)==sum(bool(x[11]) for x in result)==34
    emit("variants","ATH_key|family|H2_disposition|original_citation|H2_variant|H2_authority_route|field_records_in_r05_a_fields|measured_field_names|verdict_field_names|pending_keys|H1_comparable_only|R8_34_source|precise_R8_instance_or_condition|V13.1.115_RC_and_records|other_versions_if_same_form|selected_103a_PC_if_verdict|H4_decision|H2_primary_evidence|intended_anchor|independent_observation_and_qualification_if_verdict",result)

def tma():
    obs=index("r08_a_observations.tsv","published_coordinate_id")
    docs=(CYCLE / "configs/mechanism_tree/blackwell/sources.json").read_text()
    source=json.loads(docs)
    s5=source["tma_forms.b300.r5"]
    ex=source["tma_forms.b300.r5.experimental"]
    line=lambda k: next(i for i,s in enumerate(docs.splitlines(),1) if '"'+k+'":' in s)
    result=[]
    for n,r in enumerate(rows("r08_a_cycle_coordinates.tsv.gz"),2):
        if r["quantity"]!="cycles" or r["model_type"]!="linear" or "UBLKCP/bulk_direction=load/" not in r["root_key"]:
            continue
        cid=r["coordinate_id"]; many="destination_count=2-4294967295" in r["root_key"]
        service="service_start.root" in r["root_key"]; size=json.loads(r["coordinate"])[0]
        exp=(many and service) or (not many and ((service and size==16384) or (not service and size==4096)))
        assert r["published_value"] in s5["description"]
        prior=obs.get(cid)
        if prior:
            origin=loc("r08_a_observations.tsv",prior[0])
        elif size==4096:
            origin=loc("r07_b_source_rows.tsv",{(False,True):54,(False,False):55,(True,True):56,(True,False):56}[many,service])
        else:
            raise ValueError(cid)
        specific=f"{'mc' if many else 'uc'}-{size}B-{'service' if service else 'completion'}"
        result.append([specific,cid,r["file_under_blackwell"]+"#"+r["json_pointer"],loc("r08_a_cycle_coordinates.tsv.gz",n),
                       f"configs/mechanism_tree/blackwell/sources.json:{line('tma_forms.b300.r5')}"+(f",{line('tma_forms.b300.r5.experimental')}" if exp else ""),
                       origin,("dc2/4 压至 dc2+；rank0 发，每侧本地 barrier，自身完成" if many else "dc0–1；lane 0 发、等同一 barrier"),
                       ("U=0/1/2/4，service 拟合 U=1/2/4" if many else "U=0/1/2/4/8，32 KiB×8 省略"),
                       ("OLS U≥1，16 launches×33 reps，两轮，热 L2" if service else "校正同源 SASS offsets，elapsed(U1)−elapsed(U0)，两轮，热 L2"),
                       r["published_value"],"cyc/op" if service else "cycles","experimental（3% 门槛）" if exp else "作者发布观测","R8 W04/W05；模型格关联同一作者结果，无额外独立样本"])
    assert len(result)==len(set(r[0] for r in result))==12
    emit("tma","unique_window|model_coordinate|exact_model_pointer|coordinate_table|registry_primary_and_quality|prior_row|operation_and_observer|U_sweep|window_and_repeats|value|unit|status|origin_boundary",result)

def candidates():
    a=rows("r07_b_candidates.tsv"); b=index("r08_a_candidates.tsv","original_candidate"); c=index("r08_b_sources.tsv","source")
    decision=[
      ("可引用原件及独立导入","ncu-public copy mma-window bf16","r08_b_launches.tsv；r08_b_aggregate_audit.tsv；r08_b_study_routes.tsv"),
      ("可引用四单机采集、双卡矩阵","sm hbm p2p-copy p2p-lat latency","r08_b_napkin_runs.tsv；r08_b_napkin_shapes.tsv；r08_b_nvbandwidth.tsv"),
      ("方法，实测同 gpu004","p2p-copy p2p-lat","r08_b_nv_tool.tsv"),
      ("作者实测摘要/模型/基准 reference 分列","tma issue model other-issue ncu-ref latency","r09_a_tma.tsv；r09_a_reference.tsv；r08_a_observations.tsv；r08_a_cycle_registry.tsv"),
      ("版本化定义/离线查键/导入","ncu-case ncu-public","r08_b_official.tsv；r08_b_metrics.tsv；r08_b_presence.tsv"),
      ("完全重复，保持 H1 作者原表","redux","r03_a_device_and_microbench.tsv:7–8；同两个 blob"),
      ("精确 MXFP4 仅定位，目标 CSV 无明确许可","mx-case","R7 CSV L18–21；R8 根和 vendor 分项目许可范围查核"),
      ("仅出处/原设备自报 L20D，目标目录授权未确认","latency","R7 README L1、同目录 data，R8 三 vendor license 不涵盖该表"),
      ("许可未核，4-rank collective 分母另列","p2p-copy","R7 results.All-Reduce 与 benchmarks/nvlink_stress_b300.py"),
      ("仅定位，不同 SGEMM、details 格","ncu-case","R7 profiles/v1-naive/ncu.csv、scripts/profile.sh L39–43"),
      ("作者 API/汇总可用；六个 NCU 输入仅名和 SHA","dfma","r08_b_flash_fields.tsv；r08_b_flash_missing.tsv"),
      ("PR 表另算子；原报告和再发布权缺","ncu-case","R7 PR159 body 24–44、head 19e9177b"),
      ("原字样自冲突；整规约时间、目标未核","redux","R7 PR11974 body 20–40、head 6f815975"),
      ("只有 target 推荐，没有目标卡测量","asm","R7 README L135–145"),
      ("ISA 文档审计与真机计划","i8-redux","R8 claim_source_ledger.csv HW-B300-006，gate1_runbook.md L15,33–47,121"),
      ("仅型号佐证，运行负载不同，发布权未明","sm","R7 spec_lenovo_b300.log L9–37"),
      ("异算子 PM/重放截图，仅定位","ncu-case","R7 issue336 固定更新时间与两个附件"),
      ("DCGM 插件总耗时/状态，缺通信矩阵","p2p-copy","R7 PR1，固定 code head 4cf5054d"),
      ("作者机路径，缺公开报告","ncu-public","R7 Liger PR1401/linked #18，FLCE kernel")]
    res=[]
    for i,(r,(status,main,where)) in enumerate(zip(a,decision,strict=True),2):
        name=r["candidate"]; nb,rb=b[name]; nc,rc=c[name]
        res.append([i-1,name,r["fixed_source_or_issue_snapshot"],r["examined_coordinate"],status,main,where,
                    r["licence_and_retention"],r["connection_or_exclusion"],rb["R8_route"],rc["R8_row_mapping_or_prior_disposition"],
                    f"r07_b_candidates.tsv:{i}; r08_a_candidates.tsv:{nb}; r08_b_sources.tsv:{nc}"])
    emit("candidates","R7_ordinal|candidate|pinned_origin|original_position|R9_disposition|where_primary_ids|H4_material|rights_and_retention|scope|R8A|R8B|prior_records",res)

def cross():
    result=[]
    runs=rows("r08_b_launches.tsv"); pointer=index_many("r08_b_report_fields.tsv.gz","report")
    study=rows("r08_b_study_rows.tsv.gz"); by_raw={(r["member"],r["original_line"]):n for n,r in enumerate(study,2)}
    js=rows("r08_b_study_json.tsv.gz"); by_json={(r["member"],r["json_pointer"]):n for n,r in enumerate(js,2)}
    nv=index("r08_b_nvbandwidth.tsv","r7_cell"); primary=index("r09_a_primary.tsv","primary_id")
    refs=index("r09_a_reference.tsv","case"); tmarows=index("r09_a_tma.tsv","unique_window")
    src=index("r07_a_sources.tsv","source_id")
    for file in ("r07_a_hardware.tsv","r07_a_programming.tsv"):
        refs_by_fact=index_many("r07_a_locators.tsv","fact_id")
        for n,r in enumerate(rows(file),2):
            fact=r["fact_id"]; ids=refs_by_fact[fact]
            original=loc(file,n)
            sid=r["source_id"].split("；")[0]
            source_version="；".join(src[v[1]["source_id"]][1]["version_and_date"] for v in ids if v[1]["source_id"] in src)
            result.append([original,fact,r.get("original_label",r.get("original_target_or_variant")),r["evidence_class"],r["locator"],
                           source_version,original,loc("r07_a_locators.tsv",merged_indices(i for i,_ in ids)),r.get("limit",r.get("boundary"))])
    for n,r in enumerate(rows("r07_b_source_rows.tsv"),2):
        k,orig=r["id"],r["original_coordinate"]; here=loc("r07_b_source_rows.tsv",n); dst=here; reason="保留作者原报告行"; role=r["r6_gap"]; co=""
        if k.startswith(("GEM-","CAL-")):
            report=next(b['report'] for b in runs if (b['report'].endswith('/00_4096x4096x4096_persistent_2cta.ncu-rep') if k.startswith('GEM-') else 'calibration_tma_stream' in b['report']))
            m=next(i for i,b in pointer[report] if b['field']==r['quantity'])
            dst=loc("r08_b_report_fields.tsv.gz",m);reason="同发布包同一次 capture，作者表和离线导入共享此格";co=report
        elif k.startswith("ENV-"):
            member,field=orig.split(" ");pt="/"+field.replace(".","/");dst=loc("r08_b_study_json.tsv.gz",by_json[(member,pt)]);reason="同包同字段"
        elif k.startswith(("MEM-","AVG-","UMMA-","PWR-","NVF4-")):
            member,line,_=orig.split(" ",2);dst=loc("r08_b_study_rows.tsv.gz",by_raw[member,line.lstrip("L")]);reason="同物理行；样本、三轮统计、图表各守分母"
        elif k.startswith("NV-"):
            ni,b=nv[k];dst=loc("r08_b_nvbandwidth.tsv",ni);reason="同 JSON 格，采用工具实现的方向与统计";co=b["payload_direction_or_load_endpoints"]+" / "+b["statistic"]
        elif k.startswith("CARD-"):
            dst="r08_b_napkin_runs.tsv:2";reason="同主快照；新表记原日期，CC 10.3 在原 JSON 的 /compute_capability 回读" if k=="CARD-compute_capability" else "同主快照的同一属性";co=orig
            if k=="CARD-compute_capability":dst=here
        elif k in refs:
            dst=loc("r09_a_reference.tsv",refs[k][0]);reason="同 reference 行和 manifest ID"
        elif k in ("C-TMA-S","C-TMA-C","C-MULT"):
            keys={"C-TMA-S":["uc-4096B-service"],"C-TMA-C":["uc-4096B-completion"],"C-MULT":["mc-4096B-completion","mc-4096B-service"]}[k]
            dst=loc("r09_a_tma.tsv",merged_indices(tmarows[j][0] for j in keys));reason="r5 同一发布观测，4 KiB multicast 同段包含第二个指标";co=" / ".join(keys)
        elif k.startswith("C-"):
            co={"C-L1":"W01","C-L2":"W01/W03","C-DRAM":"W02","C-ALLOC":"W09","C-RCP":"24 cyc 复合链，扣 6 推 18"}.get(k,"")
            reason="作者发布摘要，条件/冲突随 W 条目；底层当次样本未发布"
        result.append([here,k,r["original_device"],role,orig,r["fixed_source"],dst,co,reason])
    assert len(result)==114
    emit("r7_cross","prior_record|key|original_device_or_target|claim_kind|original_coordinate|fixed_source_or_version|use_this_primary_for_same_claim|supplementary_proof_or_correction|rule",result)

if __name__=="__main__":
    variants(); tma(); candidates(); cross()
