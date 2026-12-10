# CUTLASS · 怎样定位 SM80 和 SM90 的编译断言

<a id="libraries"></a>

先在构建报错里找到被实例化的模板，再看触发断言的实际类型和坐标。下面两条来自 NVIDIA CUTLASS 固定提交 `f3fde58372d33e9a5650ba7b80fc48b3b49d40c8`。它们回答两种不同的改动：调整一个 SM80 threadblock 的 warp tile，或改 SM90 共享内存流水线的 stage 数。两条都属于源码的静态约束，B300 的例 89 使用另外的 collective。[B300 的例 89](../cute-cpp/b300-blockscaled-gemm-layout.md#example-89)

CCCL 的 `invoke_r.pass.cpp:71` 也有 `static_assert`，检查需要一个 int 参数的可调用对象在省略实参时被类型系统拒绝。该对象虽标有 `__host__ __device__`，这一项只检验通用 C++ 调用规则，没有独立的 GPU 架构或 kernel 条件；因此在来源清单列为排除。[固定 CCCL 测试第 54–71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/func.invoke/invoke_r.pass.cpp#L54-L71)

[按架构、操作和条件进入专题分册](target-selection-libraries-guide.md)。


[B200 的 FlashInfer 各次运行与未出数边界](b200-flashinfer-benchmark.md)。

**SM103 例子。** 在固定 CUTLASS `e8ecfad7` 的 array mainloop，CTA 的 N tile 可取 128、192 或 256。即使 N 维合法，A/B 的 scale 元素类型仍须一致；运行时选型标志也要同时打开或同时关闭。比如 N=192 可以继续核后两项，N=160 会先被这条 tile 谓词拒绝。相同输入概念的非 array collective 有独立源码。 [CTA 与 scale 特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L137-L180)


[NVIDIA GB200、CUDA 12.9 的 cuLA 工况](cula-gb200-workloads.md)。

[NVIDIA GB200、CUDA 13.0 的 cuLA 工况](cula-gb200-cuda-130-workloads.md)。

[NVIDIA GB300、CUDA 12.9 的 cuLA 工况](cula-gb300-workloads.md)。

[NVIDIA H200、CUDA 12.9 的 cuLA 工况](cula-h200-workloads.md)。

[NVIDIA GB200、CUDA 13.0 的 cuLA 工况](cula-kda-decode-gb200-workloads.md)。

[NVIDIA H20-3e、CUDA 12.8 的 cuLA 工况](cula-kda-decode-h203e-workloads.md)。

[dot-product 的实现/原测窗口](leetcuda-dot-product-variants.md)。

[elementwise 的实现/原测窗口](leetcuda-elementwise-variants.md)。

[elu 的实现/原测窗口](leetcuda-elu-variants.md)。

[embedding 的实现/原测窗口](leetcuda-embedding-variants.md)。

[flash-attn 的实现/原测窗口](leetcuda-flash-attn-variants.md)。

[gelu 的实现/原测窗口](leetcuda-gelu-variants.md)。

[hardshrink 的实现/原测窗口](leetcuda-hardshrink-variants.md)。

[hardswish 的实现/原测窗口](leetcuda-hardswish-variants.md)。

[hgemv 的实现/原测窗口](leetcuda-hgemv-variants.md)。

[histogram 的实现/原测窗口](leetcuda-histogram-variants.md)。

[layer-norm 的实现/原测窗口](leetcuda-layer-norm-variants.md)。

[mat-transpose 的实现/原测窗口](leetcuda-mat-transpose-variants.md)。

[nms 的实现/原测窗口](leetcuda-nms-variants.md)。

[merge-attn-states 的实现/原测窗口](leetcuda-merge-attn-states-variants.md)。

[reduce 的实现/原测窗口](leetcuda-reduce-variants.md)。

[relu 的实现/原测窗口](leetcuda-relu-variants.md)。

[rms-norm 的实现/原测窗口](leetcuda-rms-norm-variants.md)。

[rope 的实现/原测窗口](leetcuda-rope-variants.md)。

[sgemm 的实现/原测窗口](leetcuda-sgemm-variants.md)。

[sgemv 的实现/原测窗口](leetcuda-sgemv-variants.md)。

[sigmoid 的实现/原测窗口](leetcuda-sigmoid-variants.md)。

[softmax 的实现/原测窗口](leetcuda-softmax-variants.md)。

[swish 的实现/原测窗口](leetcuda-swish-variants.md)。

[ws-hgemm 的实现/原测窗口](leetcuda-ws-hgemm-variants.md)。

[向量拷贝、MX 类型组合、资源属性与旧 WMMA 门禁](sm-specific-library-preconditions.md)。

[按固定项目版本理解接口（1）](library-contracts-libraries-1.md)。

[按固定项目版本理解接口（2）](library-contracts-libraries-2.md)。

[接口的参数、形状和实际转调（1）](library-api-shapes-libraries-1.md)。

[接口的参数、形状和实际转调（2）](library-api-shapes-libraries-2.md)。

[接口的参数、形状和实际转调（3）](library-api-shapes-libraries-3.md)。

[接口的参数、形状和实际转调（4）](library-api-shapes-libraries-4.md)。

[接口的参数、形状和实际转调（5）](library-api-shapes-libraries-5.md)。

[接口的参数、形状和实际转调（6）](library-api-shapes-libraries-6.md)。

[接口的参数、形状和实际转调（7）](library-api-shapes-libraries-7.md)。

[接口的参数、形状和实际转调（8）](library-api-shapes-libraries-8.md)。

[接口的参数、形状和实际转调（9）](library-api-shapes-libraries-9.md)。

[接口的参数、形状和实际转调（10）](library-api-shapes-libraries-10.md)。

[接口的参数、形状和实际转调（11）](library-api-shapes-libraries-11.md)。

[接口的参数、形状和实际转调（12）](library-api-shapes-libraries-12.md)。

[接口的参数、形状和实际转调（13）](library-api-shapes-libraries-13.md)。

[接口的参数、形状和实际转调（14）](library-api-shapes-libraries-14.md)。

[接口的参数、形状和实际转调（15）](library-api-shapes-libraries-15.md)。

[接口的参数、形状和实际转调（16）](library-api-shapes-libraries-16.md)。

[接口的参数、形状和实际转调（17）](library-api-shapes-libraries-17.md)。

[接口的参数、形状和实际转调（18）](library-api-shapes-libraries-18.md)。

[接口的参数、形状和实际转调（19）](library-api-shapes-libraries-19.md)。

[固定文档中的配置与量纲（1）](library-manual-table-conditions-1.md)。

[固定文档中的配置与量纲（2）](library-manual-table-conditions-2.md)。

[固定文档中的配置与量纲（3）](library-manual-table-conditions-3.md)。

[CUTLASS 的 GPU/CC 与最低 Toolkit（1）](library-compatibility-table-conditions-1.md)。

[CUTLASS 的 GPU/CC 与最低 Toolkit（2）](library-compatibility-table-conditions-2.md)。

[原库实现的形状与整核测窗（1）](library-benchmark-table-conditions-1.md)。

[原库实现的形状与整核测窗（2）](library-benchmark-table-conditions-2.md)。

[deepgemm · 按真实参数检查库调用（1）](deepgemm-api-call-contracts-1.md)。

[deepgemm · 按真实参数检查库调用（2）](deepgemm-api-call-contracts-2.md)。

[cula · 按真实参数检查库调用](cula-api-call-contracts.md)。

[cute-gemm · 按真实参数检查库调用](cute-gemm-api-call-contracts.md)。

[cutlass · 按真实参数检查库调用（1）](cutlass-api-call-contracts-1.md)。

[cutlass · 按真实参数检查库调用（2）](cutlass-api-call-contracts-2.md)。

[cutlass · 按真实参数检查库调用（3）](cutlass-api-call-contracts-3.md)。

[cutlass · 按真实参数检查库调用（4）](cutlass-api-call-contracts-4.md)。

[cutlass · 按真实参数检查库调用（5）](cutlass-api-call-contracts-5.md)。

[cutlass · 按真实参数检查库调用（6）](cutlass-api-call-contracts-6.md)。

[cutlass · 按真实参数检查库调用（7）](cutlass-api-call-contracts-7.md)。

[cutlass · 按真实参数检查库调用（8）](cutlass-api-call-contracts-8.md)。

[flash-attention · 按真实参数检查库调用](flash-attention-api-call-contracts.md)。

[flashinfer · 按真实参数检查库调用（1）](flashinfer-api-call-contracts-1.md)。

[flashinfer · 按真实参数检查库调用（2）](flashinfer-api-call-contracts-2.md)。

[flashinfer · 按真实参数检查库调用（3）](flashinfer-api-call-contracts-3.md)。

[hpc-ops · 按真实参数检查库调用](hpc-ops-api-call-contracts.md)。

[ffpa-attn · 按真实参数检查库调用](ffpa-attn-api-call-contracts.md)。

[cccl · 按真实参数检查库调用（1）](cccl-api-call-contracts-1.md)。

[cccl · 按真实参数检查库调用（2）](cccl-api-call-contracts-2.md)。

[cccl · 按真实参数检查库调用（3）](cccl-api-call-contracts-3.md)。

[cccl · 按真实参数检查库调用（4）](cccl-api-call-contracts-4.md)。

[cccl · 按真实参数检查库调用（5）](cccl-api-call-contracts-5.md)。

[cccl · 按真实参数检查库调用（6）](cccl-api-call-contracts-6.md)。

[cccl · 按真实参数检查库调用（7）](cccl-api-call-contracts-7.md)。

[nccl · 按真实参数检查库调用（1）](nccl-api-call-contracts-1.md)。

[nccl · 按真实参数检查库调用（2）](nccl-api-call-contracts-2.md)。

[nixl · 按真实参数检查库调用](nixl-api-call-contracts.md)。

<a id="sm80-fp64-warp-count"></a>

## SM80 双精度 GEMM 怎样选 threadblock 和 warp tile

这条 `DefaultMmaCore` 特化的 A、B 均为 row-major 的 double，累加器为 double，操作类为 `OpClassTensorOp`。模板用 threadblock tile 的 M、N、K 分别除以 warp tile 的 M、N、K 得到 `WarpCount`，显式要求 M 与 N 各自整除，随后检查 `WarpCount::kCount > 1`。例如三个商都是 1 时，只有一个 warp，这一特化在编译时会拒绝；若三个商为 (2,1,1)，乘积 2 满足这一条。用 nvcc 13.1.115、sm_80 静态实例化上述固定头，warp tile (32,32,16)、指令 (8,8,4)、三级主循环：CTA tile (64,32,16) 编译通过，改为 (32,32,16) 在第 480 行触发“两 warp”断言。其他 tile 及操作数约束仍按所选实例检查。这个“至少两个 warp”只回答这里的 SM80 模板能否实例化。实机吞吐还须匹配具体 kernel 的测试。[具体特化与断言，第 453–481 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L453-L481)

<a id="sm90-ss-pipe"></a>

## SM90 array TMA/GMMA 的 A、B 可以有不同数量的 stage 吗

这个 `MainloopSm90ArrayTmaGmmaWarpSpecialized` 的 SS consumer 从共享内存取 A 和 B。原共享视图 `sA`、`sB` 的第 2 轴（从 0 起）是 PIPE，分区后的 `tCsA`、`tCsB` 把 PIPE 放在第 3 轴。第 516 行要求两个分区视图的 PIPE 长度相等，第 517–518 行分别要求原共享视图的 stage 数等于 `DispatchPolicy::Stages`。例如将 A 改为 3 个 stage、B 保留 2 个，分区视图也保留这个差异时，PIPE 等长断言会拒绝。若 A/B 都改 3 而 policy 仍为 2，需继续检查后两条断言。consumer 等就绪 barrier 后，用同一个 `read_stage` 索引两侧 fragment 并启动 GMMA，这说明为什么这里必须检查两路 stage 的对应关系。可按此修模板形状；改变深度后的速度需要在该 SM90 实现另测。[特化与 dispatch policy](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L73-L88) · [共享视图、分区与三项 PIPE 断言](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L482-L518) · [两侧共用的 read_stage](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L532-L548)

[按编程问题回目录](../../README.md#by-problem)

<a id="target-evidence"></a>

## 目标名来自注释、编译还是实际设备

分开记录源中的 target 拼写、展开的 nvcc gencode、PTX .target、实际 cubin 和设备自报 CC。文档列名和注释仅用于查找。例 89 的显式 compute_103a,code=sm_103a 可避开同时生成 generic 分支的路径。成功链接后仍须检查选定 kernel 是否到达 launch 和输出核对。

[按架构、操作和条件进入专题分册](target-selection-target-evidence-guide.md)。


[按固定项目版本理解接口](library-contracts-target-evidence.md)。

[接口的参数、形状和实际转调](library-api-shapes-target-evidence.md)。

[归档 Doxygen 中的历史类型与约束](doxygen-historical-source-target-evidence.md)。


<a id="source-nv-cut420-p22"></a> **P22。** 2025-09-18 发布的 CUTLASS v4.2.0 宣布 B300 SM103 kernels；列 example 89/90 与 sm103 单测。cpp:503–520 将示例运行条件写为 CUDA≥12.9、实机 CC exactly 10.3，另受 CUTLASS_ARCH_MMA_SM103_SUPPORTED 编译门控。 目标支持证明与实际 case 0 正确性证书各自独立。此 release 不证明跑过该 case。  [原来源](https://github.com/NVIDIA/cutlass/releases/tag/v4.2.0)

<a id="flashinfer-dispatch"></a>

## FlashInfer 同一 CC 为何选到不同后端

固定 0cb2bc9b 的 C++ CUTLASS mm_fp4 在 CC10.3 有专用 JIT，M128、N128/192/256、K768 和两种输出组成六个候选。wrapper 从 packed B 恢复逻辑 K，K/N 需整除 32，检查 scale、输出形状与 FP16/BF16。CuTe DSL 分支把 Sm103Kernel 设为 None，其专用 tactic 不生效。同一版的文档支持表只能给可选后端。

[返回 GPU Wiki 目录](../../README.md#by-problem)

[逐 routine 的架构和后端选择](flashinfer-backend-selection.md)。
