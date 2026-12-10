# PORTABLE · 内核配置如何取值（131）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ea2ca26983447"></a> `threadblock`。线程布局 `THREAD_N` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L541)

<a id="rule-58e837598ac2f"></a> `tiled_partition`。分支 `编译分支 UNITTESTED_FILE`。尺寸 `tile_size` 取 `1000`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/tiled_partition.cuh#L179)

<a id="rule-23c05ef214aba"></a> `to_float8`。缩放项 `scale` 取 `finfo.max / amax * 0.1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_fmha.py#L68)

<a id="rule-ca249666b1fb5"></a> `to_float8`。缩放项 `scale` 取 `finfo.max / amax * 0.1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L90)

<a id="rule-c0ae3c99de171"></a> `to_float8`。缩放项 `scale` 取 `finfo.max / amax * 0.1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L30)

<a id="rule-84c8e048f4c63"></a> `to_float8`。缩放项 `scale` 取 `finfo.max / amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mm_fp8.py#L35)

<a id="rule-4b35b264f88d5"></a> `to_float8`。缩放项 `scale` 取 `finfo.max / amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gemm.py#L219)

<a id="rule-44e624f78b826"></a> `to_nvfp4`。缩放项 `global_scale_inv` 取 `1.0 / global_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L41)

<a id="rule-0587f47cef67f"></a> `to_nvfp4`。缩放项 `global_scale` 取 `amax / (448.0 * 6.0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L40)

<a id="rule-9e655b17939b7"></a> `topk_clusters_exact`。分支 `max_model_len < 8192`。cluster 配置 `num_clusters` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/topk.py#L410)

<a id="rule-5020549465778"></a> `topk_clusters_page_table_transform`。分支 `max_model_len < 8192`。cluster 配置 `num_clusters` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/topk.py#L446)

<a id="rule-431b6df5345e6"></a> `topk_clusters_ragged_transform`。分支 `max_model_len < 8192`。cluster 配置 `num_clusters` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/topk.py#L475)

<a id="rule-b740bba5b53e8"></a> `torch_ext`。数据类型 `SF_DTYPE` 取 `dl_uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_gemm_cutlass.cu#L88)

<a id="rule-c179d465ad9f6"></a> `torch_ext`。数据类型 `SF_DTYPE` 取 `dl_uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mxfp8_gemm_cutlass.cu#L87)

<a id="rule-4af95249bf850"></a> `torch_moe_w4a8`。分支 `fc1_pre_quant_scale is not None`。缩放项 `expert_inputs_scaled` 取 `expert_inputs * fc1_pre_quant_scale[expert_id]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L271)

<a id="rule-daa40974651a5"></a> `torch_moe_w4a8`。分支 `fc2_pre_quant_scale is not None`。缩放项 `inter_scaled` 取 `inter * fc2_pre_quant_scale[expert_id]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L291)

<a id="rule-3ddd4d03521fa"></a> `total_num_items_guarantee::dispatch_batched_topk::invoke_fixed_segment_size`。块配置 `block_dim` 取 `topk_policy_t::block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batched_topk.cuh#L212)

<a id="rule-0c1dc53e8cee0"></a> `total_warps_t`。warp 数 `max_warps` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L220)

<a id="rule-32da1a2043239"></a> `total_warps_t`。warp 数 `max_warps` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L192)

<a id="rule-e4eb02bd67a39"></a> `total_warps_t`。warp 数 `max_warps` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L321)

<a id="rule-191559b2cfcbc"></a> `total_warps_t`。warp 数 `max_warps` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_helper.cuh#L169)

<a id="rule-4f55b21fe2d97"></a> `total_warps_t`。warp 数 `max_warps` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_store.cu#L147)

<a id="rule-d02c58f42fb9f"></a> `total_warps_t`。warp 数 `max_warps` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_segmented_reduce.cu#L243)

