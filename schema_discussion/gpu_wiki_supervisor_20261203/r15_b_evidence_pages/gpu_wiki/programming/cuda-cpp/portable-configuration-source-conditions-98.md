# PORTABLE · 内核配置如何取值（98）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b6b544beadf8b"></a> `_trtllm_fp4_block_scale_moe_ds_routing_reference`。缩放项 `scale` 取 `1.0 if routed_scaling_factor is None else float(routed_scaling_factor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L1321)

<a id="rule-3d6ea886a94af"></a> `_trtllm_fp4_block_scale_moe_llama4_routing_reference`。缩放项 `scale` 取 `1.0 if routed_scaling_factor is None else float(routed_scaling_factor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L1364)

<a id="rule-328eb0cae8217"></a> `_trtllm_fp4_block_scale_moe_renormalize_naive_routing_reference`。缩放项 `scale` 取 `1.0 if routed_scaling_factor is None else float(routed_scaling_factor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L1408)

<a id="rule-6d4bbac88e57d"></a> `_trtllm_fp4_block_scale_moe_renormalize_routing_reference`。缩放项 `scale` 取 `1.0 if routed_scaling_factor is None else float(routed_scaling_factor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L1251)

<a id="rule-20cb3ae3a4be2"></a> `_trtllm_fp4_block_scale_moe_topk_routing_reference`。缩放项 `scale` 取 `1.0 if routed_scaling_factor is None else float(routed_scaling_factor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L1450)

<a id="rule-6629cd24c6bbc"></a> `_trtllm_mxint4_block_scale_moe_reference`。块配置 `block1` 取 `W1.shape[-1] // s1.shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L2260)

<a id="rule-900092b2ecd9d"></a> `_trtllm_mxint4_block_scale_moe_reference`。块配置 `block2` 取 `W2.shape[-1] // s2.shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L2261)

<a id="rule-14654e74317f7"></a> `_try_fast_dense_decode`。坐标布局 `normalized_layout` 取 `'vk' if state_layout is None else str(state_layout).strip().lower()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L195)

<a id="rule-cc15779a04806"></a> `_try_fast_dense_decode`。分支 `normalized_layout == 'vk'`。坐标布局 `state_layout_is_kv` 取 `False`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L199)

<a id="rule-247dbfc0e88cc"></a> `_try_fast_dense_decode`。分支 `scale is None`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L228)

<a id="rule-38cc8973ffdaf"></a> `_try_fast_dense_decode`。分支 `非（normalized_layout == 'vk'）；normalized_layout == 'kv'`。坐标布局 `state_layout_is_kv` 取 `True`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L203)

<a id="rule-cd735d881f481"></a> `_unswizzle_mxfp8_scales_128x4`。tile 配置 `num_k_tiles` 取 `(col + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_mxfp8_grouped_quantize_reference_correctness.py#L22)

<a id="rule-71a64d8dba58d"></a> `_unswizzle_mxfp8_scales_128x4`。tile 配置 `num_k_tiles` 取 `(col + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L50)

<a id="rule-2c7b25570da5f"></a> `_unswizzle_mxfp8_scales_128x4`。tile 配置 `num_m_tiles` 取 `(row + 128 - 1) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_mxfp8_grouped_quantize_reference_correctness.py#L21)

<a id="rule-0e45b326a26ab"></a> `_unswizzle_mxfp8_scales_128x4`。tile 配置 `num_m_tiles` 取 `(row + 128 - 1) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L49)

<a id="rule-a2f7a276abc1e"></a> `_unswizzle_mxfp8_scales_128x4`。缩放项 `scale_vec_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_mxfp8_grouped_quantize_reference_correctness.py#L19)

<a id="rule-bfb4be961121f"></a> `_unswizzle_mxfp8_scales_128x4`。缩放项 `scale_vec_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L47)

<a id="rule-5cd6f6fe82708"></a> `_unswizzle_sf_128x4`。块配置 `sf_pad_blocks` 取 `(k_sf + 3) // 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4.py#L293)

<a id="rule-43a89f99bf043"></a> `_validate_moe_a2a`。缩放项 `recv_scale_factor` 取 `recv_tensors[3] if has_scale_factor else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L917)

<a id="rule-10b28f9ac7a76"></a> `_xqa_mla_reference`。几何形状 `out_shape` 取 `q.shape[:-1] + (v_head_dim,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/page.py#L494)

<a id="rule-06762543d094e"></a> `_xqa_mla_reference`。缩放项 `qk_scale` 取 `float(q_scale) * float(kv_scale)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/page.py#L493)

<a id="rule-9e6c1b9f5a0dd"></a> `_xqa_reference`。缩放项 `qk_scale` 取 `float(q_scale) * float(kv_scale) / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/page.py#L438)

<a id="rule-4f8bc60b34017"></a> `acquire`。线程布局 `threadcount` 取 `N`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/semaphore.pass.cpp#L34)

<a id="rule-4199c21b84ff8"></a> `agent_batched_topk_worker_per_segment::namespace detail::batched_topk`。尺寸 `tile_size` 取 `block_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batched_topk.cuh#L64)

<a id="rule-0b61c1b676c21"></a> `agent_batched_topk_worker_per_segment::namespace detail::batched_topk`。线程布局 `items_per_thread` 取 `ActivePolicyT::items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batched_topk.cuh#L63)

<a id="rule-0b361a06dcfad"></a> `agent_batched_topk_worker_per_segment::namespace detail::batched_topk`。线程数 `block_threads` 取 `ActivePolicyT::block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batched_topk.cuh#L62)

<a id="rule-4c812008d4ca2"></a> `agent_batched_topk_worker_per_segment_policy::namespace detail::batched_topk`。线程布局 `items_per_thread` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batched_topk.cuh#L35)

<a id="rule-1e52b2ef52d59"></a> `agent_batched_topk_worker_per_segment_policy::namespace detail::batched_topk`。线程数 `block_threads` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batched_topk.cuh#L32)

<a id="rule-01c36c165eda0"></a> `agent_block_striped_t::namespace detail::for_each`。线程布局 `items_per_thread` 取 `PolicyT::items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_for.cuh#L33)

<a id="rule-ff0ccd7a607aa"></a> `agent_dummy_algorithm_policy_t`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L52)

<a id="rule-c875b5436e6d2"></a> `agent_dummy_algorithm_policy_t`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L53)

