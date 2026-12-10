# PORTABLE · 内核配置如何取值（118）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9e5d1eaa8c37a"></a> `policy_selector::operator()`。分支 `条件分支 (arch >= ::cuda::arch_id::sm_61)`。tile 配置 `single_tile_radix_bits` 取 `(key_size > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L2231)

<a id="rule-d440fb56edb51"></a> `policy_selector::operator()`。分支 `条件分支 (arch >= ::cuda::arch_id::sm_70)`。tile 配置 `single_tile_radix_bits` 取 `(key_size > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L2039)

<a id="rule-caf509deff287"></a> `policy_selector::operator()`。分支 `条件分支 (arch >= ::cuda::arch_id::sm_80)`。tile 配置 `single_tile_radix_bits` 取 `(key_size > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1935)

<a id="rule-16778e4629dba"></a> `policy_selector::operator()`。分支 `条件分支 (arch >= ::cuda::arch_id::sm_90)`。块配置 `async_block_size` 取 `arch < ::cuda::arch_id::sm_100 ? 256 : 128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_transform.cuh#L354)

<a id="rule-f447ce1981b39"></a> `policy_selector::operator()`。分支 `条件分支 (arch >= ::cuda::arch_id::sm_90)`。对齐要求 `alignment` 取 `bulk_copy_alignment(arch)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_transform.cuh#L355)

<a id="rule-d37f51855d382"></a> `policy_selector::operator()`。分支 `条件分支 (arch >= ::cuda::arch_id::sm_90)，前项的 else 分支，条件分支 (arch >= ::cuda::arch_id::sm_80)`。线程数 `block_threads` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_transform.cuh#L412)

<a id="rule-565b86886237b"></a> `policy_selector::operator()`。分支 `编译分支 !TUNE_BASE`。tile 配置 `single_tile_radix_bits` 取 `(sizeof(KeyT) > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/policy_selector.h#L49)

<a id="rule-eaa4fa4010cfa"></a> `policy_t::namespace detail::for_each`。线程布局 `items_per_thread` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_for.cuh#L27)

<a id="rule-dc83c5e4657a5"></a> `policy_t::namespace detail::for_each`。线程数 `block_threads` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_for.cuh#L26)

<a id="rule-5c341ab56190c"></a> `policy_wrapper_t`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。tile 配置 `ITEMS_PER_TILE` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_policy_wrapper_t.cuh#L25)

<a id="rule-32883379d7247"></a> `policy_wrapper_t`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。线程布局 `ITEMS_PER_THREAD` 取 `ITEMS_PER_THREAD_`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_policy_wrapper_t.cuh#L23)

<a id="rule-bde123e5f0053"></a> `policy_wrapper_t`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。线程数 `BLOCK_THREADS` 取 `BLOCK_THREADS_`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_policy_wrapper_t.cuh#L24)

<a id="rule-480132e24d551"></a> `precompute_blockwise_cp_delta_rule_t`。块配置 `num_blocks` 取 `(chunk_len + block_size - 1) // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/reference_delta_rule.py#L520)

<a id="rule-78befc1514938"></a> `prepare_bwd_wy_dqkg_fused_inputs`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/utils.py#L569)

<a id="rule-b0357bc9019be"></a> `prepare_intra_inputs`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/utils.py#L503)

<a id="rule-f191799bc820e"></a> `prepare_low_latency_gemm_weights`。tile 配置 `epilogue_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trtllm_low_latency_gemm.py#L218)

<a id="rule-e629ff764d41e"></a> `prepare_low_latency_gemm_weights`。块配置 `block_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trtllm_low_latency_gemm.py#L225)

<a id="rule-8e415d6743a96"></a> `prepare_safe_gate_inputs`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/utils.py#L442)

