"""R02 frozen article IDs, physical names, entry questions and source families.

Every unqualified B300 source is a basename in the signed 160-page B300 directory.
The partitioner overlays explicit, topic-specific decisions for mixed source pages.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    number: int
    directory: str
    slug: str
    title: str
    question: str
    keywords: str
    conditions: str
    sources: str = ""

    @property
    def id(self):
        return f"E{self.number:05d}"

    @property
    def path(self):
        return f"{self.directory}/{self.id}-{self.slug}.md"


HARDWARE = """10001|nvidia|B300|HGX B300、SXM6 AC、L20D、GB110、CC 10.3、opt-in、FP4、NVLink|先定单卡或八卡、实机或额定值、SS/TS 与 dense 或块缩放
10002|nvidia|B200|SM100、148 SM、FP8、FP4、TMEM、TCA、MFU|区别芯片、卡与整机；HBM 与别卡比较须对齐工作集
10003|nvidia|A100-SXM-80GB|SM80、SXM 80 GB、2:4、异步拷贝、HBM|保留 SXM 80 GB 板型、精度和稀疏列
10004|nvidia|H100|Hopper、未标板型、每 SM 在途字节|资料只写 H100 时保留原范围
10005|nvidia|H100-PCIe|PCIe、Hopper、HBM、SM90、Tensor|只用 PCIe 版本数据；按精度与稀疏列比较
10006|nvidia|H100-SXM|SXM、Hopper、H20、H200、脊点|分开厂商额定规格、软件采用的上限、实测
10007|nvidia|H200|Hopper、H200、HBM3e、屋顶线|实际值与代码假设各列对象、单位和精度
10008|nvidia|H20|Hopper、H20、HBM、Roofline|用 H20 专有分母估算计算和流量
10009|nvidia|H800-SXM5|SXM5、MLA、FP8 cache、656 B|保留 SXM5 实例、稀疏和稠密的形状与缓存编码
10010|nvidia|L20|Ada、FP16 Tensor Core、119.5 TFLOP/s、HGEMM|作者负载中的 L20；硬件预算与 L20D 的历史报告各自识别
10011|nvidia|RTX-3080-Laptop|Ampere、LeetCUDA、WSL2、WMMA|具名 Laptop；未报告的显存、频率、SM 数不补桌面卡资料
10012|nvidia|RTX-4090|Ada、HGEMM、cuBLAS、attention|以作者具名板卡的形状/精度界定观测
10013|nvidia|RTX-5080|Blackwell、SM120、GDDR7、Tensor|消费卡资源和指令匹配实际目标
10014|nvidia|RTX-5090|Blackwell、SM120、shared、reduction|按公开板型、实测机器与归约宽度区分
10015|nvidia|RTX-PRO-5000-Blackwell|RTX PRO 5000、GDDR7、tensor、roofline|保留板卡完整 SKU 与原单位
10016|nvidia|RTX-PRO-6000-Blackwell-Max-Q|Max-Q、RTX PRO 6000、GDDR7、功率|按 Max-Q 版的功率与长度核算
10017|nvidia|RTX-PRO-6000-Blackwell-Workstation|Workstation、RTX PRO 6000、GDDR7、SM120|保留 Workstation 版功率、精度和内存配置
10018|amd|MI300X|CDNA3、gfx942、LDS、MFMA、dense|按具体板卡，项目的 gfx1250 编译策略另行标注
10019|amd|MI308X|CDNA3、gfx942、LDS、MFMA、ridge point|同为 gfx942 仍使用各板独立带宽与精度分母
10020|amd|MI355X|CDNA4、gfx950、LDS、MFMA、roofline|保留板型、目标与编译器专用路径的边界
10021|t-head|PPU001|AIU、LBM、shared、bank、SM count|算法包的预设和实测设备字段各列；不套 NVIDIA bank 模型"""


def hardware_entries():
    for row in HARDWARE.splitlines():
        num, vendor, card, keywords, conditions = row.split("|")
        yield Entry(int(num), f"hardware/{vendor}", card.lower()+"-hardware-specifications",
                    f"{card} 的硬件规格与适用条件", f"{card} 的哪些资源、精度或板型条件能用于这次选型？",
                    keywords, conditions, f"hardware/{vendor}/{card}_hardware_datasheet.md")


# number | B300 subdirectory | complete slug | title | reader question | searchable terms | conditions | default source stems
B300 = """20001|arithmetic|warp-reduction-latency-and-throughput|warp 归约、shuffle 与投票|CREDUX 的依赖延迟和多条独立归约的发射率分别是多少？|CREDUX.MAX.F32、REDUX、SHFL、elect.sync、ballot|依赖链或独立累加器、活动 lanes、每 SM 的 warp-inst/clk|warp-collectives opcode-warp-reduction opcode-elect-sync probe-methods-warp-collectives
20002|memory|pointer-chase-latency-by-working-set|指针链与工作集延迟|单线程走随机单环穿过 L1、L2、HBM 各需多少？|void**、8 B、clock64、32 位索引、CUDA event|工作集、步数、缓存状态、clock64 cycles/load 与壁钟 ns/load 分开|memory probe-latency
20003|tensor|tcgen05-mma-issue-and-completion|TCGEN05 MMA 的发射、完成和供数|相同形状下首发、逐次等待与末次等待应读哪一窗？|tcgen05.mma、UMMA、SS、TS、CTA group、issue、completion|注明 kind、M/N/K、A 来源、批深；每组或每 SM、周期取自哪个 SM|opcode-tcgen05-mma probe-mma-shape-ext parameters-mma-handshake umma-campaigns
20004|memory|ldgsts-and-tma-pipeline-bandwidth|LDGSTS 与 TMA 流水的有效带宽|相同 stage 和在途字节下，两种搬运怎样比较？|LDGSTS、UTMALDG、bytes in flight、payload、stage|同机三轮、工作集、逻辑载荷、整段时长；离散度与配对区间单列|copy-campaigns
20005|memory|peer-transfers-and-nvlink-direction|双卡 NVLink 读写方向|矩阵的行列怎样标出发起端、源、目的和对向吞吐？|nvbandwidth、NVLink、peer read、peer write、NUMA|区分单向/双向、CE 或 SM、单端或两端合计、同 NUMA|peer-bandwidth probe-nvlink-p2p
20006|tensor|tensor-memory-load-store-and-wait|TMEM 向寄存器的加载与写回|何时将 x128 的 101 cyc 与 545.81 cyc 分列？|tcgen05.ld、tcgen05.st、wait::ld、wait::st、LD/TM、x128|保留宽度、依赖返回和旁路操作；区分等待往返、批末等待与 burst 间隔|opcode-tcgen05-ld opcode-tcgen05-st probe-tcgen05-ldst
20007|arithmetic|fp32-alu-dependencies-and-issue-rate|FP32 加、乘与 FFMA 发射|怎样组合 warp、独立累加器和共跑负载解释 op/cyc/SM？|FFMA、FADD、FMUL、FP32、ILP、mask|分操作数依赖、活动 warp/调度器、每元素与每指令|probe-compute-units-ext-fadd probe-compute-units-ext-fmul probe-compute-units-ext-ffma
20008|arithmetic|fp64-alu-and-dfma-launch-limits|FP64 算术与 DFMA 启动失败|DFMA 的依赖斜率与寄存器门槛怎样分别核验？|DFMA、DMUL、DADD、138 reg32/thread、occupancy|保留 416/448 线程、分配取整、实际失败、未报告错码|probe-compute-units-ext-dadd probe-compute-units-ext-dmul probe-compute-units-ext-dfma
20009|arithmetic|packed-half-and-bfloat-arithmetic|FP16 与 BF16 双元素算术|打包加乘的每指令吞吐怎样换算成元素率？|HFMA2、HADD2、BFFMA2、BFADD2、HMNMX2、RELU|注明每 op 元素数、两条独立链和生成机器指令|opcode-packed-half-math probe-compute-units-ext-hadd2 probe-compute-units-ext-hfma2 probe-compute-units-ext-bfadd2 probe-compute-units-ext-bffma2
20010|arithmetic|integer-multiply-add-and-uniform-issue|整数乘加与 uniform 发射|IMAD 和 uniform XOR+ADD 如何随掩码与调度位置变化？|IMAD、UIADD、uniform、predicate、warp uniform|整 warp 的相同输入、依赖形态及控制指令计入分母|probe-compute-units-ext-imad probe-compute-units-ext-uniform-xor-add-xor-add-on-warp-uniform-values
20011|arithmetic|bitwise-dequantization-and-permutation|位操作、解量化与重排|移位、位计数和字节重排在哪些链上占用 ALU？|LOP3、FLO、POPC、PRMT、SHF、dequant|区分单条指令和重排/解码后继续 MMA 的复合操作|opcode-dequant-bitops probe-compute-units-ext-lop3 probe-compute-units-ext-flo probe-compute-units-ext-popc probe-compute-units-ext-prmt probe-compute-units-ext-shf
20012|arithmetic|reciprocal-latency-and-noftz-composite|普通倒数与无 FTZ 复合探针|为什么相关操作会得到约 20.04 和 42.0 cyc/op？|MUFU.RCP、MUFU.RCP_NOFTZ、FMUL、FSEL、FSETP|普通差分链与含两乘、两选和两比较的链；记录回边直方图|probe-compute-units-ext-mufu-rcp probe-compute-units-ext-mufu-rcp-noftz
20013|arithmetic|special-function-and-activation-throughput|超越函数与激活序列|独立的 SIN、COS、EX2、LG2、RSQ 和 TANH 各受哪种链或共跑限制？|MUFU、tanh.approx、rsqrt、sin、cos、activation|区分单操作、伴随输入变换和整段激活；记近似/精度与静态指令|opcode-activation-math probe-compute-units-ext-mufu-sin probe-compute-units-ext-mufu-cos probe-compute-units-ext-mufu-ex2 probe-compute-units-ext-mufu-lg2 probe-compute-units-ext-mufu-rsq probe-compute-units-ext-mufu-tanh
20014|arithmetic|packed-conversion-rounding-and-control|转换、打包、舍入与控制链|如何区别单向 FP4/FP8 打包、往返转换和 XOR 对照？|CVT、F2FP、BF16x2、E2M1、E4M3、E5M2、satfinite|记录源/目标、舍入、方向、编译折叠、静态或实测|opcode-cvt-quant probe-compute-units-ext-cvt-bf16x2 probe-compute-units-ext-cvt-ctl-xor probe-compute-units-ext-cvt-e2m1x2 probe-compute-units-ext-cvt-e4m3x2 probe-compute-units-ext-cvt-e5m2x2 probe-compute-units-ext-cvt-rt-bf16 probe-compute-units-ext-cvt-rt-f16 probe-compute-units-ext-cvt-rt-s32
20015|scheduling|warp-placement-and-contended-scheduler-issue|调度器放置与混合负载|同一 SMSP 与分离 SMSP 的施压者如何改变 victim 的发射？|scheduler sharing、per_scheduler_placement、issue_cost、coexistence|保留 victim/aggressor、活动 warp、掩码、窗覆盖和被测单位|probe-sched-issue parameters-coexistence parameters-per-scheduler-placement parameters-sched-remaining parameters-issue-cost
20016|scheduling|grid-waves-and-tail-occupancy|波次和尾部 CTA|刚容纳整波和多出一个 CTA 的网格各用多久？|grid_sched、waves、last CTA、tail|保留 SM 数、每 SM 准入、active SM 时钟、每 CTA/整网格时钟|probe-grid-sched parameters-grid-sched
20017|memory|global-vector-access-and-alignment|全局向量载入、对齐与事务|同样的逻辑载荷因偏移、跨距、gather 或 v4/v8 会增加多少事务？|ld.global.v4、LDG.E.128、v8、sector、rowgather|按自然对齐、层级/冷热、并发及实际字节解释无效启动和带宽|opcode-vectorized-ldst probe-global-ld probe-v8-align probe-compute-units-ext-ld-global-v4
20018|memory|cache-persistence-eviction-and-partitions|缓存驻留、驱逐与分区|同一工作集重复访问或改变访问策略后可观察何种收益？|persisting window、discard.global.L2、createpolicy、L2、DRAM|标出工作集、复用次数、策略、观测到的驻留与不同输入限制|opcode-cache-control probe-cache-control
20019|memory|shared-memory-bank-service-and-vector-access|shared 访存的 bank、宽度与服务率|改变 lane 到行/列的映射怎样区别 bank conflict、广播和向量负载？|LDS.128、ld.shared.v4、smem_bank、ldmatrix.x1|操作数、bank 数、步幅、每 warp 与每 SM 口径分别保留|probe-smem-bank probe-compute-units-ext-ld-shared-v4
20020|memory|atomic-contention-returned-values-and-reductions|原子争用、返回旧值与批量归约|同址争用、独立地址与返回值参与寻址时分别测到什么？|ATOM、REDG、atom.global.add、UB​LKRED、bulk.add|写回旧值、返回/忽略、地址分布、吞吐与依赖链、批量字节|opcode-atomics probe-atomic
20021|memory|tensor-memory-accelerator-bulk-and-prefetch|TMA bulk 发起、预取与完成|如何为 tile、在途请求及预取距离选同一组服务和带宽数据？|cp.async.bulk.tensor、UTMALDG、prefetch、TMA box|载荷、轴长、对齐、冷热、stage、发起或 mbarrier 完成|opcode-cp-async-bulk-tensor probe-tma-bulk probe-tma-prefetch
20022|memory|tensor-memory-accelerator-gather-and-scatter|TMA gather4 与 scatter|四个离散行的排列、grid 与流水级数如何改变实得带宽？|gather4、scatter4、random4、tile bytes|四行地址与每行字节、工作集、返回/完成路径；reduce 跨链另列|opcode-tma-gather-scatter probe-tma-gather4
20023|memory|cluster-shared-memory-and-multicast|cluster 本地、远端 shared 与多播|同一链访问本地和 peer shared 各多久，向八个目标复制如何计数？|DSMEM、mapa、cluster、multicast、38.01、201.01|标 local/remote、发起 CTA、cluster 大小、目标数与带宽分母|opcode-cluster-dsmem probe-dsmem probe-cluster-bulk
20024|memory|copy-engine-endpoints-and-startup|拷贝引擎的端点与启动开销|如何从 H2D、D2H、D2D 时间区分固定开销与稳态？|copy engine、DMA、H2D、D2H、D2D、pinned|明确地址类型、stream、方向、数据集大小与单端或双端计数|probe-copy-engine
20025|memory|packed-payload-scale-and-transfer-bytes|打包载荷、scale 与有效字节|FP4/FP6、BF16 等格式怎样分别计算 payload、scale 和事务流量？|MXFP4、0.5 B/元素、scale、Gelem/s、sector|记录组长、对齐、块尾、连续扫描与换算分母|probe-format-xbytes
20026|memory|hardware-decompression-format-and-bytes|硬件解压格式与字节口径|输入压缩率和 chunk 长度改变哪一个吞吐分母？|cuMemBatchDecompressAsync、LZ4、DEFLATE、SNAPPY、ANS|驱动接口实际支持集、输入与输出字节、批次数和报错|probe-decompression-engine
20027|scheduling|asynchronous-resource-occupancy-and-interference|异步资源占用与探针干扰|怎样利用中性操作、膝点和边际斜率判断 TMA/TMEM 是否竞争？|async_occupancy、knee、neutral control、containment|保留 burst、probe window、目标资源、缺测、被测资源与中性对照|probe-async-occupancy
20028|tensor|tensor-memory-allocation-and-release|TMEM 列的分配、归还与 relinquish|列数、CTA group 与分配权限何时决定延迟、拒绝或唤醒？|tcgen05.alloc、dealloc、relinquish_alloc_permit、columns|注明查得的合法列数、group、是否有竞争、实测与编译判定|opcode-tcgen05-alloc opcode-tcgen05-dealloc opcode-tcgen05-relinquish
20029|tensor|tensor-memory-copy-and-shift|SMEM 到 TMEM 搬运与位移|tcgen05.cp 和 shift 分别复制哪些行，何时计完成？|UTCCP、tcgen05.cp、shift.down、ashift、128x256b|单 warp 往返与整卡并发，group、宽度、源与目的|opcode-tcgen05-cp opcode-tcgen05-shift probe-tcgen05-cp
20030|tensor|tensor-core-commit-wait-and-fence|Tensor Core commit、wait 与 fence|提交、可见和完成各由哪个参与者判断？|tcgen05.commit、wait、fence、multicast、after_thread_sync|记录 group、等待对象、作用域、同步顺序与返回口径|opcode-tcgen05-commit opcode-tcgen05-wait opcode-tcgen05-fence
20031|tensor|warp-matrix-instructions-and-fragment-loads|warp MMA 与矩阵 fragment 进出|如何按 dtype、矩阵宽度和转置检查 mma.sync、ldmatrix 的实际路径？|mma.sync、ldmatrix、stmatrix、movmatrix、HMMA、IMMA|编译接受、结果正确、依赖/独立吞吐与实测形状分别记录|opcode-mma-sync-ldmatrix
20032|memory|asynchronous-per-thread-global-to-shared-copy|每线程 cp.async 的载荷与时窗|宽度、cache policy 和 stage 如何改变 global→shared 有效带宽？|cp.async.ca、cp.async.cg、LDGSTS、commit_group、wait_group|注明每线程宽度、来源层、完成方法与流水深度|opcode-cp-async-legacy probe-cp-async
20033|scheduling|special-registers-identities-and-clocks|特殊寄存器身份与读时钟|如何区分虚拟 SM/warp 标识、全局时间和局部周期？|smid、nsmid、warpid、clock64、globaltimer、S2R|严格区分 SM 与 SMSP、同步范围、每次读取和不同 SM 偏差|opcode-special-registers
20034|scheduling|named-barriers-warp-and-cta-participants|具名 barrier 和 warp/CTA 参与者|到达与等待、部分参与、超时或死锁分别对应哪个窗口？|bar.sync、bar.arrive、barrier.red、bar.warp.sync|保留参与线程数、barrier 标识范围、编译消除与运行条件|opcode-named-barrier
20035|scheduling|memory-fence-scope-and-proxy-visibility|内存栅栏、作用域与代理可见性|CTA、GPU、SYS 与 async proxy 的 fence 应怎样测？|fence.sc、fence.acq_rel、proxy.async、scope|标出 observer、同步之前/之后、实际码形与测得或判词|opcode-fence
20036|scheduling|mbarrier-arrival-transaction-and-parity|mbarrier 到达、事务与 parity|参与计数、期待字节和阶段翻转满足哪些条件才能脱离等待？|mbarrier、expect_tx、test_wait、try_wait、parity|记录计数、地址空间、轮询或挂起、局部/远程状态|opcode-mbarrier
20037|scheduling|persistent-cta-cancellation-and-register-reallocation|持久 CTA、取消工作与动态寄存器|常驻 CTA 如何取得新工作或调整寄存器，哪些尝试会失败？|CLC、try_cancel、griddepcontrol、setmaxnreg|工作分配与寄存器各有局部对照；CTA/cluster 形状与 SM 目标|opcode-persistent-sched opcode-setmaxnreg
20038|memory|instruction-cache-capacity-and-loop-size|指令缓存工作集|循环展开后每条指令的周期何时出现拐点？|L0I、icache、instruction fetch、loop body|保留静态码长、工作集与对比基线，避免直接反推未测容量|probe-l0i-icache
20039|memory|constant-cache-broadcast-and-divergent-addresses|常量缓存的广播与分歧地址|相同常量表改变每 warp 的唯一地址数会产生什么延迟？|constant cache、uniform、broadcast、LDC|注明工作集、lane 数、依赖链及 cache 热冷|probe-constant-cache
20040|memory|tlb-reach-page-size-and-address-translation|TLB reach 与页表|什么工作集显示页转换拐点，能否据此判定表项数？|TLB、MMU、2 MB page、reach、page stride|记录遍历方式和页大小；实测 reach 与推断层数分别列|probe-mmu-tlb
20041|tensor|fp4-matrix-operand-layout-and-scale|FP4 MMA 操作数布局|块 scale 和 packed 操作数怎样在参与线程中放置并验证？|FP4、E2M1、scale、layout、A/B、TCGEN05|注明输入尺寸、类型、线程组、比较的正确性与环境|method-fp4-operand-layout
20042|measurement|device-attributes-identity-and-topology|设备查询、实例身份与拓扑|如何从同一实机读出 SM、GPC、数组/纹理属性和 MIG 范围？|cudaDeviceProp、device__attribute、MIG、SXM6 AC、CC 10.3|同一设备、工具版本及可观测字段；OEM 名和跨卡推断分别处理|device-query
20043|scheduling|resident-warps-blocks-and-launch-resource-limits|驻留 warp、CTA 与各级资源预算|用函数寄存器、静态/动态 shared、每 CTA 预留如何核对能否 launch？|49152、232448、233472、reg32、occupancy、carveout|设备上限、函数请求、分配取整与实际启动分列|
20044|measurement|sm103-compiler-target-and-runtime-compatibility|SM103 的工具、编译目标与运行支持|给定工具链哪些目标能汇编，哪些条件才能运行某个功能？|sm_103、sm_103a、compute_103a、ptxas、CUDA 13|登记工具与库的版本，区分解析、静态编译、驱动能力和实机|
20045|measurement|effective-clock-power-and-active-sm-scaling|有效时钟、功耗与活跃 SM|从同一工作负载取哪个时钟解释周期与整卡吞吐？|effective clock、power、温度、active SM、DVFS、SM clock|采样窗、设备序号、负载/稳态和多卡干扰就地标出|clock-and-scaling
20046|measurement|roofline-bandwidth-compute-and-stage-budgets|屋顶线、带宽分母与缓冲级数|如何从所选 HBM/L2、SS/TS 峰值和延迟算脊点及 stage 数？|FLOP/byte、roofline、arithmetic intensity、ceil、per-SM|设备、频率、精度、计入字节及操作数来源必须匹配|derived-quantities
20047|measurement|kernel-launch-events-and-synchronization-time|空启动、事件和流同步|同一实例的 launch_us 与 sync_us 为何需要不同时钟和分母？|noop kernel、CUDA event、wall timer、warmup、gpu004|同轮设备与时钟，记录重复次数、中位/最小和主机同步边界|gpu004-measurements
20048|tensor|whole-kernel-gemm-shape-and-clock|整核 GEMM 的形状、精度和计时|不同 M/N/K 的整次 GEMM 应如何与每 SM 的 MMA 发射窗配准？|GEMM、TFLOP/s、GEMM hot、gpu004、BF16、shape|保留运行批次、M/N/K、精度、算术分子、整核时间|
20049|tensor|tensor-peak-by-cta-group-and-operand-source|按 CTA group 与 SS/TS 选峰值|怎样在 148 SM 实例、单/双 CTA 和不同精度之间选 MAC/周期的分母？|tensor.pipe、MAC、UTCOMMA、SS、TS、FP4、SM|标清模型或实测、SM 数、每组工作量与稀疏/块缩放|tensor-and-sm-models
20050|measurement|dependency-chain-and-independent-issue-windows|依赖、发射、差分与负对照|同一个操作在 clock64 链、多个独立操作和整核中各能回答什么？|clock64、ILP、slope、SASS gate、delta、per warp、missing|保留回边、掩码、warmup、归一和无效启动；同一原试验只计一次|instructions source-conditions probe-methods-instructions probe-methods-memory parameters-dependency-shape arithmetic-parameters
20051|measurement|calibrated-sweep-coordinates-and-unknown-axes|扫描点、拟合与未给出的物理轴|返回下标何时能对应切实的工作点，缺轴或单位时能计算到哪一步？|sweep、curve、index、latency、units、calibration|保持顺序、单位、能核实的坐标和值，不按下标猜物理轴|calibrated-sweep-points
20052|measurement|flashkda-phase-and-kernel-timing|FlashKDA 分相周期与整核时长|为什么行处理的阶段占比不能代入整次 kernel 的时长？|FlashKDA、phase cycles、row budget、wall time|同一输入/行角色、周期分母、并发与不在行窗内的工作|flashkda-phase-budget
20053|measurement|probe-family-maxima-coverage-and-repeat-observations|按字段看极值、覆盖数与重复观测|如何判断每列最大值是否同一工况，并区别已知回引与独立实验？|max、有效格数、全族、missing、compute_matrix、重复引用|保留每列分母、未知身份和未报格；未定位最大值注明范围|probe-aggregate-metrics probe-compute-matrix
20054|scheduling|grid-barrier-timing-and-convergence|跨 CTA 屏障收敛与对照计时|同一网格中屏障的中位、最慢 CTA 和失败窗口怎样读？|grid barrier、convergence、spin、CTA tail、raw timer|同网格/波次、准入与收敛状态，保留原次与统计量|probe-grid-sched-raw
20055|measurement|reported-workload-observations-and-reproduction-limits|整负载观察与复查条件|哪些工作负载只报告现象，怎样设计对照才可区分机制？|KV、TMEM、tile、kernel、reported、复核|保留形状、环境、报告者观察、缺失对照与推断边界|reported-observations
20101|models|tensor-pipeline-issue-interval-by-kind|张量管线准入的发布模型|给定 kind、CTA group、A 来源和 N，模型采用哪个准入间隔？|tensor.pipe、f16、tf32、f8f6f4、mxf4、mxf4nvf4、mxf8f6f4|含分支谓词、结构值/零、采样登记；不同观测量单独成表|
20102|models|tensor-completion-latency-by-kind|张量完成周期的发布模型|同一形状的完成字段是校准、结构性回退还是未测零？|tensor.completion、unmeasured completion、structural fallback、CTA group|注明 kind、A、M/N/K、稀疏/正常、字段级证据|
20103|models|instruction-service-result-and-completion|指令服务、结果可用与完成模型|同一 SASS 拼写和谓词状态怎样选发射组与三个周期字段？|instruction.service、SASS、predicate、result、completion|保留分类/结构约定、占位和发布值；模型与校准测量分开|model-instruction-service
20104|models|warp-queue-admission-and-release|warp 队列准入与释放模型|指令入队时哪个资源、容量或释放条件限制下一次准入？|instruction.warp_queue、queue、inflight、release|按 opcode、分支条件、参数证据和模型版本推断|model-instruction-warp-queue
20105|models|cache-dram-capacity-residency-and-service|缓存与 DRAM 服务模型|容量、驻留、服务及分区字段如何依层级和载入/存储选择？|memory.l1、memory.l2、memory.dram、residency、partition|保留读/写与工作集，区分模型参数和真正设备容量|cache-and-dram-models model-sources-storage
20106|models|data-movement-issue-completion-and-visibility|存储发起、可见性与完成模型|同一异步请求在 shared、LDGSTS 与 TMA 的哪些模型字段生效？|storage.shared、storage.ldgsts、storage.tma、visibility、issue|保留指令形态、目的数、方向、实测/估计/结构口径|data-movement-models
20107|models|control-flow-launch-and-synchronization|控制流、启动与同步释放模型|分支、CTA/cluster 释放和 mbarrier 超时如何触发模型参数？|control.branch、kernel.lifecycle、launch.dispatch、synchronization、blackwell.clc|记录 guard、原时间或周期单位、结构性零、缺登记和实测类|control-and-synchronization-models model-sources-execution
20108|models|instruction-fetch-and-register-read-service|指令取指与寄存器读模型|取指或操作数读服务的守卫、吞吐与占位如何判断？|instruction.fetch、register_file.operand_read、fetch、RF|发布模型分支及证据级别；不外推为硬件实测|on-chip-models
20109|models|tensor-memory-allocation-copy-and-service|TMEM 分配与数据服务模型|TMEM 的存活列、加载、复制和存储在何种守卫下计费？|blackwell.tmem、columns_live、load_stat、store、tensor|按 lane、列、group 和方向查询，缺项保持原状态|model-sources-umma
20110|measurement|sass-dependency-and-issue-calibration|按 SASS 操作校准依赖、结果和发射|同一操作的 issue interval 和 result latency 各来自哪些参与者？|CycleScope、wave、cycles/warp-inst/SMSP、OLS、SASS gate|每次拟合的 U、warp 数、独立链与门槛；同一模型登记只计一次|cycle-wave cycle-cyclescope
20111|measurement|ublkcp-hot-cache-service-and-burst-completion|UBLKCP 热缓存的服务和末次等待|U 与载荷改变时怎样从同一 barrier/O​LS 对照提取每操作服务？|UBLKCP.S.G、bulk copy、service、OLS、L2 hot|注明 dc、载荷、U=0 对照、launch、rep、热 L2 与未采点|cycle-ublkcp""".replace("\u200b", "")


def b300_entries():
    for row in B300.splitlines():
        num, group, slug, title, question, keywords, conditions, sources = row.split("|")
        yield Entry(int(num), f"microbench/nvidia/b300/{group}", slug, title,
                    question, keywords, conditions, sources)

# Other boards keep their own denominator and label. Some articles receive sections from a card sheet.
OTHER = """21001|nvidia/B200|instruction-latency-and-dtype-throughput|B200 的指令、功耗与逐精度吞吐|混合 ALU、张量核与不同 dtype 的值如何保持原单位和 New/N/A？|Blackwell、Table VII、MMA、TFLOPS、TOPS|保留论文板型、ILP、精度、稀疏和加速比分母；知识共享署名|instructions
21002|nvidia/B200|decompression-chunks-and-memory-working-sets|B200 的硬件解压与分层工作集|解压输入/输出字节、chunk 在途量与缓存遍历各测什么？|LZ4、100 MB、chunk、working set、L1、L2|数据模式、队列深度、原论文表与实验条件各自成节|memory
21003|nvidia/B200|flashinfer-fp8-gemm-and-moe-windows|FP8 GEMM 与专家路由计时|给定 shape 与路由、权重格式时 FlashInfer 如何比较后端？|FlashInfer 0.6.2、FP8、MoE、groupwise、CUPTI|5 次热身、30 次迭代、seed 42；聚合字节不等于 HBM 计数|flashinfer-operator-windows
21004|nvidia/B200|flashinfer-normalization-quantization-and-kv-writes|归一化、量化与 KV 写回窗口|融合残差、块 scale 与 RoPE 写入各自用哪些输出与字节？|RMSNorm、FP4、FP8、RoPE、KV cache、scale|同一例程、形状、布局和输出；保留打印精度及实际缺量|
21005|nvidia/B200|flashinfer-sampling-primitives-and-vocabulary|采样原语、词表与时间|怎样配对相同 batch/词表下的 top-k、top-p 及组合？|sampling、top-k、top-p、vocab、FlashInfer|按原语、输入分布与重复数，原零与舍入显示分开|
21006|nvidia/B200|attention-clock-corrected-mfu-and-matrix-work|B200 attention 的 MFU、时钟与矩阵工作量|同一 shape 的两种后端、padding 与 TCA 怎样归一？|FA2、cuDNN、FlashMLA、clock-corrected MFU、NVML、HMMA|同一负载的时钟和形状，矩阵操作数、每条工作量与整核量分开|
21007|nvidia/B200|cluster-residency-and-tensor-memory-budget|B200 双 CTA 的驻留与 TMEM 预算|tile、寄存器、stage 与 CLC 尾波何时改变实际驻留或时长？|SM100、cluster、TMEM、TMA、mbarrier、CLC|区分硬件资源、示例编译、具体 launch 和性能图的分母|
21101|nvidia/H100|warp-address-sectors-and-shared-memory-banks|H100 的地址、sector 与 shared bank|同为 16 sectors 的两种地址图为何需要看半行分布？|coalescing、half-line、sector、32 banks、transpose|逐 lane 地址、32 B sector、缓存线/事务、访问宽度及实测作用域|memory
21102|nvidia/H100|shuffle-shared-memory-and-mixed-reduction|H100 shared 与 SHFL 混合归约|混合热循环中如何区分每 SM 服务率与每个 warp 的等待？|SHFL、warp-mix、QuACK、B/clk/SM、softmax|同一循环、参与线程和算法/SECTOR 分子，H100 板型沿用报告|warp-collectives
21103|nvidia/H100|bandwidth-accounting-spills-and-host-transfer|H100 带宽口径、spill 与主机拷贝|怎样比较算法读写、DRAM 字节与 PCIe 端到端传输？|STREAM、softmax、register spill、constant、PCIe|注明冷热、正反向、主机是否同步和一次采集的范围|
21104|nvidia/H100-PCIe|mma-alu-power-and-cache-working-sets|H100 PCIe 的 MMA、ALU、功耗与工作集|在同一篇论文的 H100 PCIe 实验中如何按精度和协议读取结果？|GH100、MMA completion、ILP、power、L1、L2|保留 PCIe，具体实验的 ILP、warp、工作集及字段缺项|instructions memory
21201|nvidia/H200|tensor-throughput-and-unsupported-dtypes|H200 逐精度张量吞吐|比较 H200 与 B200 同形状时哪些 dtype 无数据或分母缺失？|Hopper、Table VII、N/A、New、INT8、TFLOPS|按论文原表头、数值、单位及注记，不给 New 补倍数|instructions
21202|nvidia/H200|ffpa-attention-forward-and-backward|H200 的 FFPA 前向与反向|D=512 时 8K 与 16K 的时间、主矩阵速率和 SDPA 对照怎样配对？|FFPA、SDPA、PyTorch 2.11、CUDA 13.0、BF16、FP16|按前向/反向及同输入作比，原表未给重复和离散度|ffpa-attention
21301|nvidia/L20|attention-split-q-tiling-and-stages|L20 attention 的分工与流水|按实际打印的 H、N、D，改变 tiling 或 swizzle 怎样影响时间？|split-Q、tiling-QKV、swizzle、H48、D512|L20 作者记录，同一 shape/实现计时；原标题与打印差异保留|attention
21302|nvidia/L20|gemm-precision-swizzle-and-matched-baseline|L20 GEMM 的精度、swizzle 与同形状基线|FP32、TF32、FP16 三组配置分别能与哪一个 cuBLAS 参考比较？|SGEMM、HGEMM、cuBLAS、WMMA、Tensor Core、padding|相同 M/N/K 和数学模式，分 shape/聚合范围及 shared bank 地址|sgemm-windows
21401|nvidia/RTX-3080-Laptop|attention-shape-pipeline-and-gemm-controls|RTX 3080 Laptop 的 attention 与 GEMM 对照|为什么增一级流水对 H=8 与 H=48 的同一实现得到不同方向？|split-Q、D64、D512、LeetCUDA、WSL2、HGEMM|按实际命令和打印形状；WSL2 环境只用于注明的 GEMM|attention
21402|nvidia/RTX-4090|attention-and-gemm-shape-throughput|RTX 4090 的 attention 与 GEMM 形状结果|哪些报告值能在同一形状、同一分子下重算？|LeetCUDA、HGEMM、WMMA、D64、swizzle|只有汇总范围的项目保留范围，区分两项工作负载|attention
21403|nvidia/RTX-5080|alu-tensor-power-and-cache-working-sets|RTX 5080 的 ALU、精度功耗与缓存工作集|SM120 上的混合 ALU 和矩阵精度与缓存测法各有哪些条件？|GB203、SM120、Pure INT32、FP32、FP8、CACHE|每种观测独立列论文环境、工作集、功耗单位及缺量|instructions memory
21404|nvidia/RTX-5090|reduction-width-and-shared-memory-ceilings|RTX 5090 的归约宽度与 shared 上限|哪个归约宽度接近 shared 上限，何时整核仍受别处限制？|QuACK、Hadamard、B/clk/SM、shared bandwidth|使用同卡原表的算法与物理字节、宽度和时钟|
21501|amd/MI300X|rocprof-dispatch-att-and-counter-windows|MI300X 的 dispatch、ATT 与计数器采集|怎样区分系统 trace、ATT、PMC、导出与配置缓冲区？|gfx942、rocprofv3、ATT、PMC、rocprof、HSA|按一次 dispatch、工具版本和采集类型，保留 1 GB/64 KB 含义|
21502|amd/MI300X|matrix-fragments-and-tile-roofline|MI300X 的 MFMA 分片、tile 与屋顶线|CDNA3 的 32×32×16、CK/ASM 权重及 CU 占用如何解释？|MFMA、gfx942、FP8、CK、ASM、wave64、CU utilization|矩阵编排、输入精度和峰值出处须匹配真实实现|
21503|amd/MI308X|dispatch-attention-and-occupancy-measurements|MI308X 的 dispatch、attention 与 CU 计量|同一负载的 ATT、LDS 指令比、P50、debug 拷贝与 MFU 各能证明什么？|gfx942、dispatch、ATT、P50、GDN、MoE、valid_blocks|同次同窗、形状、写回与 CU 数；区分导致比较污染的操作|
21504|amd/MI355X|lds-swizzle-and-attention-dispatch|MI355X 的 LDS swizzle 与 attention 采集|如何还原行相关 XOR 并用同形状 D256 作性能对照？|GQA、D256、gfx950、CDNA4、LDS XOR、MFMA|按实际 D256 软件版本、参考、dispatch 窗与编译目标|
21601|t-head/PPU001|shared-bank-and-aiu-transfer-patterns|PPU001 的 shared bank 与 AIU 搬运|何种访存模式暴露 bank 冲突，AIU 搬运的端点在哪里？|AIU、LBM、bank conflict、SM count|使用 PPU001 的原有地址和并发口径|memory"""


def other_entries():
    for row in OTHER.splitlines():
        num, board, slug, title, question, keywords, conditions, sources = row.split("|")
        old_dir = "microbench/" + board
        files = " ".join(f"{old_dir}/{s}.md" for s in sources.split())
        yield Entry(int(num), old_dir.lower(), slug, title, question, keywords, conditions, files)


def catalog():
    records = [*hardware_entries(), *b300_entries(), *other_entries()]
    assert len({e.number for e in records}) == len(records) == len({e.path for e in records})
    return {e.number: e for e in records}