<a id="rule-d86018fac71d1"></a> `total_warps_t`。warp 数 `total_warps` 取 `(is_arch_warp &#124;&#124; is_pow_of_two) ? max_warps : 1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L223)

<a id="rule-49ac524781dfd"></a> `total_warps_t`。warp 数 `total_warps` 取 `(is_arch_warp &#124;&#124; is_pow_of_two) ? max_warps : 1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L195)

<a id="rule-0a0c8edc89f9d"></a> `total_warps_t`。warp 数 `total_warps` 取 `(is_arch_warp &#124;&#124; is_pow_of_two) ? max_warps : 1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L324)

<a id="rule-bd3fa6766a17d"></a> `total_warps_t`。warp 数 `total_warps` 取 `(is_arch_warp &#124;&#124; is_pow_of_two) ? max_warps : 1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_helper.cuh#L172)

<a id="rule-fe63cd5681bd2"></a> `total_warps_t`。warp 数 `total_warps` 取 `(is_arch_warp &#124;&#124; is_pow_of_two) ? max_warps : 1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_store.cu#L150)

<a id="rule-1afc132ede6cc"></a> `total_warps_t`。warp 数 `total_warps` 取 `(is_arch_warp &#124;&#124; is_pow_of_two) ? max_warps : 1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_segmented_reduce.cu#L246)

<a id="rule-c327f3466e348"></a> `total_warps_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_thread>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_mask.cu#L36)

<a id="rule-1c8fd99eaea6c"></a> `total_warps_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_thread>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_mask.cu#L53)

<a id="rule-060ff0f9ef60d"></a> `total_warps_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_thread>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_mask.cu#L71)

<a id="rule-a16c8a5eb3392"></a> `total_warps_t`。warp 配置 `is_arch_warp` 取 `(LogicalWarpThreads == cub::detail::warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_helper.cuh#L170)

<a id="rule-b42b039001996"></a> `total_warps_t`。warp 配置 `is_arch_warp` 取 `(logical_warp_threads == cub::detail::warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L221)

<a id="rule-d05a2b02a9838"></a> `total_warps_t`。warp 配置 `is_arch_warp` 取 `(logical_warp_threads == cub::detail::warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L193)

<a id="rule-2c0e231f29d6b"></a> `total_warps_t`。warp 配置 `is_arch_warp` 取 `(logical_warp_threads == cub::detail::warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L322)

<a id="rule-30327fd4a2260"></a> `total_warps_t`。warp 配置 `is_arch_warp` 取 `(logical_warp_threads == cub::detail::warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_store.cu#L148)

<a id="rule-9d959a8f8ef5d"></a> `total_warps_t`。warp 配置 `is_arch_warp` 取 `(logical_warp_threads == cub::detail::warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_segmented_reduce.cu#L244)

<a id="rule-2acc907572c39"></a> `total_warps_t`。线程布局 `logical_warp_thread` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_mask.cu#L35)

<a id="rule-d739052e35032"></a> `total_warps_t`。线程布局 `logical_warp_thread` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_mask.cu#L52)

<a id="rule-9cdc5d92afb0e"></a> `total_warps_t`。线程布局 `logical_warp_thread` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_mask.cu#L70)

<a id="rule-5214a6a38624d"></a> `triton_philox`。块配置 `BLOCK_SIZE` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L42)

<a id="rule-fa812d5306740"></a> `triton_philox_offsets`。块配置 `BLOCK_SIZE` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L84)

<a id="rule-6f04f8331a2a8"></a> `triton_stochastic_round`。块配置 `BLOCK_SIZE` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L131)

<a id="rule-9fdac5aaa34ac"></a> `triton_stochastic_round_e4m3`。块配置 `BLOCK_SIZE` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L181)

<a id="rule-c88897a389d90"></a> `trtllm_allreduce`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L33)

<a id="rule-443766ef93f4a"></a> `trtllm_allreduce`。块配置 `DEFAULT_BLOCK_SIZE` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L36)

<a id="rule-e61e0432942e9"></a> `trtllm_allreduce`。块配置 `MAX_ALL_REDUCE_BLOCKS` 取 `24`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L34)

<a id="rule-a9b5df259785e"></a> `trtllm_batch_context_with_kv_cache`。几何形状 `lse_shape` 取 `(query.size(0), num_qo_heads)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4374)

<a id="rule-d1c8ad2392949"></a> `trtllm_batch_context_with_kv_cache`。缩放项 `(key_block_scales, value_block_scales)` 取 `_unpack_paged_kv_cache(kv_cache_sf, kv_layout) if kv_cache_sf is not None else (None, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4269)

<a id="rule-e954f4b2a8c14"></a> `trtllm_batch_context_with_kv_cache`。分支 `isinstance(bmm1_scale, torch.Tensor)`。缩放项 `bmm1_scale` 取 `bmm1_scale * log2e`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4367)

<a id="rule-1d219975438b2"></a> `trtllm_batch_context_with_kv_cache`。分支 `out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。几何形状 `fp4_out_shape` 取 `query.shape[:-1] + (ceil_div(query.shape[-1], 2),)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4301)

<a id="rule-81c95dc3855b6"></a> `trtllm_batch_context_with_kv_cache`。分支 `out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))；isinstance(out, FP4Tensor)`。几何形状 `fp4_out_scale_shape` 取 `(out.scale.shape[0], round_up(query.shape[1] * query.shape[2] // o_sf_vec_size, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4304)

<a id="rule-e396faaba888f"></a> `trtllm_batch_context_with_kv_cache`。分支 `out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))；非（isinstance(out, FP4Tensor)）；out is None`。几何形状 `fp4_out_scale_shape` 取 `(round_up(query.shape[0], 128), round_up(query.shape[1] * query.shape[2] // o_sf_vec_size, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4314)

<a id="rule-3c51da6627c68"></a> `trtllm_batch_context_with_kv_cache`。分支 `非（lse is not None）；非（return_lse）`。步幅 `lse_stride_heads` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4385)

<a id="rule-2f5305d972d98"></a> `trtllm_batch_context_with_kv_cache`。分支 `非（lse is not None）；非（return_lse）`。步幅 `lse_stride_tokens` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4384)

<a id="rule-10a112974cad1"></a> `trtllm_batch_context_with_kv_cache`。分支 `非（out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))）；isinstance(out_dtype, torch.dtype) or out_dtype is None`。缩放项 `out_scale_factor` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4354)

<a id="rule-518073d8003e1"></a> `trtllm_batch_context_with_kv_cache`。分支 `非（out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))）；isinstance(out_dtype, torch.dtype) or out_dtype is None；out_dtype is None`。数据类型 `out_dtype` 取 `out.dtype if out is not None else query.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4357)

