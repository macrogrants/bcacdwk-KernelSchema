# PORTABLE · 输入与测试条件（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-073be8f87297d"></a> `BatchPrefillCuteDSLWrapper._validate_run_inputs`。抛出 `ValueError` 的分支条件为 `tensor.dtype` 不等于 `self._q_data_type`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L375)

<a id="rule-ea033482f0a69"></a> `BatchPrefillCuteDSLWrapper._validate_run_inputs`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.device` 不等于 `self._device`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L401)

<a id="rule-fd868f4048259"></a> `BatchPrefillCuteDSLWrapper.plan`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L245)

<a id="rule-d8bdfb4fe6c78"></a> `BatchPrefillCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 `q_data_type` 不属于 `_dtype_map`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L275)

<a id="rule-32df3a6b131f7"></a> `BatchPrefillCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 （`self._has_params`） 且 （以下条件不成立（`ep.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L297)

<a id="rule-f4d94f33c7a87"></a> `BatchPrefillCuteDSLWrapper.plan`。断言要求 `num_qo_heads % num_kv_heads` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L250)

<a id="rule-9b0ab99aaae5f"></a> `BatchPrefillCuteDSLWrapper.plan`。断言要求 （`head_dim_vo` 对象是 `None`） 或 （`head_dim_vo` 等于 `head_dim_qk`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L254)

<a id="rule-a47e81676b9fa"></a> `BatchPrefillCuteDSLWrapper.run`。抛出 `RuntimeError` 的分支条件为 `self._compiled_fmha` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L433)

<a id="rule-f5258fcf3cea6"></a> `BitOrder.exchange`。断言要求 `0` 不超过 `bit_shift` 不超过 `len(self.v)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L141)

<a id="rule-97c3f650f81e7"></a> `BitOrder.exchange`。断言要求 `len(new_thread_bits)` 等于 `len(self.t)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L145)

<a id="rule-3b7024dfa2b91"></a> `BitOrder.exchange`。断言要求 `len(new_value_bits)` 等于 `len(self.v)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L146)

<a id="rule-78beae800c991"></a> `BitOrder.initial`。断言要求 `0` 不超过 `log_copy_vecsize` 不超过 `log_ept`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L107)

<a id="rule-639254e51a4ee"></a> `BitOrder.initial`。断言要求 `len(thread_bits)` 等于 `log_threads_per_transform`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L112)

<a id="rule-b448c4344248a"></a> `BitOrder.initial`。断言要求 `len(value_bits)` 等于 `log_ept`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L113)

<a id="rule-9913f479f77da"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.k_major_mode != cute.nvgpu.OperandMajorMode.K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L172)

<a id="rule-6748f6bb4dce5"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.q_major_mode != cute.nvgpu.OperandMajorMode.K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L170)

<a id="rule-97fa089e72d97"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.v_major_mode != cute.nvgpu.OperandMajorMode.MN)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L174)

<a id="rule-df965b94a5be6"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.q_dtype != self.k_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L178)

<a id="rule-ca4fbdfdb1e2e"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L180)

<a id="rule-6a827718d8f4b"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `ValueError` 的分支条件为 `cutlass.const_expr(smem_bytes > smem_capacity)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L238)

<a id="rule-af9b197ff7dd2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.q_dtype != self.k_dtype or self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L371)

<a id="rule-e4e1be94f1ca2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`。断言要求 `kc_copy_size` 等于 `vc_copy_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L649)

<a id="rule-16d8822ce4f25"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.can_implement`。返回 `False` 的分支条件为 `K` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3708)

<a id="rule-7ae4d3c0727be"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.can_implement`。返回 `False` 的分支条件为 `S` 小于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3706)

<a id="rule-9812b85da1322"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.can_implement`。返回 `False` 的分支条件为 `in_dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3688)

<a id="rule-fdb012d76080a"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.can_implement`。返回 `False` 的分支条件为 `mma_qk_tiler_mn[0]` 小于 `H`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3701)

<a id="rule-3af5770f0158f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.can_implement`。返回 `False` 的分支条件为 `out_dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3690)

<a id="rule-109a559af8bd8"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.can_implement`。返回 `False` 的分支条件为 （`L` 不等于 `512`） 或 （`R` 不等于 `64`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3686)

