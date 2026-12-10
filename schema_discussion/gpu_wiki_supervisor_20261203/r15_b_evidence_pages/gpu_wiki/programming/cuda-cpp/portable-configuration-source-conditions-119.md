# PORTABLE · 内核配置如何取值（119）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c68e2635c41bc"></a> `routingCustom`。cluster 配置 `MaxNumTokensSingleCluster` 取 `NumBlocksPerCluster * NumThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L600)

<a id="rule-576472658f8fc"></a> `routingCustom`。warp 数 `NumWarps` 取 `NumThreads / WarpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L598)

<a id="rule-0d7e34e8efb5f"></a> `routingCustom`。块配置 `BlockKernelMaxNumTokens` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L603)

<a id="rule-77646192ba8b5"></a> `routingCustom`。块配置 `DynBlockKernelMaxNumExperts` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L605)

<a id="rule-f1424a48499f6"></a> `routingCustom`。块配置 `DynBlockKernelMaxNumTokens` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L604)

<a id="rule-a3a11354c25e2"></a> `routingCustom`。块配置 `kBlockScoresKernelBlockDim` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L842)

<a id="rule-112f0c9c07085"></a> `routingCustom`。线程数 `NumThreads` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L597)

<a id="rule-7c9dfd8392641"></a> `routingLlama4`。cluster 配置 `MaxNumTokensSingleClusterScores` 取 `NumBlocksPerCluster * NumWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L32)

<a id="rule-bdb3b4a34bbed"></a> `routingLlama4`。cluster 配置 `MaxNumTokensSingleCluster` 取 `NumBlocksPerCluster * NumThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L31)

<a id="rule-c168b927dc02d"></a> `routingLlama4`。warp 数 `NumWarps` 取 `NumThreads / WarpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L27)

<a id="rule-ee3c62a0443ee"></a> `routingLlama4`。warp 配置 `WarpKernelMaxNumTokens` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L37)

<a id="rule-3851e30336311"></a> `routingLlama4`。步幅 `WarpKernelSmemStride` 取 `33`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L33)

<a id="rule-3f8a328301b40"></a> `routingLlama4`。线程数 `NumThreads` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L26)

<a id="rule-53981213c6a4c"></a> `run`。MMA 组织 `command` 取 `[*evaluator, '--version', 'vlong', '--no-memory', '--correctness-only', '--multi-seed', '0', '--seed', str(seed), '--shape-id', shape_id]`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/remote_numerical.py#L226)

<a id="rule-dd78957c4440d"></a> `run`。tile 配置 `tile_K` 取 `args.tile_shape_mnk[2] if len(args.tile_shape_mnk) == 3 else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm.py#L453)

<a id="rule-9d9780377e083"></a> `run`。块配置 `blocks` 取 `[]`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/runtime_tools/local_eval.py#L172)

<a id="rule-725b07675c062"></a> `run`。数据类型 `ab_dtype` 取 `_torch_dtype(args.ab_dtype) if args.ab_dtype is not None else torch.bfloat16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm.py#L459)

<a id="rule-eaff9deac436f"></a> `run`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=device) if args.dynamic_persistent else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm.py#L500)

<a id="rule-056e20e1e7922"></a> `run_bench`。块配置 `page_block_size` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mixed_attention.py#L21)

<a id="rule-ed2a686652beb"></a> `run_benchmark`。步幅 `lora_stride_a` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_bgmv_moe.py#L185)

<a id="rule-779732d1461d2"></a> `run_benchmark`。步幅 `lora_stride_b` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_bgmv_moe.py#L190)

<a id="rule-6f5d6ef25f095"></a> `run_benchmark`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L764)

<a id="rule-d7460fd09d583"></a> `run_benchmark`。访存 swizzle `swizzle_stride` 取 `'NOOP' if swizzle_stride == 1 else swizzle_stride`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/hgemm.py#L285)

<a id="rule-7d27f3201e1c7"></a> `run_benchmark`。访存 swizzle `swizzle_stride` 取 `'NOOP' if swizzle_stride == 1 else swizzle_stride`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm.py#L103)

<a id="rule-a63a68e7e7cca"></a> `run_benchmark`。分支 `swizzle`。访存 swizzle `swizzle_stride` 取 `swizzle_stride if swizzle_stride >= 256 else 1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm.py#L61)

<a id="rule-2833e70760b30"></a> `run_benchmark`。分支 `非（swizzle）`。访存 swizzle `swizzle_stride` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/hgemm.py#L235)

<a id="rule-392051985524d"></a> `run_benchmark`。分支 `非（swizzle）`。访存 swizzle `swizzle_stride` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm.py#L64)

<a id="rule-c030464791a7c"></a> `run_block_permute`。块配置 `num_blocks` 取 `1 if args.low_occupancy else args.blocks if args.blocks > 0 else props.multi_processor_count * args.blocks_per_sm`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1714)

<a id="rule-e8578fb95472c"></a> `run_block_permute_one`。计数 `tile_count` 取 `data.numel() // (BLOCK_PERM_TILE_BYTES // 4)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1674)

