# PORTABLE · 配置与计算方式

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-3bd4e18d46c549a"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。配置 `self.threads_per_cta` 在本体取 `self.threads_per_warp * len((self.mma_warp_id, self.load_tma_warp_id, self.load_pt_warp_id, *self.compute_warp_ids, *self.correction_warp_ids, *self.empty_warp_ids))`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L248)

<a id="contract-4dc63427862f847"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。配置 `softmax_exchange_sync_bar` 在本体取 `self.softmax_exchange_sync_bar_1 if is_second_compute_warp else self.softmax_exchange_sync_bar_0`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2991)

<a id="contract-7191fd40b6de224"></a> `GemmTmaBase.make_tma_epilogue_atoms_and_tensors`。配置 `(tma_atom_c, tma_tensor_c)` 在本体取 `(None, None)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L613)

<a id="contract-9740fdf0c73e655"></a> `GemmTmaBase.make_tma_epilogue_atoms_and_tensors`。配置 `(tma_atom_d, tma_tensor_d)` 在本体取 `(None, None)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L601)

<a id="contract-03350873748e083"></a> `GemmTmaBase.make_tma_load_atoms_and_tensors`。配置 `(tma_atom_a, tma_tensor_a)` 在本体取 `(None, None)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L576)

<a id="contract-5600bde3a8d80a3"></a> `GroupedQueryAttentionDecode.decode`。配置 `stensor_align` 在本体取 `128`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L537)

<a id="contract-f588ccf64035bec"></a> `GroupedQueryAttentionDecodePaged.decode`。配置 `stensor_align` 在本体取 `128`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L541)

<a id="contract-df8d893aba7e80c"></a> `make_packgqa_tiled_tma_atom`。配置 `shape_packed` 在本体取 `((qhead_per_kvhead, T.shape[0][1]), *[T.shape[i] for i in range(1, head_idx)], T.shape[0][0] // qhead_per_kvhead, *[T.shape[i] for i in range(head_idx, len(T.shape))])`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L71)

<a id="contract-76e6dd11334d950"></a> `make_packgqa_tiled_tma_atom`。配置 `shape_packed` 在本体取 `((qhead_per_kvhead, T.shape[0][1]), *[T.shape[i] for i in range(1, head_idx)], T.shape[0][0] // qhead_per_kvhead, *[T.shape[i] for i in range(head_idx, len(T.shape))])`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pack_gqa.py#L75)

<a id="contract-718ccc46899ae16"></a> `make_packgqa_tiled_tma_atom`。配置 `shape_packed` 在本体取 `((qhead_per_kvhead, T.shape[0][1]), *[T.shape[i] for i in range(1, head_idx)], T.shape[0][0] // qhead_per_kvhead, *[T.shape[i] for i in range(head_idx, len(T.shape))])`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L71)

<a id="contract-9ac5ce55b640732"></a> `pack_gqa_layout`。配置 `stride_packed` 在本体取 `((head_stride, T.stride[0]), *[T.stride[i] for i in range(1, head_idx)], head_stride * qhead_per_kvhead, *[T.stride[i] for i in range(head_idx + 1, len(T.shape))])`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L34)

<a id="contract-e95e0b06f07301f"></a> `pack_gqa_layout`。配置 `stride_packed` 在本体取 `((head_stride, T.stride[0]), *[T.stride[i] for i in range(1, head_idx)], head_stride * qhead_per_kvhead, *[T.stride[i] for i in range(head_idx + 1, len(T.shape))])`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pack_gqa.py#L34)

<a id="contract-568f95602a804f9"></a> `pack_gqa_layout`。配置 `stride_packed` 在本体取 `((head_stride, T.stride[0]), *[T.stride[i] for i in range(1, head_idx)], head_stride * qhead_per_kvhead, *[T.stride[i] for i in range(head_idx + 1, len(T.shape))])`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L34)

<a id="contract-5013e7875cdc193"></a> `unpack_gqa_layout`。配置 `shape_unpacked` 在本体取 `(T.shape[0][1], *[T.shape[i] for i in range(1, head_idx)], T.shape[head_idx] * qhead_per_kvhead, *[T.shape[i] for i in range(head_idx + 1, len(T.shape))])`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L100)

<a id="contract-475e0fd4bfd6ec4"></a> `unpack_gqa_layout`。配置 `shape_unpacked` 在本体取 `(T.shape[0][1], *[T.shape[i] for i in range(1, head_idx)], T.shape[head_idx] * qhead_per_kvhead, *[T.shape[i] for i in range(head_idx + 1, len(T.shape))])`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L100)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
