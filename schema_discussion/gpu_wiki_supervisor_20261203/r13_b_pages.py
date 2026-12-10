"""Lay out R13 discussion drafts and attach only case-appropriate cross-references."""
from r13_b_catalog import *
from collections import defaultdict
from pathlib import Path
import posixpath
ROOT=D/'r13_b_pages'
pages={}
def page(name,title,items): pages[name]=(title,items)
def item(id,title,text):return (id,title,text)

page(MX,'L20D 的 MXFP4 GEMM 怎样接输入、验输出',[
 ('input-contract','同一份 payload 要配哪种 scale','A 和 B 均按一个字节两个 E2M1 解码，低 nibble 在前。把逻辑 K 每 32 项相同的 scale 展开后，计算 A×Bᵀ，再按实参应用 alpha 和 C，最后转到 D 的 dtype 并写回。原题把量化时的 UE8M0 转成 FP32 二次幂送入 ABI，冻结候选另要求 BF16 D。公开示例 89 默认 UE4M3/16，两侧 scale 均要分组、重编码并依示例布局排列。用相同 CUTLASS 类型在主机往返，2⁻⁹ 原值可表示，2⁻¹² 得 0，2⁹ 得 448。应把重编码后的数据也送进独立参考，逐项检查可表示性。'),
 ('dispatch','如何确认这一支真的运行','固定算子包 448ab852 的 certificate、selection、NCU result 均选中同一候选树。源码包含单/双 CTA 的 block32 实现和 K%256、N%128 等门禁。历史记录确有 mxf4_gemm_kernel。每条指令是否落在该 launch 的执行路径，仍需历史模块、行表和 PC 数据。'),
 ('reference-check','尾行与三种 K 如何验','自写解码控制可以取人工 K=34，对前 32 项正负交替，再让余下两项使用第二组 scale，点积应为 7。该输入检验解码、nibble 顺序及组边界。原 case 0 有 M 尾块，K 可被 256 整除，除以 atom K96 有余数。fixed/domain 通过对应同候选树。库例换了 scale、tile 或尾部谓词后需在自己的实际调用上核输出。')])
page(CPP,'CuTe C++ 的 layout、tile 与双 CTA',[
 ('example-89','从实例 89 找到可反汇编的 kernel','CUTLASS e8ecfad7 例 89 的 A row-major、B column-major，A/B 对齐各 32 个 FP4 元素即 16 B。VS16 默认 UE4M3，FP32 累加、BF16 C/D。1SM/2SM 的 tile 分别是 (128,256,768) 与 (256,256,768)。用 nvcc/ptxas 13.1.115 的版本化产物核每个 specialization，通用 compute_103 后端拒绝 MMA；103f 和 103a 各有完整模块。这个成功条件到 cubin 为止。'),
 ('atom-selection','atom 通过后哪一层仍可拒绝','1CTA Ultra atom M=128，双 CTA 可取 128/256。atom 的 N=16..256 且为 16 的倍数，builder 的 N 必须为 64 的倍数，collective 具体只接受 128/192/256。N=64 因而可过前两层而进不了该 collective。39 个固定 TEST 的真实参数、schedule 和 runner 可逐个核对，测试名称与实际模板值冲突时读后者。'),
 ('scale-layout','SFA 与 SFB 分开取坐标','对 A 从 (M,K[,L]) 生成 SFA，对 B 从 (N,K[,L]) 生成 SFB。SM103 布局按 MN128、SF4 分块，沿 K 的 scale 分组与物理维序各自确定。stride 为 0 的广播 mode 可对应一个地址。不能靠两个问题矩阵的总元素数决定两块 scale 存储。'),
 ('layout-and-partition','分配用了多少存储，哪些 lane 实际拷贝','shape 给逻辑坐标域，stride 将坐标映入存储。给 (3,4) 视图加行 padding，size 与 cosize 会分离。取 TiledCopy 的 thread/value 分区后，同时检查源、目的空间与对齐，最后一 tile 用逻辑坐标作谓词；破坏地址对齐时需要改 atom 或存储排布。'),
 ('pipeline','一个 stage 何时才可以复用','在实际 collective 核 producer acquire、TMA 的 barrier 到达、consumer wait/release 与 phase 递进。送出异步操作后，先按其 completion 等待，再重用原 stage。grouped 例 90 在每组传入 A/B/C/D/SFA/SFB 和 stride；host 不可见各组 shape 时，调用方仍须逐组核对。'),
 ('versioned-sources','如何选定手册、生成头和实际实例','同一 CUTLASS 手册内容在多处父锁出现时，按原 blob、表头和实例行选取一次。历史 Doxygen 头若与本版源码 token 不同，保留旧版自己的行锚；同名文件只能用来搜索。源内 static_assert 是约束，TEST 是定义，成功 cubin 与真机输出另列。')])
