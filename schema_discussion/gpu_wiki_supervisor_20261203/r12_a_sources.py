"""复核卡档原列、原始数据、NCU 唯一键、模型坐标与独立离线目标。"""
import base64
import collections
import functools
import math
import re
import statistics
import sys
from decimal import Decimal
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor
from r12_a_common import *

@functools.lru_cache(None)
def by_path(p):
    return p.read_bytes()

@functools.lru_cache(None)
def raw_csv(p):
    return list(csv.DictReader(io.StringIO(by_path(p).decode())))

def history():
    @functools.lru_cache(None)
    def orig(rev,p):
        return git(AKA,rev,p)
    old={}
    for i,r in table("r03_a_hardware_source_cells.tsv"):
        data=orig(r["commit"],r["path"])
        col=int(r["column"]); line=int(r["line"])
        val=data.decode().splitlines()[line-1].strip().strip("|").split("|")[col-1].strip()
        scrub=lambda x:x.replace("**","").replace("`","").strip()
        assert scrub(val)==scrub(r["value"]),(i,val,r["value"])
        old["OLD-"+r["record"].split(".")[-1]+f"-{line}-{col}"]=(r["commit"]+":"+r["path"]+f":{line} col {col}",digest(data))
    reclass=[]
    for _,r in table("r10_a_records.tsv"):
        if r["action"]!="排除迁移错列":continue
        pos,ptr=r["source_coordinate"].split("#")
        rev,path,_=pos.split(":",2);data=orig(rev,path)
        val=pointer(json.loads(data),ptr)
        assert float(val)==float(r["source_value"])
        idx=int(re.search(r"/peak_compute/(\d+)/",ptr)[1])
        if "mi308x" in path:
            sec="mi308x";line=[25,26,27,28,29,30,119,120][idx]
            col=3 if "sparse" in ptr else 2
        else:
            sec="generic";line=22;col=2 if "dense" in ptr else 3
        k=f"OLD-{sec}-{line}-{col}"
        if k not in old:k=f"OLD-{sec}-{line}-2"
        loc,h=old[k];loc=loc.rsplit(" col ",1)[0]+f" col {col}"
        reclass.append([r["id"],r["source_coordinate"],digest(data),r["field"],val,k,loc,h,
            "迁移程序将原 Notes 或带宽列抓作 sparse" if sec=="mi308x" and "sparse" in ptr else
            "迁移程序将 roofline 中复述的矩阵吞吐归到不同执行单元" if sec=="mi308x" else "不同产品的 BF16 脊点被迁成一张卡的 dense 与 sparse"])
    assert len(old)==735 and len(reclass)==10
    write("migration","r10_record migrated_pointer migrated_sha256 migrated_field migrated_value source_id original_locator original_sha256 error_origin",reclass)
    verified=[]
    for v,e in [("2507.10789v2","S3.T2"),("2507.10789v2","S5.T4"),("2507.10789v2","S5.T6"),("2507.10789v2","S5.SS3.p3.1"),("2512.02189v3","S6.T6"),("2512.02189v3","S6.SS2")]:
        p=COL/"h1/arxiv"/v/(v+".html")
        tag=BeautifulSoup(p.read_bytes(),"html.parser").find(id=e)
        txt=" ".join(tag.stripped_strings); assert tag
        required={"S3.T2":["GH100","GB203","L2 Cache (Size MB/SM)"],"S5.T4":["tcgen05","yet to be supported"],"S5.T6":["16.753","55.823"],"S5.SS3.p3.1":["16.75W","55W","power usage"],
                  "S6.T6":["FP4 FP16","FP6 FP16"],"S6.SS2":["FP32 accumulation","FP4/FP16"]}[e]
        assert all(k in txt for k in required)
        verified.append([v,e,digest(p.read_bytes()),digest(txt.encode())," / ".join(required),"原表头、脚注或章节已实读；作者署名和修订另见旧表"])
    write("paper","version element original_sha256 element_sha256 matched scope",verified)

