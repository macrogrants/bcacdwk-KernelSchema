"""把 R6 指明的源错误精确覆盖到较早表及 R9–11 的派生行。"""
from r12_a_common import table

def add(emit):
    keys={}
    def register(names,decision,source,action):
        for name in names.split():keys[name]=(decision,source,action)
    register("c:mma_shape_ext/35988d47","MMA-WINDOW","r06_b_corrections.tsv:2","小 burst 一阶差分单位为 cyc/新增 MMA；拟合斜率及原格各自保留")
    register("c:nvlink_p2p/105a39bd c:nvlink_p2p/a7903131","TMA-LOCAL","r06_b_corrections.tsv:3","在已核的 D1/mode/peer 和不同原格上确认各自端点")
    register("f:tcgen05_shift/M034 f:tcgen05_shift/M035 f:tcgen05_shift/M005 f:tcgen05_mma/M105 i:tcgen05.mma.ashift/merged","ASHIFT","r06_b_corrections.tsv:4","保留正反原节与精确独立编译，原探针逐字输入缺失")
    register("f:tcgen05_dealloc/M030 f:tcgen05_dealloc/M031 f:tcgen05_alloc/M036 f:tcgen05_relinquish/M044 p:data/gap_spec_v2.md","TMEM-OWNER","r06_b_corrections.tsv:5","规范集体参与与受限 E7 的后继分配结果各自使用")
    register("q:arch/issue_cost.tma_load.default.issue_occupancy_cyc q:arch/issue_cost.bulk_load.default.issue_occupancy_cyc q:arch/issue_cost.bulk_load.default.fixed_overhead_cyc","TMA-ISSUE","r06_b_corrections.tsv:6","二维 44.8、linear 65.5 斜率、319.8 截距各保留窗口，原探针尾 wait 待核")
    register("d:compute_units_ext/f9baccad c:compute_units_ext/862ec067 d:compute_units_ext/c440793a c:compute_units_ext/b2127ce2","DFMA","r06_b_registers.tsv:2,3","失败 cell/dead 同源；纠正不等式，只用模型解释门禁")
    register("c:async_occupancy/831030b7 c:async_occupancy/4a892954 c:async_occupancy/aadde839 c:async_occupancy/2a4d4670","TMEM-LD","r06_b_curves.tsv:28-31","精确字段区分 issue 整窗与每条均摊，投影按 NB 坐标使用")
    for i,r in table("r06_b_curves.tsv"):
        k=r["R5开放投影"];keys[k]=("ATH-AXIS"+(" TMEM-LD" if "tmem_ld" in k else ""),f"r06_b_curves.tsv:{i}",r["判定"]+"；"+r["具名工况"]+"；"+r["可写单位与分母"])
    for i,r in table("r12_a_ath.tsv"):
        k=r["id"]
        if k.startswith("pr:") and k not in keys:
            keys[k]=("ATH-PENDING",f"r12_a_ath.tsv:{i}","原生 pending-review，限上报的 CC、实现和复现条件")
    fields={
        "r05_b_measurements.tsv":"id","r05_b_cell_context.tsv":"id","r05_b_transfer.tsv":"id","r05_a_findings.tsv":"atom_id",
        "r05_b_findings.tsv":"id","r05_a_also_measured.tsv":"atom_id","r05_a_quantities.tsv":"atom_id","r05_a_support.tsv":"id",
        "r06_a_routes.tsv":"atom","r10_b_cases.tsv.gz":"key","r10_b_transfer.tsv":"id","r10_b_cell_fields.tsv.gz":"key",
        "r10_b_quantity.tsv.gz":"key","r10_b_finding.tsv.gz":"key","r10_b_support.tsv.gz":"key","r10_b_variants.tsv":"key",
        "r11_a_ath_lookup.tsv.gz":"native_atom","r11_a_ath.tsv":"atom","r11_b_h2.tsv.gz":"atom"}
    for f,field in fields.items():
        for line,r in table(f):
            k=r[field]
            if k not in keys:continue
            ids,ev,action=keys[k]
            # Gated fields unrelated to the unit correction keep their own values.
            name=r.get("metric",r.get("field",""))
            if k=="c:mma_shape_ext/35988d47" and "slope" not in name and f in ("r05_b_measurements.tsv","r10_b_cell_fields.tsv.gz"):continue
            note=k+" "+name
            if k.startswith("c:async_occupancy/") and name and "issue_" not in name and f in ("r05_b_measurements.tsv","r10_b_cell_fields.tsv.gz"):continue
            emit(f,line,r.get("id",k),ids,ev+" | "+k,action,note)
    for i,r in table("r05_b_metric_definitions.tsv"):
        if r["family"]=="mma_shape_ext" and r["field_pattern"]=="/m_slope_points/[index]":
            emit("r05_b_metric_definitions.tsv",i,"mma_shape_ext "+r["field_pattern"],"MMA-WINDOW","r06_b_corrections.tsv:2","覆盖此 schema 对 35988d47 三个 slope_points 的单位","该格不是 R 的档位。其它 probe 沿自身字段定义核。")
    for i,r in table("r10_a_secondary.tsv"):
        if r["main_id"] in {"DEV-8","DEV-9","DEV-10","DEV-11"}:
            emit("r10_a_secondary.tsv",i,r["id"],"QUACK-H100","r12_a_quack.tsv；"+r["source_coordinate"],
                 "四字段归 H100/SM90；文字解释仍是同项证据及方法，并入主字段而不重复计数",
                 "本行原处置："+r["action"]+"；主键 "+r["main_id"])
    for i,r in table("r03_a_device_and_microbench.tsv"):
        if r["path"]=="AI/gpu_pipe_microbench_notes.md" and r["line"] in ("64","65"):
            emit("r03_a_device_and_microbench.tsv",i,r["item"],"QUACK-H100","r12_a_quack.tsv；"+r["commit"]+":"+r["path"]+":"+r["line"],"按首版作者 H100/SM90 语境更正卡型",r["item"]+" "+r["value"]+" "+r["unit"])

