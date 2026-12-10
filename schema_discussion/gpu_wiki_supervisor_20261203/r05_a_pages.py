from r05_a_facts import *
SCOPE={
'activation_math':'近似超越函数和 FMA 的依赖/发射，及激活函数精度、整段流量与融合估算。','atomics':'区分有返回、无返回、打包类型、内存层、作用域和地址争用。','cache_control':'跟踪缓存策略构造、预取、驱逐和驻留的层级及作用域。','cluster_dsmem':'核对 CTA 组坐标、分布式共享地址、到达等待、远端读写与资源协同。','cp_async_bulk_tensor':'覆盖 TensorMap、tile/box、swizzle、事务完成、带宽和预取距离。','cp_async_legacy':'按 copy 大小、补零、提交组、等待组和 L1 旁路解释传统 cp.async。','cvt_quant':'覆盖窄化/舍入、打包、块级 scale、吞吐和量化误差。','dequant_bitops':'按 PRMT/LOP3/移位组合检查低位格式解包及对 GEMM 的输入合同。','elect_sync':'检验当选谓词、活动 lane、结果依赖时延与单发异步操作。','fence':'按线程范围、代理和发布方向对齐 PTX、SASS、完成机制与计时。','fp4_operand_layout':'对齐 FP4 A/B 在 SMEM 的布局、SF 的 TMEM 地址及 block-scale 描述符。','mbarrier':'核对到达数、事务字节、奇偶相位、TMA/MMA 完成、跨 CTA 到达。','mma_sync_ldmatrix':'区分 warp 矩阵片段、寄存器布局、转置搬运、独立累加器与小 tile/MoE 基线。','named_barrier':'按命名 ID、参与线程数、阻塞/只到达与生产消费角色计量。','packed_half_math':'成对半精度算术、逐 lane 舍入与修饰、TMEM 出口转换及融合尾声。','persistent_sched':'CLC 动态领任务、过度投放、组调度与 PDL 跨 launch 重叠。','setmaxnreg':'warpgroup 寄存器预算转移、CTA 池守恒与驻留、spill 和阻塞。','special_registers':'寄存器读法与开销，持久 tile/cluster 坐标和缓存局部性。','tcgen05_alloc':'TMEM 始址和列数、分配包装、池竞争、释放及作用域。','tcgen05_commit':'通知粒度、MMA/copy 组完成、每 lane 到达与跨 CTA multicast。','tcgen05_cp':'SMEM→TMEM 的数据布局、copy 形状、广播、完成、发起及带宽。','tcgen05_dealloc':'列区成对释放、位图回收、在途运算与生命周期。','tcgen05_fence':'TCGEN 与线程同步之间的排序、寄存器依赖和实际硬件编码。','tcgen05_ld':'TMEM 到寄存器的形状/列、lane 映射、打包、依赖延时及实际读带宽。','tcgen05_mma':'四种 MMA、格式和操作数来源、描述符、输出布局、同步及计时。','tcgen05_relinquish':'区分交还分配许可与释放已持有的列，核对 CTA 与双 CTA 合同。','tcgen05_shift':'滑窗位移、分区边缘、完成渠道、卷积组合和资源干扰。','tcgen05_st':'寄存器到 TMEM 的布局和完成，按有效字节和尾等待解释发起。','tcgen05_wait':'分别检查 ld 与 st 的完成通道、scoreboard 和跨线程边界。','tma_gather_scatter':'gather4 的行粒度与 bulk reduce 的原子性、MoE 数据流及端到端缺口。','vectorized_ldst':'向量宽度、自然对齐、缓存策略、sector 与乱序/按行 gather。','warp_reduction':'warp 内归约、shuffle、投票与匹配，以及 router 负对照。'}
CROSS={
3:'按架构、精度和任务查 MMA 候选。',4:'此页来自规格/白皮书的整理，归 reference-derived。',5:'有推荐层级、诊断字典和实际 MMA 检验路线的来源定位。',
11:'Volta sm_70 的 WMMA 为同步 warp 操作。',12:'参考页把 mma 系列列为 Turing 起的同步 warp 路线，具体形状另查。',13:'稀疏 warp MMA 列于 Ampere sm_80 起。',14:'Hopper WGMMA 以 128 线程 warpgroup 异步发起并要求相应架构目标。',15:'Hopper 的异步 warpgroup 稀疏指令同样依赖 sm_90a。',16:'Blackwell 的 CTA 级异步 MMA 使用 TMEM。',17:'Blackwell 的稀疏 TCGEN 是 CTA 级异步路线。',18:'WS 在 CTA 级异步 MMA 中增加对 B 的收集器复用。',19:'WS.SP 将收集器与稀疏性结合。',25:'参考表沿 Volta WMMA、后续 warp MMA、Hopper WGMMA、Blackwell TCGEN 罗列 FP16 选择，逐目标校形状。',26:'BF16 行合并了 sm_75/80；实际 BF16 支持需分目标，不能按合并表直接选 T4。',27:'TF32 推荐需核对应目标；sm_75/80 合并列无法代表两代都支持。',28:'“精确 FP32”行给出的 opcode 可疑；不得用 TF32 Tensor Core 作为完整 FP32 输入精度证据。',29:'FP8 的参考列为 Hopper/Blackwell；本页缩写 kind::fp8 要对照实测 f8f6f4。',30:'FP6 指向 Blackwell，表中的 kind::mxf6 仅作检索词，按正式 PTX 复核。',31:'FP4 指向 Blackwell 块缩放；sm_103a 的实际形态见 MMA/M094。',32:'INT8 的架构差异明确，sm_103a 的 TCGEN i8 受阻，可核 warp IMMA。',33:'INT4 行把若干汇编拼法当选择，TCGEN i4 尤需官方目标/合法性复核。',34:'2:4 稀疏路线依次包括 Ampere warp 稀疏、Hopper 稀疏 warpgroup、Blackwell TCGEN 稀疏。',35:'WS 专门列给 Blackwell 的 TCGEN。',37:'该页建议 sm_100a 先试 TCGEN；关于 WGMMA 跨代兼容的说法属文献候选，需实际汇编核对。',39:'B300 sm_103a 的 i8 被所试 ptxas 拒，回到已测 warp IMMA 形态评估。',45:'按字节的异步 GMEM→SMEM 路径从表内 Ampere 的 cp.async 开始。',46:'tile+描述符的 TMA 从 Hopper 列起，Blackwell 有相应扩展。',47:'cluster 内的共享目标搬运列给 Hopper/Blackwell。',48:'TMA multicast 的目标选择须区分 sm_90a/sm_100a。',50:'以普通 copy、事务字节及 tensor 三类协议组织配套复核。',56:'cluster 特性从 sm_90 起，launch 配置应按真实 CUDA API。',57:'该参考页对 B100/B200 列可移植最大 8、非移植上限 16。',58:'跨 CTA 共享读须核对真实 DSMEM 映射、生命周期及同步。',59:'参考中的 cluster.sync 属概念导航；实际 PTX 读 arrive 和 wait。',60:'将跨 die fabric 列作 GB200 线索，未给可用的单卡实测。',66:'sm_100a 推荐检查 TCGEN 与 TMEM。',67:'关于 WGMMA 的次选兼容说法没有此页编译实证。',68:'TMA 的功能以 tensor 与 mbarrier 协议复核。',69:'cluster barrier 与 DSM 以其目标与组内可见性核对。',70:'mbarrier 按事务和生命周期校验。',71:'普通 cp.async 的两种缓存策略单独验证。',72:'FP8/FP6/FP4 的类型支持沿实际 kind 验证。',73:'跨 die fabric 的该项单卡无法验证。',74:'multimem 的多播还需实际参与设备和目标，页上是导航。',96:'参考页给出统一输出、A/B、M/N/K 和 stream 签名的两个 BF16→FP32 骨架。',100:'TCGEN 的 sm103a 骨架是代码线索，页自报尚未编译验证。',101:'WGMMA 的 sm90a 骨架是线索，跨代可用性尚需逐目标编译。',105:'按目标和形状选择具名实现骨架。',106:'页中构建建议未独立验证；显式 compute_103a→sm_103a 的来源另见本项目 R2。',107:'编译之后用反汇编核对真正的 MMA family；所用 SASS 名以目标实际返回为准。',108:'选定形状、类型和实现后再取真实剖析，不以命令替代报告。',110:'两骨架标注为 reference-derived 且未编译，首次使用须核 PTX 合同。',114:'合法形状和类型的另表仅作定位。',115:'完整句法由另一份 PTX 参考提供，本页不验证拼写。',116:'B200 的吞吐须另测特定组合，此处只给测量入口。'}
def ids_text(s):
    return list(dict.fromkeys(re.findall(r'`([\w.%:/+\[\]*-]+)`|\b([\w.+-]+\.(?:csv|jsonl|md|cu|sh))\b',s))) 