def compile_objects():
    res=[]
    for tab in ("r08_a_builds.tsv","r08_a_version_builds.tsv"):
        for line,r in table(tab):
            path=LOCAL/r["archive_relative_to_local_r8_sm103"]; ptx=by_path(path/"probe.ptx")
            assert digest(ptx)==r["ptx_sha256"]
            ok=int(r["ptxas_rc"])==0
            if ok:
                assert digest(by_path(path/"probe.cubin"))==r["cubin_sha256"]
                assert digest(by_path(path/"probe.sass"))==r["disassembly_sha256"]
            else:
                assert r["diagnostic"] and not (path/"probe.cubin").exists()
                assert b"error" in by_path(path/"assemble.log").lower()
            res.append([f"{tab}:{line}",r.get("toolkit","13.1.1 (V13.1.115)"),r["target"],r["form"],r["subject_ptx"],
                        str(path.relative_to(COL)),r["ptx_sha256"],r["cubin_sha256"],r["disassembly_sha256"] if ok else digest(by_path(path/"assemble.log")),
                        "static object" if ok else "assembler rejection",""])
    assert len(res)==480 and sum(x[-2]=="static object" for x in res)==314
    write("builds","previous toolkit target form operand_example source_below_collection ptx_sha256 cubin_sha256 sass_or_diagnostic_sha256 evidence runtime_value",res)
    paths=[]
    for line,r in table("r08_a_cute_builds.tsv"):
        p=LOCAL/r["archive_relative"]
        assert digest(by_path(p/"probe.ptx"))==r["emitted_ptx_sha256"]
        if r["assembled_cubin_sha256"]:
            assert digest(by_path(p/"probe.cubin"))==r["assembled_cubin_sha256"] and digest(by_path(p/"probe.sass"))==r["disassembly_sha256"]
        if r["function"].startswith("vs"):
            s=by_path(p/"probe.ptx").decode()
            f=s.split(".visible .entry "+r["function"]+"(",1)[1].split(".visible .entry",1)[0]
            assert f"[{r['function']}_param_4]" in f and "{_, %r11}, %rd3" in f
            assert r["ptx_instruction_or_guard"].strip() in f
        paths.append(["C++",f"r08_a_cute_builds.tsv:{line}",r["function"],r["target"],str(p.relative_to(COL)),r["emitted_ptx_sha256"],r["assembled_cubin_sha256"],"运行时 idesc 由参数传入，K 并非该助记符的 immed"])
    for line,r in table("r08_a_dsl.tsv"):
        p=LOCAL/r["archive_relative"]
        if r["cubin_sha256"]:
            files=list(p.rglob("*"))
            assert {r["ptx_sha256"],r["cubin_sha256"],r["disasm_sha256"]}.issubset({digest(by_path(q)) for q in files if q.is_file()})
        else: assert "OpError" in by_path(p/"build.log").decode()
        paths.append(["DSL 4.4.0",f"r08_a_dsl.tsv:{line}","VS"+r["scale_vector"]+" / M"+r["M"],r["requested_target"],str(p.relative_to(COL)),r["ptx_sha256"],r["cubin_sha256"],"合成输入完整 kernel；arch gate 与 host geometry 独立"])
    write("frontend","stack previous form target source_below_collection ptx_sha256 cubin_sha256 interpretation",paths)

def moral():
    reports=[]; counts=collections.Counter()
    for line,r in table("r08_b_launches.tsv"):
        rep=STUDY/r["report"];src=STUDY/r["author_csv"]; rh=digest(by_path(rep)); ch=digest(by_path(src))
        assert (rh,ch)==(r["sha256"],r["csv_sha256"])
        hdr,unit,row=list(csv.reader(io.StringIO(by_path(src).decode())))
        def col(k):return row[hdr.index(k)]
        assert [col(k) for k in ("ID","Context","Stream","device__attribute_display_name","device__attribute_multiprocessor_count")]==["0","1","7","NVIDIA B300 SXM6 AC","148.00"]
        assert Decimal(col("device__attribute_total_memory"))==287416123392
        key=rh+"#"+col("ID")+"/"+col("Context")+"/"+col("Stream")
        dur="gpu__time_duration.sum"; rd="dram__bytes_read.sum";wr="dram__bytes_write.sum"
        select=[k for k in [dur,rd,wr,"sm__throughput.avg.pct_of_peak_sustained_elapsed","smsp__issue_active.avg.pct_of_peak_sustained_active","smsp__warps_eligible.avg.per_cycle_active"] if k in hdr]
        counts.update(select)
        gb=""
        if rd in hdr and wr in hdr:
            assert [unit[hdr.index(k)] for k in [dur,rd,wr]]==["ns","byte","byte"]
            gb=str(round((Decimal(col(rd))+Decimal(col(wr)))/Decimal(col(dur)),6))
        reports.append([key,r["report"],ch,col("ID"),col("Context"),col("Stream"),col("Kernel Name"),r["shape_or_config"],r["method"],r["collector"],r["replay"],r["cache_control"],";".join(select),gb])
    assert len({r[0] for r in reports})==34 and len({tuple(r[3:6]) for r in reports})==1
    assert sorted(counts.values())==[28,28,34]
    write("moral_reports","report_scoped_id public_report author_csv_sha256 local_launch context stream kernel condition method collector replay cache present_fields same_launch_decimal_GBps",reports)
    groups=[]
    for _,r in table("r08_b_aggregate_audit.tsv"):
        mem="/memory_paths." in r["author_row"];primary=[];times=[]
        hashes=[]
        for c in range(1,4):
            src,lines=r[f"raw_group_{c}"].split(":");p=STUDY/src
            sub=[raw_csv(p)[int(line)-2] for line in lines.split(",")]
            assert len(sub)==30 and {int(x["sample_index"]) for x in sub}==set(range(30))
            assert all(x["method"]==r["method"] and x["correctness"]=="OK" for x in sub)
            divisor=1 if mem else int(sub[0]["cta_group"])
            val=statistics.median(float(x["effective_gbps"] if mem else x["flops_per_cycle"])/divisor for x in sub)
            assert math.isclose(val,float(r[f"campaign{c}_median"]))
            primary.append(val);hashes.append(digest(by_path(p)))
            if not mem:times.append(statistics.median(float(x["cycles_per_umma"]) for x in sub))
        assert math.isclose(statistics.mean(primary),float(r["arithmetic_mean"]))
        groups.append([r["author_row"],r["method"],r["stages_or_N"],r["inflight_KiB_or_depth"],divisor,r["unit"],statistics.mean(primary),
                       statistics.mean(times) if times else "",",".join(hashes),"3 campaign 各 30 样本；各组中位再算术均值"])
    assert len(groups)==42
    write("moral_groups","source method stages_or_N in_flight_KiB_or_depth active_sm_divisor original_unit mean_of_three_medians cycles_per_group_UMMA physical_sources_sha256 window",groups)

