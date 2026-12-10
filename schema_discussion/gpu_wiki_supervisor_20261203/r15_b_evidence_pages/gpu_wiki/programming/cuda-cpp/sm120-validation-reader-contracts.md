# SM120 · 调用与编译的必要条件

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-f908310c6a50fd"></a> `fmt not in _KV_SCALE_FORMATS`。当 `fmt` 不属于 `_KV_SCALE_FORMATS` 成立时，拒绝或抛错。 [_sparse_mla_sm120.py 第 149 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_sparse_mla_sm120.py#L149)

<a id="read-38a188f5b60b21"></a> `head_dim % 16 != 0`。当 `head_dim % 16` 不等于 `0` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L258)

<a id="read-0f99462712b8c4"></a> `head_dim not in _SUPPORTED_HEAD_DIMS`。当 `head_dim` 不属于 `_SUPPORTED_HEAD_DIMS` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L104)

<a id="read-d32fd189619e00"></a> `head_dim not in _SUPPORTED_HEAD_DIMS`。当 `head_dim` 不属于 `_SUPPORTED_HEAD_DIMS` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L254)

<a id="read-9c15319d79bfb7"></a> `k_fp4.shape != q_fp4.shape`。当 `k_fp4.shape` 不等于 `q_fp4.shape` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L247)

<a id="read-dc9ea9f70483e1"></a> `kv_cache.shape[-1] != bytes_per_token`。当 `kv_cache.shape[-1]` 不等于 `bytes_per_token` 成立时，拒绝或抛错。 [_sparse_mla_sm120.py 第 197 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_sparse_mla_sm120.py#L197)

<a id="read-525c0bc1dd9770"></a> `kv_cache.shape[-1] != bytes_per_token`。当 `kv_cache.shape[-1]` 不等于 `bytes_per_token` 成立时，拒绝或抛错。 [_sparse_mla_sm120.py 第 203 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_sparse_mla_sm120.py#L203)

<a id="read-62e8441434b5cd"></a> `kv_cache.shape[1] == 1`。当 `kv_cache.shape[1]` 等于 `1` 成立时，转到局部返回分支。 [_sparse_mla_sm120.py 第 207 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_sparse_mla_sm120.py#L207)

<a id="read-ef6a459afd54fb"></a> `kv_cache.shape[2] == 1`。当 `kv_cache.shape[2]` 等于 `1` 成立时，转到局部返回分支。 [_sparse_mla_sm120.py 第 210 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_sparse_mla_sm120.py#L210)

<a id="read-a4f5648d8a2f6b"></a> `lse.dtype != torch.float32`。当 `lse.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 404 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L404)

<a id="read-5df5a5efc46fc4"></a> `out.dtype not in _SUPPORTED_OUT_DTYPES`。当 `out.dtype` 不属于 `_SUPPORTED_OUT_DTYPES` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 388 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L388)

<a id="read-679be15ce36fe8"></a> `out_dtype not in _SUPPORTED_OUT_DTYPES`。当 `out_dtype` 不属于 `_SUPPORTED_OUT_DTYPES` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 372 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L372)

<a id="read-feb79884c7d316"></a> `out_lse.device != self._device`。当 `out_lse.device` 不等于 `self._device` 成立时，拒绝或抛错。 [_sparse_mla_sm120.py 第 598 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_sparse_mla_sm120.py#L598)

<a id="read-de7ecf14449561"></a> `out_lse.dtype != torch.float32`。当 `out_lse.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [_sparse_mla_sm120.py 第 594 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_sparse_mla_sm120.py#L594)

<a id="read-86f411e35588e0"></a> `out_lse.ndim != 2 or any((out_lse.size(d) < need[d] for d in range(2)))`。当 （`out_lse.ndim` 不等于 `2`） 或 （`any((out_lse.size(d) < need[d] for d in range(2)))`） 成立时，拒绝或抛错。 [_sparse_mla_sm120.py 第 589 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_sparse_mla_sm120.py#L589)

<a id="read-07ade03eb1dcfb"></a> `q.dtype != k.dtype or q.dtype != v.dtype`。当 （`q.dtype` 不等于 `k.dtype`） 或 （`q.dtype` 不等于 `v.dtype`） 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L94)

<a id="read-37649e107530db"></a> `q.shape != k.shape or q.shape != v.shape`。当 （`q.shape` 不等于 `k.shape`） 或 （`q.shape` 不等于 `v.shape`） 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L89)

<a id="read-14a6e1850651c7"></a> `q_fp4.dtype != torch.uint8 or k_fp4.dtype != torch.uint8 or v_fp4_t.dtype != torch.uint8`。当 （`q_fp4.dtype` 不等于 `torch.uint8`） 或 （`k_fp4.dtype` 不等于 `torch.uint8`） 或 （`v_fp4_t.dtype` 不等于 `torch.uint8`） 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L230)

<a id="read-9d90d516cc2b06"></a> `q_fp4.ndim != 4`。当 `q_fp4.ndim` 不等于 `4` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 243 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L243)

<a id="read-2adc5bc121eb18"></a> `q_scale.dtype != torch.float8_e4m3fn or k_scale.dtype != torch.float8_e4m3fn`。当 （`q_scale.dtype` 不等于 `torch.float8_e4m3fn`） 或 （`k_scale.dtype` 不等于 `torch.float8_e4m3fn`） 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L236)

<a id="read-7b6955dc4c41a5"></a> `qk_correction.dtype != torch.float32`。当 `qk_correction.dtype` 不等于 `torch.float32` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L240)

