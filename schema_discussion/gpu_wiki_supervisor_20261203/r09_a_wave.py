"""Pull the individual timing records from the original Blackwell calibration registry.
The author's named measurements, mixed chains and resource interpretation have distinct rows.
"""
import json, re, ast
from collections import defaultdict
from r09_a_join import CYCLE, emit, rows, merged_indices, loc

def main():
    p=CYCLE/"configs/mechanism_tree/blackwell/sources.json"
    body=p.read_text(); s=json.loads(body); line={k:next(i for i,l in enumerate(body.splitlines(),1) if '"'+k+'":' in l) for k in s}
    registry=rows("r08_a_cycle_registry.tsv")
    observed=defaultdict(list)
    for n,r in enumerate(rows("r08_a_observations.tsv"),2):observed[r["registry_key"]].append(n)
    arr=[]; by_source=defaultdict(list)
    for k,v in s.items():
        desc=v["description"]; stem="mechtree.w3.instruction.service."
        if not k.startswith(stem) and k not in ("mechtree.w4.pipe.HADD2","mechtree.w4.pipe.HMUL2"):continue
        rev=re.search(r"\(commit ([0-9a-f]{40})\)",desc); tool=re.search(r"V\d+\.\d+\.\d+",desc); driver=re.search(r"driver ([\d.]+)",desc)
        device=(f"{desc.count('NVIDIA B300 SXM6 AC GPU-')} × B300 SXM6 AC；driver {driver[1]}；nvcc {tool[0]}" if driver and tool else "registry 标 B300；该字段未逐卡列 driver/target")
        def add(op,metric,value,unit,window,actual,scope):
            by_source[k].append(len(arr)+2)
            arr.append([k,op,metric,str(value),unit,window,actual,device,rev[1] if rev else "",v["evidence"],v["artifact"],f"configs/mechanism_tree/blackwell/sources.json:{line[k]}",scope,"microbench/nvidia/B300/instructions.md#instruction-windows"])
        if k.endswith("xu_binding"):
            pairs=json.loads(re.search(r"per-pair cycles (\{[^}]+\})",desc)[1])
            for op,val in pairs.items():add(op,"pair cycles",val,"cycles/paired mix, two cards","alu.cu k_mix 成对 probe；两卡分列；依原配对观测推断管线共享",op,"十个配对共享本注册键；XU 分类和 resource 编号属于模型")
        elif k.endswith("result_latency"):
            op=k[len(stem):-len(".result_latency")]; m=re.search(r"result latency ([\d.]+) cycles \(raw (\[[^]]+\]), SASS (\[[^]]+\]), ([^)]*)\)",desc);assert m,k
            window="单 warp 的 U 依赖实例拟合斜率，"+m[4]
            extra={
              "HADD2":"与 HFMA2 交错；只归编译后组合链","HMUL2":"与 HFMA2 交错；只归编译后组合链",
              "ISETP":"ISETP+SEL 双指令链减 SEL 伙伴链","UISETP":"UISETP+USEL 双指令链减 USEL 伙伴链",
              "FSEL":"谓词循环不变","SEL":"谓词循环不变","IMAD":"单列 IMAD.HI.U32 9 cycles；IMAD.WIDE 未计时",
              "VIMNMX3":"两条 min.s32 被 ptxas 融为一条","FMNMX3":"三输入 max.f32",
              "LEA":"64-bit LEA + LEA.HI.X；低位到下一低位为关键路径，不代入 32-bit LEA/IMAD 混跑",
              "S2R":"单次 issue→等待消费者发射，以时戳差减窗口 stalls 再加 S2R stall；SR_VIRTID",
              "S2UR":"单次 issue→等待消费者发射，以时戳差减窗口 stalls 再加 S2UR stall；SR_VIRTUALSMID",
            }.get(op,"使用原 SASS spelling；作者把 result 和寄存器写回共享一项校准")
            if op in ("S2R","S2UR"):window=extra
            add(op,"result latency",m[1],"cycles",window,m[3]+" / per-card "+m[2],extra)
        elif k.endswith("issue_interval"):
            op=k[len(stem):-len(".issue_interval")]; m=re.search(r"issue interval ([\d.]+) cycles per warp instruction per SMSP",desc);assert m,k
            add(op,"issue interval",m[1],"cycles/warp-inst/SMSP","4 warps/SMSP × 8 independent chains；K16/32/64，slope/32",op,"依 author SASS gate；与单 warp 结果时延独立")
        else:
            op=k.rsplit(".",1)[-1];m=re.search(r"issue_interval=([\d.]+)",desc);assert m
            add(op,"mixed issue interval",m[1],"cycles/warp-inst/SMSP","4 warps/SMSP × 8 chains，K16/32/64",op+" 与 HFMA2 混合","约半条链变为 HFMA2；mix 未过作者 SASS gate，原注册 experimental，仅引混合链")
    emit("wave","source_key|operation|metric|value_or_pair|unit|timer_or_fit|SASS_and_card_values|original_device_version|probe_revision|registry_quality|original_artifact_locator|registry_line|what_this_evidence_supports|destination",arr)
    rr=[]
    for n,r in enumerate(registry,2):
        k=r["source_key"]; om=observed.get(k,[]); wm=by_source.get(k,[])
        section=f"configs/mechanism_tree/blackwell/sources.json:{line[k]}" if k in s else "登记表无此键，见模型 field 的 sources"
        rr.append([k,section,loc("r08_a_cycle_registry.tsv",n),r["evidence_class"],r["number_of_referencing_fields"],r["upstream_artifact_locator"],
                   loc("r08_a_observations.tsv",merged_indices(om)) if om else "",loc("r09_a_wave.tsv",merged_indices(wm)) if wm else "",
                   {"structural":"结构约定", "placeholder":"占位", "unregistered":"正向缺源", "experimental":"作者标实验性，依逐项门槛、窗口与原 run 查证", "measured":"作者标 measured，只有存在所引观测、设备和窗口的具体数量才能成为硬件主行"}[r["evidence_class"]]])
    emit("registry","source_key|original_position|R8_route|author_class|referencing_fields|artifact_locator_as_published|r8_observation_rows|r9_observation_rows|classification_limit",rr)
if __name__=="__main__":
    main()