<a id="rule-ba906d9855d89"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.can_implement`。返回 `False` 的分支条件为 （`acc_dtype` 不等于 `cutlass.Float32`） 或 （`lse_dtype` 不等于 `cutlass.Float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3692)

<a id="rule-c6047b44b8fba"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.can_implement`。返回 `False` 的分支条件为 （`is_var_split_kv`） 且 （以下条件不成立（`is_var_seq`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3699)

<a id="rule-093b1b2f5ad1b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.can_implement`。返回 `False` 的分支条件为 （`mma_qk_tiler_mn[0]` 不等于 `mma_pv_tiler_mn[0]`） 或 （`mma_qk_tiler_mn[0]` 不等于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3697)

<a id="rule-bd11db46ace3f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.can_implement`。返回 `False` 的分支条件为 （`mma_qk_tiler_mn[1] % page_size` 不等于 `0`） 或 （`page_size` 等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3695)

<a id="rule-d79397be6a88a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.q_dtype != self.k_dtype or self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L413)

<a id="rule-1317490e02f32"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.can_implement`。返回 `False` 的分支条件为 `K` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4109)

<a id="rule-0c41839f716b3"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.can_implement`。返回 `False` 的分支条件为 `S` 小于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4107)

<a id="rule-820e793eb3771"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.can_implement`。返回 `False` 的分支条件为 `in_dtype` 不属于 `[cutlass.Float8E4M3FN]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4089)

<a id="rule-b1c005da1fdcf"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.can_implement`。返回 `False` 的分支条件为 `mma_qk_tiler_mn[0]` 小于 `H`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4102)

<a id="rule-6bb0a5b2121ee"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.can_implement`。返回 `False` 的分支条件为 `out_dtype` 不属于 `[cutlass.Float8E4M3FN, cutlass.BFloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4091)

<a id="rule-c70814140330d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.can_implement`。返回 `False` 的分支条件为 （`L` 不等于 `512`） 或 （`R` 不等于 `64`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4087)

<a id="rule-f1e3b6c8b54a0"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.can_implement`。返回 `False` 的分支条件为 （`acc_dtype` 不等于 `cutlass.Float32`） 或 （`lse_dtype` 不等于 `cutlass.Float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4093)

<a id="rule-affee4b6aba98"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.can_implement`。返回 `False` 的分支条件为 （`is_var_split_kv`） 且 （以下条件不成立（`is_var_seq`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4100)

<a id="rule-3eadd2c9156fe"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.can_implement`。返回 `False` 的分支条件为 （`mma_qk_tiler_mn[0]` 不等于 `mma_pv_tiler_mn[0]`） 或 （`mma_qk_tiler_mn[0]` 不等于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4098)

<a id="rule-821e9e56ae46e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.can_implement`。返回 `False` 的分支条件为 （`mma_qk_tiler_mn[1] % page_size` 不等于 `0`） 或 （`page_size` 等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4096)

<a id="rule-c8bfe6920b8e8"></a> `BlackwellMultiLatentAttentionForward.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.q_dtype != self.k_dtype or self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L109)

<a id="rule-51ae78da401a4"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.q_dtype != self.k_dtype or self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L116)

<a id="rule-cb285f51016c8"></a> `BlockSparsityKernel.__call__`。分支 `const_expr(self.compute_full_blocks)`。断言要求 （`full_cnt` 对象不同于 `None`） 且 （`full_idx` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L81)

<a id="rule-295ae01cc4083"></a> `BlockSparsityKernel.__call__`。分支 `const_expr(self.compute_full_blocks)`。断言要求 （`self.full_cnt` 对象不同于 `None`） 且 （`self.full_idx` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L60)

<a id="rule-c4955d1ead192"></a> `BlockSparsityKernel.__call__`。分支 `非（const_expr(not self.is_varlen_q)）`。断言要求 `const_expr(mCuTotalMBlocks is not None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L88)

<a id="rule-af8d8beb401dd"></a> `BoundMMA.clone_frag_A`。断言要求 `self.frag_A` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L492)

<a id="rule-1eb0eaf8a2874"></a> `BoundMMASm100.t2r_C`。断言要求 （`epi_tile` 对象不同于 `None`） 或 （`num_cols` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L635)

