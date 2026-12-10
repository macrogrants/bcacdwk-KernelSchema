# PORTABLE · 输入与测试条件（15）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4f0fe409cf375"></a> `_run_mask_test`。分支 `needs_backward`。断言要求 以下条件不成立（`torch.isnan(dq_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L447)

<a id="rule-6ee1b5f1cc829"></a> `_run_mask_test`。分支 `needs_backward`。断言要求 以下条件不成立（`torch.isnan(dv_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L449)

<a id="rule-e7931706f7d72"></a> `_run_varlen_global_mask_test`。抛出 `ValueError` 的分支条件为 `(非（mask_name == 'global_packed_doc'）) and (非（mask_name == 'global_ima'）) and (非（mask_name == 'global_causal_window'）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L536)

<a id="rule-a0c6d9ff68c35"></a> `_run_varlen_mask_test`。抛出 `ValueError` 的分支条件为 `(非（mask_name == 'document'）) and (非（mask_name == 'ima'）) and (非（mask_name in STATIC_MASKS）) and (非（mask_name in PARAMETERIZED_MASK_FACTORIES）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L344)

<a id="rule-641819982f0e3"></a> `_shape_rank`。抛出 `ValueError` 的分支条件为 `shape` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor_indexing.py#L42)

<a id="rule-6d50e99359852"></a> `_slice_workspace`。抛出 `RuntimeError` 的分支条件为 `workspace.numel()` 小于 `required_elts`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L153)

<a id="rule-eee9e8058c316"></a> `_sm100_dense_tma_cta_v_map`。断言要求 `cols` 等于 `atom_k * rest_k`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L166)

<a id="rule-aefc18b2b0781"></a> `_sm100_dense_tma_cta_v_map`。断言要求 `rows` 等于 `atom_l * rest_l`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L163)

<a id="rule-343123d6ea619"></a> `_sm100_dense_tma_cta_v_map_from_shape`。断言要求 `cols % k_inst` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L196)

<a id="rule-077f9a54aadd3"></a> `_softmax_backward`。断言要求 `dy.dim()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L382)

<a id="rule-54f5142c4f07d"></a> `_softmax_backward`。断言要求 `dy.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L385)

<a id="rule-03760259ffbc0"></a> `_softmax_backward`。断言要求 `dy.shape` 等于 `y.shape`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L384)

<a id="rule-2d655a0fc5fc0"></a> `_softmax_backward`。断言要求 `y.dim()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L383)

<a id="rule-5aee0e5d4ebfc"></a> `_softmax_backward`。断言要求 `y.dtype` 等于 `dy.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L386)

<a id="rule-7f5cacf26c79f"></a> `_softmax_fwd`。断言要求 `x.dim()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L201)

<a id="rule-406e5635d9d07"></a> `_softmax_fwd`。断言要求 `x.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L202)

<a id="rule-ccccb8f40413b"></a> `_tmem_dp_stride`。断言要求 （`dtype.width` 不超过 `32`） 且 （`32 % dtype.width` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L29)

<a id="rule-740bc1b55781b"></a> `_topk_bwd`。断言要求 `dvalues.dim()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L479)

<a id="rule-5493c6444d726"></a> `_topk_bwd`。断言要求 `dvalues.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L483)

<a id="rule-b180f1ccb922f"></a> `_topk_bwd`。断言要求 `indices.dim()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L482)

<a id="rule-87f978756dc62"></a> `_topk_bwd`。分支 `values is not None`。断言要求 `values.dim()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L481)

<a id="rule-9aa377a6df57a"></a> `_topk_fwd`。断言要求 `x.dim()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L246)

<a id="rule-df093284fbb21"></a> `_topk_fwd`。断言要求 `x.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L247)

<a id="rule-716c34fb01528"></a> `_topk_fwd`。断言要求 （`k` 大于 `0`） 且 （`k` 不超过 `x.shape[1]`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L248)

<a id="rule-18982e6a47dca"></a> `_torch_to_cutlass`。抛出 `TypeError` 的分支条件为 `dtype` 不属于 `_TORCH_TO_CUTLASS_DTYPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L50)

<a id="rule-4e15639ebc18b"></a> `_tuning_key`。抛出 `AutotuneError` 的分支条件为 `missing_name` 对象不同于 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/compiler.py#L49)

<a id="rule-0eb320f4cc1ea"></a> `_unsupported_training_features`。抛出 `NotImplementedError` 的分支条件为 `unsupported`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L489)

<a id="rule-99a24a8fecd0b"></a> `_validate_cu_seqlens`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`tensor.is_cuda`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L344)

