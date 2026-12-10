"""R6 B. Rebuild checked facts and stage source-wise locators only."""
import json
import re
from collections import defaultdict

from r06_b_audit import HERE, cell, get, out, query, table


def curves():
    base = "q:arch/issue_cost."
    open_rows = table("r05_a_quantity_open")
    links = {}
    def add(branch, idx, axis, unit, support, metric, kind, rule):
        links[base+branch+f".curve[{idx}]"] = (axis,unit,support,metric,kind,rule)

    for n, suffix in [(32,"7ec47b5c"),(64,"8dacc5ff"),(128,"a8f83fe3"),(256,"ba3d0b58")]:
        idx = [32,64,128,256].index(n)
        key = "c:mma_shape_ext/"+suffix
        data, _, _ = cell(key)
        assert data["axis"] == {"M":128, "N":n, "K":32}
        for branch, metric, unit in [("mma.issue_occupancy_by_n","m_issue_cyc","cyc/新增 MMA（小 R 斜率）"),
                                     ("mma.pipe_occupancy_by_n","m_pipe_cyc","cyc/tile-mma（大 R 斜率）"),
                                     ("mma.tensor_efficiency_by_shape","m_eff_pct_perSM","% 每 SM 峰值")]:
            if metric == "m_issue_cyc" and n in (32,64):
                # Preserve indistinguishability; never map the two same-valued rows by order.
                add(branch,idx,"N∈{32,64}，两档均为44.0",unit,
                    "c:mma_shape_ext/7ec47b5c,c:mma_shape_ext/8dacc5ff",metric,"同值成对",
                    "M128 K32，同一次形状扫描。源投影两行数值相同，不能逐一指认旧 YAML 索引。")
            else:
                add(branch,idx,f"M128 N{n} K32",unit,key,metric,"具名工况互证",
                    "四个固定 M128/K32 的 N 档对照，数值在本系列唯一。M64 对照另列。")
    for branch, entries in [
        ("mma.default.issue_occupancy_cyc",[(0,"426c88c0",1),(1,"ab956bd3",4)]),
        ("tma_load.default.issue_occupancy_cyc",[(1,"53447d78",4),(2,"7023aac2",16)]),
        ("tmem_ld.default.issue_occupancy_cyc",[(0,"831030b7",1),(1,"4a892954",4),
                                                (2,"aadde839",16),(3,"2a4d4670",64)])]:
        for idx, suffix, nb in entries:
            key="c:async_occupancy/"+suffix
            data, _, _=cell(key)
            assert data['A4_scale']['burst_n']==nb
            if branch.startswith("tmem_ld"):
                metric="m6_issue_window_cyc"
                unit="cyc/burst 整窗"
                rule="32x32b.x1，1 CTA、被测 LD 与另一 warp 的 LD。NB>1 时与每条和边际斜率分列；NB=1 的整窗数值与每条相同。"
            else:
                metric="m6_issue_per_op_cyc"
                unit="cyc/条（整窗除以 NB）"
                rule="单 CTA，另一 warp 对同段 SMEM 读。TMA 为 4 KiB tile。每条均摊与边际斜率分列。"
            add(branch,idx,f"burst_n={nb}",unit,key,metric,"具名工况互证",rule)
    mirror = "q:arch/sched_remaining.S1_issuer_split_speedup"
    src=get(mirror)["source_text"]["text"]
    assert "1/2/4" in src and "1.00/1.47/1.60" in src
    for idx, count in enumerate([1,2,4]):
        add("mma.default.issuer_split_speedup",idx,f"issuers={count}","× 相对单 issuer",
            mirror,"source_text / measure_via","具名镜像",
            "mirror 明指原量；发行 warp 分处不同 scheduler 时解释。固定总发射数的另一对照为 1.31×。")
    result=[]
    for r in open_rows:
        key=r["atom_id"]
        a=get(key)
        val=a.get("value")
        assert float(val)==float(r["known_value"])
        if key in links:
            axis,unit,support,metric,kind,rule=links[key]
            cited=[]
            for id_ in support.split(","):
                cited.append(get(id_)["citation"])
                if id_.startswith("c:"):
                    data,_,_=cell(id_)
                    assert data[metric]==val
        else:
            assert ".back_to_back_cyc." in key
            axis="in_flight 档位未定"
            unit="原投影未给单位；字段名含 cyc"
            support="c:mma_shape_ext/b2540ca5,q:arch/issue_cost.mma.default.issue_occupancy_cyc"
            cited=[get(i)["citation"] for i in support.split(",")]
            metric="m_curve_cyc_per_mma 等"
            kind="原投影待核"
            rule="平均每条/整窗数与边际斜率另属口径，不做一一映射。基线旧曲线只明示 64→130.5。"
        result.append((key,val,axis,unit,kind,support,metric,a["citation"],"|".join(cited),rule))
    out("r06_b_curves",["R5开放投影","核得值","具名工况","可写单位与分母","判定","事实主键","支持字段",
                         "投影出处","另证出处","条件与边界"],result)


