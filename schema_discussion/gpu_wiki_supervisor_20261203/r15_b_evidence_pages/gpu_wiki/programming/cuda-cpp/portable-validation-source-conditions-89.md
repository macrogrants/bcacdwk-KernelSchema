# PORTABLE · 输入与测试条件（89）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e4cdea21584e9"></a> `test_ragged_transform_algorithms`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1391)

<a id="rule-6e146a189d65e"></a> `test_ragged_transform_algorithms`。测试把 `'k'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1390)

<a id="rule-d954444eb1bb0"></a> `test_ragged_transform_algorithms`。测试把 `'max_len'` 轮换为 `[4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1389)

<a id="rule-6b584578aa7b6"></a> `test_ragged_transform_algorithms`。测试把 `'num_rows'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1388)

<a id="rule-4a91b0a542739"></a> `test_ragged_transform_large_scale`。测试把 `'k'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L951)

<a id="rule-0b840c38989c3"></a> `test_ragged_transform_large_scale`。测试把 `'max_len'` 轮换为 `[8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L950)

<a id="rule-2c80ddfc99387"></a> `test_ragged_transform_large_scale`。测试把 `'num_rows'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L949)

<a id="rule-e0c0ed97df160"></a> `test_ragged_transform_multi_cta_short_rows`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1478)

<a id="rule-0ed488ee0236e"></a> `test_ragged_transform_multi_cta_short_rows`。测试把 `'num_rows'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1476)

<a id="rule-2d2ed5c23634e"></a> `test_ragged_transform_multi_cta_short_rows`。测试把 `'top_k'` 轮换为 `[256, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1477)

<a id="rule-a60aca7913955"></a> `test_ragged_transform_trivial_case`。测试把 `'k'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L756)

<a id="rule-9221a859d7d3c"></a> `test_ragged_transform_trivial_case`。测试把 `'max_len'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L755)

<a id="rule-8a571bdf13b65"></a> `test_ragged_transform_trivial_case`。测试把 `'num_rows'` 轮换为 `[4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L754)

<a id="rule-601f1a341c64b"></a> `test_ragged_transform_variable_lengths`。测试把 `'k'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L879)

<a id="rule-5f5c032d299cc"></a> `test_ragged_transform_variable_lengths`。测试把 `'max_len'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L878)

<a id="rule-1ba3a39e6a68e"></a> `test_ragged_transform_variable_lengths`。测试把 `'num_rows'` 轮换为 `[4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L877)

<a id="rule-425641bf9c191"></a> `test_random_varlen_configs`。测试把 `'seed'` 轮换为 `list(range(10))`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L587)

<a id="rule-57015dbd4f54a"></a> `test_real_imag_accessors_kernel`。断言要求 `out[0]` 等于 `complex(3.0, -4.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L468)

<a id="rule-a155b6b6a8a1e"></a> `test_recast_to_complex64_kernel`。断言要求 `out` 等于 `expected`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L529)

<a id="rule-f55489c0a5d98"></a> `test_recurrent_kda_vs_fla`。测试把 `('B', 'T', 'H', 'D', 'scale', 'gate_logit_normalizer', 'use_qk_l2norm_in_kernel', 'dtype')` 轮换为 `_VS_REFERENCE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L222)

<a id="rule-0cc13f59b67cd"></a> `test_recurrent_kda_vs_naive`。测试把 `('B', 'T', 'H', 'D', 'scale', 'gate_logit_normalizer', 'use_qk_l2norm_in_kernel', 'dtype')` 轮换为 `_VS_REFERENCE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L163)

<a id="rule-681ccb7a6bd01"></a> `test_reference_vs_triton`。断言要求 `assert_close(f'ref_vs_triton B={B} T={T} H={H}', o_ref, o_triton, atol=0.02)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L314)

<a id="rule-7848c9aab076d"></a> `test_reference_vs_triton`。测试把 `'B,T,H,K,V'` 轮换为 `[(1, 64, 1, 128, 128), (2, 128, 2, 128, 128), (2, 256, 4, 128, 128), (4, 1024, 4, 128, 128), (1, 192, 2, 128, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L289)

<a id="rule-be4fda015b514"></a> `test_reformat_x_scale`。测试把 `'actual_m'` 轮换为 `[30]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L88)