<a id="rule-dce4f9a36a2f8"></a> `prepare_trtllm_fp4_weights`。tile 配置 `epilogue_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/prepare.py#L93)

<a id="rule-83d9c702431a9"></a> `prepare_typed`。MMA 组织 `command` 取 `('python3', 'test_kernel.py', '--version', 'vlong', '--multi-seed', '1')`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/typed_numerical.py#L57)

<a id="rule-1ebdf6ddcf147"></a> `print_attention_decode_task`。tile 配置 `num_tile_per_cta` 取 `num_tile_per_cta_plus1 - 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/attention.py#L632)

<a id="rule-751bf3fda759f"></a> `print_attention_decode_task`。步幅 `kTaskStride` 取 `12`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/attention.py#L626)

<a id="rule-4bddc7a8af39d"></a> `print_config_table`。分支 `__name__ == '__main__'`。尺寸 `page_size_to_benchmark` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_rope_quantize_fp8_append_cache.py#L312)

<a id="rule-83630f79b5a8e"></a> `process_fp8_weight_layout`。分支 `weight_layout == WeightLayout.BlockMajorK`。块配置 `block_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_utils.py#L701)

<a id="rule-764a18b02eebe"></a> `profile_deepseek_mla_decode`。缩放项 `sm_scale` 取 `1.0 / (head_dim_ckv + head_dim_kpe) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/profiler/mla.py#L43)

<a id="rule-501e15bd7650e"></a> `profile_deepspeed`。数据类型 `(device, dtype)` 取 `(next(model.parameters()).device, next(model.parameters()).dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/training/src/utils/flops.py#L22)

<a id="rule-884effae8b1a9"></a> `profile_fvcore`。数据类型 `(device, dtype)` 取 `(next(model.parameters()).device, next(model.parameters()).dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/training/src/utils/flops.py#L39)

<a id="rule-7ad22e4eeae3c"></a> `pytorch_reference`。几何形状 `reshape_vals` 取 `batch_count + C.shape[-2:]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_batched.py#L78)

<a id="rule-03c3f132b7e5d"></a> `pytorch_reference`。几何形状 `reshape_vals` 取 `batch_count + C.shape[-2:]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_batched.py#L78)

<a id="rule-5ee555365299e"></a> `pytorch_reference`。几何形状 `reshape_vals` 取 `batch_count + C.shape[-2:]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_batched.py#L78)

<a id="rule-6f22bf24fd89d"></a> `qrde_hd`。tile 配置 `hd_quantiles` 取 `[min_sample] + list(hdquantiles(samples, quantiles)) + [max_sample]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/benchmarks/scripts/analyze.py#L506)

<a id="rule-cb54324b8b7ee"></a> `quant_fp8_per_tensor_batches`。缩放项 `a_scales` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2270)

<a id="rule-fb99ef396fe06"></a> `quant_paged_cache_perhead`。缩放项 `scale` 取 `cache[:, :block_size, :, :].float().abs().permute(2, 0, 1, 3).reshape(num_head_kv, -1).max(-1)[0] / 448`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L41)

<a id="rule-36e792d10a652"></a> `quant_paged_cache_perhead`。缩放项 `scale` 取 `cache[:, :block_size, :, :].float().abs().permute(2, 0, 1, 3).reshape(num_head_kv, -1).max(-1)[0].clamp_min(1e-06) / 448`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/attention_decode/bench_attention_decode_fp8.py#L103)

<a id="rule-86db1553a3620"></a> `quant_paged_cache_pertoken`。缩放项 `scale` 取 `cache[:, :block_size, :, :].float().abs().max(-1)[0] / 448`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L18)

<a id="rule-4eafbbb56c2fa"></a> `quant_paged_cache_pertoken`。缩放项 `scale` 取 `cache[:, :block_size, :, :].float().abs().max(-1)[0].clamp_min(1e-06) / 448`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/attention_decode/bench_attention_decode_fp8.py#L84)

<a id="rule-003ae85ebb3fd"></a> `quantize_and_pack_nvfp4`。缩放项 `expected_scale_elems` 取 `num_tokens * hidden_size // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_utils.py#L775)

<a id="rule-7749a47e50412"></a> `quantize_e2m1`。缩放项 `m_scale` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L93)

<a id="rule-062b2d6b1d1ff"></a> `quantize_fp8`。缩放项 `inv_scale` 取 `1.0 / scale if scale != 0.0 else 0.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_utils.py#L247)

