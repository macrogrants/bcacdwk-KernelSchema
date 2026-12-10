# BLACKWELL · 调用与编译的必要条件

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-0699b51af3d7e0"></a> `a_dtype == torch.float16`。当 `a_dtype` 等于 `torch.float16` 成立时，返回预设值。 [moe_w4a16_prepare.py 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L89)

<a id="read-c930263242d6be"></a> `blockscale.ndim > 0 and int(blockscale.shape[0]) == int(num_experts)`。当 （`blockscale.ndim` 大于 `0`） 且 （`int(blockscale.shape[0])` 等于 `int(num_experts)`） 成立时，转到局部返回分支。 [moe_w4a16_host.py 第 152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_host.py#L152)

<a id="read-3432553bebce2d"></a> `blockscale.numel() != expected_elements`。当 `blockscale.numel()` 不等于 `expected_elements` 成立时，拒绝或抛错。 [moe_w4a16_host.py 第 144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_host.py#L144)

<a id="read-8881ce9d81c4e0"></a> `qweight_i32.dtype != torch.int32`。当 `qweight_i32.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [moe_w4a16_prepare.py 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L158)

<a id="read-c87450a79c28da"></a> `size_k % _PACKED_TILE_SIZE != 0 or size_n % _PACKED_TILE_N_SIZE != 0`。当 （`size_k % _PACKED_TILE_SIZE` 不等于 `0`） 或 （`size_n % _PACKED_TILE_N_SIZE` 不等于 `0`） 成立时，拒绝或抛错。 [moe_w4a16_prepare.py 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L165)

<a id="read-590b2f117c162c"></a> `tensor.device != device`。当 `tensor.device` 不等于 `device` 成立时，拒绝或抛错。 [moe_w4a16_route_pack.py 第 43 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_route_pack.py#L43)

<a id="read-58fd4197e0da4a"></a> `tensor.dtype != dtype`。当 `tensor.dtype` 不等于 `dtype` 成立时，拒绝或抛错。 [moe_w4a16_route_pack.py 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_route_pack.py#L41)

<a id="read-708cfc978ceefa"></a> `tuple(qweight_i32.shape) != (size_k // _PACK_FACTOR_4BIT, size_n)`。当 `tuple(qweight_i32.shape)` 不等于 `(size_k // _PACK_FACTOR_4BIT, size_n)` 成立时，拒绝或抛错。 [moe_w4a16_prepare.py 第 160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L160)

<a id="read-afdc1cba7ee799"></a> `tuple(w13_fp4.shape) != (num_experts, w13_rows, hidden_size // 2)`。当 `tuple(w13_fp4.shape)` 不等于 `(num_experts, w13_rows, hidden_size // 2)` 成立时，拒绝或抛错。 [moe_w4a16_host.py 第 76 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_host.py#L76)

<a id="read-b4df36353c1c92"></a> `tuple(w2_fp4.shape) != (num_experts, hidden_size, intermediate_size // 2)`。当 `tuple(w2_fp4.shape)` 不等于 `(num_experts, hidden_size, intermediate_size // 2)` 成立时，拒绝或抛错。 [moe_w4a16_host.py 第 81 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_host.py#L81)

<a id="read-b907ba4ca7befe"></a> `w13_fp4.dtype != torch.uint8 or w2_fp4.dtype != torch.uint8`。当 （`w13_fp4.dtype` 不等于 `torch.uint8`） 或 （`w2_fp4.dtype` 不等于 `torch.uint8`） 成立时，拒绝或抛错。 [moe_w4a16_host.py 第 64 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_host.py#L64)

<a id="read-9102cc1501a014"></a> `w13_global_scale.dtype != torch.float32 or w2_global_scale.dtype != torch.float32`。当 （`w13_global_scale.dtype` 不等于 `torch.float32`） 或 （`w2_global_scale.dtype` 不等于 `torch.float32`） 成立时，拒绝或抛错。 [moe_w4a16_host.py 第 66 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_host.py#L66)

[返回BLACKWELL 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