<a id="rule-6d9ddadf41270"></a> `test_reformat_x_scale`。测试把 `'k'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L90)

<a id="rule-7f93d2ae54ac4"></a> `test_reformat_x_scale`。测试把 `'m'` 轮换为 `[1280]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L89)

<a id="rule-8c8b0f0e1397f"></a> `test_reformat_x_scale`。测试把 `'num_group'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L87)

<a id="rule-ba499d0bd7b41"></a> `test_repeated_alltoall`。测试把 `'cp_size,batch_size,head_dim,stats_dim,dtype,num_rounds'` 轮换为 `FIFO_REUSE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_dcp_alltoall.py#L236)

<a id="rule-c71045571b740"></a> `test_repeated_import_is_idempotent`。断言要求 `quack.cache.is_compile_only()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L597)

<a id="rule-fe1def5f440dd"></a> `test_repetition_penalty_and_writeback`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L230)

<a id="rule-746cec0d676e0"></a> `test_residual_scale_shift_bf16`。测试把 `'batch_size,seq_len'` 轮换为 `BF16_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_dit_layernorm.py#L242)

<a id="rule-e9fd984f9a65c"></a> `test_ring_varlen_attn_parallel`。测试把 `'attn_type'` 轮换为 `['flash-attn3', 'cutlass']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L337)

<a id="rule-1f5078b65cfa6"></a> `test_ring_varlen_attn_parallel`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L336)

<a id="rule-0d1ec2ba92a68"></a> `test_ring_varlen_attn_parallel`。测试把 `'num_heads'` 轮换为 `[24]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L331)

<a id="rule-8ff0c112a6d00"></a> `test_ring_varlen_attn_parallel`。测试把 `'seq_len_list'` 轮换为 `[torch.tensor([1021, 1024, 1027, 750, 826], dtype=torch.int32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L332)

<a id="rule-0b7409169a1b7"></a> `test_ring_varlen_attn_parallel`。测试把 `'tensor_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L338)

<a id="rule-03899c614b3a3"></a> `test_rms_final_reduce`。测试把 `'M'` 轮换为 `[1, 37, 960, 1920]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L764)

<a id="rule-a38caeb5ce274"></a> `test_rms_final_reduce`。测试把 `'N'` 轮换为 `[1, 4, 8, 16, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L763)

<a id="rule-0f9752c837bd3"></a> `test_rms_final_reduce`。测试把 `'input_dtype'` 轮换为 `[torch.float32, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L762)

<a id="rule-b54ae7de9c714"></a> `test_rmsnorm_bwd_empty`。测试把 `'has_bias'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L567)

<a id="rule-03034f3a0996b"></a> `test_rmsnorm_bwd_tuned_config`。测试把 `'cluster_n'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L745)

<a id="rule-4ce4f0c346d7e"></a> `test_rmsnorm_bwd_tuned_config`。测试把 `'num_threads,threads_per_row'` 轮换为 `[(128, 32), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L746)

<a id="rule-853dfaebba17f"></a> `test_rmsnorm_bwd_tuned_config`。测试把 `'reload_wdy'` 轮换为 `[None, 'smem']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L744)

<a id="rule-482bb601d62dd"></a> `test_rmsnorm_bwd_tuned_config`。测试把 `'reload_x'` 轮换为 `[None, 'smem']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L743)

<a id="rule-bb3df54384718"></a> `test_rmsnorm_bwd_tuned_config`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L764)

<a id="rule-08c1039f92b2b"></a> `test_rmsnorm_bwd_tuned_dispatch`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L845)

<a id="rule-853c486299ffe"></a> `test_rmsnorm_contiguous_overflow`。断言要求 `x.is_contiguous()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L524)

<a id="rule-b5011db24b4d0"></a> `test_rmsnorm_degenerate_cluster_config_is_clamped`。测试把 `'threads_per_row'` 轮换为 `[32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L597)