page(DSL,'CuTe DSL 的门禁、scale 布局和编译目标',[
 ('input-contract','通过 can_implement 要满足哪些条件','4.4.0+cu13 示例从 (L,M或N,ceil(K/VS)) 构造逻辑 scale，以 MN 的 32×4 与 K 方向的四组组织物理块。reference 独立展开 scale 并裁到实际 K。UE8M0/32、AB K-major 是可选路径。在同版实际调用中，UE4M3/32、不对齐 K、M256 与奇数 cluster M、FP4 A 取 M-major 分别被门禁拒绝。'),
 ('compile-target','为什么 103f 能过 shape、不能生成本版 atom','同一 M128/VS32 输入先过三种请求目标的 dtype/shape，随后的 SM103MmaMXF4Op 只接受白名单中的 100a/103a，generic 103 与 103f 都报 OpError。相同问题使用独立 C++ 前端能否编译，应查该前端的模块。发行包版本、base/cu13 overlay、用户实际 import 的代码和编译靶分别登记。'),
 ('compiled-modules','三个成功模块各自发出什么','在 103a 上，M128 的 VS32 用 scale_vec::2X，VS16 用 ::4X；后者的首个 UTCOMMA.BLOCK16 在自己的 0x2670。M256、cluster(2,1) 的 VS32 发 group::2，首个 UTCOMMA.2CTA 在自己的 0x28d0。对照时分别携带 PTX SHA、cubin SHA 及函数；全部属于离线编译。'),
 ('pipeline','Python 编排怎样落到实际操作','从构造实际 MMA/copy atom 的 helper 下钻，核 CTA group、scale layout 和 shared 描述符。生产者的 barrier、消费者读取与后续 TMEM drain 共享 stage 的生命周期。运行时是否走到这个 kernel，需 wrapper 的有效分发和对应 launch。')])
page(ISA,'SM103 的 PTX 操作数与实编目标',[
 ('build-target','generic、f、a 的结果怎样同时读','PTX ISA 8.8、9.1、9.2、9.3 的 matrix shape Target ISA Note 将 K96 指到 sm_103a。另把同一完整例 89 用 13.1.115 编成 103f、103a，各有两个完整 specialization，generic 103 的 16 处 MMA 拒绝。文法说明、编译器实际接受、库门禁与真实输出各留一列。R8 的 4 版 assembler 矩阵检验 160 个形式×版本的三个目标，314 成功、166 拒绝；查某格时必须还原同版操作数。'),
 ('operands','怎样读确切操作数和同步约束','SS 取 SMEM A/B 描述符，TS 的 A 改为 TMEM 地址。warp mma.sync 的 s8 或整数变体和 tcgen05 的 kind 需查各自表行。旧示意的裸 .multicast 被拒；.multicast::cluster 配相符 16-bit mask 可汇编。旧 cvt.rn.f16x2.e2m1x2 给 8-bit 源可编、16-bit 源被拒。程序中出现拼写仅支持定位。'),
 ('scale-vector','单次 K96 消耗多少个 scale','按同条矩阵形状与 block size 计算。K96 的 block32 取 M×3 与 3×N 的两侧 scale；block16 改为 M×6 与 6×N。mainloop tile K768 与 problem K 分别记在实现和输入行。'),
 ('two-cta-lifecycle','释放 TMEM 要等到什么时候','规范要求双 CTA 两侧各一整 warp 参与，分配列数在 [32,512] 且为二次幂，两侧在释放前完成使用与 cluster 同步。ATH 的 E7 在其配置里 leader 申请并释放后续 ::1 为 5/5，申请未释放则为 0/5，换进程后恢复。每侧实际申请地址与时序仍缺。relinquish 管后续申请权，单独调用不能当数据已释放。'),
 ('ashift','融合 .ashift 与独立 shift 怎样区分','先写清 TS 或 SS、A 空间、B collector、kind、.ws 与 discard/lastuse，再跑对应 assembler。把 use/fill、SS 或 .ws 拼到同一形式有实际拒绝。独立 tcgen05.shift...down 另有形参。ATH M034/M035/M105 的原判词还缺两份原 probe 的逐字实参与原工具小版本。'),
 ('f8f6f4-accumulator','同一静态 opcode 能确定舍入吗','非 blockscaled E4M3/E4M3 的 D 从 F16 改为 F32，descriptor bits 4–5 改变；两个对象的 UTCQMMA 拼写仍同。检查 TMEM 读回时还需读 LDTM 或 PACK16BIT。人工 oracle 先得到 2048，再逐 issue 加 1 共 32 次，两种假设可给出 2048 或 2080；尚缺四 warp 的同机输出。')])