<a id="rule-c9c239ed884a0"></a> `_validate_cu_seqlens`。抛出 `TypeError` 的分支条件为 `tensor.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L338)

<a id="rule-4a59e88b4e28a"></a> `_validate_cu_seqlens`。抛出 `ValueError` 的分支条件为 `first` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L348)

<a id="rule-0e3eded86d13e"></a> `_validate_cu_seqlens`。抛出 `ValueError` 的分支条件为 `tensor.ndim` 不等于 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L330)

<a id="rule-eac7e6ba4fe5f"></a> `_validate_cu_seqlens`。抛出 `ValueError` 的分支条件为 `tensor.numel()` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L332)

<a id="rule-14ef2a4ef2bfe"></a> `_validate_cu_seqlens`。抛出 `ValueError` 的分支条件为 `tensor.stride(0)` 不等于 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L340)

<a id="rule-998a870557803"></a> `_validate_cu_seqlens`。抛出 `ValueError` 的分支条件为 （`batch_size` 对象不同于 `None`） 且 （`tensor.shape` 不等于 `(batch_size + 1,)`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L334)

<a id="rule-b3c755131c18b"></a> `_validate_cu_seqlens`。抛出 `ValueError` 的分支条件为 （`tensor.numel()` 大于 `1`） 且 （`bool(torch.any(tensor[1:] < tensor[:-1]).item())`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L356)

<a id="rule-ed081790a8a4a"></a> `_validate_cu_seqlens`。抛出 `ValueError` 的分支条件为 （`total_tokens` 对象不同于 `None`） 且 （`last` 不等于 `total_tokens`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L352)

<a id="rule-3050051a0a3dc"></a> `_validate_head_dims`。抛出 `ValueError` 的分支条件为 （`head_dim` 不等于 `head_dim_v`） 或 （以下条件不成立（`MIN_SUPPORTED_HEAD_DIM` 不超过 `head_dim` 不超过 `SM90_SUPPORTED_HEAD_DIM`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L127)

<a id="rule-5ce60186b1f30"></a> `_validate_head_dims`。分支 `compute_capability == 9`。断言要求 （`is_sm90_range`） 且 （`head_dim % alignment` 等于 `0`） 且 （`head_dim_v % alignment` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L104)

<a id="rule-3367f2397b6ac"></a> `_validate_head_dims`。分支 `compute_capability == 9`。断言要求 （`is_sm90_range`） 且 （`head_dim % alignment` 等于 `0`） 且 （`head_dim_v % alignment` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L108)

<a id="rule-a1062c0a1db48"></a> `_validate_head_dims`。分支 `非（compute_capability == 9）；compute_capability in [10, 11]`。断言要求 （（`is_standard_range`） 或 （`is_deepseek_shape`） 或 （`is_deepseek_mla_absorbed_shape`） 或 （`is_dedicate_kernel_shape`）） 且 （`head_dim % alignment` 等于 `0`） 且 （`head_dim_v % alignment` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L109)

<a id="rule-4ded516d33271"></a> `_validate_head_dims`。分支 `非（compute_capability == 9）；compute_capability in [10, 11]`。断言要求 （（`is_standard_range`） 或 （`is_deepseek_shape`）） 且 （`head_dim % alignment` 等于 `0`） 且 （`head_dim_v % alignment` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L113)

<a id="rule-ce202e47a224a"></a> `_validate_max_seqlen_for_cu_seqlens`。抛出 `TypeError` 的分支条件为 （`isinstance(max_seqlen, bool)`） 或 （以下条件不成立（`isinstance(max_seqlen, int)`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L367)

<a id="rule-91888b71c47cf"></a> `_validate_max_seqlen_for_cu_seqlens`。抛出 `ValueError` 的分支条件为 `max_seqlen` 对象是 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L365)

<a id="rule-a2b6625557c5b"></a> `_validate_max_seqlen_for_cu_seqlens`。抛出 `ValueError` 的分支条件为 `max_seqlen` 小于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L371)

<a id="rule-c670622671245"></a> `_validate_max_seqlen_for_cu_seqlens`。抛出 `ValueError` 的分支条件为 `max_seqlen` 小于 `actual_max`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L378)

<a id="rule-d100ffa85fe11"></a> `_validate_qkv_common`。抛出 `TypeError` 的分支条件为 `q.dtype` 不属于 `torch2cute_dtype_map`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L447)

<a id="rule-1597ab23864ed"></a> `_validate_qkv_common`。抛出 `TypeError` 的分支条件为 （`q.dtype` 不等于 `k.dtype`） 或 （`q.dtype` 不等于 `v.dtype`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L449)

<a id="rule-0e346eedbef39"></a> `_validate_qkv_common`。抛出 `ValueError` 的分支条件为 `k.ndim` 不等于 `kv_rank`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L406)

<a id="rule-8649935cfd088"></a> `_validate_qkv_common`。抛出 `ValueError` 的分支条件为 `k.shape[-1]` 不等于 `head_dim`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L427)

<a id="rule-81ed8ae9ddf86"></a> `_validate_qkv_common`。抛出 `ValueError` 的分支条件为 `k.shape` 不等于 `expected_k_shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L443)