<a id="rule-a87fa4437141a"></a> `test_rmsnorm_degenerate_cluster_config_is_clamped`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L651)

<a id="rule-7fa895fd81f0c"></a> `test_rmsnorm_forward_backward`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L48)

<a id="rule-d3f52a18f3aac"></a> `test_rmsnorm_forward_backward`。测试把 `'M'` 轮换为 `[1, 199, 8 * 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L41)

<a id="rule-b62de5d4128e8"></a> `test_rmsnorm_forward_backward`。测试把 `'N'` 轮换为 `[192, 256, 760, 1024, 1128, 4096, 32768, 131072, 262144]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L36)

<a id="rule-6c9dc68922b14"></a> `test_rmsnorm_forward_backward`。测试把 `'eps'` 轮换为 `[1e-06]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L32)

<a id="rule-0b4e6cdcbeaa6"></a> `test_rmsnorm_forward_backward`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L34)

<a id="rule-a562a4abbbfbf"></a> `test_rmsnorm_forward_backward`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L42)

<a id="rule-bd06d641d9997"></a> `test_rmsnorm_forward_backward`。测试把 `'weight_dtype'` 轮换为 `[torch.bfloat16, torch.float32, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L33)

<a id="rule-963c6ad67dd9e"></a> `test_rmsnorm_fwd_empty`。测试把 `'store_rstd'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L549)

<a id="rule-9e347a5d73bce"></a> `test_rmsnorm_fwd_tuned_config`。测试把 `'cluster_n'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L691)

<a id="rule-38d99b0c99e04"></a> `test_rmsnorm_fwd_tuned_config`。测试把 `'num_threads,threads_per_row'` 轮换为 `[(128, 32), (128, 128), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L692)

<a id="rule-9d965248b7831"></a> `test_rmsnorm_fwd_tuned_config`。测试把 `'reload_from'` 轮换为 `[None, 'smem', 'gmem']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L690)

<a id="rule-270c3aebd4c4e"></a> `test_rmsnorm_int64_stride`。断言要求 以下条件不成立（`x.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L382)

<a id="rule-e7f89e90c229d"></a> `test_rmsnorm_large_tensor`。测试把 `'M'` 轮换为 `[32 * 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L258)

<a id="rule-9c370386b9ed9"></a> `test_rmsnorm_large_tensor`。测试把 `'N'` 轮换为 `[131072, 262144]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L253)

<a id="rule-fc74fb6ed219a"></a> `test_rmsnorm_large_tensor`。测试把 `'eps'` 轮换为 `[1e-05]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L251)

<a id="rule-c6dc29886a926"></a> `test_rmsnorm_large_tensor`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L252)

<a id="rule-0c2b0be6f9636"></a> `test_rmsnorm_large_tensor`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L259)

<a id="rule-ea07cf034bbce"></a> `test_rmsnorm_large_tensor`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L262)

<a id="rule-df8b1ec1e76b5"></a> `test_rmsnorm_noncontiguous_grad`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L100)

<a id="rule-116eb435ba4c8"></a> `test_rmsnorm_noncontiguous_grad`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L99)

<a id="rule-041b0434114a4"></a> `test_rmsnorm_prenorm_false`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L474)

<a id="rule-c9996233b2796"></a> `test_rmsnorm_qk`。测试把 `'B,S,H,D'` 轮换为 `[(2, 16, 4, 64), (1, 1, 32, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L170)

<a id="rule-2b9708a0a2e00"></a> `test_rmsnorm_qk`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L168)

<a id="rule-ea32b11d9b9dc"></a> `test_rmsnorm_qk`。测试把 `'use_bias,use_residual'` 轮换为 `[(False, False), (True, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L169)

<a id="rule-81dc691247e72"></a> `test_rmsnorm_qk`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L167)

<a id="rule-5aa988e0c839c"></a> `test_rmsnorm_quant_contiguous_overflow`。断言要求 `x.is_contiguous()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L556)

<a id="rule-c1f48a76373b6"></a> `test_rmsnorm_quant_int64_stride`。断言要求 以下条件不成立（`x.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L418)