page(SASS,'机器指令属于哪个构建、报告和地址',[
 ('same-cubin','按完整函数和 cubin 核相对偏移','CUTLASS 例 89 的 103f 模块 SHA 起于 5bedcfb5，103a 起于 013a901c。两个模块内，1CTA/2CTA 各有 8 处 block16 PTX 与 8 个对应助记符的静态 SASS 位置，首相对偏移分别为 0xc080、0xf380。固定源和同模块完整函数支持这一关联；优化后的逐 PTX 行对应仍须调试信息。另一个自写 packed_sum 在三目标各自的 cubin 内由 add.rn.f32x2 得到相对 0x50 的 FADD2。CuTe DSL 的三个 103a 模块有各自的 PTX/cubin 对，VS16 的相对 0x2670 与双 CTA VS32 的相对 0x28d0 只回其所属对象。'),
 ('report-source','报告 PC 的 PTX 与源码落在哪里','Moral 第一轮 LDGSTS 报告中，PC 0x100055df970 的 source_info 回到采集修订 memory_paths/ldgsts.cu:20，ptx_by_pc 与 sass_by_pc 分别给 cp.async.cg.shared.global 与 LDGSTS.E.BYPASS.128。第一轮单 SM UMMA 另有自己的 0x100055ddc00、umma_1sm.cu:67、tcgen05.mma.cta_group::1.kind::f16 与 UTCHMMA。十份 TMA 的 260 行是第 254 行起内联汇编的 shared mbarrier 实参；已核采集配方指定 CCCL 13.1.78-1 发行头，尚缺采集现场逐文件哈希。'),
 ('report-limits','没有 lineinfo 时最多知道什么','九份 BF16 原件各有一个 launch，完整 mangled symbol 文本分成五种，频数 3、3、1、1、1。对所选 161 个地址，SASS 可读，PTX/源行未取到。其他 25 份所选地址有 PTX，其中 15 份可回作者原 .cu，10 份指发行依赖头。跨报告的同名或同偏移只能帮助检索。'),
 ('opcode-model','操作类、回退周期与实测如何区分','CUDA Binary Utilities 13.1.1 表 8 的章节指定 CC10.0/12.0。要写 10.3 的确切后缀，应读同目标反汇编。ATH 的 opclass、operand-form、代码回退周期和布尔配置给软件解释，例如某类指令回退值为 4；实际依赖时延要回有单位、变体与测法的原探针。')])
page(PR,'从内部 MXFP4 的 case 找一次 launch',[
 ('launch','计时列怎样对应同一 capture','固定 448ab852 的 performance/ncu/0.csv 第 4 行表头、第 5 行单位，第 6 行是 aka_capture_0 内的 mxf4_gemm_kernel；gpu__time_duration.sum 以 ns 记录。结合 CSV/JSON 身份、候选树、case、NVTX、process、context、stream、kernel 与几何定位，再逐行除以 1000，对同一 capture 的 duration_us。case 0 五个窗口各一个 launch，逐个对上样本。case 2 的第一个窗口需先加第 6、7 两行。原输入和具体时长只在已有权限下读取。采集 2025.4.1.0 来自同批 result 环境；原树只含 CSV/JSON。'),
 ('missing-metrics','若要区分 DRAM 与计算应补什么','原表可读时长及部分 launch 资源，缺 DRAM read/write、SM sustained-elapsed、issue-active 与 eligible。若问题是该 case 的 DRAM，先在目标卡确认三个键可采，再用同候选、相同输入/验收和缓存策略取一个匹配的 launch 的读、写、时长。新记录带独立采集版本。其他公开 B300 的流量有独立归属。'),
 ('other-operators','其余算子怎样判断有没有测窗','同批 44 题中 20 题证书、候选树与 NCU 同树，共 200 张 case CSV、1000 窗、1900 launch。505 个窗各一个 kernel，495 个窗有 2–7 个，窗口总数用各 kernel 时长求和；端到端耗时还要时间线。其余 22 题 sampled、2 题 performance waiver，另批四题各查自己的 validation 和 production adapter。'),
 ('kernel-name-decoding','同名与名字中暗示的 tile 如何复核','ATH 的 nvJet 命名笔记是作者解码 precision/tile/CGA/布局的方法。逐字段与实际 launch 的 grid、block、cluster 和数据合同核对。GB200 的峰值章限原卡；本例的 kernel 名为 mxf4_gemm_kernel。')])