<a id="rule-2aa3d4c3ea262"></a> `quantize_fp8`。分支 `ndim == 2；scale_major_mode == 'K'`。缩放项 `x_scale` 取 `abs_max / fp8_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L297)

<a id="rule-3d88772bf31e8"></a> `quantize_fp8`。分支 `ndim == 2；非（scale_major_mode == 'K'）`。缩放项 `x_scale` 取 `abs_max / fp8_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L306)

<a id="rule-76c77130133f8"></a> `quantize_fp8`。分支 `scale is None`。缩放项 `scale` 取 `amax / fp8_max`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_utils.py#L246)

<a id="rule-e2ba2755e61d4"></a> `quantize_fp8`。分支 `非（ndim == 2）；ndim == 3；scale_major_mode == 'K'`。缩放项 `x_scale` 取 `abs_max / fp8_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L326)

<a id="rule-84c52216b9457"></a> `quantize_fp8`。分支 `非（ndim == 2）；ndim == 3；非（scale_major_mode == 'K'）`。缩放项 `x_scale` 取 `abs_max / fp8_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L341)

<a id="rule-5a8d6167ea7db"></a> `quantize_fp8_block_scale`。块配置 `num_blocks` 取 `hidden_size // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_utils.py#L277)

<a id="rule-2903a075c55bd"></a> `quantize_fp8_block_scale`。缩放项 `block_scales` 取 `block_amax / fp8_max`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_utils.py#L284)

<a id="rule-d7326596da990"></a> `quantize_fp8_block_scale`。缩放项 `inv_scales` 取 `1.0 / block_scales`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_utils.py#L287)

<a id="rule-de657017a295a"></a> `recorded_comparison`。块配置 `(blocks, timeout, repetitions)` 取 `(next(iter(blocks)), next(iter(timeouts)), next(iter(repetitions)))`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/native_abba.py#L28)

<a id="rule-1cca5beb6fe41"></a> `recover_swizzled_scales`。缩放项 `scale_n` 取 `n // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L446)

<a id="rule-b0e38bec15958"></a> `recurrent_kda_bytes`。数据类型 `state_dtype_bytes` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_recurrent_kda.py#L94)

<a id="rule-ad9e70d88e28d"></a> `recurrent_kda_decode_kernel`。warp 配置 `warp_idx` 取 `tidx // 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L716)

<a id="rule-8f4f5c73c01fc"></a> `recurrent_kda_decode_vtile_kernel`。tile 配置 `v_tile_idx` 取 `bidx % NUM_V_TILES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1168)

<a id="rule-66046bd408b23"></a> `recurrent_kda_decode_vtile_kernel`。warp 配置 `warp_idx` 取 `tidx // 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1233)

<a id="rule-9776d3119494a"></a> `reduce::type::max_policy::reduce_policy`。线程数 `block_threads` 取 `BlockThreads / sizeof(T)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/tune.pass.cpp#L35)

<a id="rule-687fe7cf45b96"></a> `reduce_tuning::fn::Policy500::ReducePolicy`。线程布局 `ITEMS_PER_THREAD` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_env.cu#L28)

<a id="rule-e90effe613072"></a> `reduce_tuning::fn::Policy500::ReducePolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_env.cu#L29)

<a id="rule-75906298918f8"></a> `ref_attention`。缩放项 `qk_scale` 取 `q_scale * kv_scale / math.sqrt(valid_elems_per_head)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L62)

<a id="rule-fd2e82aaaf0bc"></a> `ref_attention`。缩放项 `rcp_x_scale` 取 `1.0 / x_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L61)

<a id="rule-9665c48d85c5a"></a> `ref_fp4_quant`。几何形状 `sliced_shape` 取 `x.shape[:-1] + (x.shape[-1] // block_size, block_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L80)

<a id="rule-dc91625258434"></a> `ref_fp4_quant`。缩放项 `scale` 取 `global_scale * (vec_max * get_reciprocal(FLOAT4_E2M1_MAX))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L83)

<a id="rule-b4679c2f2843f"></a> `ref_fp4_quant`。缩放项 `scaled_x` 取 `sliced_x.to(torch.float32) * output_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L91)

