# E80007　TMEM 分配、读写、提交与完成

按 CTA group 协议分配 TMEM，各参与者从指定 shared 地址取得分配结果，使用者遵守线程角色与所需对齐。tcgen05.mma 异步写 accumulator；commit 到 mbarrier，再等对应 phase 后才能读结果。tcgen05.ld/st 对应 wait::ld/st，地址复用不能提早到指令刚发出。

适用条件为 PTX，Blackwell 按 CTA group、shape、重复数、scope 分别处理。

<a id="contract"></a>

## 输入和验证

释放前确认所有有效消费者、异步读取和写入已经完成，用分配时同组和列数执行 dealloc，再按协议交还 allocation permit。双 CTA 路径还需双方成对参与，不能拿单 CTA 的 barrier/释放位置直接套用。

<a id="two-cta-lifecycle"></a>

## 释放 TMEM 要等到什么时候

规范要求双 CTA 两侧各由一整 warp 参与，分配列数在 `[32, 512]` 且为 2 的幂，两侧须先完成使用与 cluster 同步后再释放；仓内尚缺双 CTA 实机的地址分配与时序实测。`relinquish` 只交还后续申请权，单独调用不等于已释放 TMEM 数据。

<a id="detail-3"></a>

## TMEM load-reduce 如何同时取得普通输出和 row extremum

固定 CCCL 头中的 `.32x32b.x2` 形式返回两个普通数据寄存器和 1 个归约结果（`.min` 或 `.max`）；FP32 的 `.abs`/`.NaN` 与 `u32`/`s32` 整数形式各有附加约束，`.16x32bx2` 另有 half-split offset。源码声明中的 `shape3` 对应 `.32x32b`、`shape4` 对应 `.16x32bx2`，模板参数 `num`/`redOp` 须代入具体拼写后才可汇编。

在 CUDA 13.1 下将 `.f32.max` 与 `.u32.min` 两种形式的结果写回 global（防止被 DCE 删除），分别在 6 个目标上共做 12 次汇编测试：仅 `sm_103f` 与 `sm_103a` 通过并产出 4 份 cubin（降级为 `LDTM.STAT` 系指令），`sm_90a`/`sm_100a`/`sm_103`/`sm_120a` 均拒绝。该指令可用于分块量化求极值，但既未证明市场宣传的“新 attention 指令”即指它，也未覆盖 `sm_101` 类目标，尚无 B300 板级延迟或量化实测。

<a id="tmem"></a>

## tcgen05.ld/st/cp 的方向怎样从操作数辨认

ld 把 TMEM 数据送入 warp 寄存器，st 反向写 TMEM，cp 按共享描述符向 TMEM 搬运。访问形状与 .xR 给出参与 datapath、模式宽度和重复数，pack::16b/unpack::16b 改变 16 位元素装字。独立 wait::ld、wait::st 管各自的读写，MMA 的完成可通过 commit 关联到 mbarrier；group::1/2 的发起、分配与释放参与者有自己的要求。MMA 的 kind、idesc 和 A 来自 shared 或 TMEM 会改变合法变体，不能从同样的助记符补造实际精度。[TMEM 传输的寄存器字数](../cute-cpp/E60009-tmem-transfer-register-width.md)

<a id="x8-fragment"></a>

## `.32x32b.x8` 的线程、寄存器和 TMEM 列怎样对应？

TMEM 地址是一个 b32，高 16 位给 TMEM lane，低 16 位给列。一个 warpgroup 的四个 warp 能访问 CTA 分得的列；warp 编号模 4 等于 0、1、2、3 时，各自可访问的 TMEM lane 为 0–31、32–63、64–95、96–127。一条 `.sync.aligned` 的 ld/st 要由 warp 的线程一致执行并传相同基址。ld 后在使用寄存器前执行 `tcgen05.wait::ld.sync.aligned`，st 的完成用 `wait::st`。生产方异步 MMA 向 D 写入时，消费者需先等对应 commit/mbarrier 并执行适用的 fence，再发 ld。[地址与访问限制](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-tensor-memory-ld-st-access-restrictions) · [读写完成等待](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-wait)

取一块按整行布局的 128×128 个 b32，首列为 c0。令 w 为 warp 编号模 4，线程 t=0…31。以下每个寄存器都是 b32，step 是调用者沿列的循环下标。

| warp 中执行的操作 | 统一传入的行与基列 C | 线程 t 的第 j 个字，j=0…7 |
| --- | --- | --- |
| `tcgen05.ld.sync.aligned.32x32b.x8.b32` | 行 32w，C=c0+8×step | r[j] ← TMEM[32w+t, C+j]。普通 st 按相同位置将寄存器写回。一次 warp 读的寄存器载荷为 32×8×4=1,024 B。 |
| 同形状 ld 加 `.pack::16b` | 行 32w，连续无重叠读取时 C=c0+16×step | 同一行相邻的 C+2j 与 C+2j+1 两列各提供一个 16 位分量，合成 r[j]，每线程仍占八字。pack 做位组合；从 FP32 转为 FP16 的数值舍入需要另外的转换。 |
| 同形状 st 加 `.unpack::16b` | 与 pack 对应 | 将 r[j] 中两个 16 位分量分写到这对相邻列。不应从分写的分量推定其余位已初始化。 |