page(BF,'公开 B300 BF16 热缓存报告怎样读',[
 ('one-launch','重新导入并找对这一份报告','先用 ncu --import "$rep" --page session 核采集器，再用 --page raw --csv --print-units base 读逻辑表头和单位行。Moral 发布修订 b6d72b97、采集代码 5f6902c5，34 份原件各一个 launch 和一个 pass。Session 为 2025.4.0.0 build 36690805，本地导入器为 2025.4.1.0 build 37053803。34 份都重用 ID 0、Context 1、Stream 7，应把报告 SHA 放在这组局部身份之前。'),
 ('gemm-hot','改宽 tile 后流量和耗时怎样变化','4096³ 的相同输入、BF16 A/B、FP32 C、persistent 双 CTA，256×128 的 DRAM 读写是 43,549,696 和 67,417,088 B，时长 84,864 ns；256×256 对应 61,414,400、67,848,448 B 与 84,608 ns。同一 launch 的 (读+写)/ns 给 1307.584 与 1527.785 GB/s。8192³ 同样配对得到 4891.405、4174.923 GB/s，同时时长从 771.648 减至 557.536 µs。两形状的比较方向不同，须保留输入、通过校验状态与具体 tile。'),
 ('tma-byte-calibration','TMA 路径与 DRAM 是否计同一批字节','独立单播校准的 useful 传输为 17,226,006,528 B，global TMA load 原计数相同，DRAM 读为 17,226,103,296 B。单个路径计数和整卡 DRAM 在该次 launch 有各自的边界。'),
 ('replay-controls','两次相同名字的采集可比较哪些窗口','先记 replay 模式、pass、冷热状态、NVTX 过滤和计时边界。热缓存配对各有五次预热，application replay，cache 与 clock control 为 none；内部 MXFP4 则有输入重放和驱逐。CLI --launch-skip 数过滤命中，--launch-skip-before-match 数所有 launch。graph replay 的事件与单普通 launch 也分别取时间。'),
 ('metrics','如何选择单位和分母','DRAM 的 .sum 是字节，.sum.per_second 是 byte/s。sm__throughput.avg.pct_of_peak_sustained_elapsed 以 elapsed 周期的持续峰值作分母；同一 throughput 的各 constituent 取最大。分别检查 metric 目录中可请求的键、原表是否有实际值、该值附什么单位。34 份中 28 份有读写总量，未采的字段留空。'),
 ('occupancy','理论可驻留与实际活跃分别查哪里','原报告均有 sm__maximum_warps_per_active_cycle_pct，按 launch 资源给理论 occupancy。实际 active warp occupancy 要 sm__warps_active.avg.pct_of_peak_sustained_active，这组报告均缺。模型预测 0 CTA/SM 时还应读该次实际 kernel 的分配粒度、动态 shared、返回状态。'),
 ('scheduler','为什么需要 eligible 和 issue 两项','eligible warp 的 per_cycle_active 观察调度器有多少候选，issue-active 的 sustained_active 表示活跃周期中能否发射。两键在 34 个真实报告里均缺，不能用较高理论 occupancy 重建。需要判断是否依赖阻塞时先补同一 kernel、同一采集窗的实值。'),
 ('classifier','诊断分类器的判词受哪些缺省值影响','AKA 工具 18 个 emit 分支经 CPU 正反输入复演。真实 34 份仅有其所需 24 输入中的 5 个，给出 A-high 6、K-medium 3、其余 25 无 emit。A-high 六项是刻意只用一个或两个 SM 的 UMMA 探针。F 在高 FMA 比例且 tensor 缺键时也可触发，须先检查缺省行为再归因。'),
 ('hotspots','IAction 能解出一条指令就有动态样本吗','34 个 action 共 9209 个 metric/report 项，2324 个带实例关联 ID，按报告与各自反汇编绝对地址求交均为空。以 launch__block_size 的 ID=0 请求 sass_by_pc 能解码函数入口，但这个 ID 来自 launch 实例；没有把 block_size、时间或 DRAM 字节分给该指令的依据。本组没有 pcsamp 命名指标。'),
 ('active-cycles','CycleScope 的 active.max 能与 duration 互换吗','CycleScope 固定 8cc965b1 的 full_gpu/reference.tsv 有七个 suite 共 500 个具名 case，每个有三次 active.max 的摘要，环境登记 2026.1.1.0。CUF-DSL-BS-SM103-C04 的 min/median/max 为 32772/33190/33219 cycle；active.max 取各 SM 活跃周期中的最大者。该 suite 未随每个 case 交付原 rep。五个独立 trace 中只有一组名称/几何相同，trace 与 NCU ordinal 仍不同。此段仅用作窗口比较。'),
 ('other-captures','只有作者摘要或路径时怎样保留事实','FlashKDA 已取得公开决策和条件，六个具名 NCU 文件在三个固定树均缺。应分别引用作者交付的汇总和缺件状态。PR 附件、作者机的本地路径、无目标许可的表各自留在相应来源索引。')])
page(CP,'公开 B300 搬运与 UMMA 的静态地址',[
 ('traffic-window','LDGSTS 的原报告到底计了什么','第一轮 2 stage、16 KiB/SM 在途、148 CTA ×128 threads 的 LDGSTS，kernel replay、单 pass。报告实得 (17,226,318,080 + 5,102,848) B / 5,534,048 ns = 3113.710 GB/s。作者另用 CUDA event 的有效输入带宽，三个各 30 次样本的组中位数再平均为 3121.525 GB/s。固定修订中同报告定位到 12 个 LDGSTS 地址；上述物理总量属于整次 launch。'),
 ('umma','发射一个 MMA 与完整 kernel 的时间窗如何分开','在第一轮单 SM、N256/D256 的报告中查函数 umma_1sm_m128n256k16_d256。作者 .cu 第 67 行对应第一个 UTCHMMA，70 行另有 255 个静态位置，71 行 UTCBAR 属 commit。2SM 是独立报告及函数。kernel event、active SM 数、每次 commit/wait 和原样本中位数必须各记分母。')])
page(H100,'既有 H100 PCIe 报告与其他工具的读法',[
 ('same-launch','一份 roofline set 是否保证有读写总字节','CuTeX 原件 txl_fa_profile.ncu-rep 的设备为 H100 PCIe / CC9.0，采集 2025.1.1.0，本机导入 2025.4.1.0。raw 逻辑第 1、2、3 行对应表头、单位和唯一 launch。其 SM、DRAM、memory composite 是三个具有各自 sustained 分母的指标。精确 DRAM 总/读/写 byte 和 achieved active warp 四个键在该表缺失。原件含主机信息，按原受众回源。'),
 ('other-cards','已有旧卡的观察怎样复用','原 SM120 GDN 笔记用 global LSU load lookup_hit 与 lookup_miss 重算子集比率，分母有别于综合 L1 sector 命中率。现存 Jetson Orin / SM8.7 的 decode 文字即使在 B200 目录也归原板型；单 kernel 与框架累计开销分别读。保留真实原卡、版次和作者方法；只给方法的资料只作旁注。'),
 ('other-tools','时间线和 dispatch counter 各能回答什么','Nsight Systems 的 GPU projected duration 可按 NVTX 步骤量 graph 重放的时间线；eager event 的起止位置另查。已有 ROCprofiler 原章只能在原 AMD dispatch、counter、单位与采集范围内解释。未取得独立原报告与采集版的旧方法不另建目录。')])

