# HOPPER attention · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-6edbd4f32155c4b"></a> `utils`。排除以下情形（（`Clear_OOB_MN` 必须为真）且（排除以下情形（`Clear_OOB_K` 必须为真）））。 [原特化第 464 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L464)

<a id="pred-7846a785ed9d3b4"></a> `::run_flash_bwd`。排除以下情形（（`Is_causal` 必须为真）且（`Is_local` 必须为真））。 [原特化第 34 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L34)

<a id="pred-6de01c75d665ede"></a> `::run_flash_fwd`。排除以下情形（（`AppendKV` 必须为真）且（`V_colmajor` 必须为真））。 [原特化第 33 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L33)

<a id="pred-e9dd30590ce6955"></a> `::run_flash_fwd`。排除以下情形（（`AppendKV` 必须为真）且（排除以下情形（`Varlen` 必须为真）））。 [原特化第 34 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L34)

<a id="pred-086046d83c6401c"></a> `::run_flash_fwd`。排除以下情形（（`Is_causal` 必须为真）且（`Is_local` 必须为真））。 [原特化第 32 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L32)

<a id="pred-e28a44c6752693e"></a> `Mask`。排除以下情形（（`PackGQA` 必须为真）且（`SwapAB` 必须为真））。 [原特化第 20 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mask.h#L20)

<a id="pred-813bea1bc078830"></a> `Mask::apply`。排除以下情形（（`Causal_mask` 必须为真）且（`Local_mask` 必须为真））。 [原特化第 48 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mask.h#L48)

[返回HOPPER attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-5237c7ea0)