<a id="rule-cb54cc197313f"></a> `trtllm_batch_decode_mla`。块配置 `block_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L386)

<a id="rule-ca402228f9f4a"></a> `trtllm_batch_decode_mla`。块配置 `block_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L392)

<a id="rule-1ca16571abf50"></a> `trtllm_batch_decode_mla`。块配置 `blocks_per_seq` 取 `(seq_lens_tensor + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L376)

<a id="rule-e2e3b1f48c542"></a> `trtllm_batch_decode_mla`。块配置 `num_blocks` 取 `(num_tokens + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L368)

<a id="rule-28c448af49094"></a> `trtllm_batch_decode_mla`。缩放项 `skip_softmax_threshold_scale_factor` 取 `1e-30 if skips_softmax else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L437)

<a id="rule-e405f3f49b463"></a> `trtllm_batch_decode_mla`。缩放项 `sm_scale` 取 `scale / (128 + 64) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L534)

<a id="rule-b399ad2163e45"></a> `trtllm_batch_decode_mla_sparse`。几何形状 `expected_shape` 取 `(batch_size, q_len_per_request, num_q_heads, kv_lora_rank)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L809)

<a id="rule-f39ad9ddf888d"></a> `trtllm_batch_decode_mla_sparse`。块配置 `block_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L747)