<a id="rule-1cea8854b15e0"></a> `run_config`。MMA 组织 `g_gamma` 取 `-(8 / H * (1 - layer_idx / num_layers)) * torch.arange(H, device=device, dtype=torch.float32)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_la_decode_vs_fla.py#L72)

<a id="rule-c7fc70404bb35"></a> `run_config`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_decode.py#L211)

<a id="rule-8666b5f70f5a8"></a> `run_config`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_la_decode_vs_fla.py#L69)

<a id="rule-8ef36c6b40e26"></a> `run_correctness_tests`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L727)

<a id="rule-6e2e985b31ce0"></a> `run_cutedsl`。缩放项 `scale` 取 `1.0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_lightning_attn.py#L137)

<a id="rule-38a350fc02bcc"></a> `run_fa4_benchmark.attention_ref`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(d)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4_benchmark.py#L159)

<a id="rule-4f1013257bdfa"></a> `run_fla`。缩放项 `scale` 取 `1.0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_lightning_attn.py#L115)

<a id="rule-64e5333945f5e"></a> `run_flash_infer`。块配置 `num_blocks` 取 `(seq_len + block_size - 1) // block_size`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/benchmark/bench_flash_mla.py#L97)

<a id="rule-f5757718993b2"></a> `run_la_decode_kernel_big_batch_pretranspose`。warp 数 `NUM_WARPS_BIG` 取 `NUM_THREADS_BIG // 32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L437)

<a id="rule-b998a5f2439d6"></a> `run_la_decode_kernel_small_batch_pretranspose`。warp 数 `NUM_WARPS_SMALL` 取 `NUM_THREADS_SMALL // 32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L521)

<a id="rule-6ceb53b7014a2"></a> `run_lowlevel_varlen_k_gemm`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=A.device) if dynamic_persistent and device_capacity == 9 else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L64)

<a id="rule-74ab72a17cf7b"></a> `run_lowlevel_varlen_m_gemm`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=A.device) if dynamic_persistent and device_capacity == 9 else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L68)

<a id="rule-74a8882390a94"></a> `run_moe_reference_dsfp8.dequant_reference_dsfp8`。tile 配置 `m_tile` 取 `128 if block_m else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2677)

<a id="rule-9bf3a9e13a723"></a> `run_moe_reference_dsfp8.dequant_reference_dsfp8`。tile 配置 `n_tile` 取 `128 if block_n else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2678)

<a id="rule-8d6ab581003fe"></a> `run_moe_test`。分支 `routing_config['has_routing_bias']`。数据类型 `bias_dtype` 取 `routing_bias_dtype if routing_bias_dtype is not None else torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L3209)

<a id="rule-4346b6a78dbdd"></a> `run_mtp_decode`。分支 `非（use_pool_indexing）`。步幅 `pool_strides_key` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2624)

<a id="rule-a0260d523363d"></a> `run_ninja`。MMA 组织 `command` 取 `['ninja', '-v', '-C', str(workdir.resolve()), '-f', str(ninja_file.resolve())]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/cpp_ext.py#L353)

<a id="rule-4ce0ce40bd1de"></a> `run_nsys_worker`。缩放项 `scale` 取 `1.0 / 256.0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/route_gemm/benchmark_gemm_bf16xfp32.py#L136)

<a id="rule-d433ac445943c"></a> `run_one`。warp 数 `total_warps` 取 `num_blocks * warps_per_block`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1577)

<a id="rule-bf0235c2678ba"></a> `run_recurrent_kda`。分支 `_v_tile_env == '16'`。tile 配置 `V_TILE_ROWS` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2193)

<a id="rule-5a5efc4a5ebac"></a> `run_recurrent_kda`。分支 `_vtile_env == '1'`。tile 配置 `use_vtile` 取 `True`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2176)

<a id="rule-2d2a1f072b094"></a> `run_recurrent_kda`。分支 `非（_v_tile_env == '16'）`。tile 配置 `V_TILE_ROWS` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2195)

<a id="rule-a45dd3018f665"></a> `run_recurrent_kda`。分支 `非（_vtile_env == '1'）；_vtile_env == '0'`。tile 配置 `use_vtile` 取 `False`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L2178)

<a id="rule-202b643437818"></a> `run_single_subprocess`。MMA 组织 `command` 取 `[sys.executable, str(script_path)]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L676)

<a id="rule-8fc7d4d1183b3"></a> `run_sq_reduce`。cluster 配置 `cluster_m` 取 `config.cluster_m if config is not None else 1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_epilogues.py#L271)

<a id="rule-9c5f133f165ab"></a> `run_sq_reduce`。cluster 配置 `cluster_n` 取 `config.cluster_n if config is not None else 1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_epilogues.py#L272)