def enrich(records,decisions):
    orig={}
    for f in ("r10_b_h1.tsv.gz","r10_a_paper_routes.tsv","r09_a_candidates.tsv"):
        orig[f]=dict(table(f))
    for row in records:
        f,line,k,ids,grade,rule,ev,note=row
        dest="|".join(dict.fromkeys(decisions[d]["main_anchor"] for d in ids.split("|")))
        audience="沿各项原权利"
        if f in ("r10_b_h1.tsv.gz","r10_a_paper_routes.tsv") and "PAPER-WATTS" in ids:
            if f=="r10_b_h1.tsv.gz":dest=orig[f][line]["anchor"]
            elif orig[f][line]["original_cell"].split("/")[-1]=="3":
                dest="microbench/nvidia/H100-PCIe/instructions.md#paper-s5-t6"
            else:dest="microbench/nvidia/RTX-5080/instructions.md#paper-s5-t6"
        if "SKU-CASE" in ids or k.startswith(("ENV-CASE","PCI-CASE")):
            audience="私有对照只限原受众；对其他受众只用独立公开证据与无私有数字的边界"
        elif "CASE-COUNTERS" in ids or "MX-ABI" in ids:
            audience="原私有值只定位；独立作者事实依各自权源"
        if f=="r09_a_candidates.tsv":
            audience=orig[f][line]["rights_and_retention"]
        if f=="r10_a_records.tsv" and "HISTORY-" in ids:
            audience="迁移错列不发布；旧文合格原列按原权利"
        if f=="r11_a_r10_resolution.tsv":
            audience="排除本仓文件作为 Programming 来源；独立准入出处另建键"
        if k.startswith(("i:","q:","c:","f:","d:","pr:")) or "r12_a_ath.tsv" in ev or f.startswith(("r05_","r06_")):
            audience="ATH 原授权受众内自述；公开独立例另证另引；原表/报告不随文扩受众"
        row.extend([dest,audience])