<a id="rule-a143710d5b001"></a> `test_rmsnorm_quant_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=32, hidden_size=2048), dict(batch_size=7, hidden_size=1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_rmsnorm_quant_reference_correctness.py#L12)

<a id="rule-fbc5dc56aac08"></a> `test_rmsnorm_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=8, hidden_size=256), dict(batch_size=3, hidden_size=320)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_rmsnorm_reference_correctness.py#L12)

<a id="rule-b83838f206c00"></a> `test_rmsnorm_residual_dtype_override`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L512)

<a id="rule-359390f3f9bbd"></a> `test_rmsnorm_strided_tensor`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L221)

<a id="rule-faf22a17a784a"></a> `test_rmsnorm_with_bias`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L378)

<a id="rule-c9830dc330726"></a> `test_rmsnorm_with_residual`。测试把 `'backward_type'` 轮换为 `['only_output', 'both']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L414)

<a id="rule-258eb2d304599"></a> `test_rmsnorm_with_residual`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rmsnorm.py#L415)

<a id="rule-e3bb5e8281107"></a> `test_rope`。测试把 `'batch_size'` 轮换为 `[1, 19, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L24)

<a id="rule-bddda39242f4d"></a> `test_rope`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L29)

<a id="rule-aeeb505dd450d"></a> `test_rope`。测试把 `'inplace'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L32)

<a id="rule-5adce985fbd30"></a> `test_rope`。测试把 `'llama_version'` 轮换为 `['llama', 'llama31']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L30)

<a id="rule-4b760fc1dac73"></a> `test_rope`。测试把 `'num_kv_heads'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L27)

<a id="rule-06ef54302a777"></a> `test_rope`。测试把 `'num_qo_heads'` 轮换为 `[8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L26)

<a id="rule-93f3c70cd24ce"></a> `test_rope`。测试把 `'offset'` 轮换为 `[0, 15, 99]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L28)

<a id="rule-dce0fa69702ed"></a> `test_rope`。测试把 `'partial_rotary_factor'` 轮换为 `[0.25, 0.5, 0.75, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L31)

<a id="rule-a2243cf0c0a7c"></a> `test_rope`。测试把 `'qkv_len'` 轮换为 `[1, 4, 19, 204]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L25)

<a id="rule-be2797dd18df2"></a> `test_rope_norm_store_kv`。测试把 `'is_prefill,mtp'` 轮换为 `[(True, None), (False, 0), (False, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_rope.py#L231)

<a id="rule-6418b4002d71e"></a> `test_rope_norm_store_kv`。测试把 `'num_q_heads,num_kv_heads,qk_head_dim'` 轮换为 `[(8, 1, 128), (64, 8, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_rope.py#L228)

<a id="rule-458973c906e3e"></a> `test_rope_norm_store_kv`。测试把 `'num_req'` 轮换为 `[7, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_rope.py#L230)

<a id="rule-12dbfc32d5ef4"></a> `test_rope_norm_store_kv`。测试把 `'qk_norm_policy'` 轮换为 `[0, 1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_rope.py#L229)

<a id="rule-f028af2c8cd55"></a> `test_rope_norm_store_kv_fp8`。测试把 `'is_prefill,mtp'` 轮换为 `[(True, None), (False, 0), (False, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_rope.py#L280)

<a id="rule-5978eef74b4cc"></a> `test_rope_norm_store_kv_fp8`。测试把 `'num_q_heads,num_kv_heads,qk_head_dim'` 轮换为 `[(8, 1, 128), (64, 8, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_rope.py#L276)

<a id="rule-d3e94cadc67e4"></a> `test_rope_norm_store_kv_fp8`。测试把 `'num_req'` 轮换为 `[7, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_rope.py#L279)

<a id="rule-f9067c20392cf"></a> `test_rope_norm_store_kv_fp8`。测试把 `'qk_norm_policy'` 轮换为 `[0, 1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_rope.py#L277)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
