# PORTABLE · 输入与测试条件（54）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c1818a728ebe3"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.shape` 不等于 `(M, N)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8338)

<a id="rule-db8beb089cad6"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （（`out_dtype` 对象不同于 `None`） 且 （`out.dtype` 不等于 `out_dtype`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8350)

<a id="rule-4f3373cc21c14"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 （`weight_is_fp8`） 且 （`weight_scale.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8322)

<a id="rule-73229215e9a0d"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 （`weight_is_fp8`） 且 （`weight_scale` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8309)

<a id="rule-32187e5dd3f27"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 （`weight_is_fp8`） 且 （以下条件不成立（（`is_per_token`） 或 （`is_per_block`）））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8316)

<a id="rule-e99d639db61d8"></a> `fp8_gemm_sm100`。断言要求 `runners`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1366)

<a id="rule-f642868d9638e"></a> `func_filter`。返回 `True` 的分支条件为 `(非（func_pattern and func_pattern[0]）)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/generate.py#L80)

<a id="rule-484ee29d0bdf7"></a> `fused_sigmoid_gating_delta_rule_update`。抛出 `NotImplementedError` 的分支条件为 以下条件不成立（`is_kda`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1823)

<a id="rule-4963b7631b2d4"></a> `gated_delta_rule`。断言要求 `T` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2761)

<a id="rule-2d151175dd4a7"></a> `gated_delta_rule`。断言要求 `initial_state_indices` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2766)

<a id="rule-147b59f1690d0"></a> `gated_delta_rule`。断言要求 `initial_state_source.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2765)

<a id="rule-3de57af671349"></a> `gated_delta_rule`。断言要求 （`K` 等于 `128`） 且 （`V` 等于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2764)

<a id="rule-06f7a99a8dfb2"></a> `gated_delta_rule`。断言要求 （`b` 对象不同于 `None`） 且 （`initial_state_source` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2758)

<a id="rule-0a62ce33fa95d"></a> `gated_delta_rule`。断言要求 （`q` 对象不同于 `None`） 且 （`k` 对象不同于 `None`） 且 （`v` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2757)

<a id="rule-b5fa74b88e956"></a> `gated_delta_rule_mtp`。断言要求 `initial_state_indices` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3603)

<a id="rule-9ed85c133617b"></a> `gated_delta_rule_mtp`。断言要求 `initial_state_source.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3602)

<a id="rule-166508c7cd309"></a> `gated_delta_rule_mtp`。断言要求 （`K` 等于 `128`） 且 （`V` 等于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3601)

<a id="rule-5d55e4817be7d"></a> `gated_delta_rule_mtp`。断言要求 （`b` 对象不同于 `None`） 且 （`initial_state_source` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3595)

<a id="rule-201d2188ca3d4"></a> `gated_delta_rule_mtp`。断言要求 （`q` 对象不同于 `None`） 且 （`k` 对象不同于 `None`） 且 （`v` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3594)

<a id="rule-980383111f711"></a> `gated_delta_rule_mtp`。分支 `cache_intermediate_states`。断言要求 `buffer_size` 等于 `B`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3627)

<a id="rule-0e53ead623e18"></a> `gated_delta_rule_mtp`。分支 `cache_intermediate_states`。断言要求 `cache_steps` 至少为 `T`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3631)

<a id="rule-a3e8236ff1eb1"></a> `gated_delta_rule_mtp`。分支 `cache_intermediate_states`。断言要求 `intermediate_states_buffer.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3634)

<a id="rule-54e10b0be3d92"></a> `gated_delta_rule_mtp`。分支 `per_request_accepted_steps`。断言要求 `accepted_steps.device` 等于 `q.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3765)

<a id="rule-fccd54c49d625"></a> `gated_delta_rule_mtp`。分支 `per_request_accepted_steps`。断言要求 `accepted_steps.dtype` 等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3762)

<a id="rule-4092c2a66c6ec"></a> `gated_delta_rule_mtp`。分支 `per_request_accepted_steps`。断言要求 `accepted_steps.shape` 等于 `(B,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3759)

<a id="rule-469218d6dbdd9"></a> `gated_delta_rule_mtp`。分支 `per_token_pool_scatter`。断言要求 `T` 至少为 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3673)

<a id="rule-ad3b9de7b9eea"></a> `gated_delta_rule_mtp`。分支 `per_token_pool_scatter`。断言要求 `intermediate_states_buffer` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3664)

<a id="rule-1399c9e7c8d8b"></a> `gated_delta_rule_mtp`。分支 `per_token_pool_scatter`。断言要求 `recovery_steps` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3670)

<a id="rule-5733d1eb2210d"></a> `gated_delta_rule_mtp`。分支 `per_token_pool_scatter`。断言要求 `ssm_state_indices.device` 等于 `q.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3683)

