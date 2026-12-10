# BLACKWELL · 目标分支

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e88f833647a8a"></a> `::dispatch`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，条件分支 (options.max_num_sm > 0)，编译分支 CUDA_VERSION >= 13000`。此处的编译或版本选择条件为 `13000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/95_blackwell_gemm_green_context/95_blackwell_gemm_green_context.cu#L601)

<a id="rule-86cc75f6607d9"></a> `::plan_kernel`。分支 `编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/plan.cuh#L142)

[返回BLACKWELL 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-2797aa103)
