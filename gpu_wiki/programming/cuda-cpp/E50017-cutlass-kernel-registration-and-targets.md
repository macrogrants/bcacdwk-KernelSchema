# E50017　CUTLASS 构建目标、候选与注册

生成器列出的候选还需经过 Toolkit/架构宏、模板特化、manifest 过滤、链接注册与运行时 can_implement。CUTLASS 的 SM103 config 要求非 Clang nvcc ≥12.9 且设备分支满足 __CUDA_ARCH__==1030；项目支持表对 B300 与 CUTLASS 3 另列 Toolkit 13.0。两者回答不同层的要求。

适用条件为 CUDA C++，CUTLASS 各版本；生成、静态实例化、注册、发射四步。

<a id="contract"></a>

## 输入和验证

验证自己实际选中的算子时，保留完整 operation 名、A/B/C/D 编码、tile 与 cluster 以及 `can_implement` 返回值，运行后核对同一次启动的函数名与反汇编。

<a id="decide-fixtures"></a>

## 哪些配置确实进入了这个测试驱动

按同一行读取 dtype、布局、CTA/warp/MMA tile、调度和实际测试调用。R/C 分别为 row-major/column-major，A、B、C 或 D 后逐项列出。

<a id="detail-3"></a>

## SM103 的生成枚举、C++ schedule 和名称后缀怎样对上

