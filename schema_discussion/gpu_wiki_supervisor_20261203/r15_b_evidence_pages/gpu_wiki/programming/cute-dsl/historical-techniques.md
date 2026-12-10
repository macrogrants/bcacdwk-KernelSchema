# cute-dsl 在已有旧卡案例中的适用条件



<a id="correctness"></a>

## 边缘、精度与正确性

nvidia/blackwell-geforce/any/cutedsl 的旧稿「1. Recast views MUST be inside the dynamic loop」记录以下条件。原 SM120 NVFP4 多 tile 测试暴露单 tile 遮住的错误。recast 与 stage 指针随动态迭代更新，ldmatrix 所见 stride 和同 stage 完成须独立检查。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/nvfp4-gemm-pitfalls.md 第 14-40 行。

nvidia/blackwell-geforce/any/cutedsl 的旧稿「Stage 3 Closeout — Path-1 fused sigmoid·gate + NVFP4 quant on sm_120」记录以下条件。原 SM120 的 CuTe DSL attention、GDN、MoE、NVFP4 案例需以项目版本、输出/最终状态和尾块为验收条件；对应具体失败与修复在 115–169。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cutedsl/sm120-fused-fa-epilogue-nvfp4-bf16-optimization.md 第 1-10 行。

[逐原题的边界与输出验证](historical-techniques-correctness.md)。

[原工况和例中指令](historical-techniques-correctness-source-observations.md)。

<a id="memory"></a>

## 布局、向量与访存

nvidia/blackwell-geforce/any/cutedsl 的旧稿「10. D-1 "all-warps-produce-and-consume" is broken with PipelineTmaAsync」记录以下条件。原 4.4.2 TMA pipeline 的 producer_acquire 会 elect 并登记事务，TMA 完成记入 full barrier；额外 warp 到达或绕开完整参与组，均可使 consumer 等不到正确 phase。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md 第 248-287 行。

nvidia/generic/any/cutedsl 的旧稿「CUTLASS Convolution and Implicit GEMM Implementation Analysis」记录以下条件。implicit GEMM 卷积由 iterator 将输出位置、filter 位置映到输入坐标；stride/padding/dilation 与 fprop/dgrad/wgrad 决定映射。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-conv-implicit-gemm.md 第 1-4 行。

[逐原题的布局、向量化与地址](historical-techniques-memory.md)。

[原工况和例中指令（1）](historical-techniques-memory-source-observations-1.md)。

[原工况和例中指令（2）](historical-techniques-memory-source-observations-2.md)。

[原工况和例中指令（3）](historical-techniques-memory-source-observations-3.md)。

<a id="scheduling"></a>

## 发射、阶段与同步

nvidia/blackwell-geforce/any/cutedsl 的旧稿「1. `__match_any_sync` warp-aggregated smem atomicAdd regressed at low duplicate rates (V」记录以下条件。原 MoE 直方图低重复率时 warp-aggregated atomic 省不掉跨 warp 冲突；大键集 sorting 和细分 warp 同时改变指令数、分支和占用。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-moe-data-prep-pitfalls.md 第 17-55 行。

nvidia/blackwell-geforce/any/cutedsl 的旧稿「11. Increasing BV per CTA can *decrease* ncu Max BW %」记录以下条件。原 streaming GDN 中每 CTA 的 V tile 加宽、跨 warp 拆 K、提高 L1 命中率各改变资源和重用；以同一输出和 wall clock 复核。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md 第 217-232 行。

[逐原题的调度、状态与同步](historical-techniques-scheduling.md)。

[原工况和例中指令](historical-techniques-scheduling-source-observations.md)。

<a id="implementation"></a>

## 实现与适用的目标

nvidia/blackwell-geforce/any/cutedsl 的旧稿「Vendoring `flash_attn.cute` on cutlass <4.5: API private-name rename trap」记录以下条件。SM120 项目的 vendored flash_attn.cute 调用私有 CuTe API。旧 cutlass-dsl 4.4.2 上导入失败，依赖必须与 vendored revision 配对。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/cute-442-vendor-flash-attn-pitfalls.md 第 1-2 行。

nvidia/blackwell-geforce/any/cutedsl 的旧稿「1. Treating sm_120 as if it were sm_100 (the biggest framing trap)」记录以下条件。原 RTX PRO 5000 / SM120 的 attention 快路不可借用 SM100 的 TMEM/tcgen05 选择；须核实际 backend 的 SM120 dispatch 与头维支持。 原始位置 ebce3d75 的 gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md 第 12-30 行。

[返回 GPU Wiki 目录](../../README.md#by-problem)

[逐原题的实现选择](historical-techniques-implementation.md)。

[原工况和例中指令](historical-techniques-implementation-source-observations.md)。