<a id="rule-1cfc473fa84c8"></a> `_validate_qkv_common`。抛出 `ValueError` 的分支条件为 `num_head % num_head_kv` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L460)

<a id="rule-8732a888f2826"></a> `_validate_qkv_common`。抛出 `ValueError` 的分支条件为 `q.ndim` 不等于 `q_rank`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L404)

<a id="rule-7b026c7f216bc"></a> `_validate_qkv_common`。抛出 `ValueError` 的分支条件为 `v.ndim` 不等于 `kv_rank`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L408)

<a id="rule-86a7cc4290545"></a> `_validate_qkv_common`。抛出 `ValueError` 的分支条件为 `v.shape` 不等于 `expected_v_shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L445)

<a id="rule-a6068e92bbb06"></a> `_validate_qkv_common`。抛出 `ValueError` 的分支条件为 （`v.shape[-3]` 不等于 `seqlen_k`） 或 （`v.shape[-2]` 不等于 `num_head_kv`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L429)

<a id="rule-88752466901cd"></a> `_validate_sm80_arch`。抛出 `RuntimeError` 的分支条件为 `arch` 小于 `80`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L235)

<a id="rule-029ac59afdd56"></a> `_validate_sm80_arch`。抛出 `RuntimeError` 的分支条件为 `cute_arch` 小于 `Arch.sm_80`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L240)

<a id="rule-09bcf86db5a53"></a> `_validate_sm80_head_dims`。抛出 `ValueError` 的分支条件为 （`head_dim` 不等于 `head_dim_v`） 或 （以下条件不成立（`min_head_dim` 不超过 `head_dim` 不超过 `SM80_SUPPORTED_HEAD_DIM`）） 或 （`head_dim % SM80_FWD_SPLIT_D_CHUNK` 不等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L147)

<a id="rule-9b05856c31b6f"></a> `_validate_sm90_arch`。抛出 `RuntimeError` 的分支条件为 `arch // 10` 不等于 `9`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L212)

<a id="rule-594fbbc8f2019"></a> `_validate_sm90_arch`。抛出 `RuntimeError` 的分支条件为 `cute_arch` 小于 `Arch.sm_90a`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L218)

<a id="rule-a43792b174195"></a> `_validate_tensor`。抛出 `RuntimeError` 的分支条件为 `tensor.device` 不等于 `expected_device`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L200)

<a id="rule-30272dd0e0f6f"></a> `_validate_tensor`。抛出 `TypeError` 的分支条件为 `tensor.dtype` 不等于 `expected_dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L196)

<a id="rule-5352e1d5ee825"></a> `_validate_tensor`。抛出 `ValueError` 的分支条件为 `tensor.shape` 不等于 `expected_shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L192)

<a id="rule-d3e7170dda381"></a> `_validate_tensor`。抛出 `ValueError` 的分支条件为 `tensor` 对象是 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L190)

<a id="rule-2257c102c2893"></a> `_validate_tensor`。断言要求 `t.device` 等于 `expected_device`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L247)

<a id="rule-7922679726e8c"></a> `_validate_tensor`。断言要求 `t.device` 等于 `expected_device`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L243)

<a id="rule-43b83260005b5"></a> `_validate_tensor`。断言要求 `t.device` 等于 `expected_device`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L136)

<a id="rule-9d2ff7143dc76"></a> `_validate_tensor`。断言要求 `t.dtype` 等于 `expected_dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L246)

<a id="rule-7579f44549793"></a> `_validate_tensor`。断言要求 `t.dtype` 等于 `expected_dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L242)

<a id="rule-d10d2051618fa"></a> `_validate_tensor`。断言要求 `t.dtype` 等于 `expected_dtype`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L133)

<a id="rule-9e596165895dc"></a> `_validate_tensor`。断言要求 `t.is_cuda`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L139)