<a id="rule-07de28c9be30a"></a> `run_sq_reduce`。tile 配置 `tile_k` 取 `config.tile_k if config is not None else args.tile_k`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_epilogues.py#L270)

<a id="rule-c75f37090fcc3"></a> `run_sq_reduce`。tile 配置 `tile_m` 取 `config.tile_m if config is not None else args.tile_m`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_epilogues.py#L268)

<a id="rule-d7e7a1476707f"></a> `run_sq_reduce`。tile 配置 `tile_n` 取 `config.tile_n if config is not None else args.tile_n`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_epilogues.py#L269)

<a id="rule-62472eb357789"></a> `run_trtllm_fmha_v2_prefill_case`。块配置 `block_tables` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L542)

<a id="rule-309f51eb40782"></a> `run_trtllm_fmha_v2_prefill_case`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L540)

<a id="rule-bfe3172fd8f91"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `dtype == torch.float8_e4m3fn`。缩放项 `bmm1_scale` 取 `sm_scale * q_scale * k_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L674)

<a id="rule-b40a5ecd37784"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `input_layout == 'PACKED_QKV'`。缩放项 `(q_scale, k_scale, v_scale)` 取 `(qkv_scale, qkv_scale, qkv_scale)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L568)

<a id="rule-f328033dd0017"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `input_layout == 'PACKED_QKV'；非（dtype == torch.float8_e4m3fn）`。缩放项 `qkv_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L566)

<a id="rule-9275795a4f0df"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `bmm2_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L678)

<a id="rule-fcb9038cd97ef"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `非（input_layout == 'PACKED_QKV'）；input_layout == 'SEPARATE_Q_K_V'`。缩放项 `(q_scale, k_scale, v_scale)` 取 `(1.0, 1.0, 1.0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L581)

<a id="rule-48acd576f1fbd"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `非（input_layout == 'PACKED_QKV'）；非（input_layout == 'SEPARATE_Q_K_V'）；input_layout == 'CONTIGUOUS_Q_KV'`。缩放项 `(k_scale, v_scale)` 取 `(kv_scale, kv_scale)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L618)

<a id="rule-0fcfdb3867996"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `非（input_layout == 'PACKED_QKV'）；非（input_layout == 'SEPARATE_Q_K_V'）；input_layout == 'CONTIGUOUS_Q_KV'；非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_scale, kv_scale)` 取 `(1.0, 1.0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L616)

<a id="rule-157ace041d684"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `非（input_layout == 'PACKED_QKV'）；非（input_layout == 'SEPARATE_Q_K_V'）；非（input_layout == 'CONTIGUOUS_Q_KV'）；input_layout in ('Q_PAGED_KV_NHD', 'Q_PAGED_KV_HND')`。几何形状 `paged_shape` 取 `(num_pages, 2, page_size, num_kv_heads, head_dim) if is_nhd else (num_pages, 2, num_kv_heads, page_size, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L626)

<a id="rule-1e0a97678a07c"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `非（input_layout == 'PACKED_QKV'）；非（input_layout == 'SEPARATE_Q_K_V'）；非（input_layout == 'CONTIGUOUS_Q_KV'）；input_layout in ('Q_PAGED_KV_NHD', 'Q_PAGED_KV_HND')`。块配置 `max_num_blocks` 取 `(max_kv_len + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L622)

<a id="rule-c48ecfd7e2c55"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `非（input_layout == 'PACKED_QKV'）；非（input_layout == 'SEPARATE_Q_K_V'）；非（input_layout == 'CONTIGUOUS_Q_KV'）；input_layout in ('Q_PAGED_KV_NHD', 'Q_PAGED_KV_HND')`。块配置 `num_blocks_needed` 取 `(seq_lens[i].item() + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L657)

<a id="rule-2099e9836dd4c"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `非（input_layout == 'PACKED_QKV'）；非（input_layout == 'SEPARATE_Q_K_V'）；非（input_layout == 'CONTIGUOUS_Q_KV'）；input_layout in ('Q_PAGED_KV_NHD', 'Q_PAGED_KV_HND')`。缩放项 `(k_scale, v_scale)` 取 `(kv_scale, kv_scale)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L664)

<a id="rule-a5d1fb945601a"></a> `run_trtllm_fmha_v2_prefill_case`。分支 `非（input_layout == 'PACKED_QKV'）；非（input_layout == 'SEPARATE_Q_K_V'）；非（input_layout == 'CONTIGUOUS_Q_KV'）；input_layout in ('Q_PAGED_KV_NHD', 'Q_PAGED_KV_HND')；非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_scale, kv_scale)` 取 `(1.0, 1.0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L649)