def register_rows():
    prompt="DFMA 61824 register gate 448 nacc=64 0x3333 GPU1"
    r5={r["id"] for r in table("r05_b_cell_context")}
    known={r["citation"].split("@")[-1]:r["deadpath_atom"] for r in table("r05_b_dead_cell_links")}
    rows=[]
    for hit in query("search",prompt,"--kind","cell","--limit","10")["results"]:
        key=hit["id"]
        a=get(key)
        j,_,_=cell(key)
        coord=a["citation"].split("@")[-1]
        mate=known.get(coord,"")
        gate=j.get("m6_occupancy_gate") or {}
        nt=j["U5_conc"]["nthreads"]
        need=gate.get("regs_needed")
        avail=gate.get("regs_avail_per_sm")
        if need is None:
            continue
        if key in r5:
            continue
        assert need == nt * gate["regs_per_thread"]
        no_perf=all(j[k] is None for k in ["m1_throughput_op_per_cyc_sm","m2_latency_cyc","m3_issue_occupancy_cyc_per_unit_per_warp"])
        assert no_perf
        if mate:
            raw=get(mate)["source_text"]
            assert f'{raw["page"]}:{raw["lines"].split("-")[0]}'==coord
        rows.append((key,coord,mate,j["U2_instr"],j["U4_ilp_accumulators"],nt,
                     gate["regs_per_thread"],need,avail,need-avail,
                     "原 > 关系错误；真正启动原因未给" if need<avail else "需求超过源报总量；无有效性能值",
                     "格、dead 同一物理行" if mate else "以源行归并"))
    assert len(rows)==7
    out("r06_b_registers",["新cell","物理源行","对应dead","指令","累加器","线程数","每线程寄存器","需求","源报SM容量",
                            "需求减容量","结论","证据计数"],rows)


def traces():
    searches = [
        ("DFMA 61824 register gate 448 nacc=64 0x3333 GPU1","cell",10),
        ("DFMA 57408 register gate 416 nacc=64 GPU1","cell",10),
        ("ashift","finding",25),("issuer split speedup","",8),
        ("back to back in flight mma 45.8 130.5","",10),
        ("MMA N shape issue occupancy pipe occupancy raw trend shape efficiency","",15),
        ("async occupancy issue per operation m6 issue burst_n tmem_ld tma_load","",12),
        ("mma_shape n32 n64 n128 tensor efficiency","",12),
        ("mma back_to_back_cyc in_flight differential commit saturation","",10),
        ("issue cost smem bandwidth mma_shape different N issue N=256 119 thin","quantity",12),
        ("2048 71.25 52 async occupancy issue burst warp","cell",12),
        ("both dealloc single elected lane 2cta pair double free leader allocation SASS","",15),
        ("cta_pair double dealloc leader fatal 2sm","quantity",10),("HFMA2 approx TElem/s ILP 8 16","finding",3),
        ("cta_group2 dealloc both CTAs leak repeated launch","quantity",10),
        ("2CTA dealloc cross kernel leakage cta_group2","",12),("cta_group2 dealloc leak","",10),
        ("cta_group2 leader only both paired alloc dealloc subsequent allocations L2 L3","",15),
        ("E7 cta_group2 TMEM poison mode1 recovery dealloc paired","quantity",14),
        ("tensor memory not completely freed E7 MODE 0 MODE 1","",15),
        ("ashift fused tmemory A base WS ISA SASS","page",15),
        ("register file per subpartition SMSP register allocation granularity 16384 warp","quantity",8),
        ("DFMA 416 448 launch out of resources registers 138 CUDA error per scheduler","",8),
    ]
    routes = defaultdict(list)
    for question,kind,limit in searches:
        args=("search",question,*(("--kind",kind) if kind else ()),"--limit",str(limit))
        a=query(*args)
        for hit in a["results"]:
            routes[hit["id"]].append(json.dumps(args,ensure_ascii=False))
    for family in ["latency","cp_async","nvlink_p2p","decompression_engine","v8_align","tma_gather4",
                   "tma_bulk","grid_sched","mma_shape_ext","async_occupancy","steady_thermal"]:
        a=query("cells",family)
        for hit in a["cells"]:
            routes[hit["id"]].append("cells "+family)
    out("r06_b_routes",["实际返回键","首条提问","另有返回该键的请求数"],
        [(k,v[0],len(v)-1) for k,v in sorted(routes.items())])


