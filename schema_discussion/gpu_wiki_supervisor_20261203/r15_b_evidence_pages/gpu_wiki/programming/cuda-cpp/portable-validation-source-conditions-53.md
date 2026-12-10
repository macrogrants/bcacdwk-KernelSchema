# PORTABLE · 输入与测试条件（53）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-cccf6a130d5df"></a> `checkpointing_ssu`。断言要求 `npredicted` 不超过 `max_window`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L405)

<a id="rule-d1ffa82340861"></a> `checkpointing_ssu`。分支 `D is not None and dt_bias is not None`。断言要求 `D.dtype` 等于 `dt_bias.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L448)

<a id="rule-55b4ca58c9826"></a> `checkpointing_ssu`。分支 `cu_seqlens is not None`。断言要求 `cu_seqlens.is_cuda`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L394)

<a id="rule-7d3edbb6f2010"></a> `checkpointing_ssu`。分支 `cu_seqlens is not None`。断言要求 （`cu_seqlens.dim()` 等于 `1`） 且 （`cu_seqlens.dtype` 等于 `torch.int32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L390)

<a id="rule-1452b7abe9453"></a> `checkpointing_ssu`。分支 `cu_seqlens is not None`。断言要求 （`x.dim()` 等于 `4`） 且 （`x.size(0)` 等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L387)

<a id="rule-4c96b7eca5d84"></a> `checkpointing_ssu`。分支 `rand_seed is not None`。断言要求 `isinstance(rand_seed, torch.Tensor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L360)

<a id="rule-56de499a32a9c"></a> `checkpointing_ssu`。分支 `rand_seed is not None`。断言要求 `philox_rounds` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L370)

<a id="rule-872cd6781b930"></a> `checkpointing_ssu`。分支 `rand_seed is not None`。断言要求 `rand_seed.dtype` 等于 `torch.int64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L366)

<a id="rule-c181ecf29c9fe"></a> `checkpointing_ssu`。分支 `rand_seed is not None`。断言要求 `rand_seed.is_cuda`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L369)

<a id="rule-e27e26303da2d"></a> `checkpointing_ssu`。分支 `rand_seed is not None`。断言要求 `rand_seed.numel()` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L363)

<a id="rule-b3388b98a5710"></a> `checkpointing_ssu`。分支 `state.dtype in _quantized_state_dtypes`。断言要求 `state_scale.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L340)

<a id="rule-c54759aae2df4"></a> `checkpointing_ssu`。分支 `state.dtype in _quantized_state_dtypes`。断言要求 `state_scale.is_cuda`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L343)

<a id="rule-760633fc34c33"></a> `checkpointing_ssu`。分支 `state.dtype in _quantized_state_dtypes`。断言要求 `state_scale.shape` 等于 `(cache_size, nheads_state, dim_state)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L336)

<a id="rule-fc9b66534c72c"></a> `checkpointing_ssu`。分支 `state.dtype in _quantized_state_dtypes`。断言要求 `state_scale` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L327)

<a id="rule-c4cb4a0262eb4"></a> `checkpointing_ssu`。分支 `state.dtype in _quantized_state_dtypes`。断言要求 （`d_split` 等于 `1`） 或 （`d_split` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L348)

<a id="rule-91cb303518931"></a> `checkpointing_ssu`。分支 `非（cu_seqlens is not None）`。断言要求 `max_seqlen` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L397)

<a id="rule-8e2a8a98d8bad"></a> `checkpointing_ssu`。分支 `非（state.dtype in _quantized_state_dtypes）`。断言要求 `state_scale` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L353)

<a id="rule-df82418289727"></a> `choose_cp_chunk_len_host`。抛出 `RuntimeError` 的分支条件为 `chunk_len_granularity % 64` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/varlen_helper.py#L53)

<a id="rule-fb1a0c36919d7"></a> `choose_cp_chunk_len_host`。抛出 `RuntimeError` 的分支条件为 `chunk_len_granularity` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/varlen_helper.py#L49)

<a id="rule-f96f73c64040f"></a> `choose_cp_chunk_len_host`。抛出 `RuntimeError` 的分支条件为 `max_seqlen` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/varlen_helper.py#L43)

<a id="rule-62f9546230f64"></a> `choose_cp_chunk_len_host`。抛出 `RuntimeError` 的分支条件为 `num_heads` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/varlen_helper.py#L45)

<a id="rule-80e238ea9b8b3"></a> `choose_cp_chunk_len_host`。抛出 `RuntimeError` 的分支条件为 `num_sms` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/varlen_helper.py#L47)

