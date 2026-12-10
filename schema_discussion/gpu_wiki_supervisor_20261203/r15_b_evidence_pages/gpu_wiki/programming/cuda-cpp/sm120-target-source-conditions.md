# SM120 · 目标分支

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-cb666f10f2e79"></a> `::compute_sm120_cutlass_group_gemm_args`。分支 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L66)

<a id="rule-89e13806967bd"></a> `::compute_sm120_cutlass_nvfp4_group_gemm_args`。分支 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L66)

[返回SM120 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-261ba1053)
