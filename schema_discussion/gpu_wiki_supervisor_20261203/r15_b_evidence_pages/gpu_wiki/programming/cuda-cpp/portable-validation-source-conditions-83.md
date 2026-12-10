# PORTABLE · 输入与测试条件（83）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-55a3be2783a0a"></a> `test_merge_tensor_helper`。断言要求 `_merge_tensor(1.0, None)` 等于 `1.0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L572)

<a id="rule-34f8fbdf61151"></a> `test_merge_tensor_helper`。断言要求 `_merge_tensor(None, 'T')` 等于 `'T'`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L574)

<a id="rule-e038fe574e0c0"></a> `test_merge_tensor_helper`。断言要求 `_merge_tensor(None, None)` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L575)

<a id="rule-50c03c1a5d712"></a> `test_mha_parallel`。测试把 `'dtype'` 轮换为 `[torch.float16] + ([torch.bfloat16] if is_sm8x else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mha_parallel.py#L16)

<a id="rule-b517fe2371fe4"></a> `test_mha_parallel`。测试把 `'embed_dim'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mha_parallel.py#L24)

<a id="rule-b4fa2ae66b514"></a> `test_mha_parallel`。测试把 `'head_dim'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mha_parallel.py#L22)

<a id="rule-53bbb2cd7a8da"></a> `test_mha_parallel`。测试把 `'sequence_parallel'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mha_parallel.py#L20)

<a id="rule-9cbe212b08f0a"></a> `test_mha_parallel`。测试把 `'world_size'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mha_parallel.py#L18)

<a id="rule-38702a4db7320"></a> `test_mhc_post_matches_reference`。测试把 `('outer_shape', 'hidden_size', 'post_ndim')` 轮换为 `[((1,), 64, 1), ((2, 3), 127, 2), ((1,), 1536, 1), ((1,), 2048, 2), ((1,), 4096, 2), ((1,), 7168, 1), ((1,), 8192, 2), ((1,), 16392, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mhc/test_mhc_post.py#L66)

<a id="rule-d1462b95daf84"></a> `test_mhc_pre_big_fuse_matches_reference`。测试把 `'num_splits'` 轮换为 `[1, 2, 4, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mhc/test_mhc_pre_big_fuse.py#L111)

<a id="rule-40c12e8d3f755"></a> `test_mhc_pre_big_fuse_matches_reference`。测试把 `('outer_shape', 'hidden_size')` 轮换为 `[((2,), 64), ((1,), 4096), ((2, 3), 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mhc/test_mhc_pre_big_fuse.py#L112)

<a id="rule-47402555f8bc6"></a> `test_mhc_pre_big_fuse_with_prenorm_matches_reference`。测试把 `('outer_shape', 'hidden_size', 'leading_split_dim')` 轮换为 `[((2,), 64, False), ((1,), 4096, True), ((4,), 7168, False)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mhc/test_mhc_pre_big_fuse.py#L167)

<a id="rule-33a26d10f01d8"></a> `test_min_p_sampling`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L292)

<a id="rule-26a64ab56e745"></a> `test_min_p_sampling`。测试把 `'p'` 轮换为 `[0.05, 0.1, 0.2, 0.7, 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L294)

<a id="rule-1e1d6793e95a4"></a> `test_min_p_sampling`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L293)

<a id="rule-d48cbe63c7866"></a> `test_min_p_sampling_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=4, vocab_size=64), dict(batch_size=4, vocab_size=96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_min_p_sampling_reference_correctness.py#L11)

<a id="rule-e9b5e18666fce"></a> `test_mixed_comm`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_mixed_comm.py#L202)

<a id="rule-c139dc053202c"></a> `test_mixed_comm`。测试把 `'local_size'` 轮换为 `[2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_mixed_comm.py#L203)

<a id="rule-647935be9209b"></a> `test_mla_decode_kernel`。断言要求 `cos_use_flashinfer` 大于 `0.99`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L498)

<a id="rule-ff40eff318861"></a> `test_mla_decode_kernel`。断言要求 `cos_use_torch_f16` 大于 `0.99`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L479)

<a id="rule-799760f048672"></a> `test_mla_decode_kernel`。断言要求 `cos_use_torch_f32` 大于 `0.99`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L462)

<a id="rule-c339a1382f20c"></a> `test_mla_decode_kernel`。断言要求 `wmape_use_flashinfer` 小于 `0.02`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L504)

