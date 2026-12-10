# SM50 · 目标分支

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-205aa961dd199"></a> `copy_sm50`。此处的编译或版本选择条件为 `500`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm50.hpp#L37)

<a id="rule-cdb63ce9e6d6a"></a> `copy_sm50`。此处的编译或版本选择条件为 `500`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm50.hpp#L37)

<a id="rule-1ea053ac0301f"></a> `MmaGeneric::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 860)`。此处的编译或版本选择条件为 `860`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm50.h#L149)

<a id="rule-ff37eaf79ca9c"></a> `MmaGeneric::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 860)`。此处的编译或版本选择条件为 `860`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm50.h#L149)

<a id="rule-ec459ccb73a19"></a> `MmaGeneric::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 860)`。此处的编译或版本选择条件为 `860`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm50.h#L149)

[返回SM50 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ba699996b)
