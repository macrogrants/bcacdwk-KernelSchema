"""Verify B300 napkin measurements and preserve each matrix's actual source axes."""
import csv
import json
import math
import statistics as st
from pathlib import Path
from r07_b_fetch import DEST, NAPKIN, table
from r08_b_reports import compact, readj, writegz
from r08_b_study import leaves

ROOT=DEST/NAPKIN[0]/NAPKIN[1]
NV="profiles/nvbandwidth/b300x2/"
def main():
    profiles=[ROOT/"profiles/b300.measured.json",*sorted(ROOT.glob("profiles/repeats/b300/*.json"))]
    all_fields=[];summaries=[];shape_rows=[];matrix=[]
    for p in [*profiles,ROOT/"profiles/b300.json",ROOT/NV/"run.json",ROOT/NV/"nvbandwidth.json"]:
        j=readj(p);rel=str(p.relative_to(ROOT));m=j.get("measured",j)
        for pointer,v in leaves(j):
            if any(k in pointer.lower() for k in ("uuid","task_id","pci.bus_id","gpu device list")):
                v="[部署字段回原件]"
            specific=(m.get("gemm_shapes") or {}) if "/gemm_shapes/" in pointer else m
            if "samples_ms" in pointer:role="original per-round time in ms"
            elif "gpu_state" in pointer:role="sampled operating state; separate clock domain and interval"
            elif "nvbandwidth.json" in rel:role="nvbandwidth result/matrix"
            elif "/b300.json" in rel:role="project input ceiling/estimate, not a measurement"
            elif pointer.startswith("/host/"):role="deployment metadata"
            else:role="author summary, provenance or validation"
            all_fields.append([rel,pointer,compact(v),specific.get("captured_at",m.get("captured_at","")),specific.get("driver_version",""),role])
        if p not in profiles:continue
        assert m["device_name"]=="NVIDIA B300 SXM6 AC" and m["compute_capability"]=="10.3"
        assert m["rounds"]==7 and m["sm_count"]==148 and m["checks"]["pointer_chase_cycle"]
        lat=m["samples_ms"]["hbm_latency_ns"];bw=m["samples_ms"]["hbm_gbps"]
        assert len(bw)==len(lat)==7 and math.isclose(st.median(lat)*1e6/1_000_000,m["hbm_latency_ns"])
        assert math.isclose(2*(512*2**20)/st.median(bw)/1e6,m["hbm_gbps"])
        assert min(m["g2g_forward_gbps"],m["g2g_reverse_gbps"])==m["g2g_gbps"]
        prefix="/measured" if "measured" in j else ""
        summaries.append([rel,prefix,m["captured_at"],m["driver_version"],m["cuda_version"],m["device_name"],m["sm_count"],m["memory_bytes"],m["rounds"],compact(lat),m["hbm_latency_ns"],m["hbm_gbps"],m["g2g_forward_gbps"],m["g2g_reverse_gbps"],m["g2g_gbps"],m["pcie_gen_host_max"],m["checks"]["pointer_chase_cycle"]])
        nested=m["gemm_shapes"]
        for i,z in enumerate(nested["shapes"]):
            shape_rows.append([rel,prefix+f"/gemm_shapes/shapes/{i}",nested["captured_at"],nested["driver_version"],nested["cuda_version"],nested["device_name"],nested["library"],z["name"],z["dtype"],z["m"],z["n"],z["k"],z["tflops"],z["check"]])
    writegz("r08_b_napkin_fields.tsv.gz",["local_relative_to_napkin","json_pointer","value","own_capture_time_or_inherited","own_driver_or_inherited","role"],all_fields)
    table("r08_b_napkin_runs.tsv","source json_base captured_at driver cuda name sm visible_bytes rounds raw_pointer_round_ms hbm_ns_per_load copy_GBps peer_forward_GBps peer_reverse_GBps slower_peer_GBps host_pcie_gen_max pointer_cycle_check".split(),summaries)
    table("r08_b_napkin_shapes.tsv","source pointer captured_at own_driver cuda device library name dtype m n k author_TFLOPS check".split(),shape_rows)
    run=readj(ROOT/NV/"run.json")
    j=readj(ROOT/NV/"nvbandwidth.json")["nvbandwidth"];cases=j["testcases"]
    names=run["command"][run["command"].index("--testcase")+1:]
    assert [z["name"] for z in cases]==names and j["version"]=="v0.10.0"
    tsv={}
    for idx,z in enumerate(cases):
        name=z["name"];desc=z["bandwidth_description"]
        assert z["status"]=="Passed"
        latency="latency" in name
        peer="device_to_device" in name
        for i,row in enumerate(z["bandwidth_matrix"]):
            for k,v in enumerate(row):
                left=("GPU" if peer else "CPU")+str(i);right="GPU"+str(k)
                label=(left+" -> "+right if " -> " in desc else right+" -> "+left if " <- " in desc else left+" <-> "+right)
                if v=="N/A":
                    initiator=direction="diagonal N/A"
                elif latency:
                    initiator=left if peer else right
                    direction="load requester "+initiator+", target "+(right if peer else "host buffer")
                elif peer:
                    initiator=left
                    direction=right+" -> "+left if "_read_" in name else left+" -> "+right
                else:
                    initiator=right
                    direction=label
                conflict="different orientation (request arrow vs code payload)" if peer and not latency and v!="N/A" else ""
                matrix.append([name,f"/nvbandwidth/testcases/{idx}/bandwidth_matrix/{i}/{k}",desc,i,k,v,"ns/access" if latency else "GB/s",label,initiator,direction,conflict,"2 MiB fixed pointer array, 1,000,000 nominal accesses" if latency else "512 MiB memcpy request", "per target block CUDA events; sum elapsed ns / 1,000,000 (no testSamples loop)" if latency else "7 copy samples, median",f"NV-{name}-{i}{k}" if v!="N/A" else "",z["sum"]])
    table("r08_b_nvbandwidth.tsv","testcase json_pointer author_axis row col original_value unit printed_label_direction initiator_or_accessing_GPU payload_direction_or_load_endpoints label_vs_payload byte_window statistic r7_cell original_test_sum_not_simultaneous".split(),matrix)
    print(len(all_fields),len(summaries),len(shape_rows),len(matrix))
if __name__=="__main__":main()
