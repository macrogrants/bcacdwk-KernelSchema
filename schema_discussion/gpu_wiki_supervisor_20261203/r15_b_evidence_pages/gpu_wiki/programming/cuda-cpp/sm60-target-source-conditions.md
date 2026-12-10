# SM60 · 目标分支

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9276f4c16025e"></a> `::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm60.h#L167)

<a id="rule-070488d2de11a"></a> `::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm60.h#L222)

<a id="rule-343ed13809f26"></a> `::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm60.h#L167)

<a id="rule-eca790af219da"></a> `::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm60.h#L222)

<a id="rule-85d0dfc1d66aa"></a> `::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm60.h#L167)

<a id="rule-6ecdbb71351a3"></a> `::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm60.h#L222)

<a id="rule-f5f2ecaf8c1c7"></a> `Mma< gemm::GemmShape<1,2,1>, 1, half_t, LayoutA, half_t, LayoutB, half_t, layout::RowMajor, OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm60.h#L121)

<a id="rule-3b9a9744a138c"></a> `Mma< gemm::GemmShape<1,2,1>, 1, half_t, LayoutA, half_t, LayoutB, half_t, layout::RowMajor, OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm60.h#L121)

<a id="rule-1f14919b68401"></a> `Mma< gemm::GemmShape<1,2,1>, 1, half_t, LayoutA, half_t, LayoutB, half_t, layout::RowMajor, OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm60.h#L121)

<a id="rule-6e65d15d3cba3"></a> `Mma< gemm::GemmShape<2,1,1>, 1, half_t, LayoutA, half_t, LayoutB, half_t, LayoutC, OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm60.h#L75)

<a id="rule-daa084e521186"></a> `Mma< gemm::GemmShape<2,1,1>, 1, half_t, LayoutA, half_t, LayoutB, half_t, LayoutC, OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm60.h#L75)

<a id="rule-5b63765bc52a5"></a> `Mma< gemm::GemmShape<2,1,1>, 1, half_t, LayoutA, half_t, LayoutB, half_t, LayoutC, OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm60.h#L75)

[返回SM60 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-e7eab413f)