<a id="rule-af80e0eb9c07b"></a> `_validate_tensor`。断言要求 `t.shape` 等于 `expected_shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L245)

<a id="rule-3bcaefd73010b"></a> `_validate_tensor`。断言要求 `t.shape` 等于 `expected_shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L241)

<a id="rule-8eadee51ad8bd"></a> `_validate_tensor`。断言要求 `t.shape` 等于 `expected_shape`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L130)

<a id="rule-7a35e54441847"></a> `_validate_tensor`。分支 `not is_fake_mode()`。断言要求 `t.is_cuda`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L249)

<a id="rule-1ba385bce3937"></a> `_validate_tensor`。分支 `not is_fake_mode()`。断言要求 `t.is_cuda`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L245)

<a id="rule-81189176ba1ec"></a> `_validate_training_dtype`。抛出 `TypeError` 的分支条件为 `q.dtype` 不属于 `torch2cute_dtype_map`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L316)

<a id="rule-f5730e071fa7f"></a> `_validate_varlen_custom_bwd_features`。抛出 `NotImplementedError` 的分支条件为 `local`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L562)

<a id="rule-3403b8011ce77"></a> `_validate_varlen_custom_bwd_features`。抛出 `NotImplementedError` 的分支条件为 `softcap` 不等于 `0.0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L554)

<a id="rule-e284e7a9475d8"></a> `_verify_deadlock_freedom`。断言要求 `found`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1961)

<a id="rule-907cde1da2e1d"></a> `_verify_deadlock_freedom`。分支 `not found and full_q_cnt is not None；full_q_idx[b, h, target_n, i].item() == m`。断言要求 `dq_wo_full[b, h, target_n, i].item()` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1956)

<a id="rule-86ba977d41154"></a> `_verify_deadlock_freedom`。分支 `q_mask_idx[b, h, target_n, i].item() == m`。断言要求 `dq_wo[b, h, target_n, i].item()` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1947)

<a id="rule-bba66ed5e72a9"></a> `_verify_unique_ranks_per_m_block`。断言要求 `lock_vals` 等于 `set(range(total))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1995)

<a id="rule-c94d135ed1fe3"></a> `add_network_from_string`。返回 `False` 的分支条件为 `detected_size` 不等于 `size`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/generate_sorting_networks.py#L166)

<a id="rule-d5119796e432c"></a> `add_rmsnorm_fp4quant`。断言要求 `block_size` 属于 `[16, 32]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L1187)

<a id="rule-a7404252ade6a"></a> `add_rmsnorm_fp4quant`。断言要求 `hidden_size % block_size` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L1185)

<a id="rule-1e59a3accb16d"></a> `add_rmsnorm_fp4quant`。断言要求 `hidden_size` 至少为 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L1186)

<a id="rule-a4c49047fd218"></a> `alias_acc_as_tmem`。断言要求 `cols` 不超过 `acc_cols * elems_per_col`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L230)

<a id="rule-5b2105e8b1069"></a> `alias_acc_as_tmem`。断言要求 `dtype.width` 不超过 `32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L228)

<a id="rule-1accfc1e16111"></a> `alias_acc_as_tmem`。断言要求 `rows` 属于 `(64, 128)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L227)

<a id="rule-2d383d4153dea"></a> `apply_rotary`。断言要求 `cos.dtype` 等于 `sin.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L484)

<a id="rule-c241b0cdfa8ed"></a> `apply_rotary`。断言要求 `headdim % 8` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L502)

<a id="rule-7de444b4fd388"></a> `apply_rotary`。断言要求 `headdim` 不超过 `512`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L501)

<a id="rule-46ef8e718e4d5"></a> `apply_rotary`。断言要求 `rotary_dim % 8` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L503)

<a id="rule-9c753b82c989c"></a> `apply_rotary`。断言要求 `rotary_dim` 不超过 `headdim`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L500)

<a id="rule-eb82e35d52160"></a> `apply_rotary`。断言要求 `seqlen_ro` 至少为 `seqlen`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L504)

<a id="rule-861ff4ba3edbc"></a> `apply_rotary`。断言要求 `x.dtype` 属于 `supported_types`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L483)

<a id="rule-44c80c47c8c6c"></a> `apply_rotary`。断言要求 （`cos.dtype` 属于 `supported_types`） 且 （`sin.dtype` 属于 `supported_types`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L485)

<a id="rule-c4272b7ca3917"></a> `apply_rotary`。分支 `非（not is_varlen）`。断言要求 `cu_seqlens.dtype` 等于 `torch.int32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L494)

<a id="rule-1fb1ae069139a"></a> `apply_rotary`。分支 `非（not is_varlen）`。断言要求 `max_seqlen` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L493)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
