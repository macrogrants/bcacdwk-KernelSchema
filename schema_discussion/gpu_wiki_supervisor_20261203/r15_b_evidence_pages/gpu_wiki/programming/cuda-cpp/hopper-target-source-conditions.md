# HOPPER · 目标分支

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c250b958a74d2"></a> `utils`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L13)

<a id="rule-534213ca73775"></a> `utils`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L15)

<a id="rule-9c2029bdd6ffd"></a> `enable_sm80_to_sm89::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDA_ARCH__ <= 890)`。此处的编译或版本选择条件为 `800, 890`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L50)

<a id="rule-3d36dd6812beb"></a> `enable_sm90::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L40)

[返回HOPPER 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-c81fd6164)
