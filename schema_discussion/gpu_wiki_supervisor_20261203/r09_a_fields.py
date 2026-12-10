"""Bounded row-by-row crosswalk for the H1 B300 sheet and all H2 transfer configurations."""
from r09_a_join import rows, index, emit, loc

def memory():
    pri=index("r06_a_routes.tsv","atom"); strong=index("r08_b_h2_pairs.tsv","H2_key")
    cmp={
       "atomic":("atomic_issue.b300.r1/r2/r3/r5；fullgpu.mechtree.m3.global_atomic；r09_a_34_sources.tsv","原格的类型、寻址、争用格/全设备；r5 probe 的 ATOMG/REDG 是 u32，指标为给定合并 cache lines/同址 lanes 的 per-SM issue，不与原吞吐互代。"),
       "copy_engine":("r08_b_nvbandwidth.tsv；r08_b_napkin_runs.tsv","比较 CPU/GPU 或 peer 端点、CE/SM、pinned 条件、并发及字节数；H3 512 MiB 7次中位单格或 napkin 自有实现。"),
       "decompression_engine":("无本组同操作 H3 探针","保留 H2 成否/错误与具体压缩格式、路径；copy 和 TMA 原件未考察该解压过程。"),
       "global_ld":("CycleScope memory_request.b300.r2.dram.outstanding_requests、mechtree.sm_dram_port.r1.read；r08_b_launches.tsv","每格原访问宽度、缓存/工作集、线程并发与其带宽保留；请求模型、TMA 入口和 BF16 捕获读字节分别引用。"),
       "cache_control":("r08_a_windows.tsv W01–03；r08_b_official.tsv cache-control","原 cache 操作和分配/驱逐条件决定范围；NCU 重放 cache policy 与 PTX／程序逐指令 cache 操作分列。"),
       "tma_prefetch":("r07_a_programming.tsv P18–P21；r09_a_tma.tsv","本格保留 prefetch 端点和访问粒度；已得 12 个 r5 knot 为 global→shared load，没有本格 prefetch 时长。"),
       "tcgen05_ldst":("r08_a_observations.tsv TMEM-wait、tmem-ld、tmem-st；r06_b_curves.tsv:28–31","比较 shape、.xN、生产者、独立 LD 间隔、ld+wait+consume 或 st+wait 组合窗；不能因 .xN 相同而合成同次测量。"),
       "tma_gather4":("CycleScope tma_forms.b300.r5；r08_a_windows.tsv W04–06","r5 注册说明首个 gather4 误对齐，r4 后续采集空；本格的 gather4 沿 H2 原几何，普通线性及二维 tile 不是其测量。"),
       "smem_bank":("CycleScope shared.b300.r1/r2/r2b；r03_a_device_and_microbench.tsv:16–22","按银行冲突、进程级 wavefront、宽度、布局和并发区分。H1 读写/归约混跑是另一窗口。"),
       "v8_align":("r08_a_observations.tsv；r08_b_aggregate_audit.tsv","归 H2 原 vector/alignment 条件；外部访存或 compiler 对象没有同一 lane 对齐 sweep。"),
       "cluster_bulk":("r09_a_tma.tsv；r08_a_windows.tsv W05；r07_a_programming.tsv P18–P20","比较 CTA rank、源、目的、mask、barrier；rank0 自身 completion 与所有目标时序分列。"),
       "constant_cache":("CycleScope constant_paths.b300.v1、crossings.constant_cache.b300.r2","按常量读、uniform/divergent 地址、并发、工作集定位；各源自己的 hit/miss/完成窗和模型主行分开。"),
       "tcgen05_cp":("CycleScope tmem_pipeline.b300.r5.cg1/.cg2；r09_a_partial34.tsv tcgen05.cp","保留原组、形状、TMEM 目的、时钟。H3 elected 独立目的 OLS/UTCCP 及已安装 knot 与原格两种窗口对读。"),
       "mmu_tlb":("无本组同操作 H3 探针；r08_a_windows.tsv W01–03","指针链在若干工作集的 aggregate 时延不能独立证明 TLB 容量或页表 walker；原格分页轴独立留证。"),
       "l0i_icache":("CycleScope ifetch.prefetch_depth.engine_default","engine default 属模型；H2 原指令 footprint/驻留/时窗是此探针的性能主行。"),
       "format_xbytes":("r07_a_programming.tsv P14–17、P23–27；r08_a_programming.tsv","保留格式、存储字节、向量及有效流量；不能用 FP4 额定峰值或另一路 E2M1/scale ABI 作同格实测。"),
       "dsmem":("r07_a_programming.tsv P18–P20；r08_a_windows.tsv W05；r06_b_corrections.tsv:3","DSM/本地 shared、peer GPU DRAM、跨 CTA multicast 不是同一端点，按 peer rank、路径、窗口分别保留。"),
    }
    out=[]
    for n,r in enumerate(rows("r05_b_transfer.tsv"),2):
        key=r["id"];family=r["family"];p=pri[key][1]
        if key in strong:
            ni,q=strong[key]; near=q["external_population"]; why=q["comparability"]
            via=loc("r08_b_h2_pairs.tsv",ni)
        else:
            near,why=cmp[family];via=""
        if key=="c:nvlink_p2p/105a39bd":why+="；以 R6 D1/mode 的 local 判定纠正 R5 residency D8；远端另格 a7903131。"
        out.append([key,family,loc("r05_b_transfer.tsv",n),p["main_atom"],p["main_evidence"],r["citation"],r["device"],r["probe"],r["instruction"],r["endpoints"],r["working_set_tile"],r["concurrency"],r["evidence"],near,via,why,p["target_page_anchor"]])
    assert len(out)==len({r[0] for r in out})==367 and len(strong)==73
    emit("memory","H2_key|family|prior_record|H2_main_atom|H2_main_record|H2_citation|original_device|probe|H2_operation|endpoints_from_source|geometry|concurrency|H2_quality|other_source_to_compare|prior_individual_pair|why_joint_or_separate|anchor",out)