def boundary_rows():
    data=[
      ("instruction_measured.csv",29,"i:fma.rn.f16x2/merged",["f:packed_half_math/M021"],"37 TElem/s（B300 整卡，两种 ILP）","缺历史行首"),
      ("memory_bandwidth.csv",41,"i:cp.async.bulk.tensor.multicast::cluster/merged",["f:cp_async_bulk_tensor/M028","f:cp_async_bulk_tensor/M029"],"4/8 CTA cluster 的 mask 送达结果；行号归属仍是候选","缺历史行首"),
      ("memory_bandwidth.csv",42,"i:red.global.add.f32/merged",["f:atomics/M024","f:atomics/M026"],"满争用约 1595× 慢与两种作用域约 1.00× 组成证据集合","42/43 与两个投影的对应未知"),
      ("memory_bandwidth.csv",43,"i:red.global.add.f32/merged",["f:atomics/M024","f:atomics/M026"],"与 42 共用两项独立对照；两个原表行分别保留","42/43 与两个投影的对应未知"),
      ("memory_bandwidth.csv",49,"i:ld.global/merged",["f:cache_control/M023"],"该 clock64 链 L1 命中约 206 cyc，L2 约 296 cyc","缺历史行首"),
      ("tensorcore.csv",18,"i:tcgen05.mma/merged",["f:tcgen05_mma/M019","f:tcgen05_mma/M067"],"f16-kind 的 c_format sweep 只有 F32 累加通过","可见本行判词与单位，缺尾注"),
    ]
    result=[]
    for filename,line,key,alt,fact,state in data:
        p=query("page",filename,"--outline")
        assert p.get("found") is False and any(x.endswith(filename) for x in p["source_files"])
        a=get(key)
        s=a["source_text"]
        if key!="i:red.global.add.f32/merged":
            assert s["text"].endswith("...") and s["excerpt"] and len(s["text"])<s["chars"]
        else:
            assert not s["page"].endswith(filename)
        if line == 18:
            assert "F32-only" in s["text"] and a["verdict"]["accumulator"]=="F32-only"
        result.append((filename,line,key,s["page"],s["lines"],s["chars"],len(s["text"]),
                       ",".join(alt)," | ".join(get(x)["citation"] for x in alt),fact,state))
    out("r06_b_boundaries",["原表","原行","精确指令键","该键打印的源文件","打印跨度","声明源字符","实显字符",
                            "证事实取键","证事实取坐标","可独立引用","原表可见界限"],result)


def reader():
    plan=query("recipe","gemm")["plan"]
    assert any("derive peak_tflops" in step for step in plan)
    m="f:tcgen05_mma/M001"; ts="f:tcgen05_mma/M061"
    pipe="q:arch/issue_cost.mma.default.pipe_occupancy_cyc"
    cp="q:l2/gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t%2Ecyc_per_cp"
    assert "SMEM" in get(m)["claim"] and "TMEM" in get(m)["claim"]
    assert "TS" in get(ts)["claim"]
    result=[
        ("输入由哪里供给","recipe gemm","plan","识别实际内核 A/B 来源，分别选择 SS 或 TS。","导航"),
        ("PTX 操作数","get "+m,get(m)["citation"],"A 可用 SMEM 描述符或 TMEM 地址；B 使用 SMEM 描述符。","语法与操作数证据"),
        ("TS 路径","get "+ts,get(ts)["citation"],"该组先由 tcgen05.cp 将 A 从 SMEM 搬到 TMEM 再发 MMA，完成了端到端数值检查。","形态验证"),
    ]
    for key, val in [(pipe,64.4),(cp,72)]:
        a=get(key);assert a["value"]==val
        result.append(("发起间隔及供数约束","get "+key,a["citation"],f"{val} "+("cyc/tile-mma" if key==pipe else "cyc/cp（derive 公式口径）"),"输入量"))
    for form in ["ss","ts"]:
        args=("derive","peak_tflops","--precision","bf16","--operand-form",form)
        a=query(*args)
        x=a["gemm_peak_by_operand_form"]
        assert x["selected_peak_tflops"]["bf16"] == (2290.0 if form=="ss" else 2048.3)
        result.append((form.upper()," ".join(args),"/gemm_peak_by_operand_form/selected_peak_tflops/bf16",
                       str(x["selected_peak_tflops"]["bf16"])+" TFLOPS", "整卡 BF16 模型上限"))
    out("r06_b_reader",["问题","已走入口","字段或引文","所获判断","证据性质"],result)


if __name__ == "__main__":
    curves()
    register_rows()
    traces()
    boundary_rows()
    reader()
