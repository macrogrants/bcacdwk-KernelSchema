# CuTe DSL

[编程目录](../README.md) › [cute-dsl](README.md)

查 Python 侧 CuTe DSL 的数值参考、view 映射、JIT/FFI 边界、异步流水与具体算子（C++ 模板规则另见 [cute-cpp](../cute-cpp/README.md)）。各条目明确编译目标与操作数；同号 `*-predicates.tsv` 按操作名查静态入口与拒绝条件。

[独立参考、view、数值与 JIT](#reference) · [copy、warp、MMA 与环形流水](#pipeline) · [attention、状态、归约与 SM120](#operators)

<a id="reference"></a>

## 独立参考、view、数值与 JIT

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E70001 CuTe DSL 的 blockscaled GEMM 怎么建独立数值参考？](E70001-blockscaled-gemm-reference.md) | CUTLASS DSL 4.4.0 默认纯 `A×Bᵀ`；区分原示例逻辑值参考与实际 payload/scale 解码复算。[目标编译与离线边界](E70001-blockscaled-gemm-reference.md#compile-target)。 |
| [E70002 domain_offset 或 group_modes 后，view 与实际存储怎样对应？](E70002-layout-transforms-and-storage.md) | 按 shape/stride、cosize、recast 位宽及对齐追踪 GMEM/SMEM/RMEM 地址。[动态 M/N 尾块如何把坐标变成实际搬运谓词？](E70003-async-copy-and-pipeline-completion.md#predicated-tail)。 |
| [E70002 表 · view 与分区准入](E70002-predicates.tsv) | 14 行。按 `copy_partition_S_vec` 等具名操作查 rank、stride、`cta_group`、`lanes` 与 `dtype.width` 入口条件。 |
| [E70006 成对 FMA、exp2 与 BF16 recast 在哪个精度下生效？](E70006-packed-math-and-scaling.md) | 两个 FP32 lane、softmax 自然分数与 `log2(e)` 换底，逐项核对 scale 位置。 |
| [E70007 何时要生成新的 JIT 特化，哪些输入只在 FFI 调用时生效？](E70007-jit-targets-and-ffi-inputs.md) | 按 target、静态 `head_dim`、shape/stride/dtype、对齐与当前 stream 区分编译键和 DLPack 缓冲。[完整冒号与 `::1`](E70007-jit-targets-and-ffi-inputs.md#slice-canonicalization) · [packed FP4x2 与 14 B 地址算例](E70007-jit-targets-and-ffi-inputs.md#packed-ffi-and-alignment) · [各固定版的 producer 调用与异常重试](E70007-jit-targets-and-ffi-inputs.md#dlpack-version-matrix)。 |
| [E70007 表 · JIT 与模板输入条件](E70007-predicates.tsv) | 97 行。按 `_canonicalize_cute_tensor_index` 查 slice/ellipsis 的展开与拒绝，或按 `BoundMMA.clone_frag_A`、`bitonic_merge` 查静态形状。 |
| [E70011 怎样选数值容差、计时 event 与打印坐标？](E70011-test-oracles-and-instrumentation.md) | 按实际输出、reference dtype、atol/rtol、stream 与 warmup，限定单个 CTA/warp/lane 核对映射。 |

<a id="pipeline"></a>

## copy、warp、MMA 与环形流水

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E70003 TMA、普通异步 copy、TMEM 读写分别等哪个完成事件？](E70003-async-copy-and-pipeline-completion.md) | 按源/目的、参与者、字节数、stage 与 phase 对照 mbarrier、commit/wait group 和 epilogue store。[动态 M 尾块、N 边界的 predication、清零与写回](E70003-async-copy-and-pipeline-completion.md#predicated-tail) · [2CTA 的 N 布局、FP6 宽度与跨版本参数](E70003-async-copy-and-pipeline-completion.md#epi-width-and-stride)。 |
| [E70003 表 · 异步 copy 与 TMA 准入](E70003-predicates.tsv) | 10 行。按 CTA 映射、`internal_type`、`cols` 与 `k_inst` 查 TMA atom 条件。 |
| [E70004 warp mask 或 warpgroup barrier 要求谁到齐？](E70004-warp-groups-and-register-limits.md) | SM90/100/120 上按 lane、warp、CTA 选参与集合，核对 `elect_one`、shuffle 与 `setmaxnreg`。 |
| [E70005 从 DSL 的 mma atom 怎么找到源操作数与可读的 accumulator？](E70005-mma-data-paths-and-accumulation.md) | 给 SM90a SS/RS 或 SM100 SS/TS、dtype、major 和 CTA group，查 `partition_A/B` 与 fragment。 |
| [E70005 表 · MMA 形状与数据源准入](E70005-predicates.tsv) | 11 行。按 `make_tiled_mma_for_arch` 的 `arch.major` 查 CTA group 与 source 允许组合。 |
| [E70013 环形流水绕回同一个 slot 后怎样选 phase？](E70013-warp-specialized-pipeline-stages.md) | SM90/100/103 对照 acquire/commit、wait/release，给定 stage 数 `R` 追到各 warp 交接点；另含 DSL 坐标/布局原语与 QuACK GEMM 调度及 epilogue 分界。 |

<a id="operators"></a>

## attention、状态、归约与 SM120

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E70008 paged attention 的 prefill、decode 或反向怎样验证 Q/K/V？](E70008-paged-attention-forward-and-backward.md) | HND 页表、`cu_seqlens_q`、Q/KV 头数和 causal；`SQ=1` 的 decode 另核 `seq_lens` 与两侧 scale。[FlashAttention backward 稀疏 Q=160/256、独立 `block_sparse_tensors_bwd`、2CTA 开关与补齐 SK](E70008-paged-attention-forward-and-backward.md#sm103-backward-sparse) · [SM90 tile 与 head dim](E70008-paged-attention-forward-and-backward.md#sm90-backward-shapes)。 |
| [E70009 GDN 状态与 QSA 稀疏索引怎样过尾块？](E70009-recurrent-and-sparse-operators.md) | GDN 以 `T=64`、128 对照 `static_tma_full_chunks`，核对 `final_state`、有效 token 与补齐区。 |
| [E70010 weighted cross entropy 遇到 ignore_index 时分母怎么算？](E70010-normalization-and-reduction-operators.md) | 两行 `logits=(0,ln3)`、类权重 `(1,3)`；另查 RMSNorm、softmax 与 top-k 的 mask 与 tie-break。[QuACK 图中的双分母与反向差值计时](E70010-normalization-and-reduction-operators.md#rmsnorm-timing-windows)。 |
| [E70010 表 · 归约入口条件](E70010-predicates.tsv) | 20 行。按 CrossEntropy 前后向操作名查 `mdX` 元素类型、rank 与拒绝条件。 |
| [E70010 表 · BF16 RMSNorm 的双分母](E70010-rmsnorm-speedup.tsv) | 41 个 B、序列长、方向组合，`hidden=4096`。 |
| [E70012 SM120 改 state layout 或 scale 打包会怎样改变供数？](E70012-sm120-state-layout-and-copy-limits.md) | 用 K-last、V-last 对照下一步读回，核对 copy 对齐、register/stage 预算及 TMA 代价。 |