<a id="rule-a7c79f18b016e"></a> `test_mla_decode_kernel`。断言要求 `wmape_use_torch_f16` 小于 `0.03`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L485)

<a id="rule-c1758b6719cdd"></a> `test_mla_decode_kernel`。断言要求 `wmape_use_torch_f32` 小于 `0.02`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L468)

<a id="rule-d6cffcd5e0e79"></a> `test_mla_decode_kernel`。测试把 `'bsz'` 轮换为 `[6]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L402)

<a id="rule-5b8f89357ee6e"></a> `test_mla_decode_kernel`。测试把 `'kv_len'` 轮换为 `[640]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L403)

<a id="rule-ac1a5aeac2cbb"></a> `test_mla_decode_kernel`。测试把 `'page_size'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L404)

<a id="rule-c956fac4cca3b"></a> `test_mla_page_index_uint32_overflow_regression`。测试把 `'backend'` 轮换为 `['fa2', 'fa3']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L512)

<a id="rule-232bbeb8ac447"></a> `test_mla_rope_quantize`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L1647)

<a id="rule-bf0c78066ab41"></a> `test_mla_rope_quantize`。测试把 `'input_dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L1645)

<a id="rule-63c4b51f349e7"></a> `test_mla_rope_quantize`。测试把 `'num_tokens'` 轮换为 `[1, 19, 128, 199, 899, 2047]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L1644)

<a id="rule-d361b6350a89a"></a> `test_mla_rope_quantize`。测试把 `'quant_dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L1646)

<a id="rule-e032f2e5e2d19"></a> `test_mlp`。测试把 `'activation'` 轮换为 `['gelu_tanh_approx', 'relu', 'swiglu', 'reglu', 'geglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L14)

<a id="rule-ade5374a1bd40"></a> `test_mlp`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L15)

<a id="rule-a8b64991d44cf"></a> `test_mlp`。测试把 `'hidden_features'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L16)

<a id="rule-d7930b454df28"></a> `test_mlp`。测试把 `'in_features'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L17)

<a id="rule-5b560e30815f9"></a> `test_mlp`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L13)

<a id="rule-3a1bb1bf7de0a"></a> `test_mlp_concat_layout`。测试把 `'activation'` 轮换为 `['swiglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L199)

<a id="rule-17cce5d9cb77d"></a> `test_mlp_concat_layout`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L200)

<a id="rule-952d6ed524d10"></a> `test_mlp_concat_layout`。测试把 `'recompute'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L198)

<a id="rule-13f2fee310a42"></a> `test_mlp_concat_layout`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L197)

<a id="rule-52e5aa1a205a0"></a> `test_mlp_concat_layout_bias_fwd`。测试把 `'activation'` 轮换为 `['swiglu', 'reglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L257)

<a id="rule-5c7f4d626224e"></a> `test_mlp_concat_layout_bias_fwd`。测试把 `'bias_dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L254)

<a id="rule-45f1a86fb744d"></a> `test_mlp_concat_layout_bias_fwd`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L258)

<a id="rule-a9f7e0c462767"></a> `test_mlp_concat_layout_bias_fwd`。测试把 `'has_bias1'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L256)

<a id="rule-3d7013681396f"></a> `test_mlp_concat_layout_bias_fwd`。测试把 `'has_bias2'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L255)

<a id="rule-6f99069bbe784"></a> `test_mlp_concat_layout_fuse_grad_accum`。测试把 `'activation'` 轮换为 `['swiglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L300)

<a id="rule-980094580e7b5"></a> `test_mlp_concat_layout_fuse_grad_accum`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L301)

<a id="rule-9e4a7db587ccb"></a> `test_mlp_concat_layout_fuse_grad_accum`。测试把 `'recompute'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L299)