<a id="rule-998491f55f0de"></a> `chunk_bound_host`。抛出 `RuntimeError` 的分支条件为 `chunk_size` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/varlen_helper.py#L11)

<a id="rule-2ab255613f8b1"></a> `chunk_delta_rule_pre_scan`。断言要求 `cu_seqlens_split` 对象不同于 `None`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L1076)

<a id="rule-1098271c0362e"></a> `chunk_delta_rule_pre_scan`。断言要求 `k.shape[0]` 等于 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L1077)

<a id="rule-a6137b824425c"></a> `chunk_kda_bwd`。断言要求 `transpose_state_layout` 对象是 `False`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk_bwd.py#L467)

<a id="rule-9abb47d5c341c"></a> `chunk_kda_fwd_intra`。断言要求 `safe_gate`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk_intra.py#L322)

<a id="rule-d368f19f28570"></a> `chunk_kda_fwd_intra`。断言要求 （`H` 大于 `0`） 且 （`HV` 大于 `0`） 且 （`HV % H` 等于 `0`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk_intra.py#L326)

<a id="rule-2180bb13b3b0f"></a> `chunk_kda_fwd_intra`。断言要求 （`cu_seqlens.dtype` 等于 `torch.int32`） 且 （`chunk_indices.dtype` 等于 `torch.int32`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk_intra.py#L336)

<a id="rule-05ecd39c0d691"></a> `compute_stream_layout`。抛出 `ValueError` 的分支条件为 （`cache_mode` 等于 `'streaming'`） 且 （`slot_count` 小于 `min_slots`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1492)

<a id="rule-caae060c87168"></a> `compute_stream_layout`。抛出 `ValueError` 的分支条件为 （`pattern_id` 属于 `{PAT_B, PAT_C, PAT_D}`） 且 （`stream_span_bytes` 小于 `far_stride_bytes`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1477)

<a id="rule-d2d6a99940f8b"></a> `compute_stream_layout`。抛出 `ValueError` 的分支条件为 （`pattern_id` 属于 `{PAT_E, PAT_F}`） 且 （`stream_span_bytes` 小于 `region_stride_bytes`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1482)

<a id="rule-aa9c65e0d025c"></a> `compute_stream_layout`。抛出 `ValueError` 的分支条件为 （`stream_span_bytes` 不超过 `0`） 或 （`slot_count` 不超过 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1472)

<a id="rule-f917093d9cd0a"></a> `create_trtllm_moe_test_data`。抛出 `ValueError` 的分支条件为 `(非（moe_kernel_type == 'fp8_block_scale'）) and (非（moe_kernel_type == 'fp8_per_tensor'）) and (非（moe_kernel_type == 'fp4_block_scale'）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L403)

<a id="rule-e0f8bea51d892"></a> `debroadcast`。抛出 `ValueError` 的分支条件为 `layout.stride[dim]` 不等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_algorithm.py#L297)

<a id="rule-e578f967fc439"></a> `debroadcast`。抛出 `ValueError` 的分支条件为 `layout.stride[dim]` 不等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L297)

<a id="rule-ad5acc5fc4b7a"></a> `debroadcast`。抛出 `ValueError` 的分支条件为 `layout.stride[dim]` 不等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L297)

<a id="rule-a560b7e10d366"></a> `debroadcast`。抛出 `ValueError` 的分支条件为 `layout.stride[dim]` 不等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L297)

<a id="rule-daf4a0116c0d1"></a> `decode.should_stop`。返回 `False` 的分支条件为 `inference_params.seqlen_offset` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L180)

<a id="rule-24ec321b16c9e"></a> `decode.should_stop`。返回 `True` 的分支条件为 `inference_params.seqlen_offset` 至少为 `max_length - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L184)

<a id="rule-2bfefc4be0010"></a> `decode.should_stop`。返回 `True` 的分支条件为 （`eos_token_id` 对象不同于 `None`） 且 （`(current_token == eos_token_id).all()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L182)

<a id="rule-6bd7fb6740407"></a> `decode_speculative`。断言要求 `batch_size` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L302)

<a id="rule-57a22ac89edc3"></a> `decode_speculative`。断言要求 `eos_token_id` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L303)

<a id="rule-508c3b0ba81fa"></a> `decode_speculative.get_logits`。分支 `非（not cg or not decoding）`。断言要求 `num_last_tokens` 不超过 `input_ids.shape[1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L367)

<a id="rule-bf4e37fda12c4"></a> `decode_speculative.sample_tokens`。断言要求 `num_tokens` 至少为 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L383)