def cycle():
    tree=CYCLE/"configs/mechanism_tree/blackwell"; reg=read_json(tree/"sources.json");assert len(reg)==318
    computed=[];model={}
    for _,r in table("r08_a_cycle_coordinates.tsv.gz"):
        path=r["file_under_blackwell"]
        if path not in model:model[path]=read_json(tree/path)
        raw=pointer(model[path],r["json_pointer"]);val=json.loads(r["published_value"])
        if isinstance(raw,dict):assert all(raw[k]==v for k,v in val.items())
        elif "/points/" in r["json_pointer"]:assert raw[:-1]==json.loads(r["coordinate"]) and raw[-1]==val
        else:assert raw==val
        assert digest((path+"#"+r["json_pointer"]).encode())[:16]==r["coordinate_id"]
        computed.append([r["coordinate_id"],path,r["json_pointer"],r["registered_source_ids"],r["disposition"],"CYCLE-MODEL"])
    assert len(model)==57 and len(computed)==12344
    byid={r[0]:r for r in computed}
    for _,r in table("r09_a_tma.tsv"):
        a=byid[r["model_coordinate"]]; assert a[1]+"#"+a[2]==r["exact_model_pointer"]
        assert pointer(model[a[1]],a[2])[-1]==float(r["value"])
        a[-1]="TMA-WINDOWS"
    byid["fc0f02e1fd95972f"][-1]=byid["03bbba5b4c108905"][-1]="CYCLE-K96"
    for r in computed:
        if r[-1]!="CYCLE-MODEL":continue
        if "unmeasured completion" in r[4] or r[4]=="placeholder":r[-1]="CYCLE-EMPTY"
        if r[4]=="unregistered source":r[-1]="CYCLE-UNREGISTERED"
    assert sum("unmeasured completion" in x[4] for x in computed)==409
    with gzip.open(D/"r12_a_model.tsv.gz","wt") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n");w.writerow("coordinate file pointer source_ids published_evidence decision".split());w.writerows(computed)
    receipts=[]
    for name in ["memlat.b300.r2","memlat.b300.r2.l2","tensor_pipe.b300.r2","tensor_pipe_forms.b300.r3"]:
        body=reg[name];receipts.append([name,"configs/mechanism_tree/blackwell/sources.json#/"+name,digest(by_path(tree/"sources.json")),body["evidence"],"注册描述；私有实验材料不在发布包"])
    for file in ["tools/microbench/memlat/protocol.json","tools/microbench/memlat/run_ncu.sh","tools/microbench/memlat/probe/stage27_memlat_memory.cu","tools/microbench/memlat/model.py","tools/microbench/tma_forms/probe/tma_forms.cu","tools/microbench/tensor_pipe_forms/protocol.json","suites/blackwell/full_gpu/reference.tsv"]:
        b=by_path(CYCLE/file);receipts.append([file.split("/")[-1],file,digest(b),"source / protocol / suite reference","固定版本原件"])
    write("cycle","key path sha256 grade scope",receipts)