page(CUDA,'CUDA 的数据路径、启动配置与验收',[
 ('copy','向量化访问究竟要对齐什么','一个 128-bit cp.async 搬八个 bf16。除了第一条源地址，还要检查相邻线程的访问宽度、shared 下一行的 stride 和尾部。旧 SM120 GDN 示例的 stride 为 130 个 bf16，每行前进 260 B，破坏下一行所需的 16 B 对齐。TMA 的 tensor map 则核类型、维度、byte stride、box 和原语版本。'),
 ('types','输入、累加、回写的精度分别是谁定的','以实际参数和消费端定解码方式。FP4 payload 的存储宽度可相同，scale 却可能是逻辑 FP32 powers of two、packed UE8M0 或 UE4M3。输入转换、累加器、epilogue 缩放、最后 cast 按运算顺序测试。'),
 ('geometry','grid、block 和 cluster 怎样对应工作量','核绑定到实际 kernel 的 launch 配置、每 CTA 处理的 tile、尾块谓词及 cluster 维度。小 grid 在只量一或两个 SM 的探针有意如此；对完整算子要另外评估剩余波次与各组行数。'),
 ('synchronization','异步错误和数据可见性在哪里查','CTA 会合、warp 掩码和 stream event 分属不同范围。核调用返回及后续同步的异步错误，再看生产者完成、消费者何时读以及 buffer 何时允许覆盖。跨 stream 的事件依赖要对上实际 record 和 wait。'),
 ('resources','资源是设备上限还是这个 kernel 的请求','cudaFuncSetAttribute 挂在具体函数。CTA 申请的 SMEM、workspace 和 register allocation 是不同字段。先查目标实例上限，再用同函数属性和原 launch 验证 residency，软件模型的拒绝仍需原错误码确认。'),
 ('dispatch','怎样识别实际后端','从 forward 或导入的实际 callable 追到 native binding、构建参数、运行门禁与被选函数。一个 header 中有若干 specialization，运行条件或 NCU 窗才能确定哪支被测。'),
 ('validation','怎样发现只在尾块出错的实现','按调用合同比较可观察输出，含写回 D、LSE 或持久 state。零长度分段、末块谓词、最后一组 scale、别名和 graph replay 的输出覆盖是不同条件。缓存中有 reference 哈希只说明已有基准数据；还要核候选树、执行模式及 compare 成功的范围。')])
page(KERN,'库分发、编译目标和原版本的使用条件',[
 ('target-evidence','目标名来自注释、编译还是实际设备','分开记录源中的 target 拼写、展开的 nvcc gencode、PTX .target、实际 cubin 和设备自报 CC。文档列名和注释仅用于查找。例 89 的显式 compute_103a,code=sm_103a 可避开同时生成 generic 分支的路径。成功链接后仍须检查选定 kernel 是否到达 launch 和输出核对。'),
 ('flashinfer-dispatch','FlashInfer 同一 CC 为何选到不同后端','固定 0cb2bc9b 的 C++ CUTLASS mm_fp4 在 CC10.3 有专用 JIT，M128、N128/192/256、K768 和两种输出组成六个候选。wrapper 从 packed B 恢复逻辑 K，K/N 需整除 32，检查 scale、输出形状与 FP16/BF16。CuTe DSL 分支把 Sm103Kernel 设为 None，其专用 tactic 不生效。同一版的文档支持表只能给可选后端。'),
 ('libraries','独立库的合同和作者计时按哪层合并','FlashMLA 的 SM90 dense decode 在该版限定 MQA 与 BF16 KV，sparse decode 给 SM90/SM100、MQA 与 FP8 KV。DeepGEMM 在 SM90/SM100 使用不同左侧 scale 编码与 TMA 对齐/转置。cuLA 作者 GB300 表要区分 kernel-only 和 wrapper，FlashInfer 的 B200 0.6.2 benchmark 保留原命令窗口。一般库函数以真实参数、返回值和调用者限定，纯工程连接按原源定位。')])
