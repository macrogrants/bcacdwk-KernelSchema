"""Read published capture metadata in memory and check its explicit relationship to each NCU summary."""
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
import hashlib,json,base64
from r09_a_reference import REV, REPO, remote
from r09_a_join import emit, index, loc

def main():
    api=f"https://api.github.com/repos/{REPO}/"
    tree=remote(api+"git/trees/"+REV+"?recursive=1")
    assert not tree["truncated"]
    allpaths={node["path"]:node for node in tree["tree"] if node["type"]=="blob"}
    device_paths=sorted(p for p in allpaths if p.startswith("examples/captures/blackwell/") and p.endswith("/device.json"))
    def one(path):
        info=allpaths[path]
        payload=base64.b64decode(remote(info["url"])["content"])
        assert hashlib.sha1(b"blob "+str(len(payload)).encode()+bytes([0])+payload).hexdigest()==info["sha"]
        return path,payload
    needed=[p.rsplit("/",1)[0]+"/"+n for p in device_paths for n in ("device.json","launches.jsonl","functions.jsonl","trace_check.txt")]
    with ThreadPoolExecutor(max_workers=8) as workers:
        src=dict(workers.map(one,needed))
    ref=index("r09_a_reference.tsv","case")
    out=[]; audit=[]
    for p in device_paths:
        folder=p.rsplit("/",1)[0]; case=folder.rsplit("/",1)[1]; n,r=ref[case]
        dev=json.loads(src[p]); launches=[json.loads(s) for s in src[folder+"/launches.jsonl"].splitlines()]
        funcs={f["function_id"]:f for f in (json.loads(s) for s in src[folder+"/functions.jsonl"].splitlines())}
        trace_text=src[folder+"/trace_check.txt"].decode().strip()
        trace,offset=json.JSONDecoder().raw_decode(trace_text)
        trace["check_status_text"]=trace_text[offset:].strip()
        for ln,b in enumerate(launches,1):
            if not b["traced"]:continue
            geom="/".join("x".join(str(x) for x in b[k]) for k in ("grid","block","cluster"))
            co=str(b["function"]==r["kernel"]); cgeom=str(geom==r["grid_block_cluster"]); f=funcs[b["function_id"]]
            out.append([case,loc("r09_a_reference.tsv",n),folder,p+"#/name",dev["name"],dev["sm_count"],dev["total_mem_bytes"],
                        dev["l2_cache_bytes"],dev["driver_version"],dev["cuda_version"],f'{folder}/launches.jsonl:{ln}',b["launch"],r["ordinal"],
                        co,cgeom,geom,b["smem_dynamic"],b["function_id"],f.get("instructions"),str(f.get("module")),b.get("function_prior_launches"),
                        json.dumps(trace,separators=(",",":")),"相同 case 和具名几何/函数/ordinal 依实际比较；独立 NVBit instrumented capture 的 launch、动态字段和 NCU 三次中位数各归原件；不可推同次硬件时间或原 case0 PC。"])
        for key in ("device.json","launches.jsonl","functions.jsonl","trace_check.txt"):
            path=folder+"/"+key
            audit.append([path,allpaths[path]["sha"],hashlib.sha256(src[path]).hexdigest(),len(src[path]),"MIT 仓库同版 notices；仅留核验信息和自写解释"])
    emit("capture","case|reference_record|fixed_folder|device_pointer|device|SM|visible_bytes|L2_bytes|device_driver_version_field|device_cuda_version_field|traced_launch_source|trace_launch_number|NCU_reference_ordinal|literal_kernel_equal|literal_grid_block_cluster_equal|trace_grid_block_cluster|dynamic_smem_B|function_id|static_instruction_count|module_field|function_prior_launches|author_trace_check|join_limit",out)
    emit("capture_sources","path_at_CycleScope_revision|git_blob|sha256|bytes|rights",audit)
    def count(test):
        return sum(test(p) for p in allpaths)
    tests=[("full recursive tree entries",len(tree["tree"])),("regular blob paths",len(allpaths)),
           ("blackwell example device.json",len(device_paths)),("any .ncu-rep",count(lambda p:p.endswith(".ncu-rep"))),
           ("memlat/tma_forms/tensor_pipe run JSONL or samples-named path",count(lambda p:any(k in p for k in ("memlat","tma_forms","tensor_pipe")) and (p.endswith(".jsonl") or "samples" in p))),
           ("leaf_values_alu.json / pipe_model.json original W3/W4 named intermediates",count(lambda p:p.endswith(("/leaf_values_alu.json","/pipe_model.json"))))]
    emit("tree_check","test|count|fixed_tree|truncated",[[key,num,REV,tree["truncated"]] for key,num in tests])
if __name__=="__main__":
    main()
