# SM61 · 目标分支

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1f8ac6acfb2b7"></a> `mma_sm61`。此处的编译或版本选择条件为 `610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm61.hpp#L38)

<a id="rule-20eee94ed1360"></a> `mma_sm61`。此处的编译或版本选择条件为 `610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm61.hpp#L38)

<a id="rule-6d3887f5ed6ef"></a> `mma_sm61`。此处的编译或版本选择条件为 `610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm61.hpp#L38)

<a id="rule-ad06ac2de1f8b"></a> `Mma`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 610))`。此处的编译或版本选择条件为 `610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm61.h#L120)

<a id="rule-8f7268c81aa6d"></a> `Mma`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 610))`。此处的编译或版本选择条件为 `610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm61.h#L120)

<a id="rule-3fb49dbb6f878"></a> `Mma`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 610))`。此处的编译或版本选择条件为 `610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm61.h#L120)

<a id="rule-750f5e46ca140"></a> `Mma< gemm::GemmShape<1,1,4>, 1, int8_t, LayoutA, int8_t, LayoutB, int, LayoutC, OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 610))`。此处的编译或版本选择条件为 `610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm61.h#L71)

<a id="rule-e968ea05715b3"></a> `Mma< gemm::GemmShape<1,1,4>, 1, int8_t, LayoutA, int8_t, LayoutB, int, LayoutC, OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 610))`。此处的编译或版本选择条件为 `610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm61.h#L71)

<a id="rule-c58e9677feb44"></a> `Mma< gemm::GemmShape<1,1,4>, 1, int8_t, LayoutA, int8_t, LayoutB, int, LayoutC, OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 610))`。此处的编译或版本选择条件为 `610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm61.h#L71)

[返回SM61 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-df7403e40)