page(OPT,'按待解释的现象选择一个改动',[
 ('reuse','复用与算术强度由哪些字节决定','先算该 tile 的有效输入/输出和中间量，再和同工况 DRAM 字节对照。fusion 或 recompute 可能省掉写回、增加算术或寄存器压力。原窗口缺流量时只列可检验的假设。'),
 ('precision','改变指令精度后怎样验算','分别固定 A/B/scale 编码、累加和输出转换。packed SIMD 须对每个 lane 的值与 NaN/舍入条件校验；把普通或整数 MMA 的支持搬到另一矩阵形状前先查实参。'),
 ('memory','为什么向量宽度和命中率都不足以定结论','核每 lane 地址、跨行对齐、有效掩码、cache selector 与工作集。shared bank conflict 要在实际访存宽度和 bank 映射上解释；缓存比率使用同一请求子集的分母。'),
 ('pipeline','增加 stage 或并发度该检查哪项','明确生产者提交、消费者等待与每 stage 在途数据。MLP、软件 pipeline 和 warp specialization 采用不同并行度；比较前固定问题规模、可占用 CTA、同步频率及计时窗。'),
 ('parallelism','怎么区分尾波、负载不均和指令依赖','把 tile 数、grid、实际驻留与每组有效任务配起来。小网格可能设计来测部分 SM。分支发散、ILP、持久队列和波次量化需分别用相应实测验证。'),
 ('diagnostic-selection','原子库的映射能回答哪个问题','方法映射将症状连到候选技术、探针和待验证的量。例如研究 L1 carveout 时要显式设档并扫工作集，按每档实际有效容量解释。映射、代码中的回退周期和真实运行返回各自注明。')])
page(PTXC,'从 PTX 的操作数和作用域查一次调用',[
 ('operands','怎样核一条完整的拼写','先分 mnemonic、操作数类型、宽度、修饰符和地址空间。warp redux 的 f32 列 min/max；整数 add 是另一种形式。add.rn.f32x2 对两个 lane 分别加法。把可用的单精度变体改写成 max.f32x2，在四版测试的精确输入上均因类型被拒。'),
 ('memory','搬运完成后谁可以读取','线性 cp.async.bulk 从 global 到 shared 以 mbarrier complete_tx::bytes 跟踪完成。反向 shared 到 global 的 bulk group 用发起线程的 commit/wait。tensor 形式还要核 tensorMap、坐标、方向、目的 CTA rank 及 mask。'),
 ('synchronization','为什么 proxy fence 与 barrier 需要分别核','fence.proxy.tensormap::generic.release.gpu 处理 tensor-map 与 generic proxy 的排序，.gpu 给作用域。mbarrier phase 还要核 pending arrivals 与 transaction bytes 都满足，parity 属当前 phase；CTA/cluster 的线程会合需自己的参与约束。'),
 ('target','API、PTX 规范和汇编器提供哪些保证','先核固定版 wrapper 的 ISA/arch guard，回同版规范看 target note，再核原 PTX 输入在特定 ptxas 目标上的成功或拒绝。目标字样、声明或离线对象单独出现时，记录其实际证据层级。')])
page(CUTEOPS,'CuTe C++ 的张量视图、atom 和流水',[
 ('layout','同一 shape 换 stride 会改变什么','layout 把坐标映成地址，make_tensor 保留 engine 与 layout。用 cosize 对含 padding 的 backing store 计算所需偏移范围；广播 stride 可以映到同址。取局部 tile 后继续核逻辑坐标及边界谓词。'),
 ('atom','构造 atom 后哪些参数仍由 collective 决定','make_tiled_copy 或 make_tiled_mma 将原子动作嵌入 thread/value 布局。partition_S/D 或 fragment 的形状必须与选中 atom 匹配。Kernel schedule、cluster 和 epilogue 在 collective/builder 层继续约束，编译测试原名需用实际实例参数复读。'),
 ('stages','同名 wait 由谁等待','warpgroup_wait、cp_async_wait、tma_store_wait 等待的队列不同。查实际发起和消费方、stage 号、phase 和 buffer 的复用时机；源码定义和实际硬件数据分别取证。')])
page(DSLOPS,'CuTe DSL 的视图、stage 与分发',[
 ('layout','Python view 如何约束底层数据','按 Python 函数的实际 Tensor/layout、dtype、stride 和 A/B/C 角色核物理偏移。SM120 的多 tile 旧例中，recast 视图必须跟随动态循环当前 buffer。首 tile 成功仍要测后续 tile 和输出 state。'),
 ('stages','Python pipeline 的 full 与 empty 如何推进','原 4.4.2 的 PipelineTmaAsync 里，producer_acquire 的 elect 和到达、TMA 完成记入 full barrier、消费者释放分别驱动不同计数。增加额外 warp 到达会改变 phase；据实际 pipeline 类和生产/消费组核参与者。'),
 ('dispatch','怎样知道 Python 前端产生了 kernel','沿实际 import 和 wrapper 找所选 kernel，再核导入的发行 overlay、目标、编译日志和生成物。固定 FlashInfer 的 CuTe DSL 专用 103 runner 为 None，独立厂商示例的 103a 编译产物另有自己的发布版本和输入。')])