<a id="rule-80f21d7b686bb"></a> `ref_fp4_quant`。分支 `sf_use_ue8m0`。缩放项 `scale` 取 `scale.view(torch.int32) + 8388607 & 2139095040`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L85)

<a id="rule-ee063337320b5"></a> `ref_fp4_quant_4over6_te`。scale factor 配置 `sf4_high_precision` 取 `sf6_high_precision * 1.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L362)

<a id="rule-47720c2c61463"></a> `ref_fp4_quant_4over6_te`。分支 `nvfp4_4over6_config.err_use_fast_math`。缩放项 `original_scaled` 取 `x_blocks * global_encode_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L392)

<a id="rule-53fe21a0e9a7f"></a> `ref_fp4_quant_4over6_te`。分支 `per_token_rowwise`。缩放项 `error_global_decode_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L343)

<a id="rule-39b5b179d43aa"></a> `ref_fp4_quant_te`。缩放项 `decode_scale` 取 `vec_max * global_encode_scale_multiplier`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L178)

<a id="rule-248227ae7fa6f"></a> `ref_fp4_quant_te`。缩放项 `global_encode_scale_multiplier` 取 `global_encode_scale * torch.reciprocal(FLOAT4_E2M1_MAX)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L174)

<a id="rule-b91486f858813"></a> `ref_fp4_quant_te`。缩放项 `scaled_x` 取 `x.to(torch.float32) * encode_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L199)

<a id="rule-02a1154fd6907"></a> `ref_masked_act_mul_and_blockwise_quant`。缩放项 `scale` 取 `out.abs().reshape(out.size(0), -1, 128).max(dim=-1).values / 448`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L112)

<a id="rule-2bbaccf62f336"></a> `ref_paged_mqa_logits`。块配置 `num_blocks` 取 `(context_len + block_size - 1) // block_size`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_attention.py#L261)

<a id="rule-953bda407babc"></a> `ref_sparse_attn_decode`。几何形状 `output[lonely_q_mask.unsqueeze(-1).broadcast_to(output.shape)]` 取 `0.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_sparse_mla_dsv4.py#L791)

<a id="rule-61c62ff8f2fcf"></a> `ref_sparse_attn_decode`。分支 `t.attn_sink is not None`。缩放项 `sink_scale` 取 `1.0 / (1.0 + torch.exp(t.attn_sink.view(1, 1, p.h_q) - lse))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_sparse_mla_dsv4.py#L784)

<a id="rule-9470620215396"></a> `reference_torch.scaled_dot_product_attention`。掩码或有效范围 `output[lonely_q_mask.unsqueeze(-1).broadcast_to(h_q, s_q, dv)]` 取 `0.0`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/test_flash_mla_dense_decoding.py#L115)

<a id="rule-182b69e1c5069"></a> `reference_torch_rmsnorm_with_scale`。缩放项 `inv_scale` 取 `1.0 / scale`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_normalization.py#L18)

<a id="rule-f3740502b72e0"></a> `release`。线程布局 `threadcount` 取 `N`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/semaphore.pass.cpp#L22)

<a id="rule-dc345d9f2a676"></a> `reorderer`。数量 `num_devices` 取 `cuda_try<cudaGetDeviceCount>()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/reorderer.cuh#L114)

<a id="rule-c7ded680d1f1f"></a> `request_from_argv`。分支 `not command and kind == 'run' and sol`。MMA 组织 `command` 取 `('python3', 'test_kernel.py')`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/tool_requests.py#L129)

<a id="rule-36144a4d9f376"></a> `request_from_argv`。分支 `非（kind == 'run'）；args.profile_shape_id`。几何形状 `request['reference']['shapes']` 取 `{args.profile_shape_id: request['reference']['shapes'][args.profile_shape_id]}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/tool_requests.py#L280)