<a id="rule-b34b31bfe9292"></a> `test_mlp_parallel`。测试把 `'activation'` 轮换为 `[F.silu, F.sigmoid]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mlp_parallel.py#L20)

<a id="rule-8e78a97491b14"></a> `test_mlp_parallel`。测试把 `'dim'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mlp_parallel.py#L22)

<a id="rule-50e1833b0369e"></a> `test_mlp_parallel`。测试把 `'dtype'` 轮换为 `[torch.float16] + ([torch.bfloat16] if is_sm8x else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mlp_parallel.py#L14)

<a id="rule-cb2c628f717d0"></a> `test_mlp_parallel`。测试把 `'sequence_parallel'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mlp_parallel.py#L18)

<a id="rule-b266572ada150"></a> `test_mlp_parallel`。测试把 `'world_size'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_mlp_parallel.py#L16)

<a id="rule-a61a78aa5a940"></a> `test_mlp_recompute`。测试把 `'activation'` 轮换为 `['gelu_tanh_approx', 'swiglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L83)

<a id="rule-523a608bf5e10"></a> `test_mlp_recompute`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L84)

<a id="rule-1acd01c47469d"></a> `test_mlp_recompute`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L82)

<a id="rule-5b83fcff15108"></a> `test_mlp_recompute_partial_grad`。测试把 `'activation'` 轮换为 `['gelu_tanh_approx', 'swiglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L132)

<a id="rule-f8e45b688d28b"></a> `test_mlp_recompute_partial_grad`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L133)

<a id="rule-adb900e1bb6af"></a> `test_mlp_recompute_partial_grad`。测试把 `'freeze'` 轮换为 `['x', 'weight1', 'weight2', 'x_weight1', 'x_weight2', 'weight1_weight2']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L134)

<a id="rule-c29e4a046b436"></a> `test_mlp_zero_stride_grad`。测试把 `'activation'` 轮换为 `['gelu_tanh_approx', 'swiglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L54)

<a id="rule-398f3409e6709"></a> `test_mlp_zero_stride_grad`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L55)

<a id="rule-a58371abd2465"></a> `test_mlp_zero_stride_grad`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_mlp.py#L53)

<a id="rule-99079295c7f98"></a> `test_mm_bf16`。测试把 `'auto_tuning'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16.py#L20)

<a id="rule-84c62150a0df3"></a> `test_mm_bf16`。测试把 `'backend'` 轮换为 `['cudnn', 'cutlass', 'tgv', 'cublaslt', 'tinygemm', 'cutile', 'auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16.py#L17)

<a id="rule-79d685ea08dd4"></a> `test_mm_bf16`。测试把 `'enable_bias'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16.py#L15)