<a id="rule-2372742df139b"></a> `gated_delta_rule_mtp`。分支 `per_token_pool_scatter`。断言要求 `ssm_state_indices.dtype` 等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3680)

<a id="rule-efa2cecadc4e5"></a> `gated_delta_rule_mtp`。分支 `per_token_pool_scatter`。断言要求 `ssm_state_indices.shape` 等于 `(B, T)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3676)

<a id="rule-82e0e2e07896a"></a> `gated_delta_rule_mtp`。分支 `per_token_pool_scatter`。断言要求 以下条件不成立（`disable_state_update`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3667)

<a id="rule-2c0ea3d7ce197"></a> `gated_delta_rule_mtp`。分支 `recovery_steps > 0`。断言要求 `wv_tile_v` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3696)

<a id="rule-03862923f9a1a"></a> `gated_delta_rule_mtp_wide_vec`。断言要求 `0` 不超过 `recovery_steps` 不超过 `T_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3059)

<a id="rule-8ff4cedd5a183"></a> `gated_delta_rule_mtp_wide_vec`。断言要求 `initial_state_source.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2979)

<a id="rule-923ceb7354c14"></a> `gated_delta_rule_mtp_wide_vec`。断言要求 `tile_v` 属于 `(32, 64, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2980)

<a id="rule-d167046a9098b"></a> `gated_delta_rule_mtp_wide_vec`。断言要求 （`K_val` 等于 `128`） 且 （`V_val` 等于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2978)

<a id="rule-d84aa7d0c9f34"></a> `gated_delta_rule_mtp_wide_vec`。断言要求 （`V_val % tile_v` 等于 `0`） 且 （`tile_v // NUM_GROUPS % ILP_ROWS` 等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2981)

<a id="rule-8d7cc800b6775"></a> `gated_delta_rule_mtp_wide_vec`。断言要求 （`b` 对象不同于 `None`） 且 （`initial_state_source` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2972)

<a id="rule-ef452182a5093"></a> `gated_delta_rule_mtp_wide_vec`。断言要求 （`q` 对象不同于 `None`） 且 （`k` 对象不同于 `None`） 且 （`v` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2971)

<a id="rule-8c0d4e76520f6"></a> `gated_delta_rule_mtp_wide_vec`。分支 `cache_intermediate_states`。断言要求 `buffer_size` 等于 `B_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3026)

<a id="rule-61b2392f03304"></a> `gated_delta_rule_mtp_wide_vec`。分支 `cache_intermediate_states`。断言要求 `cache_steps` 至少为 `T_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3030)

<a id="rule-72e9e36d97a6e"></a> `gated_delta_rule_mtp_wide_vec`。分支 `cache_intermediate_states`。断言要求 `intermediate_states_buffer.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3031)

<a id="rule-9c96b95fdf3c5"></a> `gated_delta_rule_mtp_wide_vec`。分支 `per_request_accepted_steps`。断言要求 `accepted_steps.device` 等于 `q.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3091)

<a id="rule-f8e146c636be2"></a> `gated_delta_rule_mtp_wide_vec`。分支 `per_request_accepted_steps`。断言要求 `accepted_steps.dtype` 等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3088)

<a id="rule-274abe440f05a"></a> `gated_delta_rule_mtp_wide_vec`。分支 `per_request_accepted_steps`。断言要求 `accepted_steps.shape` 等于 `(B_val,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3085)

<a id="rule-18984f205dfb4"></a> `gated_delta_rule_mtp_wide_vec`。分支 `per_token_pool_scatter`。断言要求 `T_val` 至少为 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3110)

<a id="rule-40e1284495b9f"></a> `gated_delta_rule_mtp_wide_vec`。分支 `per_token_pool_scatter`。断言要求 `intermediate_states_buffer` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3101)

<a id="rule-87dc19479cb8b"></a> `gated_delta_rule_mtp_wide_vec`。分支 `per_token_pool_scatter`。断言要求 `recovery_steps` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3107)

<a id="rule-27e2d9f98ca2d"></a> `gated_delta_rule_mtp_wide_vec`。分支 `per_token_pool_scatter`。断言要求 `ssm_state_indices.device` 等于 `q.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3121)