<a id="read-96ad97a51c7e57"></a> `qk_correction.ndim != 4 or qk_correction.shape[0] != batch or qk_correction.shape[1] != num_heads`。当 （`qk_correction.ndim` 不等于 `4`） 或 （`qk_correction.shape[0]` 不等于 `batch`） 或 （`qk_correction.shape[1]` 不等于 `num_heads`） 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 281 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L281)

<a id="read-6e7ecd9281b189"></a> `qk_correction.shape[-1] != seq_len`。当 `qk_correction.shape[-1]` 不等于 `seq_len` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L295)

<a id="read-fcca79eff7ab89"></a> `qk_correction.shape[2] != expected_delta_groups`。当 `qk_correction.shape[2]` 不等于 `expected_delta_groups` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 290 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L290)

<a id="read-167ecded6d8a7f"></a> `sm_scale is not None and softmax_scale is not None`。当 （`sm_scale` 对象不同于 `None`） 且 （`softmax_scale` 对象不同于 `None`） 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L366)

<a id="read-e974b2f0c9d472"></a> `tensor.device != ref.device`。当 `tensor.device` 不等于 `ref.device` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 57 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L57)

<a id="read-fa55de5de970be"></a> `tensor.dtype not in _SUPPORTED_QKV_DTYPES`。当 `tensor.dtype` 不属于 `_SUPPORTED_QKV_DTYPES` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L79)

<a id="read-732acad5a57be2"></a> `tensor.ndim != 4`。当 `tensor.ndim` 不等于 `4` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 84 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L84)

<a id="read-288e593046631a"></a> `tensor.shape[-1] != _D_V`。当 `tensor.shape[-1]` 不等于 `_D_V` 成立时，拒绝或抛错。 [_sparse_mla_sm120.py 第 141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_sparse_mla_sm120.py#L141)

<a id="read-edf88ae5c5a0ec"></a> `tuple(k_scale.shape) != expected_sf_qk`。当 `tuple(k_scale.shape)` 不等于 `expected_sf_qk` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L270)

<a id="read-d9c1828111117e"></a> `tuple(lse.shape) != (batch, num_heads, seq_len)`。当 `tuple(lse.shape)` 不等于 `(batch, num_heads, seq_len)` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 400 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L400)

<a id="read-875c9d98a421ea"></a> `tuple(out.shape) != (batch, num_heads, seq_len, head_dim)`。当 `tuple(out.shape)` 不等于 `(batch, num_heads, seq_len, head_dim)` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 384 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L384)

<a id="read-d4aa1c392adbe0"></a> `tuple(q_scale.shape) != expected_sf_qk`。当 `tuple(q_scale.shape)` 不等于 `expected_sf_qk` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 266 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L266)

<a id="read-b3ce16cc58f796"></a> `tuple(v_fp4_t.shape) != expected_v`。当 `tuple(v_fp4_t.shape)` 不等于 `expected_v` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L262)

<a id="read-75d703084d9642"></a> `tuple(v_scale_t.shape) != expected_v_scale`。当 `tuple(v_scale_t.shape)` 不等于 `expected_v_scale` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L276)

<a id="read-ff4f6bcb7eb414"></a> `v_scale_t.dtype != torch.float8_e4m3fn`。当 `v_scale_t.dtype` 不等于 `torch.float8_e4m3fn` 成立时，拒绝或抛错。 [nvfp4_attention_sm120.py 第 238 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/nvfp4_attention_sm120.py#L238)

[返回SM120 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
