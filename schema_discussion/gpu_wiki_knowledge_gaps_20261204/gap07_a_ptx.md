# 从 TMEM 读出 .32x32b.x8 的行、列与寄存器

四套 NVIDIA 定版 PTX ISA 都实际取得正文、fragment 图、pack/unpack 图以及 Layout F 的逻辑行图和地址图。各版本图号见下表。这四幅图分别跨版逐字节同 SHA，图中的线程/寄存器、布局及箭头已复看。图号和寄存器表号需要随版本引用。[逐件 URL、字节数与 SHA](gap07_a_sources.tsv)

| CUDA 归档 / PTX ISA | .32x32b fragment 图 | pack 图；Layout F 逻辑行 / 地址图 | ld / st 寄存器表 |
| --- | ---: | --- | --- |
| [12.8.0 / 8.7](https://docs.nvidia.com/cuda/archive/12.8.0/parallel-thread-execution/index.html#tcgen05-mma-fragment-3232b) | 182 | 187；209 / 210 | 46 / 47 |
| [12.9.1 / 8.8](https://docs.nvidia.com/cuda/archive/12.9.1/parallel-thread-execution/index.html#tcgen05-mma-fragment-3232b) | 183 | 193；215 / 216 | 48 / 49 |
| [13.1.1 / 9.1](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-mma-fragment-3232b) | 183 | 193；215 / 216 | 49 / 50 |
| [13.2.1 / 9.2](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-mma-fragment-3232b) | 183 | 193；215 / 216 | 49 / 50 |

## 以 128 行、128 列的普通 32 位 tile 为例

TMEM 的 32 位地址中，高 16 位是 TMEM lane，低 16 位是 TMEM 列。一个 warpgroup 的四个 warp 都能访问分给本 CTA 的列，warp 编号模 4 为 0、1、2、3 时，其可访问 TMEM lane 分别为 0–31、32–63、64–95、96–127。一个 warp 中所有线程为同一条 ld/st 传相同基址，参与线程须一致执行，同步修饰符不代替异步完成等待。[PTX 9.2 地址](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tensor-memory-addressing) · [访问限制与同步约束](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-tensor-memory-ld-st-access-restrictions)

设四个 warp 各用自己 32 个 TMEM lane 的首行作基址，列从 `c0` 开始。下例的 step 是调用者沿 N 的循环下标，从 0 到 15。对无 pack 的 `tcgen05.ld.sync.aligned.32x32b.x8.b32`，warp 中线程 `t=0…31` 得到八个 b32。图中同一行依次写 Tt:r0、Tt:r1，.num 表把列方向重复展开到 x8，于是 `r[j] ← TMEM[32*w+t, c0+8*step+j]`，`j=0…7`。若逻辑 D 与这种整行布局相合，去掉 c0 后方可把坐标读作矩阵的 m、n。warp 的一次传送为 32 × 8 × 4 = 1024 个寄存器载荷字节，16 次扫过 128 列；四个 warp 联合扫到 128 × 128 个不同 b32。这里的 1024 是寄存器载荷大小。[fragment 图](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-mma-fragment-3232b) · [ld 的 .num 表与语义](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-ld)

取 c0=0，warp=2、t=5、step=2。统一传入的本次读基址为 `(64 << 16) | 16 = 0x00400010`，线程 5 的 TMEM 行为 69，r0…r7 来自 16…23 列，r3 来自列 19。若后续程序独立将元素量化成一个字节、按 128 字节行距写回、基址对齐 32 字节，则该线程的标量地址偏移为 69 × 128 + 19 = 8851 B，sector 编号为 276。warp0 的 t=0、1、31 对应 19、147、3987 B，即 sector 0、4、124；固定 j 的整条满 warp 标量写触及 32 个不同 sector。它们只计该地址集合，无法推出旧 kernel 的 global store 指令数、请求数、DRAM 字节或实测速率。[全量覆盖和示例的可执行算式](gap07_a_recompute.py)

## 改成 pack，或让 MMA 直接使用 A

| 操作 | 数据来源与去向 | 在 .32x32b.x8 下如何理解 |
| --- | --- | --- |
| 普通 `tcgen05.ld / st` | ld 从 TMEM 到线程寄存器；st 从线程寄存器到 TMEM | 每线程八个 b32，沿同一行的八列；st 把 r0…r7 按相应位置写回。 |
| `ld … .x8.pack::16b.b32` | 从相邻 TMEM 列各取一个 16 位分量，装入一个 32 位寄存器 | 对同一个地址基列 C，rj 取列 C+2j 与 C+2j+1，r0…r7 涉及 16 列。连续无重叠扫时下一步的 C 加 16。寄存器仍为八个 b32，没有把 FP32 转为 FP16 的数值舍入步骤。 |
| `st … .x8.unpack::16b.b32` | 把源寄存器的两个 16 位分量分送相邻 TMEM 列 | 对应上行的列对。例如 C=32、j=3，访问 38 与 39。根据图和正文仅使用选中的 16 位分量；不据此推定其它位的初始化值。 |
| `tcgen05.mma` | D 为 TMEM 中的 M×N；A 为 TMEM 中的 M×K（a-tmem）或 shared 中的 M×K（a-desc）；B 经 b-desc 取 K×N 的 shared 矩阵。用谓词控制是否读入原 D。 | 单线程即可发起集体计算。TS 已有合规 A 时 MMA 直接按地址读 TMEM；若生产者在寄存器算出数据，应按 A 需要的布局写入 TMEM。SS 采用 shared A 描述符。结果 D 的读回图不能当作全部 A 的内存组织。 |

ld/st 的 wait 按方向区分。每个执行线程的 `tcgen05.wait::ld.sync.aligned` 或 `wait::st.sync.aligned` 等待该线程此前相应操作完成。跨角色的 MMA 完成、内存可见性仍按对应 CTA 组、commit/mbarrier 和 fence/order 协议处理。PTX 将基础 ld/st 记为 8.6 引入，8.8 起注明 sm_100f 同族及以上；9.2 的 .target 表把 sm_100f、sm_103f 列在同一个 sm_10x family。局部编译验证使用本机 ptxas V13.1.115（build 37061995）、PTX 9.1，在 sm_103a 与 sm_103f 各编 plain 和 pack 往返，八个数据寄存器四次全部通过。反汇编分别为 LDTM.x8/STTM.x8、LDTM.x8.PACK16BIT/STTM.x8.EXPAND16BIT。每项改成七个寄存器的负对照均被 ld 的操作数 0 与 st 的操作数 1 以向量大小不符拒绝。此处没有设备执行。[pack 与 unpack 图](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-ld-st-pack-unpack) · [wait](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-wait) · [MMA 的操作数](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) · [.target](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#ptx-module-directives-target) · [本轮编译记录](gap07_a_builds.tsv)

## M=64 时读到的零来自哪一次

Layout F 的条件是 M=64、CTA group ::1、无 .ws；各 warp 负责 16 个逻辑行。官方允许该布局为每个 32 行块选择 TMEM lane alignment **0 或 16**。warp0 的逻辑 M0…15 可放在 TMEM lane 0…15 或 16…31，warp1 的 M16…31 可放在 32…47 或 48…63，warp2 与 warp3 同理。矩阵 A、D 与使用的稀疏元数据的 TMEM lane 对齐须一致。若 warp2 选择高半组，逻辑 m=32…47 占用 TMEM lane 80…95，例 m=37 对应 lane 85；若选低半组，同一逻辑 m 对应 lane 69。M=64 的 .ws 变体另用 Layout E。[PTX 9.2 Layout 总表](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-data-path-layout-organization) · [图 215 与 216](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-data-path-layout-f)

B300 的一次 F8− MMA 行标记探针在 M=64、Layout F 的 D 上使用 .32x32b，确实读到线程 lane 0…15 有效、16…31 为 0。规范规定的是可访问和被布局使用的行，未将该次未用半组的零规定为所有操作的读值。改变对齐、先前写入或所读的矩阵，需重新区分有效行与其余内容。不得把这项观察改成“硬件总屏蔽高 16 线程”，也不得据读出一半就让其余线程跳过 aligned 指令。[R06 原始出处登记，M063](gap06_b_receipts.tsv)