def gen():
    papers=readtab('families')+[{'family':'INDEX','page_id':'p:data/idioms/INDEX.md'},{'family':'platform','page_id':'p:data/arch/gb300_csv/README.md'}]
    fs=readtab('verified_findings'); locs={(r['family'],int(r['page_claim_line'])):r['atom_id'] for r in fs}
    lims={(r['family'],int(r['line'])):r['判读'] for r in tab('lims')};out=[]
    for pp in papers:
        f=pp['family'];key=pp['page_id'];r=exact(key);lc=r['citation'].rsplit(':',1)[0];s=claim(r)
        if 'claim_file' in r:Path(r['claim_file']).unlink()
        hd='';ref=''
        for n,l in enumerate(s.splitlines(),1):
            if not l.strip():continue
            if l.startswith('#'):hd=l.lstrip('# ').strip()
            if (f,n) in locs:continue
            targets=[k[0] or k[1] for k in ids_text(l)];numbers=num(l)
            state='语义实取';v='';default_anchor=anchor(f)
            if l.startswith('#') or l.startswith(('```','|---')) or (l.lstrip().startswith('|') and n in (9,23,43,54,64,98) and f=='cross-arch-mma-selection'):
                v='章节、表头或代码边界，请沿本页后续来源行读取。';state='结构定位'
                if l.startswith('#') and numbers: v+=' 标题中的实验参数在数值/目标字段保留。';state='含条件的章节定位'
            elif (f,n) in lims:v=lims[f,n];state='条件/纠正/局限实取'
            elif f=='cross-arch-mma-selection':
                v=CROSS.get(n,'按任务依次检查低精度要求、目标架构和合法形状；该树的跨代降级需实际汇编验证。' if 79<=n<=91 else '导航到随附筛选流程和书目。')
                default_anchor='programming/cuda/tensor_core.md#architecture-selection'
            elif f=='latency':
                v='依赖加载的 L1/L2/DRAM/SMEM 层级应查 B 的 latency 主行，指令链另记。' if n==2 else '以同指令的真实 loop-carried 依赖计周期，再独立研究发射率、管线、ILP 拐点与共发射。' if n in (4,23) else '这里列 PRO5000/sm120 的建议实现、反汇编、测量结果或报告坐标，未给 B300 实测。' if n<13 else '拟测的高优先级指令链，所列名称见标识字段，本页没有相应 B300 数值。'
            elif f=='platform':
                v={3:'来源平台 NVIDIA B300 / sm_103a、CC10.3、148 SM、228KB SMEM/SM、CUDA13.2。',6:'三种实测 TCGEN SASS 与受目标限制的 INT8 要区分。',7:'TMEM 每 SM 512 列×128 行，容量 256KB，读约 1.80 TB/s/SM；并行 MMA 的另一配置可达约 3.9。',8:'该卡有 cluster/DSMEM、TMA、事务 barrier 和 warpgroup 寄存器重分配。',19:'源记录分设备实验与汇编工具链边界，原始实验目录仅作追溯坐标。'}.get(n,'表索引按测量量、张量核心、存储或同步分工，详见 R5 的 csv_facts。')
            elif f=='INDEX':
                if 46<n<55:
                    v={47:'这份历史清单聚焦 GEMM/MoE/attention，有列出的族未覆盖。',48:'历史算术缺清单含标量、DP4A/DP2A 和 FP64 超越；其中 FP32 FMA 已有新实测，要逐键核对。',49:'位操作、谓词判断和 activemask 是作者列出的测量缺口。',50:'WGMMA/WMMA 是此层未覆盖的其它架构候选。',51:'多卡/跨空间地址操作和 tensormap 操作列为存在性线索。',52:'纹理、surface 和视频 SIMD 没有本层时序。',53:'栈操作、nanosleep、pmevent 未列 B300 时序。',54:'该段来自 PTX 规格，只声称可能存在，性能须另查。'}[n]
                elif n>=200:v='纯 CUDA 的布局/描述符、TMEM/稀疏放置或低位解包已有代码与逐元素验证索引，按本行正式文件和 M 号定位。'
                elif 12<=n<=44 or 62<=n<199:v='索引按操作/族导航到相应实取原子。正式族及完整变体以 R5 的 findings/variants 为主。';state='索引合并'
                elif n==59:v='历史统计是 31 族/1452 条，R4 精确 finding 账户实数为 32 族/1468 条。'
                else:v='按具名操作查族页、按实际字段回查有条件的标量；原始负对照的故意错误不能当结论。'
            elif 'platform:' in l:v='本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。'
            elif 'confidence:' in l:v='作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。';v+=(' FP4 的 M128N128K64 以独立随机 scale 验证，16384/16384。' if f=='fp4_operand_layout' else '')
            elif '方法：' in l:v='随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。'
            elif 'evidence:' in l or '复现证据' in l:v='源、日志、结果及原任务的位置仅作证据导航，负对照的失败有意构造。';state='证据导航'
            elif l.startswith('> 系统化实测'):v='本族保留指令行为和 SASS；系统参数扫量另参 R5 B 的 '+', '.join(targets)+' 对应 cells。'
            elif 'limit' in hd.lower() and '无' in l:v='原页此处自报本族范围内无另列缺项。'
            elif f=='fp4_operand_layout' and n==5:v='两份 CUDA 布局实现与端到端测试相连，FP4 INTER 逐元素对照、描述符及 UE4M3 位型均已核过。'
            else:v=SCOPE[f]+' 来源中的参数与具名操作见同一行的条件字段。'
            env=list(dict.fromkeys(re.findall(r'(?i)(?:NVIDIA B300|sm_\d+[af]?|compute_\d+[af]?|(?:CUDA|nvcc|ptxas|ncu)\s*V?\d+(?:\.\d+)+|\d+(?:\.\d+)?\s*(?:MHz|GHz))',l)))
            out.append({'family':f,'page_id':key,'line':n,'source':lc+':'+str(n),'state':state,'technical_summary':v,'document_scope':SCOPE.get(f,''),'source_identifiers':targets,'source_numeric_conditions':numbers,'tools_targets_in_line':env,'related_marker_ids':re.findall(r'M\d{3}',l),'proposed_anchor':default_anchor})
    write('pages',out)
if __name__=='__main__':gen()