def operators():
 paths={(r['batch'],r['operator']):r for _,r in rows('r11_a_operator_paths.tsv')}
 sections=defaultdict(list)
 titles={'moe-routing-and-combine':'MoE 路由、专家计算与结果合并','grouped-and-quantized-gemm':'分组 GEMM、mask 与量化合同','attention-cache-contracts':'注意力的页表、量化与输出合同','recurrent-state-contracts':'递推算子的序列边界与 state 写回','operator-entry-points':'四题包的 CuTe DSL 入口和验收层次'}
 statuses={'certified':'同树认证并有本批 NCU 窗口','passed_sampled':'按原包 sampled 条件核验','accepted_by_user_with_performance_waiver':'用户接受该题的性能豁免','原包 validation':'按四题包自己的 validation/production 区分'}
 for i,r in rows('r11_a_operators.tsv'):
  name=r['operator'];p,anchor=oper(name).split('#')
  if p==MX:continue
  ref=paths[r['batch'],name]; contract=r['execution_contract']
  if name=='bf16_nvfp4_gemm':contract='参考在 K 方向每 16 个值展开 scale。helper 定义的 swizzled 默认 True，第 11 行实际传 False。先解码 packed 权重，再与 BF16 激活相乘，核最终写回。'
  calls=(ref['bound_callable'] or ref['actual_forward_calls']).split('；')[0]
  role=statuses.get(r['acceptance'],r['acceptance'])
  scope='内部合同自述，原有权读者' if r['batch']=='20261030' else '2133621f 固定四题包，baseline、selected、production 各有自己的入口'
  body=f"{contract} 调用定位到 {Path(ref['source_file']).name} 第 {ref['source_forward_line']} 行；{calls}。参考位置 {r['reference_line']}。{scope}按「{role}」回读原件。"
  sections[p].append((anchor,name,body))
 for p,ss in sections.items():page(p,titles[Path(p).stem],ss)
def wrappers():
 families=[]
 for _,r in rows('r11_a_cccl.tsv'):
  f=r['family']
  s=f"{r['contract']} 固定 CCCL 87686768 有 {r['overloads']} 个重载，{r['compile_tests']} 个目标实例化测试。请从 {r['manual']} 的目标/ISA 行与 {r['source']} 的具体定义共同选签名。"
  families.append((f.replace('_','-'),f,s))
 page(WRAP,'按操作选择 CCCL 的 PTX wrapper',families)
def histories():
 route={r['id']:r for _,r in rows('r13_b_history.tsv.gz')}
 raw={r['history_id']:r for _,r in rows('r11_a_history.tsv')}
 picks=defaultdict(list)
 for k,r in route.items():
  dest=r['primary']
  if '/historical-techniques.md#' in dest:picks[dest].append(raw[k])
 labels={'correctness':'边缘、精度与正确性','memory':'布局、向量与访存','scheduling':'发射、阶段与同步','implementation':'实现与适用的目标'}
 for stack,p in HIST.items():
  ss=[]
  for frag,label in labels.items():
   pool=picks[a(p,frag)]
   if not pool:continue
   # Select two different source sections and preserve the original card, scope and provenance.
   selected=[];seen=set()
   for r in sorted(pool,key=lambda r:(-min(180,len(r['selfwritten_reading'])),r['history_id'])):
    if r['original_path'] in seen or any(y['selfwritten_reading']==r['selfwritten_reading'] for y in selected):continue
    seen.add(r['original_path']);selected.append(r)
    if len(selected)==2:break
   para=[]
   for r in selected:
    para.append(r['original_target']+' 的旧稿「'+r['problem_or_heading'][:88]+'」记录以下条件。'+r['selfwritten_reading']+' 原始位置 '+r['old_revision'][:8]+' 的 '+r['original_path']+' 第 '+r['original_lines']+' 行。')
   ss.append((frag,label,'\n\n'.join(para)))
  page(p,stack+' 在已有旧卡案例中的适用条件',ss)
operators();wrappers();histories()

# Each pair links in both directions. Conditions below define the relationship for both anchors.
EDGES=[
 (a(BF,'tma-byte-calibration'),a(SASS,'report-source'),'校准报告的同 action、PTX 与发行头坐标；计数归整 launch'),
 (a(MX,'dispatch'),a(PR,'launch'),'同一认证树、case 与具名 launch；原 cubin 缺'),
 (a(MX,'input-contract'),a(PR,'launch'),'同一 case 的 ABI 与计时窗；正确性 record 与 profile 属两个过程'),
 (a(CPP,'example-89'),a(ISA,'build-target'),'例 89 的同一 nvcc 输入、PTX、版本与分目标后端结果'),
 (a(ISA,'build-target'),a(SASS,'same-cubin'),'同 target、cubin SHA、完整 specialization 内的 PTX/SASS'),
 (a(DSL,'compiled-modules'),a(SASS,'same-cubin'),'DSL 自己的三组 PTX/cubin 对；与例 89 分别取各自对象'),
 (a(CP,'traffic-window'),a(SASS,'report-source'),'同份 LDGSTS 报告、action、PC 与作者 .cu；字节归整个 launch'),
 (a(CP,'umma'),a(SASS,'report-source'),'同份 UMMA 报告、action、PC 与作者 .cu；逐 PC 动态计数缺'),
 (a(BF,'hotspots'),a(SASS,'report-limits'),'九份 BF16 各以自己的报告和函数核静态位置，五种符号文本'),
 (a(BF,'gemm-hot'),a(BF,'one-launch'),'每个 tile 的时间和字节按同一报告 + action 求值，两份报告只在输入配对后比较'),
 (a(PR,'missing-metrics'),a(BF,'gemm-hot'),'独立方法对照；内部原 case 的缺键继续留空')]