<a id="rule-a8d7c9ae405d6"></a> `dequant_reference_dsfp8`。断言要求 `m % m_tile` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2305)

<a id="rule-632ab5259fe75"></a> `dequant_reference_dsfp8`。断言要求 `n % n_tile` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2306)

<a id="rule-7d01af968da97"></a> `dequant_reference_dsfp8`。断言要求 `scale.shape` 等于 `(m // m_tile, n // n_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2307)

<a id="rule-b7d6f9e8a3d83"></a> `dequantize_fp8`。断言要求 `ndim` 属于 `[2, 3]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L381)

<a id="rule-1c4020d3265ca"></a> `dequantize_fp8`。断言要求 `ndim` 等于 `len(x_scale.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L382)

<a id="rule-7b067e126c5f7"></a> `detect_gpu_archs`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/setup.py#L31)

<a id="rule-3d873e86a1e6c"></a> `detect_hipify_v2`。返回 `True` 的分支条件为 `Version(__version__)` 至少为 `Version('2.0.0')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L185)

<a id="rule-ccd50abdcd78f"></a> `detect_hipify_v2`。返回 `True` 的分支条件为 `Version(__version__)` 至少为 `Version('2.0.0')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L184)

<a id="rule-f88c55c15190d"></a> `detect_sm103`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/benchmarks/tune_ex2_emu.py#L83)

<a id="rule-62baad23890db"></a> `detect_sm103`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/tune_ex2_emu.py#L84)

<a id="rule-eb1482a4f3e9e"></a> `device_support_pdl`。返回 `False` 的分支条件为 `device.type` 不等于 `'cuda'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L698)

<a id="rule-31fd8f81a7033"></a> `dispatch_job_in_container`。返回 `True` 的分支条件为 `compare_dispatch_jobs(job, job2)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L712)

<a id="rule-3585ed6dd598f"></a> `execute_cudnn_gemm_fp4_graph_override_shape`。抛出 `ValueError` 的分支条件为 （`real_a_stride[-1]` 不等于 `1`） 或 （`real_b_stride[-2]` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2675)

<a id="rule-de281fd0f4306"></a> `execute_cudnn_gemm_fp8_graph_override_shape`。抛出 `ValueError` 的分支条件为 `a.stride(-1)` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3222)

<a id="rule-c31b625297f1b"></a> `execute_cudnn_gemm_fp8_graph_override_shape`。抛出 `ValueError` 的分支条件为 `b.stride(-2)` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3228)

<a id="rule-9e19163af7048"></a> `execute_cudnn_gemm_mxfp8_graph_override_shape`。抛出 `ValueError` 的分支条件为 `a.stride(-1)` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2899)

<a id="rule-3141a465efb49"></a> `execute_cudnn_gemm_mxfp8_graph_override_shape`。抛出 `ValueError` 的分支条件为 `b.stride(-2)` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2905)

<a id="rule-1e75fe990dd3a"></a> `expand_patterns`。抛出 `ValueError` 的分支条件为 `(非（key in PATTERN_GROUPS）) and (非（key in PATTERNS）)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1208)

<a id="rule-33020e09e6ae2"></a> `expand_perms`。抛出 `ValueError` 的分支条件为 `(非（key in PERM_GROUPS）) and (非（key in PERMS）)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1228)

<a id="rule-5fd592c694aab"></a> `expected_block_perm_counts`。抛出 `ValueError` 的分支条件为 `sorted(slots)` 不等于 `list(range(BLOCK_PERM_THREADS))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1290)

<a id="rule-7053e175fb479"></a> `expected_counts`。抛出 `ValueError` 的分支条件为 `addr % 4` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1406)

<a id="rule-57e7ce87f7e30"></a> `extract_doxygen_items.is_nested_and_parent_exists`。返回 `False` 的分支条件为 `'::'` 不属于 `name`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/_ext/auto_api_generator.py#L236)

<a id="rule-b1aa17e00f900"></a> `extract_doxygen_items.is_nested_and_parent_exists`。返回 `True` 的分支条件为 `item_name` 等于 `parent_name`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/_ext/auto_api_generator.py#L245)

<a id="rule-7895bf4485bd5"></a> `extract_sass`。抛出 `NotImplementedError` 的分支条件为 `(非（backend == 'triton'）) and (非（backend == 'cutedsl'）) and (backend == 'cuda')`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/extract_nvidia_asm.py#L333)

<a id="rule-18d6e1d415757"></a> `extract_sass`。抛出 `ValueError` 的分支条件为 `(非（backend == 'triton'）) and (非（backend == 'cutedsl'）) and (非（backend == 'cuda'）)`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/extract_nvidia_asm.py#L338)