<a id="rule-a66dba1437c29"></a> `agent_dummy_algorithm_t`。尺寸 `tile_size` 取 `block_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L64)

<a id="rule-ee7ee23f10f29"></a> `agent_dummy_algorithm_t`。线程布局 `items_per_thread` 取 `ActivePolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L63)

<a id="rule-f4ec213c9a4bc"></a> `agent_dummy_algorithm_t`。线程数 `block_threads` 取 `ActivePolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L62)

<a id="rule-00669d76394f5"></a> `agent_large_buffer_policy::namespace detail::batch_memcpy`。线程布局 `BYTES_PER_THREAD` 取 `_BYTES_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_batch_memcpy.cuh#L33)

<a id="rule-f0e3ca5acfca6"></a> `agent_large_buffer_policy::namespace detail::batch_memcpy`。线程数 `BLOCK_THREADS` 取 `_BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_batch_memcpy.cuh#L31)

<a id="rule-00dd8b27fea5d"></a> `agent_policy_t::namespace detail::merge`。tile 配置 `ITEMS_PER_TILE` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L50)

<a id="rule-56ab66492dc6f"></a> `agent_policy_t::namespace detail::merge`。共享内存配置 `use_block_load_to_shared` 取 `UseBlockLoadToShared`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L53)

<a id="rule-4c59ee46f26f1"></a> `agent_policy_t::namespace detail::merge`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L49)

<a id="rule-b32872b944edb"></a> `agent_policy_t::namespace detail::merge`。线程数 `BLOCK_THREADS` 取 `ThreadsPerBlock`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L48)

<a id="rule-3f6cc4740ac0f"></a> `agent_segmented_scan::namespace detail::segmented_scan`。tile 配置 `tile_items` 取 `block_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_scan.cuh#L138)

<a id="rule-2b42a29f899ef"></a> `agent_segmented_scan::namespace detail::segmented_scan`。线程布局 `items_per_thread` 取 `AgentSegmentedScanPolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_scan.cuh#L137)

<a id="rule-6beef69aa4eb2"></a> `agent_segmented_scan::namespace detail::segmented_scan`。线程数 `block_threads` 取 `AgentSegmentedScanPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_scan.cuh#L136)

<a id="rule-fb3d6cef4001c"></a> `agent_t::consume_tile`。线程布局 `keys1_count_thread` 取 `keys1_count_tile - keys1_beg_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L239)

<a id="rule-0c1a142983990"></a> `agent_t::consume_tile`。线程布局 `keys2_beg_thread` 取 `diag0_thread - keys1_beg_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L237)

