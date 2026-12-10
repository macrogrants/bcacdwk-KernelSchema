from r16_a2_old_storylib import *
C='programming/cuda-cpp/kernel-optimization.md';V='programming/cuda-cpp/vector-copy-tail.md';AT='programming/cuda-cpp/attention-and-gemm-dispatch.md'
def run():
    h=Historical('community');root='gpu-wiki/docs/generic/ref-docs/'
    h.chapter(root+'cuda-performance-fundamentals.md',V,'cuda-access',[
    (1,81,'lane-address','线程相邻时，怎样逐地址计算 sector 和向量尾部？','全活跃 32 lanes 连续读 4 B FP32，对齐 32 B sector 时涵盖 4 个 sector；首地址偏移 4 B 涵盖 5 个。Point3D 结构体三项 float 紧排，warp 仅读 x 时 stride=12 B，对齐起点需 12 个 sector，而将 x 分列通常只需 4 个。旧示例 idx=blockIdx.x×threadIdx.x+256 在 block 0/1/2 分别为广播/连续/步长二，不能简单称为全程跨步。float4 每次传 16 B，还应将非四倍数尾部、原始指针与子视图偏移单独处理。社区原汇编的错位百分比缺统一卡型、缓存和采样，不用它作固定罚时。'),
    (82,132,'tile-residency','共享 tile 的 padding、归并和拷贝完成条件有何关系？','32 个 4 B bank 的模型里，不同 lane 访问 float tile[lane][c]。行距 32 个 word 时同 bank、不同地址，行距 33 时依次分布于各 bank；相同地址的广播要另算。加一列每行步距 132 B，可能破坏 float4 行首对齐。一个 CTA 先协作装 tile，经 barrier 后使用，下一轮覆盖前再次协调；异步 copy 则按指定 group/phase 等待。shared 容量还会影响可驻留 CTA。'),
    (133,183,'resource-guard','怎样使用“每线程 37 个寄存器”的例子？','occupancy 是 active warps / 该 SM 的 warp 上限。37 regs/thread 时，128 threads/block 的裸需求为 4,736 个，320 threads 为 11,840 个。原表称分别可排 12/4 块、75%/63%；要复算必须知道 SM 上限、每 warp 分配粒度、shared 和其他 CTA 限额。128 或 256 threads 是候选，尾 warp 合法但可能闲置。限制寄存器可产生 local spill，CUDA 13 的共享内存 spilling 是专门的编译选项，不自动生效；较高 occupancy 也可能因降低 ILP 而变慢。'),
    (184,230,'warp-control','如何区别分歧、predication、vote 与 warp shuffle？','分支按 lane 数据变化可能让不同活跃子集依次执行，按 warp 一致的分支可避免同一 warp 内的路径分裂。短路径是否 predicated 由实际 SASS 判断。shuffle 的 source lane 必须在参与掩码内；跨 warp 的交换还需 shared 和同步。将 not_selected、barrier、scoreboard 与原指令数据流对上再归因。'),
    (231,276,'launch-window','短 kernel 应比较 graph、融合还是常驻 worker？','若计算本身约 1 µs，宿主调度可占很大部分。事件对 GPU 同一流内工作计时，API wall 包含提交与等待，两者分开。复用 CUDA Graph 需付首次捕获、实例化并保持地址/依赖可重放；融合可去掉中间写回和 launch，可能增加寄存器/共享占用；persistent worker 可摊销启动，却会改变队列、尾部和其他工作抢占条件。不要把某次图的倍数作为普适收益。'),
    (277,353,'hidden-extra','哪些隐式行为会改变同一次 A/B？','浮点字面量或整数运算提升类型、昂贵除法/取余、隐式 host sync 与进程 spin-wait 都可能在不同层消耗时间。用 f 后缀及原类型复核 FP32 路径，带符号负数不能直接用右移复现按零截断的除法。观察 CPU 时间线、高占比 cudaDeviceSynchronize、LDL/STL 与 ptxas spill，不把等待全部算成 kernel，也不从 local 空间一个计数反推出 spill 原因。'),
    (354,448,'estimate','“关键数字”怎样用于粗算而不当作实机读数？','用同卡同精度峰值和同口径字节推 roofline，算力/带宽的 ridge 与输入 FLOP/byte 对比；原教材列的各级 cycles、容量和带宽缺同工作集命中窗时只作示意。先核正确性与主热点，再测带宽/计算/并行与源代码变化是否一致。重算与读回的选择要同时核 FLOP、流量和依赖；线程 coarsening 可以减重复装载，但可能降低 grid 并行与 occupancy。'),
    (449,454,'refs','原参考资料提供哪些入口？','同层硬件表、warp 执行、ISA 与编程工具各自保留实际目标，旧文参考列表只供导航。',ROLE)])
    h.chapter(root+'gemm-optimization-guide.md',C,'legacy-gemm',[
    (1,29,'scope','如何阅读社区 GEMM 的优化阶梯？','旧文把不同实现相对 cuBLAS 的结果串作技术路线，含 A6000 FP32、其他卡 Tensor Core 等不同对象。缺每次具体库算法、时钟、布局、warmup/计时与允许再发布的原报告，不能用这些数补某张卡的测量表。可独立复算的工作与流量以及各项改动见后续条件。',OUT),
    (30,99,'flops','朴素 NN GEMM 的工作和 warp 地址怎样核？','C=A×B 对 M×N×K 约计 2MNK FLOP；计时秒和同精度基线决定 TFLOP/s 及百分比。逐输出元素的点积重复读 A/B，固定 k 时让相邻 lane 沿 B 的连续列读取，C 输出也沿连续列写。原教材用 4092² 形状、若干卡的理论峰值和社区跑分作为线索；同一代码在改变布局/对齐、转置或库默认 TF32 后数值和分母都会变，缺原报告不引用旧倍数。'),
    (100,137,'shared','tile 能使显式的 A/B 读多少次？','对输出 tile BM×BN 和一段 BK，A/B 有 BM×BK、BK×BN 个元素，乘加 2×BM×BN×BK 次，故暂忽略 C/scale 时 AI≈2BM BN/[b(BM+BN)]（b 为每元素字节）。64³、16×16 目标示例的朴素全局元素读 524,288，按 CTA 复用为 32,768，另写 4,096 个 C。边缘 tile、缓存和实际 DRAM 要另测。两道屏障分别保护装入后消费与下一轮复用。'),
    (138,198,'register','每线程生成 TM×TN 个输出时资源怎样增长？','线程将一段 A 的 TM 项与 B 的 TN 项作外积，可积累 TM×TN 个输出。增 TM/TN 提高每次加载的再用次数，也线性/乘积增加操作数和 accumulator 活区。warp tile 决定 lane 间分工，CTA tile 决定数据共享；分开计算每 warp 寄存器、shared 双缓冲、block 中线程和尾波，核 ptxas 资源与真实吞吐。'),
    (199,309,'vector-pipeline','float4、shared padding 与双缓冲的收益会互相抵消吗？','对齐两端的 16 B 地址与长度可用 float4 合并读写，余数仍需处理；列向 shared 的 bank 映射可能由 padding 或 swizzle 改善，但 padding 行距又会破坏下一行的 16 B 对齐。双缓冲把下一块装入与本轮 MMA 重叠，必须在覆盖同一 stage 前等 consumer 完成；prefetch、异步指令、增加 stage 都以寄存器/SMEM 和 prologue/drain 成本为代价。'),
    (310,376,'matrix-core','WMMA/MMA 的 tile、类型和写回合同怎样对齐？','先选目标支持的输入、累加器和 M/N/K atom，再确定 lane fragment 的实际布局。WMMA 接口使用 warp 参与，内联 mma.sync 需精确寄存器组和类型，不能把任意矩阵指针当作合法 fragment。以 FP16 输入/FP32 累加时，基线 cuBLAS 必须选择同样数学模式，尾部不足 tile 的元素须安全 predication/padding；原文的多个版本排行不是共同工况。'),
    (377,441,'split','何时用 split-K 或 Stream-K？','9 个等时 CTA 在四个可用槽需要 3 波，槽利用率 9/12；它与矩阵边缘填满几何 tile 的有效输出比例是两件事。当 M/N 网格不足时 split-K 将 K 段并行，增加 partial 工作区、原子或第二次归约；Stream-K 则按累积 K 工作量分配和协调边缘 tile。GEMV 的 M=1 常受权重流量限制，向量访问、多独立装载或双流水需等同精度/边界输入复测。'),
    (442,527,'choice','怎样选 BM/BN/BK 和比较库实现？','算法用途先定精度、布局、常规/skinny shape 和 epilogue。较大的 BM/BN 提高复用，过大的 tile 可能让网格、寄存器或 shared 限制主导；BK 增加一轮 stage 内 K 工作与容量，不应凭 tile 总元素判并行度。不同 cuBLAS autotune、GPU/时钟功率、边界与精度可能改变赢家；社区跨平台对照只保留有限来源与原比较口径，代码或单个峰值不构成固定保证。'),
    (528,537,'refs','哪些原资料只作检索定位？','第三方链接和基准名作为回查线索，具体结果要回实际原卡/运行。',ROLE)])
    h.chapter(root+'operator-optimization-cookbook.md',C,'operator-cases',[
    (1,21,'index','这个算子清单怎样使用？','旧汇编按 reduce、softmax、归一化、转置、elementwise 和其他算子分类；它的目录及文章来源不是独立运行。',ROLE),
    (22,113,'reduce','reduce 的同形状比较需对齐哪些阶段？','先每线程顺序累加，再用有效 mask 做 warp shuffle/规约；跨 warp 用少量 shared、barrier 后合并，跨 CTA 用多 pass 或定义明确的原子。交错取数、非合并访存、bank 冲突、循环展开和 thread coarsening 各是一种改动。尾部 N 不是 2 的幂时以恒等元或谓词处理。V100 等社区表的各次 GB/s/累计加速缺原报告，不作当前卡保证。'),
    (114,169,'softmax','safe softmax 的必要数据和 tile 边界是什么？','逐行先求 m=max(x)，再求 l=sum(exp(x−m))，归一结果为 exp(x−m)/l。大 N 分块时移动到同一最大值后合并局部分母；小 N 可由一 warp 处理一行，别的行宽需多 warp/CTA 或分段。float4 读写依赖真实地址与尾长，不能只由 N 的数值推 16 B 对齐。旧 A100 阶段时长属于社区对照，不能视作更改某条指令的独立增益。'),
    (170,216,'normalization','Welford、LayerNorm 和 RMSNorm 的状态可以互换吗？','两个 Welford 样本组计数 n_a,n_b、均值 m_a,m_b，合并 m=m_a+(m_b−m_a)n_b/(n_a+n_b)，平方差和再加 (m_b−m_a)² n_a n_b/(n_a+n_b)。LayerNorm 需要均值和方差，RMSNorm 用二阶矩、eps 和可选 weight，无均值相减。小行可在 warp 内完成，较大行用 block 共享或多阶段；输入精度和 FP32 中间量分别验证。'),
    (217,266,'transpose','转置以每线程、shared 中转还是地址 swizzle 实现？','把行连续读入 tile，在 shared 中转后尽量连续写目标。若按列访问 float[32][32]，32-bank 模型会冲突；padding 为 33 或可逆的 XOR 置换改变 bank 映射，读取方必须用同一布局。线程内 4×4 重排可用寄存器完成局部转置，但跨线程和最终写回仍要核地址。社区转置的有效带宽、硬件参数与 NCU 百分比分母不同。'),
    (267,316,'elementwise','怎样判断省一次读写是否值得增加计算？','float4 做 16 B 向量访问需要对齐并处理尾部。融合 elementwise/RoPE 可省中间张量；将查表 sin/cos 改为即时计算，会改变指令量和误差。半精度、近似指数/激活应与相同参考及容差比较，并覆盖溢出、下溢和特殊值；选 GPU event 窗与实际物理流量区分有效 GB/s。'),
    (317,404,'others','哪些算子适用不同的计量分子？','Embedding/EmbeddingBag 是按索引 gather 后可能做 bag 规约，读量受重复 ID 与 cache 影响；radix sort 的位数、pass 数和额外工作区改变流量；GEMV 读权重并做行点积；卷积隐式 GEMM 需区别 fprop/dgrad/wgrad；scan 需给 inclusive/exclusive 和块间前缀。整数缩窄、除法和取余要保留溢出与符号规则。用相同输出、有效输入/输出字节及同窗耗时比较，不能跨算子照搬速度倍数。'),
    (405,423,'refs','手册后的外部链接是否提供独立运行？','旧资料列相关章节与原社区文章。访问与复用按其独立来源和许可。',ROLE)])
    h.chapter(root+'llm-inference-kernel-optimization.md',AT,'old-inference',[
    (1,45,'fa','沿 FA 版本比较注意力，哪些是算法合同而哪些是架构优化？','固定 Q/K/V 形状、causal mask、精度与输出，按 K/V tile 流式算分数和 online softmax，无须在 HBM 保存整张 N² 分值。各块保留 m、l 和输出累加，最大值改变时重新缩放既有项；可用 exp2 计算时须同时转换指数底。FA2 的线程分工、Hopper 的异步 WGMMA/TMA、Blackwell 的 TMEM/流水分属实现层；取单一案例的 TFLOP/s 或近似指数误差不代表所有 head_dim。'),
    (46,67,'triton','这段第三方编译链应占哪个范围？','原段讲 Triton 专用 IR/编译调试。可对照 TTIR、PTX 等阶段的存在与最终目标证据，但此段不作为获准的 CUDA/CuTe 五栈实现。',OUT),
    (68,107,'kv','为什么 paged KV 的 page、GQA 和压缩比需要分开？','页表将逻辑 token 位置映射到物理页及页内偏移，最后页的有效长度和碎片不等于有效元素数。split-KV 并行处理序列分片后应合并已对齐最大值的 softmax 状态；GQA 的若干 query heads 共用较少 KV heads。4-bit 相对 FP16 的纯 payload 是四分之一，单靠位宽只省 75%，不能由此得出旧文“约99%总缓存”的说法。scale、索引、metadata、稀疏度和对比基线须逐项计。'),
    (108,167,'quantized-moe','专家、量化和通信的速度应以哪个输入与输出为基线？','EP 分派 token 到专家，TP 切参数/矩阵轴。top-k 后的权重、路由计数、group GEMM 顺序、all-gather 编码和 scale 布局都会改变实际数据；跨 rank 需核收发、路由及合并时序。FP8/FP4 输入的组宽、块 scale 与输出累加类型决定可用 kernel，不把按位宽估计的网络字节减少当作端到端收益。旧跨项目百分数只作历史线索。'),
    (168,192,'recurrence','GDN 与线性 attention 的状态输出是什么？','随 token 递归更新的 state 与当次输出应同时对正确性；prefill 分 chunk 并行、随后 chunk 间传递状态，与 T=1 decode 的计量边界不同。原 Gluon 专用前端优化按范围保留出处；已准入 CuTe/实机观察可从 GDN 原卡页及对应实现回查。'),
    (193,249,'systems','DeepSeek/MLPerf 的系统结果能用来选一个本地 kernel 吗？','不同硬件、并行拓扑、精度、KV 布局、服务负载和投测规则要先配对。系统报告的聚合速度不能证明某个指令或 CUDA kernel 的因果收益。AI 生成实现仍需按实际 shape 的参考、编译目标和独立时间窗验证。社区汇编的版本排名、未取得原件的数值及非指定前端实现不进入设备常数。'),
    (250,275,'measurement','系统 profiler 与单核报告怎样贯通？','Nsight Systems 看 host/device 时间线、launch 与通信重叠；PyTorch Profiler 关联 operator/shape 和 CPU/GPU 活动；flame graph 的调用栈样本有自己的时间分母。确定热点 kernel 的具体 action 后才读取 NCU 指标，不能由训练端到端图推单指令时延。'),
    (276,304,'refs','如何沿来源索引复查？','原文后列来源与相关阅读，索引可追溯文章而不是一次独立测量。',ROLE)])
    h.finish()
if __name__=='__main__':run()
