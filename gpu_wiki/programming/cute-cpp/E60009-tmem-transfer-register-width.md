# E60009　TMEM 传输形状和寄存器宽度

TMEM LOAD 用一个 32-bit 地址寄存器，返回每 lane 的若干 32-bit 数据字；STORE 反向。16dp×32b 的真实形态是 16x32bx2，R 次重复为 R 个字。16dp×64、16dp×128、16dp×256、32dp×32 各是 R、2R、4R、R 个字。16dp×256、R=1 已经占 4 个数据字。

适用条件为 CuTe C++，SM100/103 具名 shape、repeat、register width 和 wait 协议。

<a id="contract"></a>

## 输入和验证

在所列 SM100 头里，前两种窄形态与 32dp×32 可到 R=128；16dp×128 到 64，16dp×256 到 32，R 取 2 的幂。后缀 16b 改变分量打包；在目标寄存器可用或 store 完成之前按协议 wait::ld/st。

<a id="register-count"></a>

## 每个参与 lane 需要几个 32 位数据字

在固定 SM100 CuTe 头中，src/dst 的寄存器别名是 32 位接口字。对 LOAD，S 是一个 32 位 TMEM 地址，D 是读出的字；对 STORE，D 是地址，S 是写入的字。

<a id="detail-3"></a>

| datapath 数 | 每模式位宽 | 此头里的 R | 每 lane 的数据寄存器字数 |
| --- | --- | --- | --- |
| 16 | 32 | 1, 2, 4, 8, 16, 32, 64, 128 | 1 × R |
| 16 | 64 | 1, 2, 4, 8, 16, 32, 64, 128 | 1 × R |
| 16 | 128 | 1, 2, 4, 8, 16, 32, 64 | 2 × R |
| 16 | 256 | 1, 2, 4, 8, 16, 32 | 4 × R |
| 32 | 32 | 1, 2, 4, 8, 16, 32, 64, 128 | 1 × R |

<a id="detail-4"></a>

16dp×32b 是要注意的反例：实际 PTX 为 16x32bx2，小半片有两份，R=1 仍是一个数据字而不是半个字。16dp×256b 的 R=1 则给四个字。同规格名尾带 _16b 的 pack/unpack 会改变 16 位分量如何装进字，不能仅凭字数判断元素解释。完整图块的逻辑 dtype、lane 参与、TMEM 地址与 wait::ld/wait::st 各自核验。

<a id="x8-plain-packed"></a>

### 32dp×32b、R=8 时 CuTe 的八个数据字覆盖多少列？