例如 c0=0、w=2、t=5、step=2。普通 ld 的统一地址是 `(64 << 16) | 16 = 0x00400010`，r0…r7 取行 69 的列 16…23，r3 对应列 19。pack 的第 2 步从列 32 开始，r3 取 38、39。128 列需普通 x8 共 16 步，pack 共 8 步；若 pack 沿用 8 的步长，前 8 步只覆盖 0…71 列，漏掉最后 56 列。量化后逐字节写出时还须单独算 global 地址。[逐坐标可执行例](../../examples/layout/README.md#tmem-x8) · [量化写回的行距与 sector](../../microbench/nvidia/b300/arithmetic/E20014-packed-conversion-rounding-and-control.md#row-major-quant-writeback)

`tcgen05.mma` 的 TS 形式以 TMEM 地址读取 M×K 的 A，SS 形式以 shared 描述符读取 A，B 的 K×N 来自 shared 描述符，D 的 M×N 位于 TMEM。已有合规布局的 A 时可直接传地址；若 A 是线程寄存器的计算结果，先依 A 的布局用 st 放进 TMEM 并完成生产者协议。读回 D 时的矩阵行映射不能直接当作 A 的描述符。[MMA 操作数与 D 输入谓词](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma)

<a id="layout-f"></a>

### M64 的哪 16 个 TMEM lane 装有结果？

Layout F 对应 M=64、CTA group ::1、无 .ws。每个 warp 的 32 个物理 TMEM lane 容纳 16 个逻辑行，可按 0 或 16 对齐，A、D 和适用的稀疏元数据使用相同的 lane 对齐。逻辑行 m=16w+i（0≤i<16）映到 TMEM lane 32w+alignment+i。例如 w=2、m=37 时，alignment=0 落在 69，alignment=16 落在 85。M64 带 .ws 另查 Layout E。在 B300 的一次 M64 MMA 实验中，研究者用行标记辨认输出 D，按 .32x32b 读回时线程 0…15 得到有效行，16…31 得到零。这个零值来自该次输入与读回，换上半对齐后有效线程也会改变；aligned 指令仍由完整 warp 参与。[布局适用条件](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-data-path-layout-organization) · [Layout F 的逻辑行与地址](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-data-path-layout-f) · [B300 的行标记实测](../../microbench/nvidia/b300/tensor/E20006-tensor-memory-load-store-and-wait.md#tcgen05-ld-operands-and-participants)

<a id="x8-versions"></a>

### 四版规范的图和寄存器数在哪一处？

| CUDA 归档 / PTX ISA | .32x32b fragment 图 | pack/unpack 图 | Layout F 逻辑行 / 地址图 | ld / st 的寄存器数量表 |
| --- | --- | --- | --- | --- |
| [12.8.0 / 8.7](https://docs.nvidia.com/cuda/archive/12.8.0/parallel-thread-execution/index.html#tcgen05-mma-fragment-3232b) | 182 | 187 | 209 / 210 | 46 / 47 |
| [12.9.1 / 8.8](https://docs.nvidia.com/cuda/archive/12.9.1/parallel-thread-execution/index.html#tcgen05-mma-fragment-3232b) | 183 | 193 | 215 / 216 | 48 / 49 |
| [13.1.1 / 9.1](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-mma-fragment-3232b) | 183 | 193 | 215 / 216 | 49 / 50 |
| [13.2.1 / 9.2](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-mma-fragment-3232b) | 183 | 193 | 215 / 216 | 49 / 50 |

PTX 记载基础 ld/st 于 8.6 引入，8.8 起记载 sm_100f 同族目标，9.2 的目标表将 sm_103f 列在 sm_10x family。本地静态例以 PTX 9.1、ptxas 13.1.115（build 37061995）组装。同样的八个 b32 数据寄存器在 sm_103a、sm_103f 都生成 `LDTM.x8 / STTM.x8`，pack/unpack 生成 `LDTM.x8.PACK16BIT / STTM.x8.EXPAND16BIT`。仅改为七个数据寄存器，两目标均在 ld 的参数 0、st 的参数 1 报向量大小错误。保留八个字改为基础 sm_103，也在该版被拒。这些结果可在无 GPU 的主机复编。[本地 PTX 与目标/寄存器反例](../../examples/disassembly/README.md#tmem-x8-build) · [PTX ld 的 .num 表](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-ld) · [pack/unpack 图](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#tcgen05-ld-st-pack-unpack) · [PTX 目标表](https://docs.nvidia.com/cuda/archive/13.2.1/parallel-thread-execution/index.html#ptx-module-directives-target)

<a id="detail-5"></a>

## tcgen05.commit 是否可以仿照 WGMMA 只写 CTA group

不能。SM100 的 `tcgen05.mma` 由单个 elected thread 为 1CTA 或已配对的 2CTA 发起，累加结果写入 TMEM；配套 `commit` 须写明实际的 `mbarrier` 完成形式与地址（旧伪码仅写 `tcgen05.commit.cta_group::1` 在汇编测试中被拒）。`tcgen05.wait::ld.sync.aligned` 只等待当前线程的 TMEM load，不能当作 MMA 完成通知。分配列数与 shared 返回槽、ld/st 数据组织及释放顺序均须成套核对。

<a id="enum-operands"></a>

## 包装器接受的操作数枚举

按 [具名 wrapper、参数与允许值](E80007-wrapper-enums.tsv) 同时匹配函数名和 argument。只有该特化接受的值才可代入；例如目的空间、CTA group、kind 或 scope 是各自独立的约束。这里的 C++ 枚举集合不代替对应目标 ptxas 对整条指令的检查。

## 相关条目

[TMEM 传输形状和寄存器宽度](../cute-cpp/E60009-tmem-transfer-register-width.md) · [mbarrier、fence、atom 和 cluster 同步](E80004-barriers-fences-and-memory-orders.md)