<a id="rule-a1ad189739846"></a> `gated_delta_rule_mtp_wide_vec`。分支 `per_token_pool_scatter`。断言要求 `ssm_state_indices.dtype` 等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3118)

<a id="rule-98e7f3cf0c2e1"></a> `gated_delta_rule_mtp_wide_vec`。分支 `per_token_pool_scatter`。断言要求 `ssm_state_indices.shape` 等于 `(B_val, T_val)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3114)

<a id="rule-a283f694d15b0"></a> `gated_delta_rule_mtp_wide_vec`。分支 `per_token_pool_scatter`。断言要求 以下条件不成立（`disable_state_update`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3104)

<a id="rule-eb33fea8b9e79"></a> `gated_delta_rule_mtp_wide_vec`。分支 `recovery_steps > 0`。断言要求 以下条件不成立（`cache_intermediate_states`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3063)

<a id="rule-3676e2b58a097"></a> `gated_delta_rule_mtp_wide_vec`。分支 `recovery_steps > 0`。断言要求 以下条件不成立（`disable_state_update`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3066)

<a id="rule-9946172822c45"></a> `gated_delta_rule_t1_wide_vec`。断言要求 `initial_state_source.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3352)

<a id="rule-13373579a540e"></a> `gated_delta_rule_t1_wide_vec`。断言要求 `tile_v` 属于 `(32, 64, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3353)

<a id="rule-c95509a16c6c8"></a> `gated_delta_rule_t1_wide_vec`。断言要求 （`K_val` 等于 `128`） 且 （`V_val` 等于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3351)

<a id="rule-e192770137579"></a> `gated_delta_rule_t1_wide_vec`。断言要求 （`V_val % tile_v` 等于 `0`） 且 （`tile_v // NUM_GROUPS % ILP_ROWS` 等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3354)

<a id="rule-d16fcaae8c3a2"></a> `gated_delta_rule_t1_wide_vec`。断言要求 （`b` 对象不同于 `None`） 且 （`initial_state_source` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3345)

<a id="rule-a7e2a15539241"></a> `gated_delta_rule_t1_wide_vec`。断言要求 （`q` 对象不同于 `None`） 且 （`k` 对象不同于 `None`） 且 （`v` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3344)

<a id="rule-c59366e131008"></a> `gated_delta_rule_t1_wide_vec`。分支 `cache_intermediate_states`。断言要求 `buffer_size` 等于 `B_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3375)

<a id="rule-83a29b646b64c"></a> `gated_delta_rule_t1_wide_vec`。分支 `cache_intermediate_states`。断言要求 `cache_steps` 至少为 `T_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3379)

<a id="rule-5d6a0abebcc93"></a> `gated_delta_rule_t1_wide_vec`。分支 `cache_intermediate_states`。断言要求 `intermediate_states_buffer.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3380)

<a id="rule-7b2ed8b3d6e4c"></a> `gemm_fp8_nt_groupwise`。抛出 `ValueError` 的分支条件为 `(backend == 'cutlass') and (非（is_sm12x_supported(a.device)）) and (非（is_sm100a_supported(a.device)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6810)

<a id="rule-e7e9c385875e0"></a> `gen_device.update_b2b_args`。分支 `mnk[1] > 1024`。断言要求 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L190)

<a id="rule-07f364c9eb290"></a> `gen_device.update_b2b_args`。分支 `mnk[1] > 1024`。断言要求 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L190)

<a id="rule-0e5a000907fc8"></a> `gen_device.update_b2b_args`。分支 `mnk[1] > 1024`。断言要求 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L190)

<a id="rule-184bd6d737b7b"></a> `gen_moe_utils_module`。断言要求 `h`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/moe_utils.py#L60)

<a id="rule-cf28d3b6b72cd"></a> `gen_trtllm_gen_fused_moe_sm100_module`。断言要求 `checksum`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/fused_moe.py#L256)

<a id="rule-e4a1c9da2a6ef"></a> `gen_trtllm_gen_fused_moe_sm100_module`。断言要求 `h`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/fused_moe.py#L271)

<a id="rule-36a3932a72798"></a> `gen_trtllm_gen_fused_moe_sm100_module`。断言要求 `metainfo`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/fused_moe.py#L265)

<a id="rule-e0748d2807bcc"></a> `gen_trtllm_gen_gemm_module`。断言要求 `checksum`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L676)

<a id="rule-87c6dcee73561"></a> `gen_trtllm_gen_gemm_module`。断言要求 `h`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L693)

