# 架构 other-targets · 编译与分发条件

对照同一修订的条件宏、实例或构建项判断候选能否进入编译，这些证据不替代独立目标卡运行。

<a id="target-ac53f4c5657e5"></a> 此处分支对 `sm_version == 103` 使用 `else if (gemm_config.sm_version == 103 && std::is_same_v<T, __nv_fp4_e2m1> &&` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L458)

<a id="target-5947b0938e9d8"></a> 此处分支对 `sm_version == 103` 使用 `if (options.mPatchF2fp && sm_version == 103)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L137)

<a id="target-d404c4524bae4"></a> 预处理判断 `#elif __CUDA_ARCH__ == 900 &#124;&#124; __CUDA_ARCH__ == 1000 &#124;&#124; __CUDA_ARCH__ == 1030 &#124;&#124; \` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L54)

<a id="target-b5febdc291765"></a> 此处分支对 `arch == 103` 使用 `if op.arch == 103` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L386)

[返回架构 other-targets 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-b5044fbcc)
