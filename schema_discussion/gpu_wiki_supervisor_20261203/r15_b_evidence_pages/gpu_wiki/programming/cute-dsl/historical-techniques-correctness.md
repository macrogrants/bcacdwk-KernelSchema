# 边界与输出验证 · 按原工作负载查旧卡经验

旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。

<a id="h511"></a>

### sm120-gdn-decode-cpasync-cache-mode · nvidia/blackwell-geforce/any/cutedsl

SM120 原 GDN 将可证明的 16 B 对齐传给 DLPack 后采用 .cg 的 128-bit G2S；测量只归原 FP32 state 的流式 decode。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/kernel-opt/cutedsl/sm120-gdn-decode-cpasync-cache-mode.md，76-86 行`。

<a id="h130"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

同一 launcher 条件切换 Bx2/Bx4 copy atom 改变静态分区；非尾块通过而 T 尾部失败，须把尾块加入参考比较。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，561-580 行`。

<a id="h131"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

该 cache-policy 改动分别出现错误输出、正确但变慢；原报告 replay 也拉长 K1，因此绝对延迟另取同负载独立计时。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，581-601 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，602-619 行`。

<a id="h153"></a>

### nvfp4-gemm-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原 SM120 NVFP4 多 tile 测试暴露单 tile 遮住的错误。recast 与 stage 指针随动态迭代更新，ldmatrix 所见 stride 和同 stage 完成须独立检查。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/nvfp4-gemm-pitfalls.md，14-40 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/nvfp4-gemm-pitfalls.md，62-99 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/nvfp4-gemm-pitfalls.md，100-121 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/nvfp4-gemm-pitfalls.md，122-145 行`。

<a id="h166"></a>

### sm120-tma-warp-spec-pitfalls · nvidia/blackwell-geforce/any/cutedsl

4.4.2 现场 @cute.struct 注解需实际 DSL type；host class、迟求值注解与动态 ceil_div 的常量形参分别走不同前端路径。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-tma-warp-spec-pitfalls.md，61-106 行`。

<a id="h265"></a>

### sm120-fused-fa-epilogue-nvfp4-bf16-optimization · nvidia/blackwell-geforce/any/cutedsl

原 SM120 的 CuTe DSL attention、GDN、MoE、NVFP4 案例需以项目版本、输出/最终状态和尾块为验收条件；对应具体失败与修复在 115–169。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cutedsl/sm120-fused-fa-epilogue-nvfp4-bf16-optimization.md，1-10 行`。

<a id="h266"></a>

### sm120-gdn-chunk-fwd-bf16-neumann-optimization · nvidia/blackwell-geforce/any/cutedsl

原 SM120 的 CuTe DSL attention、GDN、MoE、NVFP4 案例需以项目版本、输出/最终状态和尾块为验收条件；对应具体失败与修复在 115–169。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cutedsl/sm120-gdn-chunk-fwd-bf16-neumann-optimization.md，1-10 行`。

<a id="h267"></a>

### sm120-gdn-decode-fp32state-bf16qkv-optimization · nvidia/blackwell-geforce/any/cutedsl

原 SM120 的 CuTe DSL attention、GDN、MoE、NVFP4 案例需以项目版本、输出/最终状态和尾块为验收条件；对应具体失败与修复在 115–169。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cutedsl/sm120-gdn-decode-fp32state-bf16qkv-optimization.md，1-6 行`。

<a id="h268"></a>

### sm120-moe-data-prep-optimization · nvidia/blackwell-geforce/any/cutedsl

原 SM120 的 CuTe DSL attention、GDN、MoE、NVFP4 案例需以项目版本、输出/最终状态和尾块为验收条件；对应具体失败与修复在 115–169。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cutedsl/sm120-moe-data-prep-optimization.md，1-11 行`。

<a id="h269"></a>

### sm120-nvfp4-inline-ptx-gemm · nvidia/blackwell-geforce/any/cutedsl

原 SM120 的 CuTe DSL attention、GDN、MoE、NVFP4 案例需以项目版本、输出/最终状态和尾块为验收条件；对应具体失败与修复在 115–169。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cutedsl/sm120-nvfp4-inline-ptx-gemm.md，1-2 行`。

<a id="h270"></a>

### sm120-nvfp4-persistent-gemm-pro5000-optimization · nvidia/blackwell-geforce/any/cutedsl

原 SM120 的 CuTe DSL attention、GDN、MoE、NVFP4 案例需以项目版本、输出/最终状态和尾块为验收条件；对应具体失败与修复在 115–169。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cutedsl/sm120-nvfp4-persistent-gemm-pro5000-optimization.md，1-2 行`。

<a id="h271"></a>

### sm120-pipeline-tma-async-api-notes · nvidia/blackwell-geforce/any/cutedsl

原 SM120 的 CuTe DSL attention、GDN、MoE、NVFP4 案例需以项目版本、输出/最终状态和尾块为验收条件；对应具体失败与修复在 115–169。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cutedsl/sm120-pipeline-tma-async-api-notes.md，1-6 行`。

<a id="h353"></a>

### cutedsl-api-reference-guide · nvidia/generic/any/cutedsl

把 tile 的 load、MMA、TMEM drain 分到不同角色，满/空 stage 别混；可按同版 helper、atom、pipeline 的实际签名回查。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutedsl-api-reference-guide.md，1-6 行`。

<a id="h362"></a>

### cutlass-epilogue-visitor-tree · nvidia/generic/any/cutedsl

epilogue 的 bias、activation 或量化通过组合的访客/算子执行；融合需保证布局、输出 dtype 与 reference 的舍入一致。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-epilogue-visitor-tree.md，1-4 行`。

<a id="h368"></a>

### quack-architecture-overview · nvidia/generic/any/cutedsl

epilogue 的 bias、activation 或量化通过组合的访客/算子执行；融合需保证布局、输出 dtype 与 reference 的舍入一致。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-architecture-overview.md，1-4 行`。

<a id="h369"></a>

### quack-gemm-epilogue · nvidia/generic/any/cutedsl

epilogue 的 bias、activation 或量化通过组合的访客/算子执行；融合需保证布局、输出 dtype 与 reference 的舍入一致。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-gemm-epilogue.md，1-8 行`。

[返回边界与输出验证 专题](historical-techniques.md#correctness) · [GPU Wiki 目录](../../README.md)