# Source-level technical evidence stays traceable in the discussion. Final wiki uses the original
# sections in the individual rows; a path in discussion is never an alternative to an original.
refs={
 MX:['r08_a_programming.tsv','r12_a_case.tsv','r12_b_scales.tsv'],CPP:['r03_b_sm103_tests.tsv','r12_b_build.tsv','r08_a_cute_builds.tsv'],DSL:['r08_a_dsl.tsv','r12_a_frontend.tsv','r12_a_licenses.tsv'],ISA:['r11_a_manual.tsv','r11_a_build_matrix.tsv','r12_a_h1_syntax.tsv','r12_b_build.tsv'],SASS:['r12_b_build.tsv','r08_a_dsl.tsv','r11_b_pc.tsv','r12_b_header.tsv','r12_b_examples.tsv'],PR:['r11_b_private.tsv','r08_b_case_scope.tsv','r12_a_case.tsv'],BF:['r08_b_launches.tsv','r12_b_reports.tsv','r12_b_correlation.tsv','r11_b_rules.tsv','r09_a_reference.tsv'],CP:['r11_b_pc.tsv','r12_a_moral_reports.tsv','r12_a_moral_groups.tsv'],H100:['r01_b.md','r11_b_已有工具.md'],CUDA:['r11_a_operator_paths.tsv','r11_a_source_facts.tsv.gz'],OPT:['r11_a_ath.tsv','r05_b_cell_context.tsv'],KERN:['r03_b_flashinfer_dispatch.tsv','r11_a_repositories.tsv','r11_a_targets.tsv.gz'],WRAP:['r11_a_cccl.tsv','r03_b_cccl_ptx.tsv.gz','r03_b_cccl_ptx_tests.tsv.gz']}
for p in HIST.values(): refs[p]=['r13_b_history.tsv.gz','r11_a_history.tsv','r11_a_history_sections.tsv.gz']
orig_refs={
 CPP:[('例 89，定版源行','https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L84')],
 DSL:[('厂商 4.4.0 发行元数据','https://pypi.org/pypi/nvidia-cutlass-dsl/4.4.0/json'),('定版示例','https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/python/CuTeDSL/cute/blackwell/kernel/blockscaled_gemm/sm103_dense_blockscaled_gemm_persistent.py')],
 ISA:[('K96 Target ISA Note','https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-matrix-shape-target-isa-note')],
 SASS:[('采集版 .cu 第20行','https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/memory_paths/ldgsts.cu#L20')],
 CP:[('采集版 .cu 第20行','https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/memory_paths/ldgsts.cu#L20'),('发布包与数据来源','https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38')],
 BF:[('采集 worker','https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/scripts/profile_gemm.py#L76'),('2025.4 指标命名','https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-naming-conventions'),('独立 suite 原摘要','https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv')],
 PR:[('2025.4 归档的 launch 过滤与采集语义','https://archive.docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#profile')]}
refs[PTXC]=['r11_a_manual.tsv','r11_a_build_matrix.tsv']; refs[CUTEOPS]=['r11_a_source_facts.tsv.gz','r03_b_sm103_tests.tsv']; refs[DSLOPS]=['r11_a_history.tsv','r08_a_dsl.tsv']
refs_default=['r11_a_operator_paths.tsv','r11_a_operators.tsv','r12_b_contracts.tsv','r11_b_private_contracts.tsv']
def link(source,endpoint):
 p,_,f=endpoint.partition('#')
 return posixpath.relpath(p,posixpath.dirname(source) or '.')+('#'+f if f else '')
def write_pages():
 other={r['operator'] for _,r in rows('r11_b_private.tsv') if r['operator']!='mxfp4_gemm'}
 EDGES.extend((oper(name),a(PR,'other-operators'),'同一算子可按该题原 case CSV 回查同树计时') for name in sorted(other))
 by=defaultdict(list)
 for left,right,quality in EDGES:
  for x,y in [(left,right),(right,left)]:by[x].append((y,quality))
 idx=[]
 for p,(title,ss) in pages.items():
  lines=['# '+title,'','H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。','']
  for frag,h,t in ss:
   idx.append([p,frag,h,'R13 初稿，R15 对来源逐命题转写后验收'])
   lines += [f'<a id="{frag}"></a>','','## '+h,'',t,'']
   for target,quality in by[a(p,frag)]:
    tp,tf=target.split('#');label=next(heading for f,heading,_ in pages[tp][1] if f==tf)
    lines+= [f'{quality}。[{label}]({link(p,target)})','']
  rr=refs.get(p,refs_default)
  if p in orig_refs:lines+=[' · '.join('['+label+']('+url+')' for label,url in orig_refs[p]),'']
  lines+=['编辑原证索引。'+' · '.join('['+r+']('+posixpath.relpath('../'+r,posixpath.dirname(p))+')' for r in rr),'']
  dest=ROOT/p;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text('\n'.join(lines))
 dump('r13_b_anchors.tsv','page anchor reader_question editorial_state',idx)
 dump('r13_b_edges.tsv','from_section return_section evidence_scope',EDGES)
if __name__=='__main__':write_pages()