def p2p():
    p=NAP/"profiles/nvbandwidth/b300x2/nvbandwidth.json";j=read_json(p);res=[]
    for line,r in table("r08_b_nvbandwidth.tsv"):
        raw=pointer(j,r["json_pointer"])
        assert str(raw)==r["original_value"]
        pos=r["json_pointer"].split("/");item=pointer(j,"/".join(pos[:4]))
        assert item["name"]==r["testcase"] and item["bandwidth_description"]==r["author_axis"]
        res.append([r["json_pointer"],r["testcase"],r["row"],r["col"],raw,r["unit"],r["initiator_or_accessing_GPU"],
                    r["payload_direction_or_load_endpoints"],r["statistic"],r["byte_window"],r["printed_label_direction"],r["r7_cell"],r["label_vs_payload"],digest(by_path(p))])
    assert len(res)==30 and sum(bool(x[-2]) for x in res)==8
    write("p2p","json_pointer testcase row col raw unit initiator payload_or_request_target statistic bytes_or_accesses printed_direction old_key correction file_sha256",res)

def private():
    def read(rel):return git(D.parent.parent,PRIVATE,CASE+"/"+rel)
    j=json.loads(read("performance/ncu/result.json"));c=json.loads(read("performance/CERTIFIED_BEST.json"))
    assert c["tree"]==j["formal_candidate_tree"] and all(c[k]["full_pass"] for k in ("fixed","domain"))
    for folder,hashes in [("candidate",j["source_files"]),("problem",j["contract_sha256"])]:
        assert all(digest(read(folder+"/"+p))==h for p,h in hashes.items())
    rr=case_csv();head,units=rr[3:5];k=head.index("Kernel Name");duration=head.index("gpu__time_duration.sum")
    row0=j["shapes"]["0"]
    for data,cap,us in zip(rr[5:10],row0["kernels"],row0["samples_us"],strict=True):
        assert len(cap)==1 and data[k]==cap[0]["name"] and "mxf4_gemm_kernel" in data[k]
        assert units[duration]=="ns" and Decimal(data[duration])/1000==Decimal(str(us))==Decimal(str(cap[0]["duration_us"]))
    focus=[r["full_key"] for _,r in table("r08_b_metrics.tsv")]
    assert sum(metric in head for metric in focus)==5
    write("case","metric unit_if_present status scope original",[[metric,units[head.index(metric)] if metric in head else "","present" if metric in head else "absent","5/5 同一 candidate/shape/kernel；一 capture 一 kernel",PRIVATE+":"+CASE+"/performance/ncu/0.csv:4-10"] for metric in focus])

def quack():
    root=AKA/"reference-projects/quack"; lock="0735c7d47572bff49b334d5edf35731dffbd2465"
    path="AI/gpu_pipe_microbench_notes.md";versions=["0dbc1ac12ba3df8a951ba3adb0aa5dbd230e7f03","b2330ec2773958cfe0fbdc0b95c7bddecc3e6203",lock]
    texts=[];rows=[]
    for rev in versions:
        if rev==lock:b=git(root,lock,path)
        else:b=base64.b64decode(json.loads(fetch("https://api.github.com/repos/Dao-AILab/quack/contents/"+path+"?ref="+rev))["content"])
        ss=b.decode().splitlines()
        if rev==versions[0]:
            assert ss[23]=="## H100 / SM90 results"
            assert "mixed kernels" in ss[34] and ss[36]=="## Does SHFL compete with SMEM?"
            assert all("B300" not in v for v in ss)
            nums=ss[41:43]
        else:nums=ss[63:65]
        texts.append(nums)
        for n,v in enumerate(nums):
            rows.append([rev,path,42+n if rev==versions[0] else 64+n,digest(b),digest(v.encode()),"L24 H100 / SM90；L35 对照两套实现的 mixed kernels，L37 新问题标题" if rev==versions[0] else "同一对数行逐字一致"])
    assert texts[0]==texts[1]==texts[2]
    write("quack","revision path line file_sha256 physical_row_sha256 card_evidence",rows)

if __name__=="__main__":
    tasks={"history":history,"build":compile_objects,"moral":moral,"cycle":cycle,"p2p":p2p,"case":private,"quack":quack}
    for k in sys.argv[1:] or tasks:
        tasks[k]()