<a id="rule-0ffa6bb9acf62"></a> `trtllm_batch_decode_mla_sparse`。块配置 `blocks_per_seq` 取 `(seq_lens_tensor + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L736)

<a id="rule-41b33b86416e3"></a> `trtllm_batch_decode_mla_sparse`。数据类型 `used_mask[torch.tensor(all_indices, dtype=torch.int64, device='cpu')]` 取 `True`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L789)

<a id="rule-ca46230cfb399"></a> `trtllm_batch_decode_mla_sparse`。缩放项 `sm_scale` 取 `scale / (qk_nope_head_dim + qk_rope_head_dim) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L876)

<a id="rule-1707d7c11534b"></a> `trtllm_batch_decode_mla_sparse`。分支 `use_cum_seq_lens_q`。几何形状 `expected_shape` 取 `(query_input.size(0), num_q_heads, kv_lora_rank)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L828)

<a id="rule-9dbd02b72d377"></a> `trtllm_batch_decode_sparse_mla_dsv4`。分支 `isinstance(bmm1_scale, torch.Tensor)`。缩放项 `bmm1_scale` 取 `bmm1_scale * log2e`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1244)

<a id="rule-74152b884c6e2"></a> `trtllm_batch_decode_with_kv_cache`。缩放项 `k_block_scales` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2707)

<a id="rule-663a5ad2a149f"></a> `trtllm_batch_decode_with_kv_cache`。缩放项 `v_block_scales` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2708)

<a id="rule-0650659ee1174"></a> `trtllm_batch_decode_with_kv_cache`。分支 `backend == 'xqa'；out_dtype is None`。数据类型 `out_dtype` 取 `out.dtype if out is not None else query.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2754)

<a id="rule-da0ca8e828b9c"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'`。几何形状 `lse_shape` 取 `(query.size(0), num_qo_heads)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2887)

<a id="rule-41e7b08065083"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；isinstance(bmm1_scale, torch.Tensor)`。缩放项 `bmm1_scale` 取 `bmm1_scale * log2e`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2873)

<a id="rule-522b4c142bd2b"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。几何形状 `fp4_out_shape` 取 `query.shape[:-1] + (ceil_div(query.shape[-1], 2),)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2805)

<a id="rule-69dfa6ef54816"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))；isinstance(out, FP4Tensor)`。几何形状 `fp4_out_scale_shape` 取 `(out.scale.shape[0], round_up(query.shape[1] * query.shape[2] // o_sf_vec_size, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2808)

<a id="rule-eaf1879987dad"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))；非（isinstance(out, FP4Tensor)）；out is None`。几何形状 `fp4_out_scale_shape` 取 `(round_up(query.shape[0], 128), round_up(query.shape[1] * query.shape[2] // o_sf_vec_size, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2818)

<a id="rule-aabc93670c6f9"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；非（lse is not None）；非（return_lse）`。步幅 `lse_stride_heads` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2898)

<a id="rule-6913580be1c10"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；非（lse is not None）；非（return_lse）`。步幅 `lse_stride_tokens` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2897)

<a id="rule-a820b86a85323"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；非（out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))）；isinstance(out_dtype, torch.dtype) or out_dtype is None`。缩放项 `out_scale_factor` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2860)

<a id="rule-4733d01ef72f1"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；非（out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))）；isinstance(out_dtype, torch.dtype) or out_dtype is None；out_dtype is None`。数据类型 `out_dtype` 取 `out.dtype if out is not None else query.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2863)

<a id="rule-9520deefb5ee0"></a> `trtllm_batch_decode_with_kv_cache_mla`。几何形状 `expected_out_shape` 取 `query.shape[:-1] + (kv_lora_rank,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2990)