<a id="rule-ebf6dc663224b"></a> `agent_t::consume_tile`。线程布局 `keys2_count_thread` 取 `keys2_count_tile - keys2_beg_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L240)

<a id="rule-ee9e34553a94e"></a> `agent_t::consume_tile`。计数 `keys1_count_tile` 取 `static_cast<int>(keys1_end - keys1_beg)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L162)

<a id="rule-acb816dd132c0"></a> `agent_t::consume_tile`。计数 `keys2_count_tile` 取 `static_cast<int>(keys2_end - keys2_beg)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L163)

<a id="rule-3584f7914385f"></a> `agent_t::namespace detail::find`。tile 配置 `tile_items` 取 `block_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_find.cuh#L48)

<a id="rule-6e74c9c48473d"></a> `agent_t::namespace detail::find`。线程布局 `items_per_thread` 取 `AgentFindPolicy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_find.cuh#L47)

<a id="rule-1e3bab3a6e03f"></a> `agent_t::namespace detail::find`。线程数 `block_threads` 取 `AgentFindPolicy::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_find.cuh#L46)

<a id="rule-2392bb5151a9f"></a> `agent_t::namespace detail::merge`。tile 配置 `items_per_tile` 取 `Policy::ITEMS_PER_TILE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L71)

<a id="rule-6353faff1f82c"></a> `agent_t::namespace detail::merge`。线程布局 `items_per_thread` 取 `Policy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L69)

<a id="rule-62ec189a01226"></a> `agent_t::namespace detail::merge`。线程数 `threads_per_block` 取 `Policy::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L70)

<a id="rule-afaa1735c18b8"></a> `air_top_p`。块配置 `BLOCK_SIZE` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L39)

<a id="rule-65621cbb62566"></a> `alignas`。tile 配置 `TMA_COL_TILE` 取 `Traits::TMA_COL_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L416)

<a id="rule-15e0596dab86f"></a> `alignas`。tile 配置 `TMA_ROW_TILE` 取 `Traits::TMA_ROW_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L415)

<a id="rule-cccb4b2857d17"></a> `alignas`。tile 配置 `nbCacheVTilesPerXTile` 取 `exactDiv(warpTile.x, cacheVTileSeqLen)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L306)

<a id="rule-abfdc0d796e16"></a> `alignas`。warp 数 `NUM_CONSUMER_WARPS` 取 `Traits::NUM_CONSUMER_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L422)

<a id="rule-4b1a1b492195d"></a> `alignas`。warp 配置 `ROWS_PER_WARP` 取 `Traits::ROWS_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L419)

<a id="rule-fd308e4e2d180"></a> `alignas`。warp 配置 `nbWarpGrpsPerXTile` 取 `mha::min(nbCacheVTilesPerXTile, gemm1NbWarpGrps)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L308)

<a id="rule-dd4f111201682"></a> `alignas`。共享内存配置 `SMEM_STAGE_SIZE` 取 `Traits::SMEM_STAGE_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L421)

<a id="rule-3f029dbe0432f"></a> `alignas`。流水级数 `NUM_STAGES` 取 `Traits::NUM_STAGES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L417)

<a id="rule-6be5519eff6d9"></a> `alignas`。线程布局 `CVT_FP16_TO_FP4_ELTS_PER_THREAD` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L57)

<a id="rule-db866787fc33e"></a> `alignas`。线程布局 `CVT_FP16_TO_MXFP8_ELTS_PER_THREAD` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L58)

<a id="rule-c23d9e9fcf793"></a> `alignas`。线程布局 `CVT_FP8_TO_FP4_ELTS_PER_THREAD` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L218)

<a id="rule-06af08507ed53"></a> `alignas`。线程布局 `ELTS_PER_THREAD` 取 `Traits::ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L413)

<a id="rule-6b3bfbad5a929"></a> `alignas`。线程数 `CVT_FP4_THREADS_PER_WARP` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L217)

<a id="rule-9d485e833cef6"></a> `alignas`。线程数 `CVT_NUM_THREADS_PER_SF` 取 `SF_VEC_SIZE / ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L247)

<a id="rule-bb5f68cb7cd65"></a> `alignas`。线程数 `CVT_NUM_THREADS_PER_SF` 取 `SF_VEC_SIZE / ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L414)

<a id="rule-124bc664b5965"></a> `alignas`。线程数 `THREADS_PER_ROW` 取 `Traits::THREADS_PER_ROW`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L418)

