# SM100 · 调用与编译的必要条件

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-49a73a98dd36f0"></a> `cutlass.const_expr(cute.rank(tensor.layout) == 3)`。当 `cutlass.const_expr(cute.rank(tensor.layout) == 3)` 成立时，转到局部返回分支。 [sm100_hd256_2cta_fmha_backward.py 第 76 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L76)

<a id="read-376857faf922a9"></a> `cutlass.const_expr(cute.rank(tensor.layout) == 4)`。当 `cutlass.const_expr(cute.rank(tensor.layout) == 4)` 成立时，转到局部返回分支。 [sm100_hd256_2cta_fmha_backward.py 第 37 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L37)

<a id="read-fa9924b09e5b51"></a> `cutlass.const_expr(cute.rank(tensor.layout) == 5)`。当 `cutlass.const_expr(cute.rank(tensor.layout) == 5)` 成立时，转到局部返回分支。 [sm100_hd256_2cta_fmha_backward.py 第 35 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L35)

<a id="read-7383d8ba291037"></a> `layout_type == LayoutType.SWIZZLE_128B_BASE32B`。当 `layout_type` 等于 `LayoutType.SWIZZLE_128B_BASE32B` 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 251 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L251)

<a id="read-30097c4e95b150"></a> `layout_type == LayoutType.SWIZZLE_128B_BASE32B`。当 `layout_type` 等于 `LayoutType.SWIZZLE_128B_BASE32B` 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 251 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L251)

<a id="read-c3040e65e34071"></a> `layout_type is not LayoutType.SWIZZLE_NONE and stride_00 != 1`。当 （`layout_type` 对象不同于 `LayoutType.SWIZZLE_NONE`） 且 （`stride_00` 不等于 `1`） 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 240 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L240)

<a id="read-013446f8932635"></a> `layout_type is not LayoutType.SWIZZLE_NONE and stride_00 != 1`。当 （`layout_type` 对象不同于 `LayoutType.SWIZZLE_NONE`） 且 （`stride_00` 不等于 `1`） 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 240 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L240)

<a id="read-504cbbad61427e"></a> `layout_type is not LayoutType.SWIZZLE_NONE and stride_10 != 1`。当 （`layout_type` 对象不同于 `LayoutType.SWIZZLE_NONE`） 且 （`stride_10` 不等于 `1`） 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 262 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L262)

<a id="read-639fc7b76289dc"></a> `layout_type is not LayoutType.SWIZZLE_NONE and stride_10 != 1`。当 （`layout_type` 对象不同于 `LayoutType.SWIZZLE_NONE`） 且 （`stride_10` 不等于 `1`） 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 262 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L262)

<a id="read-734c183c3f38a8"></a> `not cute.is_congruent(canonical_layout, ((1, 1), (1, 1)))`。当 以下条件不成立（`cute.is_congruent(canonical_layout, ((1, 1), (1, 1)))`） 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 237 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L237)

<a id="read-a120027b173d4a"></a> `not cute.is_congruent(canonical_layout, ((1, 1), (1, 1)))`。当 以下条件不成立（`cute.is_congruent(canonical_layout, ((1, 1), (1, 1)))`） 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 256 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L256)

<a id="read-7926f4c2bb5e9c"></a> `not cute.is_congruent(canonical_layout, ((1, 1), (1, 1)))`。当 以下条件不成立（`cute.is_congruent(canonical_layout, ((1, 1), (1, 1)))`） 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 237 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L237)

<a id="read-1da9484572e59b"></a> `not cute.is_congruent(canonical_layout, ((1, 1), (1, 1)))`。当 以下条件不成立（`cute.is_congruent(canonical_layout, ((1, 1), (1, 1)))`） 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 256 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L256)

<a id="read-79315ef2e4b8f8"></a> `not cute.size(layout.shape[0]) % 8 == 0`。当 以下条件不成立（`cute.size(layout.shape[0]) % 8` 等于 `0`） 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 253 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L253)

<a id="read-e847a7cfcef24b"></a> `not cute.size(layout.shape[0]) % 8 == 0`。当 以下条件不成立（`cute.size(layout.shape[0]) % 8` 等于 `0`） 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 253 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L253)

<a id="read-aa3f900bbe2d6d"></a> `stride_00 != swizzle_atom_mn_size`。当 `stride_00` 不等于 `swizzle_atom_mn_size` 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 259 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L259)

<a id="read-3dc9e152f194a8"></a> `stride_00 != swizzle_atom_mn_size`。当 `stride_00` 不等于 `swizzle_atom_mn_size` 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 259 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L259)

<a id="read-af18619edeefef"></a> `stride_10 != swizzle_atom_mn_size`。当 `stride_10` 不等于 `swizzle_atom_mn_size` 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 243 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L243)

<a id="read-6554708b31db7f"></a> `stride_10 != swizzle_atom_mn_size`。当 `stride_10` 不等于 `swizzle_atom_mn_size` 成立时，拒绝或抛错。 [mma_sm100_desc.py 第 243 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L243)

[返回SM100 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
