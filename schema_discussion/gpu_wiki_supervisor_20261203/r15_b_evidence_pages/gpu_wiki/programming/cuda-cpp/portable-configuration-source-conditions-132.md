# PORTABLE · 内核配置如何取值（132）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b4d093ff5c66b"></a> `uninitialized_buffer::__get_data`。分支 `编译分支 __CUDAX__CONTAINERS_UNINITIALIZED_BUFFER_H`。对齐要求 `__alignment` 取 `alignof(_Tp)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__container/uninitialized_buffer.cuh#L93)

<a id="rule-a37baa9287c39"></a> `unswizzle_sf`。tile 配置 `num_k_tiles` 取 `(col + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L121)

<a id="rule-1a1cb13d2fc38"></a> `unswizzle_sf`。tile 配置 `num_m_tiles` 取 `(row + 128 - 1) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L120)

<a id="rule-218689e8f2c2f"></a> `update_graph_cache`。分支 `(device, dtype) != (cache.device, cache.dtype) or batch_size > cache.max_batch_size or max_seqlen > cache.max_seqlen`。数据类型 `(cache.device, cache.dtype)` 取 `(device, dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L644)

<a id="rule-7c2bffa555e00"></a> `update_summary_entry`。分支 `job_times and job['id'] in job_times；'command_time' not in entry`。MMA 组织 `entry['command_time']` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L80)

<a id="rule-5e82ac7049b8d"></a> `valid_cluster_shape`。块配置 `blocks_in_2d` 取 `cluster_shape[0] * cluster_shape[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L181)

<a id="rule-8f933c8407853"></a> `valid_stage_count`。共享内存配置 `smem_arch` 取 `SharedMemPerCC[cc] << 10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L134)

<a id="rule-5ace37e4171a0"></a> `valid_stage_count`。共享内存配置 `smem_arch` 取 `SharedMemPerCC[cc] << 10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L136)

<a id="rule-56cb925f5aab1"></a> `valid_stage_count`。共享内存配置 `smem_arch` 取 `SharedMemPerCC[cc] << 10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L136)

<a id="rule-f313ced919f13"></a> `valid_stage_count`。共享内存配置 `smem_usage_mainloop` 取 `smem_per_stage * td.stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/check.py#L133)

<a id="rule-6595eb36a7768"></a> `valid_stage_count`。共享内存配置 `smem_usage_mainloop` 取 `smem_per_stage * td.stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L135)

<a id="rule-d081d7b52c28b"></a> `valid_stage_count`。共享内存配置 `smem_usage_mainloop` 取 `smem_per_stage * td.stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L135)

<a id="rule-6ed8d27f6267a"></a> `validate_performance_baseline`。几何形状 `metadata_shapes` 取 `metadata.get('shapes') if isinstance(metadata, dict) else None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/problem/inputs.py#L90)

<a id="rule-001294cc446b6"></a> `validate_performance_baseline`。几何形状 `shape` 取 `metadata_shapes.get(shape_id) if isinstance(metadata_shapes, dict) else None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/problem/inputs.py#L94)

<a id="rule-f8ad0a2b72a81"></a> `variable_input_scan_example`。尺寸 `tile_size` 取 `threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/scan.py#L118)

<a id="rule-757886f23ca5c"></a> `variable_input_scan_example`。线程布局 `items_per_thread` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/scan.py#L97)

<a id="rule-b37a9e42c2808"></a> `variable_input_scan_example`。线程数 `threads_per_block` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/scan.py#L98)

<a id="rule-00babe773291f"></a> `variant_ratio`。tile 配置 `quantiles` 取 `[]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/benchmarks/scripts/analyze.py#L645)

<a id="rule-c9a67a7924e0e"></a> `verify_correctness`。缩放项 `scale` 取 `1.0 / head_size ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_decode.py#L906)

<a id="rule-f60f62da32622"></a> `verify_correctness_pretranspose`。缩放项 `scale` 取 `1.0 / head_size ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_decode.py#L989)

<a id="rule-7306cbb27c222"></a> `verify_mxfp4_correctness`。缩放项 `scale_match_pct` 取 `(scale_cuda == scale_cute).float().mean().item() * 100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp4_quantize_backend_comparison.py#L142)

<a id="rule-8fe7f1b7a15f1"></a> `verify_mxfp8_correctness`。缩放项 `scale_match_pct` 取 `(scale_cuda == scale_cute).float().mean().item() * 100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp8_quantize_backend_comparison.py#L114)

<a id="rule-8a5ba85a36c78"></a> `verify_nvfp4_correctness`。缩放项 `scale_match_pct` 取 `(scale_cuda == scale_cute).float().mean().item() * 100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L203)

<a id="rule-94cfc208d8df4"></a> `verify_nvfp4_correctness`。分支 `per_token_activation`。缩放项 `per_token_scale_match_pct` 取 `(per_token_scale_cuda == per_token_scale_cute).float().mean().item() * 100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L187)

<a id="rule-c948cce5eb192"></a> `vertical_constants`。warp 数 `NUM_WARPS` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_vertical.cuh#L51)

<a id="rule-bdafef9a096de"></a> `vertical_constants`。参与组或分组 `NUM_COMPUTE_WARPS_PER_GROUP` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_vertical.cuh#L50)

<a id="rule-39cbe03493528"></a> `vllm`。块配置 `kMaxBlocks` 取 `36`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L46)

<a id="rule-4820d4b0e1feb"></a> `warp_reduce_t`。线程数 `logical_warp_threads` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L229)

<a id="rule-fea58a3201bef"></a> `warp_reduce_t`。线程数 `logical_warp_threads` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L268)

<a id="rule-3c6f02e43d43a"></a> `warp_reduce_t`。线程数 `logical_warp_threads` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L311)

<a id="rule-94313cc187b23"></a> `warp_reduce_t`。线程数 `logical_warp_threads` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L251)

<a id="rule-2141718c98e4b"></a> `warp_reduce_t`。线程数 `logical_warp_threads` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L293)

<a id="rule-5eb4fc87e9870"></a> `warp_reduce_t`。线程数 `logical_warp_threads` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L337)

<a id="rule-954db428fed41"></a> `write_project_summary`。MMA 组织 `summary` 取 `{'heading': heading, 'body': body}`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L343)

<a id="rule-2f610229c91b2"></a> `xqa_batch_decode_with_kv_cache`。缩放项 `kv_scale_value` 取 `bmm2_scale * o_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L3092)

<a id="rule-dc28eded56309"></a> `xqa_batch_decode_with_kv_cache`。缩放项 `q_scale_value` 取 `bmm1_scale / kv_scale_value * head_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L3093)

<a id="rule-228971312955f"></a> `xqa_batch_decode_with_kv_cache_mla`。分支 `out is None`。几何形状 `out_shape` 取 `query.shape[:-1] + (kv_lora_rank,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3275)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
