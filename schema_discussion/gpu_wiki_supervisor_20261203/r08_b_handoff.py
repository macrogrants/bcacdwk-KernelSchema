"""R9 source and issue coverage, including scoped links to pre-existing H1/H2 evidence."""
import csv
import json
from collections import Counter
from pathlib import Path
from r07_b_fetch import DISC, table
from r08_b_reports import ROOT, compact, readj
from r08_b_metrics import REV,BASE,git

def tsv(path):
    with (DISC/path).open() as s:return list(csv.DictReader(s,delimiter="\t"))
def main():
    local=[]
    for line,x in enumerate(tsv("r05_b_transfer.tsv"),2):
        fam=x["family"]
        if fam not in ("cp_async","tma_bulk","latency","nvlink_p2p"):continue
        tile=json.loads(x["working_set_tile"] or "{}");conc=json.loads(x["concurrency"] or "{}")
        if fam=="cp_async":
            external="r08_b_aggregate_audit.tsv | method=ldgsts"; known=f"H2 grid/block {conc.get('grid')}/{conc.get('block')}; B300 Moral 148/128, 32 passes, 1 resident CTA/SM"
        elif fam=="tma_bulk":
            external="r08_b_aggregate_audit.tsv | method=tma; r08_b_launches.tsv | family=TMA calibration"
            known=f"H2 {x['probe']}, rank {tile.get('rank','unspecified')}, grid/block {conc.get('grid')}/{conc.get('block')}; Moral unicast 2D, 148/128, CUDA events; historical issue/latency have their own clocks"
        elif fam=="latency":
            external="r08_b_napkin_runs.tsv | hbm_ns_per_load"; known=f"H2 WS {tile.get('working_set_bytes','unspecified')} B, steps {tile.get('steps','unspecified')}, {x['instruction']}; napkin 1 GiB index array, 1M dependent steps, event ns/load"
        else:
            external="r08_b_nvbandwidth.tsv | memcpy or latency by endpoint, direction, method"
            known=f"H2 {x['instruction']}, {x['endpoints']}, axes={x['working_set_tile']}; nvbandwidth separate tool/run/paths, memcpy 512 MiB request / latency fixed 2 MiB"
        local.append([x["id"],f"r05_b_transfer.tsv:{line}",x["citation"],fam,x["probe"],x["working_set_tile"],x["concurrency"],external,known,"分别保留主行；无同一 launch 对照"])
    table("r08_b_h2_pairs.tsv","H2_key R5_line H2_citation family probe H2_tile_axes H2_concurrency_axes external_population comparability disposition".split(),local)
    spec=[
        ("卡型与部署","指定实例已补","r08_b_launches.tsv | 34/34 原机、driver、CC、可见 bytes；r08_b_napkin_runs.tsv | 4 采集。","L20D 与 B300 SXM6 AC 的板级对应仍缺；保留各自原设备名称。"),
        ("计算峰值和精度","工作负载实测已补","analysis/umma_device_scaling.csv:2–5、analysis/umma_power.csv:2–3、r08_b_cpu_reproduction.tsv；r08_b_aggregate_audit.tsv","148-SM event TFLOP/s、per-SM 循环、名义 BF16 峰值不同；原厂主行沿 R7A。"),
        ("内存与通信","路径、单位和测试参数已补","r08_b_nvbandwidth.tsv 全 30 格；r08_b_nv_tool.tsv；r08_b_napkin_runs.tsv 全 4 次","topo -m exit 255，设备 peer 可用性与链路状态保留；完整交换网络路由未知。"),
        ("编译目标","原采集 metadata/具体构建证据交 A","r08_b_study_json.tsv.gz | /git_commit；r08_b_launches.tsv；r08_b_flash_fields.tsv | /budget_table/production/b300","原编译器和 SASS 目标以具体项目为限；其他编译证据见 R8A。"),
        ("TCGEN .ashift","B 无同构原始执行","R8A 编译原件；r07_b_gaps.tsv 对应三条 H2 主行","B 的 BF16 UMMA 指令批次没有 H2 两个 .ashift 对象和运行结果。"),
        ("双 CTA TMEM 生命周期","双 CTA wait/计时源码及其真实执行可对照","5f6902 umma_throughput/umma_2sm.cu:53–117；r08_b_aggregate_audit.tsv | umma_2sm","后继分配算法、dealloc 协作角色及同 H2 E7 的返回码仍需原始记录。"),
        ("F8F6F4 读回","B 的 BF16 与 scale 比较仅属旁证","r08_b_study_rows.tsv.gz | precision/raw/validation.csv、umma 文件；R8A","本来源类型和验证输入无法判定 H2 长 K F8F6F4 的内部舍入行为。"),
        ("TMA 和 multicast 合同","实取 unicast 计数；多目的由 A 补","r08_b_launches.tsv | TMA calibration、BF16 GEMM；r08_a_cycle_coordinates.tsv.gz","单一源/多目的同一 kernel 的 DRAM 对照仍缺，不能用 unicast 校准数字预测 multicast 节省。"),
        ("发射与完成计量","真实工作负载的完整时窗已核","r08_b_aggregate_audit.tsv、r08_b_h2_pairs.tsv；r08_a_cycle_registry.tsv","Moral UMMA 内含 commit/wait，2SM 每轮另有 CTA/cluster 同步；整核 copy 不能给 ATH linear 65.5 的原计时边界。"),
        ("独立链与依赖链","实取 HBM 依赖链的计时及样本","r08_b_napkin_runs.tsv、r08_b_h2_pairs.tsv；R8A/CycleScope","未取得 H1/H2 CREDUX.MAX.F32 同一 cubin 的独立/依赖链、动态回边和原始计数。"),
        ("寄存器门禁","kernel 资源及 occupancy 来源分别可回取","r08_b_metrics.tsv；r08_b_flash_fields.tsv | api_instances/b300、devices/sm_103a、carveout/b300；r08_b_flash_missing.tsv","不同 CFBI kernel 的 occupancy API 不能解释 H2 138-reg/416/448 的错误码、申请/分配粒度或 native launch。"),
        ("存储工作集与时钟","三轮有效带宽与两种时钟口径已补","r08_b_aggregate_audit.tsv、r08_b_napkin_runs.tsv、r08_b_h2_pairs.tsv、campaign-*/raw/umma_device_scaling_loops.csv","外部 1 GiB/事件 ns、H2 的 cyc/load、Moral 全核 GB/s 各按自己窗口；跨源 cache/clock 条件不足以相除换算。"),
        ("MXFP4 输入与实现","同卡 NVFP4/其他格式对照；H1 归原 case","r08_b_study_rows.tsv.gz | precision/raw/*、analysis/precision_*.csv；r08_b_case_scope.tsv","Moral E4M3/16 的 NVFP4 与原 MX 量化合同分别保留。w2ais 精确 MXFP4 表根/该路径许可未明。"),
        ("NCU case 0","同 launch 诊断方法已补；原算子计数仍缺","r08_b_launches.tsv、r08_b_metrics.tsv、r08_b_case_scope.tsv、r08_b_official.tsv","固定 case0 五个同名 kernel 时长逐次核齐；同一 candidate/shape 无补充字节、SM/issue/per-cycle-eligible，当前 cuInit=100，未开新 profiling。"),
    ]
    r6=tsv("r06_a_r7.tsv");assert [q[0] for q in spec]==[q["question_group"] for q in r6]
    table("r08_b_gaps.tsv","R6_group state B_or_cross_evidence R9_boundary".split(),spec)
    revisions=git("log","--all","--format=%H","--",BASE+"performance").decode().split()
    candidates=tsv("r07_b_candidates.tsv")
    add={
        "Antonio Moral":"r08_b_members.tsv (155), r08_b_launches.tsv (34), r08_b_cpu_reproduction.tsv (16), r08_b_aggregate_audit.tsv (42)",
        "gpu004":"r08_b_napkin_fields.tsv.gz; r08_b_napkin_runs.tsv; r08_b_napkin_shapes.tsv; r08_b_nvbandwidth.tsv",
        "NVIDIA nvbandwidth":"r08_b_nv_tool.tsv: 20 exact code/doc spans",
        "CycleScope":"R8A r08_a_cycle_registry.tsv, r08_a_cycle_coordinates.tsv.gz, r08_a_cycle_coverage.tsv",
        "NVIDIA Nsight":"r08_b_metrics.tsv, r08_b_official.tsv, r08_b_presence.tsv",
        "FlashKDA":"r08_b_flash_fields.tsv, r08_b_flash_missing.tsv; six target NCU input filenames absent from all three examined recursive trees",
        "w2ais":"pin tree complete; only two GB10 vendor reference licenses, neither covers chosen B300 CSV; GitHub repo license=null",
        "Ziyu":"pin tree complete; three vendor/subdirectory licenses outside chosen B300 memory hierarchy; GitHub repo license=null"
    }
    sources=[]
    for i,x in enumerate(candidates,2):
        detail=next((v for k,v in add.items() if x["candidate"].startswith(k)),None)
        sources.append([x["candidate"],x["fixed_source_or_issue_snapshot"],f"r07_b_candidates.tsv:{i}",detail or x["disposition"],x["licence_and_retention"],"R8 fixed scope" if detail else "沿 R7 原行，R8 未重新抓取；原界限继续适用"])
    sources.append(["H1 case0 local private scope",REV+":"+BASE,"r03_b_case.md","r08_b_case_scope.tsv；本地 ref 可到达、改变该 performance 子树的提交 "+",".join(revisions),"原报告独立再发布权未明；字段定位、输入匹配与是否存在可讨论；具体值留原仓","5 original captures of case0; current local refs only"])
    table("r08_b_sources.tsv","source fixed_origin previous_coordinate R8_row_mapping_or_prior_disposition rights scope_boundary".split(),sources)
    print(len(local),len(spec),len(sources))
if __name__=="__main__":main()
