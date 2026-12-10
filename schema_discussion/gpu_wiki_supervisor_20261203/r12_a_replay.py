"""重读公共运行、五份同 blob 的来源边与作者汇总。只把本轮新增的检验结果留讨论区。"""
import collections
import math
import re
import statistics
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from r12_a_common import *

def main():
    rows=[];remote="https://api.github.com/repos/CycleScope-project/CycleScope"
    j=json.loads(fetch(remote+"/git/trees/"+CYCLE_SHA+"?recursive=1"))
    assert j["sha"]==CYCLE_SHA and not j["truncated"]
    blobs={r["path"]:r["sha"] for r in j["tree"] if r["type"]=="blob"}
    group=[p for p in blobs if p.startswith("examples/captures/blackwell/") and p.endswith("/device.json")]
    assert len(group)==5 and len({blobs[p] for p in group})==1 and not any(p.endswith(".ncu-rep") for p in blobs)
    absent=[p for p in blobs if any(k in p for k in ["/memlat/","/tma_forms/","/tensor_pipe/","/tensor_pipe_forms/"]) and (p.endswith(".jsonl") or "samples" in Path(p).name)]
    assert not absent
    present=next(p for p in group if (CYCLE/p).is_file());b=(CYCLE/present).read_bytes();gpu=json.loads(b)
    assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==blobs[present]
    assert (gpu["sm_count"],gpu["total_mem_bytes"],gpu["l2_cache_bytes"],gpu["memory_bus_width_bits"])==(148,287428640768,132644864,7680)
    for path in sorted(group):rows.append(["CycleScope device",CYCLE_SHA+":"+path,digest(b),"本 JSON driver_version/cuda_version=13.2；148 SM，287428640768 B，7680 bit，132644864 B L2，同 blob"])
    rpath="suites/blackwell/full_gpu/reference.tsv";orig=list(csv.DictReader(io.StringIO((CYCLE/rpath).read_text()),delimiter="\t"))
    for x,(_,r) in zip(orig,table("r09_a_reference.tsv"),strict=True):
        assert (x["case"],x["kernel"],x["launch_ordinal"],x["cycles_median"],x["cycles_min"],x["cycles_max"])==(r["case"],r["kernel"],r["ordinal"],r["sm__cycles_active.max_median"],r["min"],r["max"])
        assert x["repeats"]=="3" and int(x["cycles_min"])<=int(x["cycles_median"])<=int(x["cycles_max"])
    assert len({r["case"] for r in orig})==500
    rows.append(["CycleScope NCU references",CYCLE_SHA+":"+rpath,digest((CYCLE/rpath).read_bytes()),"500 个不同 case 的 3 次摘要，已逐行比 kernel/ordinal/min/median/max"])
    for _,r in table("r08_b_napkin_runs.tsv"):
        p=NAP/r["source"];gpu=pointer(read_json(p),r["json_base"])
        assert gpu["sm_count"]==148 and gpu["memory_bytes"]==287416123392 and gpu["rounds"]==7
        times=gpu["samples_ms"]["hbm_latency_ns"]
        assert len(times)==7 and math.isclose(statistics.median(times)*1e6/1_000_000,float(r["hbm_ns_per_load"]))
        rows.append(["gpu004 snapshot",r["source"]+"#"+r["json_base"],digest(p.read_bytes()),"148 SM；287416123392 B；原次七轮 pointer-chase 中位 "+str(round(statistics.median(times),3))+" ns/access"])
    def import_one(entry):
        _,r=entry;p=STUDY/r["report"];ref=list(csv.reader(io.StringIO((STUDY/r["author_csv"]).read_text())))
        ncu="/opt/nvidia/nsight-compute/2025.4.1/ncu"
        out=subprocess.check_output([ncu,"--import",str(p),"--page","raw","--csv","--print-units","base","--print-fp","--print-kernel-base","function"])
        fresh=list(csv.reader(io.StringIO(out.decode()))); assert fresh==ref,r["report"]
        hdr,unit,vals=fresh
        val=lambda k:Decimal(vals[hdr.index(k)])
        rate=""
        if "dram__bytes_read.sum" in hdr and "dram__bytes_write.sum" in hdr:
            rate="；本 report (读+写)/ns="+str(round((val("dram__bytes_read.sum")+val("dram__bytes_write.sum"))/val("gpu__time_duration.sum"),6))+" GB/s"
        return ["Moral fresh import",r["report"],r["sha256"],str(len(hdr))+" 个原字段表头/单位/值与发布 CSV 相符"+rate]
    with ThreadPoolExecutor(3) as pool:
        rows.extend(pool.map(import_one,table("r08_b_launches.tsv")))
    # Exact code source and scope was verified separately in r12_a_rights.py.
    for _,r in table("r12_a_p2p.tsv"):
        if "device_to_device_memcpy" in r["testcase"] and r["raw"]!="N/A":
            owner="GPU"+r["row"];peer="GPU"+r["col"]
            source,destination=(peer,owner) if "_read_" in r["testcase"] else (owner,peer)
            assert r["initiator"]==owner and r["payload_or_request_target"]==source+" -> "+destination
            assert r["printed_direction"]==destination+" -> "+source
    write("replay","asset source sha256 verification",rows)
if __name__=="__main__":main()