<a id="rule-5ef7d5d0e6647"></a> `test_mm_bf16`。测试把 `'k'` 轮换为 `[1024, 2048, 3072]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16.py#L13)

<a id="rule-689381a92fc54"></a> `test_mm_bf16`。测试把 `'m'` 轮换为 `[1, 8, 16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16.py#L11)

<a id="rule-83e849ba5609d"></a> `test_mm_bf16`。测试把 `'n'` 轮换为 `[1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16.py#L12)

<a id="rule-f3c8e7948eebb"></a> `test_mm_bf16`。测试把 `'pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16.py#L16)

<a id="rule-a6957b3c9daf2"></a> `test_mm_bf16`。测试把 `'res_dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16.py#L14)

<a id="rule-38d981723fda2"></a> `test_mm_bf16_fp4_reference_correctness`。测试把 `'backend'` 轮换为 `['cudnn', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_mm_bf16_fp4_reference_correctness.py#L12)

<a id="rule-a4df7f7bccf48"></a> `test_mm_bf16_fp4_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(M=32, N=1024, K=1024), dict(M=16, N=2048, K=512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_mm_bf16_fp4_reference_correctness.py#L13)

<a id="rule-c386655860085"></a> `test_mm_bf16_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(M=32, N=1024, K=1024), dict(M=16, N=2048, K=1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_mm_bf16_reference_correctness.py#L12)

<a id="rule-b84d52635d86d"></a> `test_mm_fp4`。测试把 `'auto_tuning'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L126)

<a id="rule-f31797690b750"></a> `test_mm_fp4`。测试把 `'backend'` 轮换为 `['trtllm', 'cudnn', 'cutlass', 'cute-dsl', 'b12x']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L124)

<a id="rule-b27f65d23ef2f"></a> `test_mm_fp4`。测试把 `'fp4_type'` 轮换为 `['nvfp4', 'mxfp4', 'mxfp4_alpha']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L127)

<a id="rule-995b1a2cea069"></a> `test_mm_fp4`。测试把 `'k'` 轮换为 `[128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L122)

<a id="rule-932add7ce274f"></a> `test_mm_fp4`。测试把 `'m'` 轮换为 `[1, 2, 3, 4, 5, 7, 8, 9, 12, 13, 15, 16, 17, 20, 24, 31, 32, 48, 64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L117)

<a id="rule-51dd6f47f9340"></a> `test_mm_fp4`。测试把 `'n'` 轮换为 `[128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L121)

<a id="rule-8f4c93205207f"></a> `test_mm_fp4`。测试把 `'res_dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L123)

<a id="rule-055a4a083bce7"></a> `test_mm_fp4`。测试把 `'use_128x4_sf_layout'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L125)

<a id="rule-6fd200ceb177a"></a> `test_mm_fp4_b12x_ragged_k`。测试把 `'auto_tuning'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L155)

<a id="rule-fe70a6b4cf501"></a> `test_mm_fp4_b12x_ragged_k`。测试把 `'k'` 轮换为 `[96, 192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L154)

<a id="rule-562b3e3c07047"></a> `test_mm_fp4_backend_auto`。测试把 `'auto_tuning'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L143)

<a id="rule-c0d732aa6dc6d"></a> `test_mm_fp4_backend_auto`。测试把 `'fp4_type'` 轮换为 `['nvfp4', 'mxfp4', 'mxfp4_alpha']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L144)

<a id="rule-2062478484018"></a> `test_mm_fp4_backend_auto`。测试把 `'k'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L140)

<a id="rule-f10a53ab227f1"></a> `test_mm_fp4_backend_auto`。测试把 `'m'` 轮换为 `[1, 48, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L138)

<a id="rule-52cce02f48eaa"></a> `test_mm_fp4_backend_auto`。测试把 `'n'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L139)

<a id="rule-ca590c4a029d6"></a> `test_mm_fp4_backend_auto`。测试把 `'res_dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L141)

<a id="rule-ac36ed2feee78"></a> `test_mm_fp4_backend_auto`。测试把 `'use_128x4_sf_layout'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L142)

<a id="rule-335a636145533"></a> `test_mm_fp8`。测试把 `'input_dtype'` 轮换为 `[torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp8.py#L17)

<a id="rule-91390eeff8667"></a> `test_mm_fp8`。测试把 `'k'` 轮换为 `[8192, 16384, 32768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp8.py#L16)

<a id="rule-8b42c49986537"></a> `test_mm_fp8`。测试把 `'m'` 轮换为 `[1, 2, 4, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp8.py#L14)

<a id="rule-c14c8e52c02cd"></a> `test_mm_fp8`。测试把 `'mat2_dtype'` 轮换为 `[torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp8.py#L18)

<a id="rule-07107339fa0b7"></a> `test_mm_fp8`。测试把 `'n'` 轮换为 `[2560, 5120]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp8.py#L15)

<a id="rule-4103cf0154729"></a> `test_mm_fp8`。测试把 `'res_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp8.py#L19)

<a id="rule-23157e772a4ad"></a> `test_mm_mxfp8`。测试把 `'auto_tuning'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L196)

<a id="rule-00caa87d85ef5"></a> `test_mm_mxfp8`。测试把 `'backend'` 轮换为 `['cutlass', 'cute-dsl', 'trtllm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L195)

<a id="rule-7547b6de169ce"></a> `test_mm_mxfp8`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L193)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
