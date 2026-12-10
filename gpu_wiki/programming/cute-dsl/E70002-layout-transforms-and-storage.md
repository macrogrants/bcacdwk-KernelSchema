# E70002　CuTe DSL 的 view、形状和存储空间

CuTe DSL 的 tensor view 是数据引擎与 layout 的配对。make_layout、domain_offset、slice、group_modes 重排逻辑坐标或改变起点，不会自动在 GMEM/SMEM/RMEM 之间搬运。保留底层存储直到 consumer 完成，recast 另检起点对齐、位宽与跨度。

适用条件为 CuTe DSL，CuTe DSL 固定调用；区分编译期逻辑形状和真实数据搬运。若问题是运行时 M/N 尾块会读写哪些元素，从分区坐标继续查[实际 copy 的边界谓词、填零与输出](E70003-async-copy-and-pipeline-completion.md#predicated-tail)。

<a id="contract"></a>

## 输入和验证

例如 shape=(2,3)、stride=(1,4)，取列 2 时起点增 8、两个元素连续。整块视图有六个逻辑元素，占到元素偏移 9。以 size 分配或用紧密拷贝替代实际索引会读错。

在 QuACK 的索引补丁下，`A[:]` 保留整模，`A[0:2]` 与 `A[::1]` 都触发 ValueError。嵌套 shape 须逐层展开省略号。[坐标表与可运行反例](E70007-jit-targets-and-ffi-inputs.md#slice-canonicalization)

<a id="shape-stride"></a>

## 同一组逻辑坐标怎样得到不同地址

`make_layout` 显式给定 shape 和 stride，`make_ordered_layout` 按 mode 的 major 顺序生成紧凑 stride；两者都须分别核对逻辑元素数与最大地址跨度。

<a id="detail-3"></a>

同为 `shape=(2,3)`（6 个逻辑元素），`stride=(1,2)` 时坐标 `(1,2)` 偏移为 5，`stride=(1,4)` 时为 9。

<a id="view"></a>

## 构造视图会不会复制数据

不会。指针或 iterator 提供底层存储，layout 只做地址变换，切换 view 仍读写同一存储；若改变元素类型（如 `recast`），须同时核对起点对齐、位宽与跨度。

<a id="detail-5"></a>

验证时可用两种 stride 的视图写同一底层缓冲，对照 `(1,2)` 的偏移与实际改动的单元。

<a id="tile-view"></a>

## 如何把工作 tile 映到原张量

先用 tiler 把源 layout 分解为 tile 内坐标与外部 tile 坐标，再由 `local_tile` 选中工作 tile。不同 divide 变体生成的 mode 分组不同，后续 selector 须与该 rank 配套。

<a id="detail-7"></a>

例如一维长度 130 按 64 分块，末块仅 2 个有效坐标；thread 分区与视图构造都不会替最终 load/store 自动屏蔽其余 62 项。

<a id="size-span"></a>

## 分配按元素数、地址跨度还是字节

按 `cosize` 确定像空间的元素跨度（而非逻辑元素数 `size`），再结合元素位宽与实际格式的打包规则换算存储字节。

<a id="detail-9"></a>

以上文 `shape=(2,3)`、`stride=(1,4)` 为例，`size=6` 而 `cosize=10`；按 BF16 裸元素覆盖完整跨度需 `20 B`。

<a id="tensor-rmem"></a>

## 什么时候创建线程私有的 fragment

需要线程私有的寄存器工作区（如 MMA 累加器或中间归约缓冲）时，按线程分区后的 shape、dtype 与访问布局创建 register fragment。它不共享源张量存储，必须显式 load/copy 或初始化。

<a id="detail-11"></a>

例如用 half 输入构造 FP32 累加 fragment 时，需保持每线程坐标映射一致，并先清零或初始化再发起 MMA。

<a id="layout-modes"></a>

## 如何区分变换后的 mode 与坐标

切片与 `select` 保留或重排指定 mode，`group_modes` 合并嵌套层级，`coalesce` 仅在相邻 stride 连续相容时压缩 mode，`composition` 则把内映射结果交给外映射；变换前后须用同一组坐标核对 rank 与偏移。

<a id="detail-13"></a>

例如 `(2,3):(1,2)` 可 `coalesce` 成长度 6 的单 mode，而 `(2,3):(1,4)` 存在空洞则无法合并。

<a id="kda-retiling"></a>

## 局部名称 A_tiled_copy 能证明它按 MMA 的 A 坐标排列吗

不能凭变量名判断。cuLA 该版 SM100 KDA WIP 源码中，`A_tiled_copy`、`C_tiled_copy` 通过 `make_tiled_copy_B` 对齐 B 分片，`D_tiled_copy` 用 `make_tiled_copy_A`，输出则用 `make_tiled_copy_C`。核对实际读写区域时，必须从定义追到所选 tiled MMA、转置 atom、thread slice 与 `partition_S/D`。其半尺寸路径把逻辑 K 从 128 拆为 64，寄存器分片由 `16×8×16` warp MMA 组织；源码里三组不同命名的 copy 也不等于三次独立访存限制。此处仅记录源码分工，不将 WIP 变体当作已验证的产线性能。

<a id="layout"></a>

## Python view 如何约束底层数据

须按 Python 函数的实际 Tensor/layout、dtype、stride 与 A/B/C 角色核对物理偏移。在 SM120 多 tile 示例中，`recast` 视图必须放在动态循环内以跟随当前 stage 指针；首 tile 通过后仍须测后续 tile 与输出 state。

<a id="detail-16"></a>

## 形状和 stride 的嵌套结构必须一致

显式传入 `stride` 时，其嵌套结构必须与 `shape` 匹配：例如 `shape=((2,2),3)` 不能直接配扁平 `stride=(1,4)`，会在构建前被拒；省略 `stride` 时由 `shape` 生成标准紧凑布局。

<a id="detail-17"></a>

| 调用函数 | 局部表达式 | 随后的用途 |
| --- | --- | --- |
| GemmGatedMixin.epi_visit_subtile | `cute.make_layout(2)` | `cute.flat_divide(tRS_rD, cute.make_layout(2))` |
| Sm103BlockScaledPersistentDenseGemmKernel.make_desc_and_call_mma | `cute.make_layout(1, stride=0)` | `a_tensor = cute.make_tensor(a_desc, view_layout)` |
| MatrixInverse64x64.load_row_mat8x8 | `cute.make_layout(8)` | `cute.make_rmem_tensor(cute.make_layout(8), mat.element_type)` |

<a id="detail-18"></a>

## make_rmem_tensor 继承了什么，又需要单独初始化什么

`make_rmem_tensor` 仅按传入的 `Numeric` dtype 与 layout/shape 为当前线程分配 rmem tensor（传 shape 时先建布局），不会从同形状源拷贝数据。例如 `make_rmem_tensor((4,), Float32)` 只分配 4 个 FP32 槽，归约前仍须显式写初值；布尔 dtype 底层按 `i8` 分配，最终每线程寄存器占用以编译器资源报告为准。

<a id="detail-19"></a>

| 调用函数 | 局部表达式 | 随后的用途 |
| --- | --- | --- |
| scalar_to_ssa | `cute.make_rmem_tensor(1, dtype)` | `vec[0] = a` |
| relu2_16 | `cute.make_rmem_tensor((16,), Float32)` | `out[i] = v * v` |

<a id="detail-20"></a>

## 用 select 保留轴并交换顺序

对三元组 `(M,N,K)`，`select(..., mode=[2,0])` 得 `(K,M)`；下标 `[3]` 超出 `rank=3` 会被拒。tuple 分支直接按给定下标取项，Layout/ComposedLayout 分支交给对应 IR 操作；重排后后续 tile 与坐标须同步按新顺序配对。

<a id="detail-21"></a>

| 调用函数 | 局部表达式 | 随后的用途 |
| --- | --- | --- |
| GatedDeltaNetChunkedKernel.tma_qkv_warp | `cute.select(self.mma_tiler_qk, mode=[0, 2])` | `gK = cute.flat_divide(mK, qk_tile)` |
| dKGemmKernel.__call__ | `cute.select(dS.layout, [2, 1, 0])` | `cute.make_tensor(dS.iterator, cute.select(dS.layout, [2, 1, 0]))` |
| bmm | `cute.select(a.layout, mode=[1, 2, 0])` | `cute.make_tensor(a.iterator, cute.select(a.layout, mode=[1, 2, 0]))` |

<a id="quack-epilogue-compose"></a>

## 怎样把 bias、行/列向量与统计量组合进同一次 epilogue

各 epi op 描述实际输入/输出、广播维度、所需 shared/寄存器、是否需要额外 store 或 reduction。组合器按确定顺序构造 Params 和上下文，资源费用在同一 tile 汇总。向量广播的方向不能由相同长度猜测；选择实际元素类型、最终写回及是否发生激活/量化。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E70002-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。谓词中的变量沿用所列接口或特化的参数名。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

## 相关条目

[CuTe 逻辑坐标与地址跨度](../cute-cpp/E60002-tensor-layout-span-and-stride.md) · [布局组合、乘积与逻辑除法](../cute-cpp/E60019-layout-composition-and-logical-division.md)