<a id="rule-d612ecc175aef"></a> `ColVecReduce.end_loop`。分支 `const_expr(epi_coord[1] == epi_tile_shape[1] - 1)`。断言要求 `lanes_in_N` 等于 `1 << int(math.log2(lanes_in_N))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L912)

<a id="rule-f691063c2dfc7"></a> `ColVecReduce.end_loop`。分支 `const_expr(epi_coord[1] == epi_tile_shape[1] - 1)；const_expr(lanes_in_N > 1)`。断言要求 `lane_layout_MN.stride[1]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L920)

<a id="rule-f5f0070962d68"></a> `Complex64.__c_pointers__`。抛出 `ValueError` 的分支条件为 以下条件不成立（`isinstance(self.value, float)`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/complex.py#L187)

<a id="rule-fca3c83ccc276"></a> `Complex64.__init__`。抛出 `TypeError` 的分支条件为 `isinstance(x, ir.Value)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/complex.py#L84)

<a id="rule-9cb317d6147ef"></a> `CorrectionRole.epilog`。断言要求 `self.epi_tile` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L182)

<a id="rule-89fa9f3ef11e8"></a> `CorrectionRole.epilog`。断言要求 `self.o_dtype` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L181)

<a id="rule-534d0aba2f3a9"></a> `CpasyncGatherKVManager.compute_bitmask`。断言要求 `cute.size(self.rTopk_NonInterleaved)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L172)

<a id="rule-f288170e08e0c"></a> `CpasyncGatherKVManager.compute_bitmask`。断言要求 `self.cpasync_barrier` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L169)

<a id="rule-cf59ebfae6e92"></a> `CpasyncGatherKVManager.compute_bitmask`。断言要求 `self.pipeline_bitmask` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L168)

<a id="rule-76e031d911cad"></a> `CpasyncGatherKVManager.create`。断言要求 `cute.arch.WARP_SIZE % gmem_threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L89)

<a id="rule-e6042fac3da97"></a> `CpasyncGatherKVManager.create`。断言要求 `gmem_k_block_size % async_copy_elems` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L87)

<a id="rule-55b9f9ab81d94"></a> `CpasyncGatherKVManager.create`。断言要求 `hdim % 64` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L75)

<a id="rule-d85defa8af9ca"></a> `CpasyncGatherKVManager.create`。断言要求 `hdim_v // num_hdimv_splits // cta_group_size % 64` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L76)

<a id="rule-e6da1828d2e90"></a> `CpasyncGatherKVManager.create`。断言要求 `num_threads % cute.arch.WARP_SIZE` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L77)

<a id="rule-7d1333f9dcb7b"></a> `CpasyncGatherKVManager.create`。断言要求 `num_threads` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L74)

<a id="rule-d569e142b922c"></a> `CpasyncGatherKVManager.create`。断言要求 `tile_n % num_threads` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L73)

<a id="rule-4dfefdc5259c8"></a> `CpasyncGatherKVManager.load_X`。断言要求 `K_or_V` 属于 `('K', 'V')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L227)

<a id="rule-bb8a90fe60bfe"></a> `CrossEntropy.__call__`。断言要求 `mX.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L82)

<a id="rule-93c91b37cb42e"></a> `CrossEntropy.__call__`。分支 `const_expr(mdX is not None)`。断言要求 `mdX.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L86)

<a id="rule-0a7eef1a13ff4"></a> `CrossEntropy.kernel`。分支 `row < shape[0] and tXcX[0][1] == 0 and (not should_ignore)；非（const_expr(cute.rank(mTargetLogit.shape) == 2)）`。断言要求 `cute.rank(mTargetLogit.shape)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L190)

<a id="rule-67bfcf10dd106"></a> `CrossEntropyBackward.__call__`。断言要求 `mX.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L431)

<a id="rule-0090eab2fe478"></a> `CrossEntropyBackward.__call__`。断言要求 `mdX.element_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L432)

<a id="rule-f4473932828cc"></a> `CrossEntropyBackward._get_tiled_copy`。断言要求 `self.N % vecsize` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L407)

<a id="rule-6cafce1ac8ccc"></a> `CuteDslMoEWrapper.__init__._forward_with_tactic_weak`。抛出 `RuntimeError` 的分支条件为 `wrapper` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/fused_moe.py#L446)