<a id="rule-16ad3693931d5"></a> `trtllm_batch_decode_with_kv_cache_mla`。分支 `has_var_q`。几何形状 `expected_out_shape` 取 `query.shape[:-1] + (kv_lora_rank,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2927)

<a id="rule-b37f4ba09b3a7"></a> `trtllm_batch_decode_with_kv_cache_mla`。分支 `isinstance(bmm1_scale, torch.Tensor)`。缩放项 `bmm1_scale` 取 `bmm1_scale * log2e`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2845)

<a id="rule-4bf82460f82e5"></a> `trtllm_batch_decode_with_kv_cache_mla`。分支 `return_lse`。几何形状 `flat_lse_shape` 取 `(query.size(0) * query.size(1), query.size(2))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3008)

<a id="rule-29837ec1d0ace"></a> `trtllm_batch_decode_with_kv_cache_mla`。分支 `return_lse`。几何形状 `nested_lse_shape` 取 `(query.size(0), query.size(1), query.size(2))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3009)

<a id="rule-81fd3abde0e64"></a> `trtllm_create_ipc_workspace_for_all_reduce_fusion`。缓冲区 `lamport_buffer_dtype` 取 `torch.float16 if not use_fp32_lamport else torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_ar.py#L650)

<a id="rule-2cb35b6233bd2"></a> `trtllm_fmha_v2_prefill`。缩放项 `scale_softmax` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4770)

<a id="rule-c654d4c8c3949"></a> `trtllm_fmha_v2_prefill`。缩放项 `softcapping_scale` 取 `logits_soft_cap_scale if logits_soft_cap_scale is not None else 0.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4771)

<a id="rule-0160c484a18ca"></a> `trtllm_mnnvl_fused_allreduce_add_rmsnorm_quant`。分支 `output_scale is None`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L628)

<a id="rule-17302b4056228"></a> `trtllm_mnnvl_fused_allreduce_add_rmsnorm_quant`。分支 `quant_type == MNNVLQuantType.FP8`。缩放项 `scale_out` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L685)

<a id="rule-495fffd252a58"></a> `trtllm_mnnvl_fused_allreduce_add_rmsnorm_quant`。分支 `非（quant_type == MNNVLQuantType.FP8）；quant_type == MNNVLQuantType.NVFP4`。几何形状 `expected_quant_shape` 取 `(token_num, hidden_dim // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L693)

<a id="rule-629f6f7ea570d"></a> `trtllm_mnnvl_fused_allreduce_add_rmsnorm_quant`。分支 `非（quant_type == MNNVLQuantType.FP8）；quant_type == MNNVLQuantType.NVFP4`。缩放项 `expected_scale_out_numel` 取 `token_num * hidden_dim // 16 if layout_code == QuantizationSFLayout.LINEAR else _compute_swizzled_layout_sf_size(token_num, hidden_dim // 16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L710)

<a id="rule-a726b44c53fbb"></a> `trtllm_ragged_attention_deepseek`。分支 `backend == 'cute-dsl'`。数据类型 `_SUPPORTED_DTYPES` 取 `(torch.float16, torch.bfloat16, torch.float8_e4m3fn)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3991)

<a id="rule-9d7002ba8544a"></a> `trtllm_ragged_attention_deepseek`。分支 `非（backend == 'cute-dsl'）；isinstance(bmm1_scale, torch.Tensor)`。缩放项 `bmm1_scale` 取 `bmm1_scale * log2e`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4039)

<a id="rule-030c87dd72b76"></a> `trtllm_ragged_attention_deepseek`。分支 `非（out is None）`。几何形状 `expected_shape` 取 `(query.shape[0], query.shape[1], value.shape[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3965)

<a id="rule-82ee49752b8a1"></a> `uneven_all_gather`。分支 `tensor.shape[dim] < max_dim_size`。几何形状 `pad_shape[dim]` 取 `max_dim_size - tensor.shape[dim]`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/utils/dist.py#L51)

<a id="rule-ce91ef0861e7f"></a> `uninitialized_buffer::__get_allocation_size`。分支 `编译分支 __CUDAX__CONTAINERS_UNINITIALIZED_BUFFER_H`。对齐要求 `__alignment` 取 `alignof(_Tp)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__container/uninitialized_buffer.cuh#L86)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