<a id="rule-4a4c0b8cae64e"></a> `request_from_argv`。分支 `非（not command and kind == 'run' and sol）；not command and kind == 'run'`。MMA 组织 `command` 取 `('python3', 'test_kernel.py', '--version', args.version or 'v0', '--multi-seed', str(cases - 1), '--timed-runs', str(timed))`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/tool_requests.py#L138)

<a id="rule-26b052ad14dc9"></a> `request_from_argv`。分支 `非（not command and kind == 'run' and sol）；非（not command and kind == 'run'）；not command and kind == 'profile'`。MMA 组织 `command` 取 `('python3', 'profile_driver.py')`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/tool_requests.py#L145)

<a id="rule-63af16828d9fc"></a> `reshape`。几何形状 `permuted_splitted_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L149)

<a id="rule-59bb50fded021"></a> `reshape`。几何形状 `permuted_splitted_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L149)

<a id="rule-8648287701880"></a> `reshape`。几何形状 `permuted_splitted_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L149)

<a id="rule-9a159fce1cd82"></a> `reshape`。几何形状 `splitted_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L213)

<a id="rule-d969d3cde4183"></a> `reshape`。几何形状 `splitted_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L213)

<a id="rule-3657830792a8e"></a> `reshape`。几何形状 `splitted_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L213)

<a id="rule-31bd61ac149cd"></a> `reshape`。步幅 `splitted_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L214)

<a id="rule-4cbd72d030511"></a> `reshape`。步幅 `splitted_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L214)

<a id="rule-fc64393d091ca"></a> `reshape`。步幅 `splitted_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L214)

<a id="rule-929fe2b851574"></a> `result_from_eval`。几何形状 `correctness_shapes` 取 `correctness_shapes if isinstance(correctness_shapes, dict) else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/native_harness.py#L339)

<a id="rule-eba10189bc05c"></a> `result_from_eval`。几何形状 `shape_result` 取 `shape_result if isinstance(shape_result, dict) else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/native_harness.py#L357)

<a id="rule-e386243d1dcd0"></a> `result_from_eval`。数量 `numerical_metrics` 取 `{}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/native_harness.py#L345)

<a id="rule-5b8d4ee61e72c"></a> `result_from_eval`。分支 `metric in output；value is None`。数量 `numerical_metrics[metric]` 取 `None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/native_harness.py#L374)

<a id="rule-fb7ef85c50e4a"></a> `result_from_eval`。分支 `require_performance`。几何形状 `latency_by_shape[shape_id]` 取 `statistics.median(sample_ms) * 1000.0`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/native_harness.py#L417)

<a id="rule-66a591083ed21"></a> `result_from_eval`。分支 `require_performance`。几何形状 `performance_shapes` 取 `performance_shapes if isinstance(performance_shapes, dict) else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/native_harness.py#L396)

<a id="rule-7da572e973eb5"></a> `result_from_eval`。分支 `require_performance`。几何形状 `shape_result` 取 `shape_result if isinstance(shape_result, dict) else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/native_harness.py#L401)

<a id="rule-692ef7da92374"></a> `rmsnorm_bwd_runner`。数据类型 `residual_dtype` 取 `DTYPE_MAP[residual_dtype_name] if residual_dtype_name else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_rmsnorm.py#L191)

<a id="rule-c5e28d26f0444"></a> `rmsnorm_fwd_runner`。数据类型 `residual_dtype` 取 `DTYPE_MAP[residual_dtype_name] if residual_dtype_name else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_rmsnorm.py#L157)

<a id="rule-f5c2a852ae832"></a> `rope_norm_store_kv_fp8_fake`。分支 `非（quant_policy == 1）`。缩放项 `q_scale` 取 `None`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/rope.py#L319)

<a id="rule-9de5dc1b86458"></a> `routingCustom`。cluster 配置 `MaxNumTokensSingleClusterScores` 取 `NumBlocksPerCluster * NumWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L601)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