| Python 枚举键 | 映射字段与实际返回 |
| --- | --- |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103` | `KernelScheduleSuffixes` → `_o_vs16_ultra_1sm`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103DisablePrefetch` | `KernelScheduleSuffixes` → `_o_vs16_ultra_1sm_nopf`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch` |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized1SmVs16Sm103TmaPrefetch` | `KernelScheduleSuffixes` → `_o_vs16_ultra_1sm_tmapf`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch` |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103` | `KernelScheduleSuffixes` → `_o_vs32_ultra_1sm`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103DisablePrefetch` | `KernelScheduleSuffixes` → `_o_vs32_ultra_1sm_nopf`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch` |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized1SmVs32Sm103TmaPrefetch` | `KernelScheduleSuffixes` → `_o_vs32_ultra_1sm_tmapf`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch` |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103` | `KernelScheduleSuffixes` → `_o_vs16_ultra_2sm`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103DisablePrefetch` | `KernelScheduleSuffixes` → `_o_vs16_ultra_2sm_nopf`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch` |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized2SmVs16Sm103TmaPrefetch` | `KernelScheduleSuffixes` → `_o_vs16_ultra_2sm_tmapf`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch` |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103` | `KernelScheduleSuffixes` → `_o_vs32_ultra_2sm`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103DisablePrefetch` | `KernelScheduleSuffixes` → `_o_vs32_ultra_2sm_nopf`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch` |
| `KernelScheduleType.MxNvf4UltraTmaWarpSpecialized2SmVs32Sm103TmaPrefetch` | `KernelScheduleSuffixes` → `_o_vs32_ultra_2sm_tmapf`；`KernelScheduleTag` → `cutlass::gemm::KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs16Sm103` | `KernelScheduleSuffixes` → `_o_vs16_ultra_1sm`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs16Sm103DisablePrefetch` | `KernelScheduleSuffixes` → `_o_vs16_ultra_1sm_nopf`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs16Sm103TmaPrefetch` | `KernelScheduleSuffixes` → `_o_vs16_ultra_1sm_tmapf`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs32Sm103` | `KernelScheduleSuffixes` → `_o_vs32_ultra_1sm`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs32Sm103DisablePrefetch` | `KernelScheduleSuffixes` → `_o_vs32_ultra_1sm_nopf`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized1SmVs32Sm103TmaPrefetch` | `KernelScheduleSuffixes` → `_o_vs32_ultra_1sm_tmapf`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs16Sm103` | `KernelScheduleSuffixes` → `_o_vs16_ultra_2sm`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs16Sm103DisablePrefetch` | `KernelScheduleSuffixes` → `_o_vs16_ultra_2sm_nopf`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs16Sm103TmaPrefetch` | `KernelScheduleSuffixes` → `_o_vs16_ultra_2sm_tmapf`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs32Sm103` | `KernelScheduleSuffixes` → `_o_vs32_ultra_2sm`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs32Sm103DisablePrefetch` | `KernelScheduleSuffixes` → `_o_vs32_ultra_2sm_nopf`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch` |
| `KernelScheduleType.PtrArrayMxNvf4UltraTmaWarpSpecialized2SmVs32Sm103TmaPrefetch` | `KernelScheduleSuffixes` → `_o_vs32_ultra_2sm_tmapf`；`KernelScheduleTag` → `cutlass::gemm::KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch` |

<a id="preprocessor"></a>

## 宏的函数式拼写是不是一次运行时调用

例如 CCCL 的 _CCCL_CUDA_COMPILER(NVHPC) 检查编译器，Thrust 的 host/device detail-header 宏在 include 位置选择实现。命名空间前缀、宏实参和实际后端运行的证据要分开。

<a id="benchmark-registration"></a>

## 类型轴和计时区为什么要分开判断

NVBENCH_BENCH_TYPES 和 NVBENCH_TYPE_AXES 给出基准函数及类型组合。某一次计时是否包括初始化、存储查询或填充，要看实际 state.exec lambda 和 stream。仅注册某个 block 或 dtype 不证明测得速率。

<a id="inactive-builder"></a>

## 为什么同名 schedule 出现两次却只有一条生效

在有此旧注释的 SM90 builder 中，M==64 时选 PingPong、其余选 Cooperative 的 conditional_t 位于已被注释的备选实现。核对应修订注释结束后的实际 KernelWarpSpecializedSchedule 别名，不能把注释内两个分支作为已启用目标。

<a id="sm80-fp64-warp-count"></a>

## SM80 双精度 GEMM 怎样选 threadblock 和 warp tile

这条 `DefaultMmaCore` 特化的 A、B 均为 row-major 的 double，累加器为 double，操作类为 `OpClassTensorOp`。模板用 threadblock tile 的 M、N、K 分别除以 warp tile 的 M、N、K 得到 `WarpCount`，显式要求 M 与 N 各自整除，随后检查 `WarpCount::kCount > 1`。例如三个商都是 1 时，只有一个 warp，这一特化在编译时会拒绝；若三个商为 (2,1,1)，乘积 2 满足这一条。其他 tile 及操作数约束仍按所选实例检查。这个“至少两个 warp”只回答这里的 SM80 模板能否实例化。实机吞吐还须匹配具体 kernel 的测试。

<a id="sm90-ss-pipe"></a>

## SM90 array TMA/GMMA 的 A、B 可以有不同数量的 stage 吗

这个 `MainloopSm90ArrayTmaGmmaWarpSpecialized` 的 SS consumer 从共享内存取 A 和 B。原共享视图 `sA`、`sB` 的第 2 轴（从 0 起）是 PIPE，分区后的 `tCsA`、`tCsB` 把 PIPE 放在第 3 轴。第 516 行要求两个分区视图的 PIPE 长度相等，第 517–518 行分别要求原共享视图的 stage 数等于 `DispatchPolicy::Stages`。例如将 A 改为 3 个 stage、B 保留 2 个，分区视图也保留这个差异时，PIPE 等长断言会拒绝。若 A/B 都改 3 而 policy 仍为 2，需继续检查后两条断言。consumer 等就绪 barrier 后，用同一个 `read_stage` 索引两侧 fragment 并启动 GMMA，这说明为什么这里必须检查两路 stage 的对应关系。可按此修模板形状；改变深度后的速度需要在该 SM90 实现另测。

<a id="target-evidence"></a>

## 目标名来自注释、编译还是实际设备

分开记录源中的 target 拼写、展开的 nvcc gencode、PTX .target、实际 cubin 和设备自报 CC。文档列名和注释仅用于查找。例 89 的显式 compute_103a,code=sm_103a 可避开同时生成 generic 分支的路径。成功链接后仍须检查选定 kernel 是否到达 launch 和输出核对。

<a id="compiled-architecture-flags"></a>

## 为什么看到 SUPPORTED，当前 kernel 仍会被目标拒绝

下表汇总的是不同 `-arch` 下设备编译阶段（device pass）实际启用的宏开关。只要编译器版本达标，就能定义 `SUPPORTED`，但这不代表当前目标同时定义了 `ENABLED`、`SM103A` 或 `SM103F`。此外，Ultra atom 的头文件宏门禁与 `ptxas` 对完整指令的最终校验也是两道独立关卡。

<a id="detail-11"></a>

| PTX target | 工具支持 SM103 | SM103 通用门限 | SM103A | SM103F | Ultra atom 可见 | TMEM stat 可见 | float2 宏 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `sm_80` | 是 | 否 | 否 | 否 | 否 | 否 | 否 |
| `sm_90a` | 是 | 否 | 否 | 否 | 否 | 否 | 否 |
| `sm_100a` | 是 | 否 | 否 | 否 | 是 | 否 | 是 |
| `sm_100f` | 是 | 否 | 否 | 否 | 是 | 否 | 是 |
| `sm_103` | 是 | 是 | 否 | 否 | 是 | 否 | 否 |
| `sm_103f` | 是 | 是 | 否 | 是 | 是 | 是 | 是 |
| `sm_103a` | 是 | 是 | 是 | 是 | 是 | 是 | 是 |

<a id="detail-12"></a>

这版 config.h 的 SM103 工具版本门禁是非 Clang CUDA 且 nvcc ≥12.9；设备目标数值检查 __CUDA_ARCH__==1030 后才在相应条件下定义更专门的宏。README 的项目支持表另标 B300 使用 CUTLASS 3 的最低 Toolkit 为 13.0。前者回答源码中这道编译器门，后者是项目级环境要求；不要据一项代替另一项。[按指令和目标查汇编结果](../ptx/E80002-target-and-assembler-matrix.md)

<a id="flashinfer-dispatch"></a>

## FlashInfer 同一 CC 为何选到不同后端

固定 0cb2bc9b 的 C++ CUTLASS mm_fp4 在 CC10.3 有专用 JIT，M128、N128/192/256、K768 和两种输出组成六个候选。wrapper 从 packed B 恢复逻辑 K，K/N 需整除 32，检查 scale、输出形状与 FP16/BF16。CuTe DSL 分支把 Sm103Kernel 设为 None，其专用 tactic 不生效。同一版的文档支持表只能给可选后端。

<a id="client-r16-associated-types"></a>

## 各实现的输入与选择条件

生成的 schedule 及 tile 要和实际 collective 对上：同一个 epilogue 类别可以因输出类型、指针对齐而构成不同 operation。[构造 mainloop 的选择条件](../cute-cpp/E60012-collective-mainloop-selection.md)

<a id="detail-15"></a>

## 生成器支持的名字为何在当前筛选下没有候选

核生成函数的 CUDA toolkit 门限，再核实际 append 的 operation 与 Manifest 过滤配置。

<a id="detail-16"></a>

## 枚举名和实际 C++ schedule 是否相同

用同一版 Python 模块的实际键分别读取 type tag 与 procedural-name 后缀，避免从字符串中的 32 推断 SM 数。

<a id="native-arch-and-launch"></a>

## 怎样从实际源码区分编译架构门槛与一次 launch 的参数

__CUDA_ARCH__ 等值在编译设备分支时决定代码是否存在，CUDART_VERSION/编译器版本是另一维。比如针对 >800 的分支在 800 和 900 下结论不同；不能据名称推定一个 cubin 已装入哪张设备。triple-chevron 的前两项是 grid/block，第三项是动态 shared 字节，第四项是 stream；同一 grid 数不保证驻留或时长相同。

<a id="detail-18"></a>

## 历史 CUDA 12.8 发布说明可以为哪些 Blackwell 功能作证

按当时版本区分条件 CUDA Graph IF/ELSE/SWITCH、CUTLASS 3.8、cuBLAS 的 MX 数据类型、数学库、Python 入口与架构生命周期。cudaStreamGetDevice 查询 stream 对应设备，不能推出对应 kernel 在该 device 上已运行。发布例给近 98% 峰值、MoE grouped FP4 对 H200 FP16 约 5×、graph 约 2×，均不是同精度的全型号保证。

<a id="decide-launch"></a>

## 哪些启动参数改变网格或资源请求

用这一启动传入的 grid、block、动态 shared 字节和 stream 还原执行配置。每次改分块，重新核对尾部覆盖与所选 kernel 的属性。

<a id="manifest"></a>

## SM103a 的 Toolkit 门槛

调用 `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled` 时，CUDA 12.9.0 在 13.0 版本门限前直接返回（0 个候选），而 13.0.0 同样请求生成 1,080 个候选且所用 manifest 全部接纳。全架构对照统一按 Toolkit 13.1.0、空 `kernels` 过滤与该版可表示目标执行，可按库修订、生成函数和 Toolkit 查 [生成结果与实际候选](E50017-cutlass-manifest.tsv)（`accepted_filtered` 列记接纳/筛除数，示例编码给出 A/B/C/D、tile/cluster 及该函数取值域大小）。例如 Toolkit 13.1.0 下同名 `GenerateSM100_TensorOp_16b_UMMA_gemm`，`df18f5e4` 接纳 1,120 项、`f3fde583` 接纳 2,240 项（筛除数均为 0）——生成器成员与 tile/cluster 域随修订变化，不可跨版本合并为同一清单。

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `_compile_fwd_combine` | 满足时拒绝 | `not fa_combine.can_implement(dtype, dtype_partial, head_dim, tile_m, k_block_size, log_max_splits, num_threads=256)` | `RuntimeError` |
| `_ffpa_attn_forward_sm80` | 满足时拒绝 | `not KernelClass.can_implement(dtype, head_dim, head_dim_v, SM80_FWD_TILE_M, SM80_FWD_TILE_N, actual_num_stages, SM80_FWD_NUM_THREADS, causal, smem_capacity_arch=smem_capacity_arch, d_chunk=actual_d_chunk)` | `RuntimeError` |
| `cp_delta_rule_dsl_sm90` | 满足时拒绝 | `not _FullyFusedDeltaRuleSm90.can_implement(num_q_heads, num_k_heads, num_v_heads, d, q.element_size())` | `RuntimeError` |

## 相关条目

[CUTLASS 原生 API 的模板与失败谓词](E50018-cutlass-template-preconditions.md) · [由输入选择 mainloop、kernel 和流水](../cute-cpp/E60012-collective-mainloop-selection.md) · [SM103 指令形式与汇编目标](../ptx/E80002-target-and-assembler-matrix.md) · [持久 CTA、取消工作与动态寄存器 · cancellation](../../microbench/nvidia/b300/scheduling/E20037-persistent-cta-cancellation-and-register-reallocation.md#cancellation)
