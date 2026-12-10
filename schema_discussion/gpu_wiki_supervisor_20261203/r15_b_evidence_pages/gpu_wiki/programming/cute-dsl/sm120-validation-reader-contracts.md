# SM120 · 调用与编译的必要条件

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-73ba5e92a159fe"></a> `dtype not in [cutlass.Float16, cutlass.BFloat16]`。当 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]` 成立时，返回 False。 [flash_fwd_sm120.py 第 35 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L35)

<a id="read-b3f0d963dbeef8"></a> `dtype not in [cutlass.Float16, cutlass.BFloat16]`。当 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]` 成立时，返回 False。 [flash_bwd_sm120.py 第 32 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L32)

<a id="read-be2c08df0eb5be"></a> `head_dim % 8 != 0`。当 `head_dim % 8` 不等于 `0` 成立时，返回 False。 [flash_fwd_sm120.py 第 37 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L37)

<a id="read-a33b6a1812614a"></a> `head_dim % 8 != 0`。当 `head_dim % 8` 不等于 `0` 成立时，返回 False。 [flash_bwd_sm120.py 第 34 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L34)

<a id="read-22f3b13d940aa8"></a> `head_dim_v % 8 != 0`。当 `head_dim_v % 8` 不等于 `0` 成立时，返回 False。 [flash_fwd_sm120.py 第 39 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L39)

<a id="read-62f4a38037bc9d"></a> `head_dim_v % 8 != 0`。当 `head_dim_v % 8` 不等于 `0` 成立时，返回 False。 [flash_bwd_sm120.py 第 36 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L36)

<a id="read-71330d8f236b3c"></a> `len(scale_granularity_mnk) != 3`。当 `len(scale_granularity_mnk)` 不等于 `3` 成立时，拒绝或抛错。 [core.py 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cute_sm120_mxfp8_groupwise/core.py#L58)

<a id="read-ae57ef852a653c"></a> `m_indptr.dtype != torch.int32`。当 `m_indptr.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [core.py 第 43 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cute_sm120_mxfp8_groupwise/core.py#L43)

<a id="read-45f2ac5ee6f41f"></a> `out_dtype != torch.bfloat16`。当 `out_dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [core.py 第 189 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cute_sm120_mxfp8_groupwise/core.py#L189)

<a id="read-3607a5cbea0983"></a> `scale_granularity_mnk[0] != 1`。当 `scale_granularity_mnk[0]` 不等于 `1` 成立时，拒绝或抛错。 [core.py 第 63 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cute_sm120_mxfp8_groupwise/core.py#L63)

<a id="read-960f452d655888"></a> `scale_granularity_mnk[1] != 1`。当 `scale_granularity_mnk[1]` 不等于 `1` 成立时，拒绝或抛错。 [core.py 第 67 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cute_sm120_mxfp8_groupwise/core.py#L67)

<a id="read-23d5d3142a616b"></a> `scale_granularity_mnk[2] not in (32, 128)`。当 `scale_granularity_mnk[2]` 不属于 `(32, 128)` 成立时，拒绝或抛错。 [core.py 第 73 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cute_sm120_mxfp8_groupwise/core.py#L73)

<a id="read-e47b96905162e5"></a> `scale_major_mode != <literal>`。当 `scale_major_mode` 不等于 `'MN'` 成立时，拒绝或抛错。 [core.py 第 87 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cute_sm120_mxfp8_groupwise/core.py#L87)

<a id="read-1ca60eef98bcdf"></a> `sf.dtype == torch.int32 and gran_mn == 1`。当 （`sf.dtype` 等于 `torch.int32`） 且 （`gran_mn` 等于 `1`） 成立时，转到局部返回分支。 [test_cute_sm120_mxfp8.py 第 125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_cute_sm120_mxfp8.py#L125)

<a id="read-d06822ff46170c"></a> `smem_usage > smem_capacity`。当 `smem_usage` 大于 `smem_capacity` 成立时，返回 False。 [flash_fwd_sm120.py 第 55 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L55)

<a id="read-21b6f7bf403e6a"></a> `smem_usage > smem_capacity`。当 `smem_usage` 大于 `smem_capacity` 成立时，返回 False。 [flash_bwd_sm120.py 第 53 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm120.py#L53)

<a id="read-f9569dadec0f8f"></a> `tile_m * 2 % num_threads != 0`。当 `tile_m * 2 % num_threads` 不等于 `0` 成立时，返回 False。 [flash_fwd_sm120.py 第 57 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L57)

<a id="read-b8f152958887f7"></a> `tile_n % 16 != 0`。当 `tile_n % 16` 不等于 `0` 成立时，返回 False。 [flash_fwd_sm120.py 第 41 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm120.py#L41)

[返回SM120 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