<a id="rule-e347a075ef06f"></a> `extract_sass_cutedsl`。抛出 `ImportError` 的分支条件为 `spec` 对象是 `None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/extract_nvidia_asm.py#L245)

<a id="rule-b27c831fbadb7"></a> `extract_sass_from_cubin`。抛出 `FileNotFoundError` 的分支条件为 以下条件不成立（`shutil.which('cuobjdump')`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/extract_nvidia_asm.py#L75)

<a id="rule-e7a6ceeb0f1d9"></a> `extract_sass_from_cubin`。抛出 `RuntimeError` 的分支条件为 `result.returncode` 不等于 `0`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/extract_nvidia_asm.py#L84)

<a id="rule-0c184dd9e6378"></a> `extract_sass_from_ncu_rep`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`ncu_helpers_dir`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/extract_nvidia_asm.py#L182)

<a id="rule-8afe0824fcf3a"></a> `extract_sass_from_ncu_rep`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`sass_by_pc`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/extract_nvidia_asm.py#L209)

<a id="rule-4f0799d30839f"></a> `extract_sass_triton`。抛出 `FileNotFoundError` 的分支条件为 以下条件不成立（`cubin_path`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/extract_nvidia_asm.py#L156)

<a id="rule-6dea574f435ec"></a> `extract_sass_triton`。抛出 `ImportError` 的分支条件为 `spec` 对象是 `None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/extract_nvidia_asm.py#L146)

<a id="rule-847087f9c0015"></a> `fake_moe`。分支 `is_ep`。断言要求 （`ep_rank` 对象不同于 `None`） 且 （`num_experts_per_rank` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L814)

<a id="rule-1db1038504dc4"></a> `finalize_workflow_dispatch_groups`。断言要求 `len(producers)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L765)

<a id="rule-504029ff0ea24"></a> `find_loaded_library`。断言要求 `filename.rpartition('.so')[0].startswith(lib_name)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/cuda_ipc.py#L64)

<a id="rule-7ac26bebfc842"></a> `fmha_v2_prefill_deepseek`。抛出 `ValueError` 的分支条件为 以下条件不成立（`is_sm12x_supported(query.device)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4485)

<a id="rule-bcf8dcd4b6c9b"></a> `fmha_v2_prefill_deepseek`。断言要求 （`query.shape[3]` 等于 `192`） 且 （`key.shape[3]` 等于 `192`） 且 （`value.shape[3]` 等于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4486)

<a id="rule-b1afd9bb2f23f"></a> `forced_config_from_args`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_autotuned.py#L261)

<a id="rule-1b44d64288152"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 `(非（input_is_fp8）) and (input_scale is not None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8302)

<a id="rule-6376d5cf8e4c1"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 `(非（input_is_fp8）) and (not input_is_bf16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8297)

<a id="rule-2ae1efab56836"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 `(非（out is not None）) and (out_dtype not in [torch.bfloat16, torch.float16])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8358)

<a id="rule-80a98878784dc"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 `(非（weight_is_fp8）) and (not weight_is_bf16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8325)

<a id="rule-f3e38bcac76cc"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 `(非（weight_is_fp8）) and (weight_scale is not None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8330)

<a id="rule-2e2b206ab741e"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 `K % BLOCK_SIZE` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8265)

<a id="rule-a17da848e75ff"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 `K_weight` 不等于 `K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8258)

<a id="rule-8d6191da7ab60"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 `N % 64` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8270)

<a id="rule-eb7667c11919d"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 `input.ndim` 不等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8250)

<a id="rule-0cc08c262307d"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 `weight.ndim` 不等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8252)

<a id="rule-36b3e019fda41"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 以下条件不成立（`_match_sm_version(input.device, ['90', '90a'])`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8244)

<a id="rule-cea57d8388e91"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 （`input_is_fp8`） 且 （`input_scale.device` 不等于 `input.device`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8291)

<a id="rule-a92b493aa4627"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 （`input_is_fp8`） 且 （`input_scale.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8289)

<a id="rule-af90fd6161b19"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 （`input_is_fp8`） 且 （`input_scale` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8287)

<a id="rule-27f1a92ede16a"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 （`input_is_fp8`） 且 （`weight_is_bf16`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8280)

<a id="rule-3ecd3a4bac748"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.device` 不等于 `input.device`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8342)

<a id="rule-d1ad4477a4cc5"></a> `fp8_blockscale_gemm_sm90`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.dtype` 不属于 `[torch.bfloat16, torch.float16]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8346)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
