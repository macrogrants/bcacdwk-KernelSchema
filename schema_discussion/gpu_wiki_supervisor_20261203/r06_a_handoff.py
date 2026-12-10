"""Make per-key H3/H4/H5 handoffs without promoting pending or partially accessible evidence."""
from r06_a_discover import *
from collections import Counter
def main():
    routes={r['atom']:r for r in read('r06_a_routes')}; rows=[]
    def add(item,key,ask,required,owner,use):
        rows.append([item,key,ask,required,owner,use])
    add('卡型与部署','q:arch/chip_scale.sm_count | q:arch/chip_scale.gpc_count | r03_a_case0_device_fields.tsv','NVIDIA B300、HGX B300、GB300 与 case 0 设备自报 L20D/CC10.3 如何对应？148 个 SM 的探针和 160 SM 的架构分析分别是哪种板卡、启用规模？','NVIDIA 规格中产品及板级边界、可核设备属性及 SKU/UUID 脱敏坐标、可见 SM 数和日期。','R7 A 原厂 / B 原机','卡页 #identity；型号字符串、部署配置与营销规格各列。')
    add('计算峰值和精度','q:xarch/sm_103/tensor_peak_tflops.bf16 | r03_a_hardware_source_cells.tsv','单卡 dense FP32 的原厂口径，以及 FP8/NVFP4 含稀疏或 scale 的计数如何与 HGX 八卡 600÷8、SM103 探针 SS/TS 模型并列？','列精度、稠密/稀疏、单卡/整机、计一次 FMA 的 FLOP、功率和时钟；显式 SS/TS，不从汇总页补单卡额定。','R7 A','卡页 tensor-core / 编程页 operand-form。')
    add('内存与通信','r05_b_quantities.tsv | r05_b_transfer.tsv | c:nvlink_p2p/105a39bd','铭牌与 CUDA 可见 HBM 288/287 GB，以及 NVLink5 单方向/双向总带宽、PCIe/HGX 拓扑各适用哪个 B300 SKU？','厂商版本与单位、每方向数和卡/系统分母；另要原机拓扑、peer/source/destination、工作集和计时方法。','R7 A 额定 / B 实测','卡页 memory，microbench memory.md；本地对照 138.71 GB/s 与远端对照各按其路径。')
    add('编译目标','i:tcgen05.mma.kind::i8/merged | i:redux.sync.add.f32/merged | pr:packed_half_math/PR004','哪些 PTX ISA/CUDA 小版本和 target 接受 TCGEN kind::i8、FP32 redux.add、packed f32x2；哪些是语义/正确性、SASS 编码或目标的支持边界？','有版本号的 PTX ISA 语法及 Target ISA Notes，nvcc/ptxas 子版本，编译对象的 .target 和反汇编；实机另列。','R7 A / R8 A','PTX 和 SASS 用原变体、精度与目标落页；34 个 verdict-only 逐键还在下表。')
    add('TCGEN .ashift','f:tcgen05_mma/M105 | f:tcgen05_shift/M034 | f:tcgen05_shift/M035 | f:tcgen05_shift/M005','融合 MMA A-shift 的确切修饰符顺序、.ws 条件和支持目标是什么，什么情况只有独立 UTCSHIFT.DOWN？','PTX 原节、同目标最小构建、精度/形状/A 来源/输入及两条对照路径、对应 PC 的 cubin/SASS。','R7 A 语法；R8 B 独立编译/原机文档','保留正反两例的测法和同源局限。')
    add('双 CTA TMEM 生命周期','f:tcgen05_alloc/M036 | f:tcgen05_dealloc/M030 | p:data/gap_spec_v2.md#T-5-E7','一个或两个 CTA 各自申请时，permit、relinquish、commit、dealloc 的参与 warp、可释放对象与对端条件如何定义？','有版本的 PTX allocation/deallocation 与 .sync.aligned 条款；同一卡、同一实现、多个 kernel 后继分配与正确性。','R7 A / R8 B','依实际申请方配对，保留 leader-only 与两侧分别申请的 5/5 证据。')
    add('F8F6F4 读回','pr:compute/PR017 | pr:tcgen05_mma/PR018, PR027, PR028, PR029, PR030 | pr:instructions/PR038；见 r05_a_support.tsv 精确键','f8f6f4 是 F16 还是 F32 累加/输出？相互撤回的上报各在哪个 descriptor、寄存器读回布局和目标条件下成立？','精确 kind/atype/btype/ctype、descriptor bit 与布局、具名测试以长 K/舍入敏感输入对 FP16 与 FP32 参考做数值判别；PTX 版本及 B300 实机。','R7 A 原厂；R8 B 报告','f16-kind 的 F32 累加 sweep 另按其取证范围引用。')
    add('TMA 和 multicast 合同','pr:cp_async_bulk_tensor/PR001 | f:cp_async_bulk_tensor/M030 | c:nvlink_p2p/105a39bd','Cluster store 与 TMA load 的本地/对端 barrier、mbarrier phase 与 tx-count 如何区分？多播送达目标数与 DRAM 请求节省何时同向？','PTX cp.async.bulk.tensor 与 mbarrier 章节，CUDA TensorMap 文档；同一 kernel 按源地址、mask、L2 流量、HBM 读扇区对照。','R7 A / R8 A、B','programming/ptx 与 microbench/memory；传输格单位沿源。')
    add('发射与完成计量','q:arch/issue_cost.tma_load.default.issue_occupancy_cyc | c:mma_shape_ext/35988d47 | r06_b_curves.tsv','是否有可复查 B300 各数据路径的发射斜率、burst 总窗、完成时延和访存端口占用？旧 linear 探针的循环/等待边界在哪里？','注明计时指令、R、tile、grid、warp、重复数、数据依赖、是否等待，留 fitted slope/原样本/编译目标。','R7 B / R8 A','分别对照 TMA 44.8、linear 65.5 及新 4-KiB 量；不给未披露 YAML 点虚构原轴。')
    add('独立链与依赖链','i:redux.sync.max.f32/merged | f:warp_reduction/M030 | r03_a_device_and_microbench.tsv','同一种 CREDUX.MAX.F32 的独立指令率和 warp 真依赖时延可否在同 target 及计时窗复对？其余无真依赖的 CVT/RCP 可否保留实际目标指令？','H2 CSV :34 已有 31 cyc；H1 独立吞吐 1.70–1.71 warp-inst/clk/SM。另查带 cubin 或动态回边计数的 probe、时钟和受测体无消除证明。','R7 B','优先检验两来源适用条件；不重复把独立吞吐转换成单链周期。')
    add('寄存器门禁','d:compute_units_ext/f9baccad | d:compute_units_ext/c440793a | r06_b_registers.tsv','哪个约束使 138 reg × 416/448 threads 的 DFMA 配置失败？总需求 57408/61824 均小于 65536。','实例设备和 kernel 属性、寄存器分配粒度及 launch 原始错误；给控制配置的实测运行状态。','R7 A 资源规则 / B 原机','H4 记失败，仅能按原实际诊断条件归因。')
    add('存储工作集与时钟','c:latency/0427abf3 | q:arch/droop_model.form | r05_b_transfer.tsv','B300 的 L1/L2/DRAM 随工作集/旁路策略的转折和稳定频率、热负载如何复现？','区分 clock64 周期和墙钟，注明工作集、依赖链、并发/地址模式、热稳态、板上 TDP 与有效 SM clock。','R7 B','查询序列与额定硬件能力各留自己的引用。')
    add('MXFP4 输入与实现','r03_b_case.md | r03_b_sm103_tests.tsv | r05_a_findings.tsv#fp4_operand_layout','官方 CUDA C++、CuTe C++、CuTe DSL Python 哪个已发布版本明确支持该 B300 blockscaled GEMM，各对象如何打包、布局 scale 和处理边缘 tile？','精确版本、示例源码/参数、支持表、输入合同、构建、输出参考，与 H1 case 0 的 shape/tree 对齐。','R7 A 原章节 / R8 A 示例','编程页分别标运行、官方适用和待检验；保持 case 0 固定来源。')
    add('NCU case 0','r03_b_case.md | r02_b.md | r05_b_counters.tsv','在原采集器 2025.4.1.0 的 NVIDIA L20D/CC10.3 case 0 上，哪组可用指标能区分 DRAM 流量、SM 计算与发射瓶颈？','同 case/同 kernel 的真实 B300 报告，指标全名、单位、集成周期和版本化指标说明；报告匹配模块/PC 时保留编译凭证。','R7 B / R8 B','五次已有 launch 各有时长；缺计数不能从型号估出。')
    out('r7','question_group exact_local_basis question evidence_needed owner intended_page_or_interpretation',rows)
    opens=[]
    def entry(k,typ,owner,need,action):
        l=routes[k];opens.append([typ,k,l['citation'],l['main_evidence'],l['target_page_anchor'],owner,need,action])
    for r in read('r05_a_variants'):
        k=r['atom_id'];g=json.loads(r['classification'])[0]
        if g=='correctness_only':entry(k,'34 个只有语义/正确性判词的变体','R7 B 优先随现有算子查；R10 标缺测','该精确变体的目标、形状及独立吞吐/依赖时延，若不可构造则给验证所得。','在有支持的数据行旁写原判词；避免拿兄弟变体代值。')
        if g=='blocked':entry(k,'2 个受阻变体','R7 A/R8 A','核工具版本与精确 PTX 目标；另附明确的支持来源。','保留原拒绝和测试条件。')
    for r in read('r05_a_quantity_open'):entry(r['atom_id'],'30 个原投影欠轴/单位','ATH 维护者给原轴；R7 B 可补独立 B300 工况','查询该来源坐标的原轴名、坐标、单位、计时边界与来源版本。','已备逐项独立曲线复核；原表次序只依实际记录。')
    for r in read('r05_a_quantities'):
        if '无单一标量' in r['disposition']:entry(r['atom_id'],'17 个单值缺测/曲线量','R10 A；需要独立测量时 R7 B','按每条条件分别处理 null、只有曲线或编译器消除依赖。','存在可用曲线时用相应具名工况。')
    for r in read('r05_a_support'):
        if r['kind']=='pending':entry(r['id'],'42 个 pending','ATH 探针维护者复核；R7 A/B 可提供旁证','按原上报环境、repro、PTX/工具版本及冲突修订，分别判断适用性。','继续在待复核带，外部类似结果作旁证。')
    for r in read('r05_a_partial'):
        opens.append(['历史 CSV 原行或尾注',r['origin'],r['origin'],'r05_a_partial.tsv；r06_a_csv_replay.tsv','microbench/nvidia/B300/instructions.md#historical-csv-boundaries','ATH 维护者','仅需对应 5 个原始行首、1 项尾注或获准的逐行读取。',r['scope_of_alternative']])
    for r in read('r06_a_topic_coverage'):
        if r['still_without_native_ID']!='0':opens.append(['原生主题中未知身份',r['topic']+' / '+r['kind']+' / '+r['still_without_native_ID'],'topic '+r['topic'],'r06_a_topic_coverage.tsv','各正式主题的目标段；取得键后定位','ATH 维护者提供正式只读清单；H4 逐条','实名行的 ID 和源行坐标；cell 细分见 r06_a_cell_families.tsv。','原接口只给有限样本/折叠/具名查询；外部论文不能恢复 ATH 身份。'])
    out('open','gap_type identity native_source current_evidence proposed_route responsible missing_or_needed next_action',opens)
if __name__=='__main__':main()