<a id="rule-c15b368c24ed5"></a> `alignas`。调度 `kTaskScheduleInfoStride` 取 `sizeof(TaskScheduleInfo) / sizeof(int)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sched_task_info.h#L33)

<a id="rule-f13617e9bc4b5"></a> `alignas`。分支 `前项的 else 分支`。线程布局 `CVT_FP16_TO_FP4_ELTS_PER_THREAD` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L60)

<a id="rule-66d970bfeb9fd"></a> `alignas`。分支 `前项的 else 分支`。线程布局 `CVT_FP16_TO_MXFP8_ELTS_PER_THREAD` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L61)

<a id="rule-7f54511e67fa3"></a> `aligned_accessor`。分支 `编译分支 _CUDA_STD___MDSPAN_ALIGNED_ACCESSOR_H`。对齐要求 `byte_alignment` 取 `_ByteAlignment`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__mdspan/aligned_accessor.h#L49)

<a id="rule-480996a2e8a58"></a> `all_to_all.chunk_tensor`。几何形状 `new_shape` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/parallel_wrapper.py#L42)

<a id="rule-8dd60f0db2f06"></a> `all_to_all.reorder_tensor`。几何形状 `new_shape` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/parallel_wrapper.py#L78)

<a id="rule-f07cc71ee398d"></a> `allocate_inference_cache`。几何形状 `kv_cache_shape` 取 `(max_batch_size, max_seqlen, 2, nheads, headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L599)

<a id="rule-93e4095f14c58"></a> `allreduce_fusion`。分支 `isinstance(workspace, TRTLLMAllReduceFusionWorkspace)；pattern in [AllReduceFusionPattern.kARResidualRMSNormPerTokenGroupFP8PackedQuant, AllReduceFusionPattern.kARResidualRMSNormOutPerTokenGroupFP8PackedQuant]`。几何形状 `expected_shape` 取 `(token_num, k_num_packed)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L802)

<a id="rule-c9e32c22801c6"></a> `allreduce_fusion`。分支 `isinstance(workspace, TRTLLMAllReduceFusionWorkspace)；pattern in [AllReduceFusionPattern.kARResidualRMSNormPerTokenGroupFP8PackedQuant, AllReduceFusionPattern.kARResidualRMSNormOutPerTokenGroupFP8PackedQuant]`。步幅 `expected_stride` 取 `(1, tma_aligned_mn)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L803)

<a id="rule-a3683f79eab45"></a> `allreduce_fusion`。分支 `非（isinstance(workspace, TRTLLMAllReduceFusionWorkspace)）；isinstance(workspace, MNNVLAllReduceFusionWorkspace)`。坐标布局 `mnnvl_layout_code` 取 `QuantizationSFLayout.SWIZZLED_128x4 if layout_code is None else layout_code`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L927)

<a id="rule-33b2a1fa63629"></a> `apply_scaling`。缩放项 `scale_factor` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/rope_reference.py#L18)

<a id="rule-e04ade390ea72"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_enable_wgmma_smem_smem` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L333)

<a id="rule-bcf5f38923b7b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_enable_wgmma_smem_smem` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L215)

<a id="rule-8397a339a719d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_enable_wgmma_smem_smem` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L215)

<a id="rule-6abe3e313be13"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_enable_wgmma_smem_smem` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L225)

<a id="rule-71ad35523f54e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_enable_wgmma_smem_smem` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L219)

<a id="rule-709cfe155e726"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_header_wgmma_smem_smem` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L334)

<a id="rule-9a25aa304d183"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_header_wgmma_smem_smem` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L216)

<a id="rule-7ec91937fd582"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_header_wgmma_smem_smem` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L216)

<a id="rule-1d7c89a305b1c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_header_wgmma_smem_smem` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L226)

<a id="rule-cac495c345657"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_header_wgmma_smem_smem` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L220)

<a id="rule-fc68df5ec3bae"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_length_wgmma_smem_smem` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L335)

<a id="rule-1156851a71f82"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_length_wgmma_smem_smem` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L217)

<a id="rule-eddb793c58b59"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_length_wgmma_smem_smem` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L217)

<a id="rule-612eebd65f9a2"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_length_wgmma_smem_smem` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L227)

<a id="rule-7bd7ee4d06b07"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。MMA 的 SM 参与数 `synclog_length_wgmma_smem_smem` 取 `synclog_length_prefix + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L221)

<a id="rule-0f5e4d7494128"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_enable_syncwarp` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L209)

<a id="rule-8d74c30208a0b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_enable_syncwarp` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L105)

<a id="rule-4f0074be4dd6c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。warp 配置 `synclog_enable_syncwarp` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L105)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