<a id="rule-a43d7705a96d8"></a> `CutezTraceSession.decode_buffer`。抛出 `TypeError` 的分支条件为 `words.dtype` 不等于 `torch.int64`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/session.py#L127)

<a id="rule-55cb21e78b0ba"></a> `CutezTraceSession.decode_buffer`。抛出 `ValueError` 的分支条件为 `words.numel()` 不等于 `self.buffer_numel`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/session.py#L131)

<a id="rule-f55ff81895731"></a> `CutezTraceSession.resolve_sm_clock_khz`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/session.py#L85)

<a id="rule-4446d0bfd0519"></a> `FFPAAttnBwdPreprocess.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mO.element_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L149)

<a id="rule-e2984fd525377"></a> `FFPAAttnBwdPreprocess.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mPdPsum.element_type not in [Float32])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L151)

<a id="rule-fd5a6c0728595"></a> `FFPAAttnBwdPreprocess.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(not mO.element_type == mdO.element_type)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L147)

<a id="rule-f719878f7e26a"></a> `FFPAAttnBwdPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mLSE is not None)`） 且 （`const_expr(mLSE.element_type not in [Float32])`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L158)

<a id="rule-0ffc95cec7231"></a> `FFPAAttnBwdPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mLSE is not None)`） 且 （`const_expr(mLSElog2.element_type not in [Float32])`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L160)

<a id="rule-3f3230d89cd51"></a> `FFPAAttnBwdPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mdLSE is not None)`） 且 （`const_expr(mdLSE.element_type not in [Float32])`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L163)

<a id="rule-ab3d20cf61d2f"></a> `FFPAAttnBwdPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mdQaccum is not None)`） 且 （`const_expr(mdQaccum.element_type not in [Float32])`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L154)

<a id="rule-64dca0fec5cd3"></a> `FFPAAttnBwdPreprocess.__call__`。分支 `const_expr(mLSE is not None)`。断言要求 `mLSElog2` 对象不同于 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L156)

<a id="rule-7cba3cab50a1d"></a> `FFPAAttnBwdPreprocess._setup_attributes`。断言要求 `self.tile_m * self.head_dim_padded // num_copy_elems_dQaccum % self.num_threads` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L119)

<a id="rule-d843f972dcfec"></a> `FFPAAttnBwdPreprocess.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L90)

<a id="rule-8f52e655f1c8c"></a> `FFPAAttnBwdPreprocess.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L92)

<a id="rule-297754ffe5d27"></a> `FFPAAttnBwdPreprocess.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L94)

<a id="rule-f34ad1088908f"></a> `FFPAAttnBwdPreprocess.can_implement`。返回 `False` 的分支条件为 `num_threads` 小于 `tile_m`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L96)

<a id="rule-97d604208d0a4"></a> `FFPAAttnBwdPreprocess.kernel`。分支 `work_tile.is_valid_tile`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L314)

<a id="rule-59049ae052224"></a> `FFPAAttnBwdPreprocess.kernel`。分支 `work_tile.is_valid_tile`。断言要求 `tOgO.shape` 等于 `tOgdO.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L298)

<a id="rule-1b9fb0511d89c"></a> `FileCacheManager.__init__`。抛出 `RuntimeError` 的分支条件为 `(非（self.cache_dir）)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/autotuner.py#L79)

<a id="rule-390b0d066be8c"></a> `FileLock.__enter__`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`acquired`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cache_utils.py#L135)

<a id="rule-98811026cb4ec"></a> `FileLock.__enter__`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`acquired`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/cache_utils.py#L142)

<a id="rule-27f03aa3e45fb"></a> `FileLock.__enter__`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`acquired`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/cache_utils.py#L142)

<a id="rule-5df63a5fe8abb"></a> `FlashAttentionBackwardPostprocess.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mdQ.element_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L223)

<a id="rule-c27774104d9f0"></a> `FlashAttentionBackwardPostprocess.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mdQ.element_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L223)

<a id="rule-98f6fc2638656"></a> `FlashAttentionBackwardPostprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mdQaccum is not None)`） 且 （`const_expr(mdQaccum.element_type not in [cutlass.Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L226)

<a id="rule-354c87d7c3c59"></a> `FlashAttentionBackwardPostprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mdQaccum is not None)`） 且 （`const_expr(mdQaccum.element_type not in [cutlass.Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L226)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