<a id="rule-6b28e04bd0e3b"></a> `gen_trtllm_gen_gemm_module`。断言要求 `metainfo`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L685)

<a id="rule-04d552611203e"></a> `gen_trtllm_low_latency_gemm_module`。断言要求 `checksum`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L850)

<a id="rule-d3716b2960df7"></a> `gen_trtllm_low_latency_gemm_module`。断言要求 `h`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L867)

<a id="rule-6b699ae92c946"></a> `gen_trtllm_low_latency_gemm_module`。断言要求 `metainfo`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L859)

<a id="rule-ba6a71fb10210"></a> `generate_gemm_operations.is_mixed_dtype_grouped`。返回 `False` 的分支条件为 `isinstance(op, GemmSm80LauncherConfig)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L1065)

<a id="rule-7afb3cc3bf540"></a> `generate_random_seq_lens`。断言要求 `all((s >= min_seq_len for s in seq_lens))`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/utils.py#L350)

<a id="rule-9a5118f590675"></a> `generate_random_seq_lens`。断言要求 `sum(seq_lens)` 等于 `total_len`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/utils.py#L349)

<a id="rule-740ea7c1e8f01"></a> `generate_random_seq_lens`。断言要求 `total_len` 至少为 `num_seqs * min_seq_len`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/utils.py#L274)

<a id="rule-0ae0d0116a583"></a> `generate_seq_lens`。断言要求 `seq_lens.sum()` 等于 `total_T`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_chunk_delta_h.py#L219)

<a id="rule-48b4cbdae7e6d"></a> `get_GMMA_shape`。断言要求 `gmma_n` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L366)

<a id="rule-97143fe83ee97"></a> `get_GMMA_shape`。断言要求 `n_target * warps_n` 等于 `n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L360)

<a id="rule-c81165d3d771e"></a> `get_GMMA_shape`。断言要求 （`n_supported[0]` 等于 `256`） 且 （`n_supported[-1]` 等于 `8`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L361)

<a id="rule-fc2176f5054de"></a> `get_api_code.gen_warp_spec`。分支 `kspec.sage_block_sizes is not None`。断言要求 `kspec.output_dtype` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L1016)

<a id="rule-d6cfe52233ccd"></a> `get_api_code.gen_warp_spec`。分支 `kspec.sage_block_sizes is not None`。断言要求 `kspec.output_dtype` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L795)

<a id="rule-689f73f807385"></a> `get_arch_flags`。断言要求 `CUDA_HOME` 对象不同于 `None`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/setup.py#L28)

<a id="rule-9727846db3442"></a> `get_arch_flags`。分支 `major < 12 or (major == 12 and minor <= 8)`。断言要求 `DISABLE_SM100`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/setup.py#L39)

<a id="rule-342fb956abb8d"></a> `get_arch_major`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/testing/utils.py#L7)

<a id="rule-1f8fcfc40b57c"></a> `get_batch_prefill_module.paged_run`。分支 `backend == 'trtllm-gen'`。断言要求 `batch_size` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L687)

<a id="rule-7ba5430d0fdfc"></a> `get_batch_prefill_module.paged_run`。分支 `backend == 'trtllm-gen'`。断言要求 `block_tables` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L683)

<a id="rule-06fd83f5f845a"></a> `get_batch_prefill_module.paged_run`。分支 `backend == 'trtllm-gen'`。断言要求 `cum_seq_lens_kv` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L689)

<a id="rule-297a3de46cd4c"></a> `get_batch_prefill_module.paged_run`。分支 `backend == 'trtllm-gen'`。断言要求 `cum_seq_lens_q` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L688)

<a id="rule-093330ebf5389"></a> `get_batch_prefill_module.paged_run`。分支 `backend == 'trtllm-gen'`。断言要求 `enable_pdl` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L690)

<a id="rule-0d5defc396117"></a> `get_batch_prefill_module.paged_run`。分支 `backend == 'trtllm-gen'`。断言要求 `kv_lens_buffer` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L684)

<a id="rule-47832b6ad2517"></a> `get_batch_prefill_module.paged_run`。分支 `backend == 'trtllm-gen'`。断言要求 `max_kv_len` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L686)

<a id="rule-8f70b6449aa89"></a> `get_batch_prefill_module.paged_run`。分支 `backend == 'trtllm-gen'`。断言要求 `num_kv_heads` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L682)

<a id="rule-b6b4237712f9d"></a> `get_batch_prefill_module.paged_run`。分支 `backend == 'trtllm-gen'`。断言要求 `num_qo_heads` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L681)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