def h1():
    out=[]
    for n,r in enumerate(rows("r03_a_hardware_source_cells.tsv"),2):
        if "b300" not in r["record"].lower():continue
        k=r["row_key"];col=r["original_column"]; low=k.lower()
        if "B200" in col:
            c="H1 同表比较卡列";pick="原 H1 B200 单元格";why="按 B200 原归属，不对外搜"
        elif col in ("Delta","Optimization Implication"):
            c="H1 作者比较/归纳";pick="同表两种产品列+本列";why="差量/优化解释保留作者假设；H3 单卡规格按 H06–13"
        elif col in ("Ridge Point (FLOPs/Byte)","Precision"):
            c="H1 roofline 分母/派生";pick="H1 同表 precision/ridge；r07_a_hardware.tsv:7–14";why="保留使用的 TFLOP/s 与带宽口径"
        elif col=="SM103 Path":
            c="H1 作者实现选择";pick="r08_a_programming.tsv；原 H1 对应路径";why="官方适用、静态构建和真机 case 各自落页"
        elif "fp32 (cuda" in low or "fp32 cuda" in low:
            c="单卡规格与作者均摊";pick="r07_a_hardware.tsv:7（H06）";why="原 600÷8 的出处及空稀疏列保留"
        elif low.startswith(("fp8","fp4","int8","tf32","fp16","fp64")):
            c="厂商按精度/稠密稀疏";pick="r07_a_hardware.tsv:8–13（按原 dtype 行）";why="FP4 单卡14、平台均摊13.5；FP64 原厂有合并标签；保留原值/单元和分母"
        elif any(x in low for x in ("vram","memory capacity","bandwidth","hbm3e","l2 cache","memory interface")):
            c="额定/实例或数据通路";pick="r07_a_hardware.tsv:14–17,23；r09_a_capture.tsv；r08_b_napkin_runs.tsv";why="容量按 bytes/产品分，带宽或延迟还需实际操作和窗口"
        elif any(x in low for x in ("register","l1","shared","warp size")):
            c="架构上限/实例";pick="r07_a_hardware.tsv:24–28；r09_a_capture.tsv 及各 device.json";why="额定存储上限、驻留模型、per-thread 分配及具体核测量分列"
        elif any(x in low for x in ("gpc","streaming multiprocessor","compute capability","form factor","cooling","nvlink","pcie","tdp")):
            c="产品/板级/实例";pick="r07_a_hardware.tsv H01–H05,H13–H22；r06_a_supp_quantity.tsv:19";why="按原设备及部署分列；冷却/混配接口不由 CC 推得"
        elif any(x in low for x in ("tmem","tcgen","tma")):
            c="架构编程或访存";pick="r07_a_programming.tsv P10–P21；r08_a_programming.tsv";why="保留版本/CTA group/操作数与测法"
        else:
            c="本来源的架构分析";pick=loc("r03_a_hardware_source_cells.tsv",n);why="核心数/调度数等沿原版，未在已得外部同板配置上逐项核实"
        out.append([loc("r03_a_hardware_source_cells.tsv",n),r["path"],r["line"],r["column"],r["section"],k,col,c,pick,why])
    assert len(out)==129
    emit("h1_card","H1_record|original_path|source_line|source_column|section|row|column|classification|read_this_primary_for_scope|limit",out)
if __name__=="__main__":
    memory();h1()
