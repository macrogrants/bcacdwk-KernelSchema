# SM80 · 被选中的实际类型

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-a851fd06a76bf51"></a> `CollectiveMainloopBwdSm80`。类型 `SmemLayoutLSEMma` 由 `SdP_swapAB` 选择。条件为真用 `cute::Layout<cute::Shape<Int<kBlockN>, Int<kBlockM>, Int<kStages>>, cute::Stride<_0, _1, Int<cute::round_up(kBlockM, 64)>>>`，为假用 `cute::Layout<cute::Shape<Int<kBlockM>, Int<kBlockN>, Int<kStages>>, cute::Stride<_1, _0, Int<cute::round_up(kBlockM, 64)>>>`。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L163)

[返回SM80 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