LOAD 的一个 b32 地址和八个 b32 数据字属于不同的 operand。普通形式每个 lane 的 r0…r7 各持一列；`_16b` 对应的 pack 每个字接收相邻两列各一个半字，一共 16 列。STORE 交换地址与数据所在的操作数位置，unpack 把半字分回两列。例基列 C=32，普通 r3 对列 35，pack/unpack 的 r3 对列 38、39。一项 x8 的 warp 寄存器载荷两种形式都是 1,024 B。若确认真实 tile 的逻辑元素数，还需选对 A 或 D 的矩阵形状、每 warp 的行组及其对齐。[四版 ISA 图号与目标反例](../ptx/E80007-tensor-memory-allocation-and-completion.md#x8-versions) · [由 w、lane、step、r 枚举地址](../../examples/layout/README.md#tmem-x8)

<a id="detail-5"></a>

## Hopper 的寄存器 fragment 迁到 SM100 时要改哪一个槽

WGMMA 的寄存器累加器迁到 SM100 时，使用 tcgen05.mma 和 TMEM 累加器；SS 的 A、B 均来自 SMEM descriptor iterator，不需要给这两个槽增加显式 SMEM→寄存器 copy atom。TS 的 A 来自 TMEM。支持窄格式、块缩放、CTA pair 的能力要依具体 atom；桌面 SM120 另选实现。单一 elected thread 可以发出该 MMA。系列目录与迁移目标只提供出处。

<a id="detail-6"></a>

## 如何识别 1SM、2SM 的分片、多播与分配器

ThrLayoutVMNK 的 atom 参与者数为 1 或 2；两 CTA 沿 M 配对时 cluster M 必须可成对。教材的范围 M=64–128 / 128–256 依所选变体。1Sm/2Sm schedule 配相应 TMEM 分配器，SM90_TMA_LOAD 或 SM100_TMA_2SM_LOAD 分别有 multicast 版本。先将 cluster layout 按 AtomThrID 做 tiled_divide，再由 CTA 坐标计算 peer/multicast mask；mask 需与实际接收 CTA 和传输字节一致。

<a id="detail-7"></a>

## 可否只让 A 在运行时选 F4/F6/F8

该 SM100 collective 要求 A、B 同时静态或同时是运行时类型；一动一静触发 static_assert。动态时采用 type-erased 4/6/8-bit 载体，运行时把 format 的低 3 位写入 idesc 的 a_format、b_format 字段。原枚举中的 E4M3=0、E5M2=1、E2M3=3、E3M2=4 等编码要按同版枚举；运行时选择的只是已支持的格式。同版枚举还有 E2M1=5、INVALID=7；a_format 在位 [7,10)，b_format 在 [10,13)。

<a id="detail-8"></a>

## TMEM 资源的分配、基址和释放要怎样配对

SM100 TMEM 总容量为 `128 行 × 512 列 × 32 bit = 256 KiB`（独立于 shared 与 RF），按 `32…512` 的 2 的幂列数分配。分配 warp 令硬件将 32 位 TMEM 基址（高 16 位为 lane/数据路径域、低 16 位为 column 域，并非普通字节指针）写入共享返回槽，再装入 `accumulators.data()` 并同步给 MMA/读出方。须按 1SM/2SM 选匹配 allocator 并按其 warp 参与协议配对释放：`relinquish_alloc_permit` 只归还分配许可，真正 `free` 必须等所有读者结束。同一 warpgroup 内各 warp 对应各自的 32 条数据路径；调试时可配合编译器的 `tensor-memory-access-check` 开关。

<a id="detail-9"></a>

## 哪一个阶段通知 epilogue 可以读累加器

AccumulatorPipelineStageCount 形成 accumulator 的 stage 维；MMA 可在另一 stage 计算的前提是前一使用者已归还相应列。PipelineUmmaAsync 的 producer_commit 在 1SM 发出 umma_arrive，在 2SM 对 tmem_sync_mask 发 multicast arrive，再推进 producer state。epilogue 读完前不能重新占用同一 stage。

<a id="detail-10"></a>

## CLC fetch 的第一次和后续 tile 分别来自哪

第一次由 blockIdx 提供；后续调度 warp 先等 load 方让出 throttle，再取空 response slot 并发 query。该响应 16 B，pipeline 深度来自 SchedulerPipelineStageCount，该示例选 3。参与方等对应 full phase、读成功标志和坐标，最后 release。取消失败时不得把响应当有效新 tile。

<a id="detail-11"></a>

## 同一 CTA 的五种 warp 角色如何判断参与

例将 MMA、调度、A/B load、epilogue load 与 epilogue 分开。各角色按原 warp 序号分流，CTA 总线程数由各角色的线程预算求和。2SM 发起还要满足 leader 条件；线程属于 MMA warp 本身不足以发第二次指令。该 kernel 枚举按 0 MMA、1 Sched、2 MainloopLoad、3 EpilogueLoad、4 起 Epilogue；前四项各 32 个线程，最后一组来自 CollectiveEpilogue::ThreadCount。

<a id="detail-12"></a>

## 非静态 cluster 的 fallback 要替换什么

IsDynamicCluster 由 ClusterShape 是否静态决定，宿主为主/备 cluster 构造各自 A/B TMA descriptor。device 依据实际 cluster shape 选择成套布局和描述，不能仅改变 launch 数。尾波和并发可改变可调度资源；块缩放例对各维≤4 的限制来自该多播配置，需在相应 builder 再核。

<a id="detail-13"></a>

## 为什么不能把 SM100 的 K 形状直接给 SM120

SM120 例以寄存器 MMA 消费，需显式 shared→register copy；F8/F6/F4 的 unpacksmem 载体影响 TMA internal element、共享占用与 copy atom。合作与 ping-pong 路径不同，该示例给的 load/math 寄存器预算属于其 kernel；形状应以对应 SM120 builder 的约束检查。旧源码示例 LoadRegisterRequirement=40、MmaRegisterRequirement=232，两项作用于不同参与者。SM100 与 GeForce SM120 的编译目标和指令支持须分别检查。

<a id="detail-14"></a>

## SM100_MMA_F16BF16_SS 的 M/N/K 和数据源怎样读

以该单 CTA dense 形式为例，M=64 可取 N 的 8 倍数，M=128 取 16 的倍数，N≤256，K=16。分别核指令描述和 A/B 的 shared descriptor。F16BF16 标记输入类别，SS 表示 A/B 均为 SMEM，TS 改变 A。ThrID 表示 atom 的 CTA 参与者，其含义不同于每 lane 的内存读出分布。

<a id="detail-15"></a>

## 何时从 CTA 级 MMA 切回 warp 级 tcgen05.ld

取得 MMA 完成通知后，再由整个 warp 一致执行 `tcgen05.ld`，按指令行数与位宽从本 warp 可达的数据路径将结果读入寄存器，并遵守 `ld` 完成协议。注意三类传输指令方向各异：`tcgen05.cp` 为 SMEM→TMEM，`tcgen05.st` 为寄存器→TMEM，`tcgen05.ld` 才是 TMEM→寄存器；一个 warp 对应 32 条数据路径不代表单条指令必读满 32 个完整行。

<a id="detail-16"></a>

## 简单 UMMA GEMM 第一个 K-block 为什么用 ScaleOut::Zero

示例先取 CTA 局部 tile 与 MMA 分片、以相容 swizzle 载入 SMEM，再由 `make_fragment` 构造描述符（TMEM 指针 stride 中的 `65536` 对应地址行域）。首 K-block 用 `ScaleOut::Zero` 覆盖旧内容，后续 K-block 再切换为累加模式，发起后经 mbarrier 通知读方。单 SM、`1×1×1` cluster 示例不能推导出双 CTA 或低精度支持。

<a id="detail-17"></a>

## 同一 TMEM 能存几个 128×256 的 FP32 accumulator

单片 `128×256×4 B = 128 KiB`，在 `256 KiB`（512 列）TMEM 中紧凑放置两片即占满；若再存 scale 或其他累加器须重算列预算。TMEM 并非仅由 MMA 访问，epilogue 发布与归还仍要严守完成顺序（见上文分配与释放配对），且迁到 TMEM 不等于一律省去 50% 寄存器——寄存器仍需承载地址、类型转换与读出片段。并发上限受多种资源共同制约：例中 H100 按 `174 regs × 128 = 22,272` 得 `floor(65536/22272) = 2`；另一 SM100 例按 `29 regs × 256 = 7,424` 寄存器上可放 8 CTA，但每 CTA 需 256 列 TMEM，512 列仍只容 2 份（实际还受 shared、cluster 与分配粒度限制）。旧文 `4/30/200 cycles` 仅作粗估，未附采样。

<a id="detail-18"></a>

## AB 的 shared 环与 D 的 TMEM 双缓冲为何要分配不同 state

A/B 充填与 MMA 的消费保护 shared 库存；MMA 与 epilogue 保护 TMEM 的结果列。两条环可能级数不同，必须各自推进 index/phase，并等本缓冲最后的 reader。该示例让输出从 TMEM 经寄存器做转换、按需要经 shared TMA 写出，不能把跨阶段 overlap 理解成同时覆盖同一 tile。Hopper 累加器多占寄存器，SM100 epilogue 的显式 load 也会形成带宽/寄存器压力。

<a id="detail-19"></a>

## WGMMA 到 tcgen05 的迁移需要重做哪四种映射

核该 MMA 变体是 SS、RS 还是 TS；只有描述符输入才可省掉相应寄存器 load。再核 cluster 1CTA/2CTA、shared major 与 swizzle、TMEM 的 accumulator 地址和读出线程到输出的映射；最后把 WGMMA commit/wait 更换为所选 UMMA 的完成通知。2CTA 协作需要匹配的 cluster/peer mask；每 SM 的 TMA 并行不保证用户带宽翻倍。64 B→128 B swizzle 是该示例的布局选择，不能作为所有 Blackwell 操作数的迁移规则。

<a id="detail-20"></a>

## 手写 PTX 与 CuTeDSL 伪码怎样落到同一可核验实现

示例从 MMA atom/SMEM descriptor、A/B copy atom 到 SMEM transaction barrier，取合适发起者提交 tcgen05 并在读出前等完成。DSL wrapper 名或字符串可生成 IR；要核最终目标靠编译命令、PTX/cubin 及 disassembly。旧教程“98% cuBLAS”是对某形状的记载，未随这段提供设备结果。

<a id="detail-21"></a>

## GB202、GB100、B200 和 B300 分别能从哪种证据判断兼容性

GB202 的图形 SM 整数/浮点通道描述不能推出数据中心 SM100 的 TC/TMEM；B200 的双 die、NV-HBI 与 L2 亦不能替代设备报告或具体 SKU 的规格。普通目标、family f 和 specific a 的 PTX/cubin 兼容条件不同，带架构专属 MMA 不能用“下一代一定可运行”概括。区分 GB100 架构、产品名和 CTA pair 的协作范围。

<a id="detail-22"></a>

## preferred cluster 与 CLC 在何时决定工作归属

preferred/fallback 给运行时两套合法 cluster 形状，按资源和实际 launch 选用，大小必须符合该设备、函数、非便携 opt-in 与 fallback 的约束；“SM90A 一律 16”不是可移植规则。CLC 取消尚未开始的工作并返回坐标，不能把正在其他 SM 执行的 tile 搬走。有效回复后再迭代，静态 Hopper 持久方案则预先确定步长。cluster size 4 与 18 个可用 SM 的旧图每 GPC 只能先排 16 个，剩 2 个；这是资源量化示例，不是每个设备必然出现的尾波。

<a id="detail-23"></a>

## 哪些 TMEM 操作须整个 warp，哪些只需 elected 发起者

按参与粒度分三类：`tcgen05.mma` 可由单个 elected 线程发起；`tcgen05.ld`/`st` 须整个 warp 一致执行；`alloc`/`dealloc` 由所需参与 warp 协作执行（2CTA 时两 CTA 按同一 group 协作，分配列数与释放配对见[上文](#detail-8)）。

<a id="detail-24"></a>

## 怎样从 tcgen05.ld/st/cp 的形状还原线程数据和复制方向

`warp_idx % 4` 决定该 warp 对应哪组 32 条 TMEM 数据路径；各形状的 repeat 上限见[首节表格](#register-count)（具体以所选指令为准）。`.pack` load 把两个 16b 分量合入一个 32b 寄存器，`.unpack` store 做逆操作；`tcgen05.cp` 负责 SMEM→TMEM（含窄格式展开），其 `.32x128b`、`.64x128b`、`.128x128b` 的形状与多播掩码不可互换，`ld` 与 `st` 各自配独立的 wait。

<a id="detail-25"></a>

## 同一组 A/B/C 指针能调用所有 tcgen05.mma kind 吗

.kind::f16、tf32、i8、f8f6f4 与 block-scaled mxf8f6f4/mxf4/mxf4nvf4 各有独立 dtype、K、形状、scale 与对齐条件。普通 FP16 单 CTA 的 M=64 时 N 按 8 增长，M=128 按 16，N≤256；2CTA 与权重驻留变体另核。非块缩放 f8f6f4 的 dense K=32 与专用 mxf4 K=64/96 不能混认。SS/TS 的 A 来源及 D 输入使能也会改变指令。共享 stride/major/swizzle 必须能编码为描述符。

<a id="detail-26"></a>

## collector 的 fill/use/lastuse 与 block scale 是否共用同一份状态

collector buffer 复用一种操作数，fill 载入、use 继续复用、lastuse 最后使用、discard 丢弃；这些修饰依对应 ws/collector 指令合法形式。block scale 另由 A/B 的 scale 地址提供分组比例，正确等式是 D←(scaled A)·(scaled B)+旧 D（若启用），不能把 D 再加两次。稀疏还需独立 metadata。跨线程时按数据流使用 mbarrier/同步前后 fence，TMEM ld/st 的本线程等待不能代 MMA 完成。

<a id="detail-27"></a>

## 多播 A、B 的线程块与发起 pair-MMA 的 CTA 是同一集合吗

2D 输出 cluster 中沿 N 的 CTA 可复用 A，沿 M 的 CTA 可复用 B。按 cluster layout 和实际 rank 生成相应 multicast mask，期望字节需与每个 barrier 真实收到的事务对应。若为 2CTA，区分 pair 的两个 CTA、行/列多播接收者和 MMA leader；一组 CTA 可能参与拷贝而不独自发 MMA。例的数据流是 GMEM→SMEM→MMA/TMEM→寄存器→epilogue/GMEM。

<a id="detail-28"></a>

## 2CTA 的 bit 0、leader 与完成通知怎样核对

在该 CUTLASS cluster layout 中 rank^1 是 peer，偶数 rank 为 leader，前提是实际 cluster 按要求沿 M 成对。AtomThrID 的 size 2 用 tiled_divide 产生 (v,m,n,k)，256×256 例沿 M 平分输出。leader 对 pair 提交 cta_group::2，完成需使两个 CTA 对应的 barrier 都获得正确通知；A/B 的多播和 peer mask 是三个不同用途。相同 FLOP 下只对能共享的输入减少流量，不能把总算术强度无条件翻倍。

<a id="detail-29"></a>

## 16 个 FP4 或 FP6 进入 SMEM 后占什么空间

GMEM 中 16×4 bit=8 B，16×6 bit=12 B。16U4_ALIGN16B / 16U6_ALIGN16B 的 shared 目标段为 16 B，分别填 8 B/4 B；随后 UTCCP 可按目标宽度展开进 TMEM。packed、padded 和 unpacked 是不同表示。受这些特殊 tensor-map 形式约束时，以固定 driver 文档、基址/外维 stride 和连续维长度的 builder 实检为准，不能以 16 B 对齐泛化所有格式。该示例列基址 32 B、连续维为 128 的倍数、interleave 与 swizzle，两个修饰字段不能混用。

<a id="type-selections"></a>

## TMEM 的 STORE 从哪个 LOAD 取得参考布局

用 STORE 或 LOAD 的全名检索。表中两个展开式分别是寄存器侧与 TMEM 侧的 (thread,bit) 布局，按位计；_16b 变体还需用各自的 ValID 解释打包。 例如 16dp128b1x 的 LOAD 源为 `Layout<Shape<_32,_2048>,Stride<_0,_1>>`，目的为 `Layout<Shape<Shape<_4,_8>,Shape<_32,_2>>,Stride<Stride<_32,_128>,Stride<_1,_1024>>>`，其 RefLayout 取 SrcLayout。反向 STORE 交换这两个布局，RefLayout 引用配对 LOAD 的 RefLayout。74 对均核得这种关系。LOAD_STAT 两个专用读形态没有这张表中的配对 STORE，另一个拷贝族 SM100_UTCCP_128dp256bit_1cta 以 DstLayout 为参考。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60009-type-selections.tsv)

## 相关条目

[TMEM 分配、读写、提交与完成](../ptx/E80007-tensor-memory-allocation-and-completion.md) · [Blackwell MMA 的 tile 和数据来源](E60006-blackwell-mma-shapes-and-source.md)
