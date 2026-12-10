"""Replay the bounded crosswalk and real examples. --write-samples writes only r09_a_samples.tsv."""
import csv
import gzip
import io
import hashlib
import json
import statistics
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path
from collections import Counter
from r09_a_join import D,H3,PROBE,CYCLE,rows,emit,index
from r08_b_reports import ROOT, audit, cli, READ, WRITE, DUR, TMA
from r08_b_metrics import body

def ptr(v,path):
    for token in path[1:].split("/"):
        tok=token.replace("~1","/").replace("~0","~")
        v=v[int(tok)] if isinstance(v,list) else v[tok]
    return v
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def main(write):
    examples=[]
    def sample(name,origin,raw,unit,method,bound):
        examples.append([name,origin,str(raw),unit,method,bound])
    groups=rows("r09_a_matrix.tsv"); assert len(groups)==14 and len(rows("r09_a_candidates.tsv"))==19
    assert len(rows("r09_a_r7_cross.tsv"))==114
    assert len(rows("r09_a_h1_card.tsv"))==129
    mr=rows("r09_a_memory.tsv")
    assert len(mr)==367 and len({r["family"] for r in mr})==21 and sum(bool(r["prior_individual_pair"]) for r in mr)==73
    assert {r["H2_variant"] for r in rows("r09_a_partial34.tsv")}=={r["native_key"][2:-7] for r in rows("r08_a_34.tsv")}
    # Every compared static object uses the PTX actually given to ptxas.
    counts=Counter()
    for tab in ("r08_a_builds.tsv","r08_a_version_builds.tsv"):
        for r in rows(tab):
            sub=PROBE/r["archive_relative_to_local_r8_sm103"]; ok=r["ptxas_rc"]=="0"
            assert sha(sub/"probe.ptx")==r["ptx_sha256"]
            if ok:
                assert sha(sub/"probe.cubin")==r["cubin_sha256"] and sha(sub/"probe.sass")==r["disassembly_sha256"]
            else:
                assert r["diagnostic"] and not r["cubin_sha256"] and not (sub/"probe.cubin").exists()
            counts[ok]+=1
    assert counts=={True:314,False:166}
    vv=rows("r09_a_variants.tsv")
    assert len(vv)==144 and sum(bool(r["R8_34_source"]) for r in vv)==34
    sample("融合 .ashift", "r08_a_builds.tsv:164","0x90 UTCHMMA.ASHIFT","static PC","PTX 9.1，ptxas13.1.115，sm_103a；原 PTX/cubin/SASS 散列重核","不同于 H2 原现场运行；另一个对象 0xf0 UTCSHIFT.DOWN")
    coord=rows("r08_a_cycle_coordinates.tsv.gz"); model={}
    assert len(coord)==len({r["coordinate_id"] for r in coord})==12344
    for r in coord:
        path=r["file_under_blackwell"]
        if path not in model:model[path]=json.loads((CYCLE/"configs/mechanism_tree/blackwell"/path).read_text())
        orig=ptr(model[path],r["json_pointer"]);stored=json.loads(r["published_value"])
        if isinstance(orig,dict):
            assert {k:orig[k] for k in stored}==stored
        elif "/points/" in r["json_pointer"]:
            assert orig[-1]==stored and orig[:-1]==json.loads(r["coordinate"])
        else:assert orig==stored
    assert len(model)==57 and sum(r["disposition"].startswith("unmeasured completion") for r in coord)==409
    for r in rows("r09_a_tma.tsv"):
        c=next(x for x in coord if x["coordinate_id"]==r["model_coordinate"])
        assert r["value"]==c["published_value"]
    sample("multicast fused scope", "r09_a_tma.tsv (mc-16384B-service, mc-16384B-completion)","124.54 / 564.15","cyc/op / cycles","dc2/4；OLS U=1,2,4（experimental）；rank0 completion_own 扣 offset","与 dc0–1 126.65/515.56 各自独立；同构建没有 HBM/最慢 peer 对照")
    sample("UMMA 模型冲突", "tensor.pipe fc0f02e1fd95972f / tensor.completion 03bbba5b4c108905","168.73471069335938 / 0","model cycles","同发布文件 group2 SS M256N160K96；另回注册源的旧 80 和失败重测","两格都不提供缺失的硬件延迟，0 为结构值")
    for r in rows("r07_a_occupancy.tsv"):
        regs,threads=int(r["regs_thread"]),int(r["threads_block"]); warps=(threads+31)//32
        warped=(regs*32+255)//256*256
        assert int(r["cuda_header_regs_warp"])==warped and int(r["cuda_header_regs_assumed_CTA"])==((warps+3)//4)*4*warped
    sample("DFMA 原失败与模型", "r06_b_registers.tsv:2–3 / r07_a_occupancy.tsv:3–4","57408,61824 / 59904,64512 / 73728,73728","32-bit registers","裸乘法/每 warp 取整实际记账/四子分区准入三步","原运行无性能值、具体错误码欠取；离线准入 0 CTA")
    # Reimport public originals in place, plus recalculate a public matched pair.
    reports=sorted(ROOT.rglob("*.ncu-rep"))
    assert "2025.4.1.0 (build 37053803)" in cli("--version")
    with ThreadPoolExecutor(max_workers=3) as pool:
        again=list(pool.map(audit,reports))
    fields={b[0]:(b,cells) for b,cells,k in again}
    assert len(fields)==34 and sum(len(cs) for _,cs in fields.values())==9601 and sum(len(k) for _,_,k in again)==544
    metrics={r["full_key"]:r for r in rows("r08_b_metrics.tsv")}
    for n in [26,27,35]:
        row=rows("r08_b_launches.tsv")[n-2]; rep=row["report"]; field=fields[rep][1]
        z={col[2]:(col[3],col[4]) for col in field}
        assert [z[READ][0],z[WRITE][0],z[DUR][0]]==["byte","byte","ns"]
        rb,wb,ns=(Decimal(z[k][1]) for k in [READ,WRITE,DUR]); gb=(rb+wb)/ns
        assert abs(gb-Decimal(row["derived_dram_GBps"])) < Decimal("0.000001")
        sample("真实公开 NCU "+str(n),rep+"; "+row["sha256"],f"{rb}+{wb} / {ns} = {gb:.3f}","B+B / ns = decimal GB/s",f'{row["kernel"]}, ID {row["launch_id"]}, ctx {row["context"]}, stream {row["stream"]}, {row["replay"]} replay, cache/clock none; '+row["shape_or_config"],"collector 2025.4.0.0，reader 2025.4.1.0；历史 L20D case 0 是其他实现")
    priv=list(csv.reader(io.StringIO(body("performance/ncu/0.csv").decode())));res=json.loads(body("performance/ncu/result.json"));cert=json.loads(body("performance/CERTIFIED_BEST.json"))
    assert cert["tree"]==res["formal_candidate_tree"] and all(cert[k]["full_pass"] for k in ("fixed","domain"))
    assert len(res["source_files"])==3 and len(res["contract_sha256"])==7
    for folder,m in [("candidate",res["source_files"]),("problem",res["contract_sha256"])]:
        assert all(hashlib.sha256(body(folder+"/"+p)).hexdigest()==h for p,h in m.items())
    header,units=priv[3:5]; dur=header.index(DUR); kname=header.index("Kernel Name")
    assert units[dur]=="ns" and sum(k in header for k in metrics)==5
    for i,(row,cap) in enumerate(zip(priv[5:],res["shapes"]["0"]["kernels"],strict=True),6):
        assert len(cap)==1 and "mxf4_gemm_kernel" in row[kname] and row[kname]==cap[0]["name"]
        assert row[header.index("device__attribute_display_name")]=="NVIDIA L20D"
        val=Decimal(row[dur])/1000
        assert abs(val-Decimal(str(cap[0]["duration_us"])))<Decimal("1e-9")
        assert abs(val-Decimal(str(res["shapes"]["0"]["samples_us"][i-6])))<Decimal("1e-9")
    sample("历史 case 0","448ab852 performance/ncu/0.csv L4/5/6–10, result.json /shapes/0/kernels","5/5 same-kernel durations; 3+7 hashes; fixed/domain PASS","ns → µs，仅就地回核","原机 NVIDIA L20D CC10.3，build_target 10.3a，collector 2025.4.1.0","16 诊断键中 5 在表；未抄形状和原时长；无同 launch 的读写、SM、issue、eligible")
    # Re-read the raw pointer timings and the direction labels, not a calculated headline.
    na=next((H3/"gpu004/napkin-math-gpu").iterdir())
    for r in rows("r08_b_napkin_runs.tsv"):
        doc=json.loads((na/r["source"]).read_text()); d=ptr(doc,r["json_base"]) if r["json_base"] else doc
        timed=json.loads(r["raw_pointer_round_ms"])
        assert len(timed)==7 and abs(statistics.median(timed)-float(r["hbm_ns_per_load"]))<1e-8
        assert "samples_ms" in json.dumps(d) and all(str(v) in json.dumps(d) for v in timed)
    nv=json.loads((na/"profiles/nvbandwidth/b300x2/nvbandwidth.json").read_text())
    ns=rows("r08_b_nvbandwidth.tsv")
    for r in ns:
        assert str(ptr(nv,r["json_pointer"]))==r["original_value"]
    assert sum(r["original_value"]!="N/A" for r in ns)==20 and sum(bool(r["label_vs_payload"]) for r in ns)==8
    sample("P2P CE 和 latency", "gpu004 f2b4f8fb nvbandwidth.json testcase 4 [0][1]、9 [0][1]","764.161 / 1614.82","GB/s / ns/access","前者 row0 发起、payload GPU1→GPU0，512 MiB、7 次中位；后者 GPU0 追 GPU1、2 MiB，累计事件/名义1000000","两个 testcase；矩阵 sum 不能给同时双向带宽")
    obs=rows("r09_a_reference.tsv")
    assert len(obs)==500 and len(set(r["case"] for r in obs))==500
    raw=list(csv.DictReader((CYCLE/"suites/blackwell/full_gpu/reference.tsv").open(),delimiter="\t"))
    assert all(a["case"]==b["case"] and a["sm__cycles_active.max_median"]==b["cycles_median"] for a,b in zip(obs,raw,strict=True))
    capture=rows("r09_a_capture.tsv")
    assert len({r["case"] for r in capture})==5
    sample("CycleScope capture+reference","r09_a_capture.tsv；case CUF-DSL-DENSE-F16-2CTA-C02","19872 [19595,19924]；148；287428640768","active cycles / SM / B","三次 NCU 汇总；另有同 case instrumented capture 的设备字段，设备字节实报","另一公开 SXM6 AC 的 287416123392 B 应保留各自原件")
    hdr="sample|origin|verified_result|unit|matching_and_window|boundary"
    if write:emit("samples",hdr,examples)
    else:
        assert [list(x.values()) for x in rows("r09_a_samples.tsv")]==[[str(c) for c in row] for row in examples]
    print("verified 14 groups, 19 candidates, 144 variants, 480 builds, 12344 model positions, 500 reference rows, 34 reports / 9601 columns, 5 private captures, 30 P2P cells and",len(examples),"check examples")
if __name__=="__main__":
    main("--write-samples" in sys.argv)