<a id="rule-f1461f5a14205"></a> `sampling`。分支 `编译分支 FLASHINFER_SAMPLING_CUH_`。线程数 `BLOCK_THREADS` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L80)

<a id="rule-054334f623d8f"></a> `sampling`。分支 `编译分支 FLASHINFER_SAMPLING_CUH_`。线程数 `BLOCK_THREADS` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L83)

<a id="rule-8e6fdae298d86"></a> `scaled_fp8_quant_fake`。缩放项 `scale_tensor` 取 `scale if scale is not None else torch.empty((1,), dtype=torch.float32, device=input.device)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/act.py#L150)

<a id="rule-ec3b5fc976ba7"></a> `scaled_fp8_quant_local`。分支 `scale is None`。缩放项 `scale` 取 `x.float().abs().max().clamp_min(1e-06) / 448.0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/backends/base.py#L66)

<a id="rule-54a9b8729d10b"></a> `scan_tuning::fn::Policy500::ScanPolicyT`。分支 `编译分支 TEST_LAUNCH == 0`。线程布局 `ITEMS_PER_THREAD` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L125)

<a id="rule-0dd3fa8122d45"></a> `scan_tuning::fn::Policy500::ScanPolicyT`。分支 `编译分支 TEST_LAUNCH == 0`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L124)

<a id="rule-1d1602e0c91d8"></a> `scan_tuning::type::max_policy::reduce_policy`。线程数 `block_threads` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/tune.pass.cpp#L57)

<a id="rule-35f781be6ec1c"></a> `sdpa_paged_reference`。缩放项 `sm_scale` 取 `1.0 / head_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L543)

<a id="rule-251ae9c2c9e51"></a> `shared_memory_mdspan`。分支 `编译分支 _CUDA___MDSPAN_SHARED_MEMORY_MDSPAN_H`。共享内存配置 `is_shared_memory_mdspan_v` 取 `false`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/shared_memory_mdspan.h#L120)

<a id="rule-09c273f3d6c8e"></a> `silu_and_mul`。几何形状 `out_shape` 取 `x.shape[:-1] + (x.shape[-1] // 2,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/tutorials/jax_tvm_ffi/flashinfer_jax_tvm_ffi.py#L392)

<a id="rule-e2dc97d7c328b"></a> `simple_horiz`。warp 配置 `ROWS_PER_WARP` 取 `warpSize / LANES_PER_ROW`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L52)

<a id="rule-4698a387a9b68"></a> `single_decode_with_kv_cache`。分支 `rope_scale is None`。缩放项 `rope_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L560)

<a id="rule-256fef56c8463"></a> `single_decode_with_kv_cache`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L554)

<a id="rule-d9aabfb6fb14d"></a> `single_prefill_with_kv_cache`。分支 `rope_scale is None`。缩放项 `rope_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1315)

<a id="rule-0ed5f61423e48"></a> `single_prefill_with_kv_cache`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(q.size(-1))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1313)

<a id="rule-bc0c8b522bbd8"></a> `single_prefill_with_kv_cache_ref`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L42)

<a id="rule-934c9bd8343d2"></a> `slot_for_perm`。warp 配置 `warp` 取 `tidx // WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1240)

<a id="rule-918790908163f"></a> `slot_for_perm`。分支 `perm_id == PERM_UNIT8_INTERLEAVE`。warp 配置 `unit_in_warp` 取 `lane // 8`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1265)

<a id="rule-ff941664b2106"></a> `sm100_tuning`。线程数 `threads` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce_by_key.cuh#L622)

<a id="rule-aa4a3634bed14"></a> `sm100_tuning`。线程数 `threads` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce_by_key.cuh#L633)

<a id="rule-91971fe1c0b09"></a> `sm100_tuning`。线程数 `threads` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce_by_key.cuh#L656)

<a id="rule-91254d56c5c78"></a> `sm100_tuning`。线程数 `threads` 取 `160`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce_by_key.cuh#L689)

<a id="rule-e5572bdb80eb3"></a> `sm100_tuning`。线程数 `threads` 取 `160`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_scan_by_key.cuh#L756)

<a id="rule-7d7de6ce1fe59"></a> `sm100_tuning`。线程数 `threads` 取 `160`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_scan_by_key.cuh#L768)

<a id="rule-8c64cf8964345"></a> `sm100_tuning`。线程数 `threads` 取 `160`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_scan_by_key.cuh#L842)

<a id="rule-28523e7ee945b"></a> `sm100_tuning`。线程数 `threads` 取 `160`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_scan_by_key.cuh#L867)

<a id="rule-2c6053ae1fe30"></a> `sm100_tuning`。线程数 `threads` 取 `192`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_scan_by_key.cuh#L731)

<a id="rule-a8bc5a185afc6"></a> `sm100_tuning`。线程数 `threads` 取 `224`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce_by_key.cuh#L611)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
