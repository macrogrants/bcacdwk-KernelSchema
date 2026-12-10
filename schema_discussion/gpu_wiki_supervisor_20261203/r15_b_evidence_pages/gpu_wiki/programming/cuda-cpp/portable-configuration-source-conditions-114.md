# PORTABLE · 内核配置如何取值（114）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a9489b3cfb4e2"></a> `merge_init_value_scan_op_t`。线程数 `logical_warp_threads` 取 `c2h::get<0, TestType>()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L365)

<a id="rule-1820066b31915"></a> `merge_init_value_scan_op_t`。线程数 `logical_warp_threads` 取 `c2h::get<0, TestType>()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L426)

<a id="rule-390bbb75dafd0"></a> `mhc_pre_big_fuse`。分支 `num_splits == 1`。几何形状 `expected_dot_shape` 取 `outer_shape + (_MHC_MIX,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L268)

<a id="rule-f93fd3cb860d9"></a> `mhc_pre_big_fuse`。分支 `非（num_splits == 1）`。几何形状 `expected_dot_shape` 取 `(num_splits,) + outer_shape + (_MHC_MIX,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L281)

<a id="rule-db73bc6518211"></a> `mhc_pre_big_fuse`。分支 `非（num_splits == 1）`。几何形状 `expected_sq_shape` 取 `(num_splits,) + outer_shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L282)

<a id="rule-8dd6266ec2dd9"></a> `mhc_pre_big_fuse_with_prenorm`。几何形状 `expected_dot_shape` 取 `outer_shape + (_MHC_MIX,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L405)

<a id="rule-edcd8028c67cf"></a> `mhc_pre_big_fuse_with_prenorm`。几何形状 `split_dot_shape` 取 `(1,) + expected_dot_shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L406)

<a id="rule-4f9f8f8a4cf76"></a> `min_init_value_scan_op_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L544)

<a id="rule-1628ffa048a51"></a> `min_init_value_scan_op_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L612)

<a id="rule-28c37e711ed2a"></a> `min_init_value_scan_op_t`。尺寸 `tile_size` 取 `logical_warp_threads * total_warps`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L545)

<a id="rule-263918c6184c8"></a> `min_init_value_scan_op_t`。尺寸 `tile_size` 取 `logical_warp_threads * total_warps`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L613)

<a id="rule-3baac84438125"></a> `min_init_value_scan_op_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, params::logical_warp_threads - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L322)

<a id="rule-1e7e6c2525fcb"></a> `min_init_value_scan_op_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, params::logical_warp_threads - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L416)

<a id="rule-a52b600d13c64"></a> `min_init_value_scan_op_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, params::logical_warp_threads - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L511)

<a id="rule-7147a36e027e6"></a> `min_init_value_scan_op_t`。线程数 `logical_warp_threads` 取 `c2h::get<0, TestType>()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L543)

<a id="rule-570628a976186"></a> `min_init_value_scan_op_t`。线程数 `logical_warp_threads` 取 `c2h::get<0, TestType>()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L611)

<a id="rule-2a9f9bed33d35"></a> `min_reduce_example`。线程数 `threads_per_block` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/reduce.py#L85)

<a id="rule-4dc29f2803b31"></a> `mixed_comm`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm_decl.cuh#L36)

<a id="rule-3ec618f1295ae"></a> `mm_fp8`。数据类型 `supported_out_dtypes` 取 `(torch.bfloat16,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4024)

<a id="rule-8f421b74d3645"></a> `moe_prepare`。流水模式 `THREADS_PER_PIPELINE` 取 `THREADS_PER_UNIT * UNIT_PER_PIPELINE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall_prepare.cuh#L41)

<a id="rule-999a86b8a0117"></a> `moe_prepare`。线程数 `THREADS_PER_CTA` 取 `THREADS_PER_PIPELINE * PIPELINE_PER_CTA`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall_prepare.cuh#L42)

<a id="rule-fee1afbb57391"></a> `multi_block_example`。块配置 `block_end` 取 `(i + 1) * threads_per_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/reduce.py#L148)

<a id="rule-2ed90c2ac27ea"></a> `multi_block_example`。块配置 `block_start` 取 `i * threads_per_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/reduce.py#L147)

<a id="rule-edd7fd90f476c"></a> `multi_block_example`。块配置 `num_blocks` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/reduce.py#L119)

<a id="rule-9830ea2384875"></a> `multi_block_example`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/block/reduce.py#L118)

<a id="rule-bbbb73b8503f8"></a> `multi_warp_example`。warp 数 `num_warps` 取 `threads_per_block // 32`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/warp/reduce.py#L100)

<a id="rule-83ef1e50c0240"></a> `multi_warp_example`。warp 配置 `warp_end` 取 `(warp_id + 1) * 32`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/warp/reduce.py#L112)

<a id="rule-d422a1e44824b"></a> `multi_warp_example`。warp 配置 `warp_start` 取 `warp_id * 32`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/warp/reduce.py#L111)

<a id="rule-2d7980ecd6762"></a> `multi_warp_example`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/warp/reduce.py#L99)

<a id="rule-355274d665df5"></a> `multi_warp_example.kernel`。warp 配置 `warp_id` 取 `thread_idx // 32`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/examples/warp/reduce.py#L89)

<a id="rule-4e564e276cd24"></a> `mxfp4_quantize_cute_dsl`。坐标布局 `_valid_sf_layouts` 取 `(SF_LAYOUT_128x4, SF_LAYOUT_8x4, SF_LAYOUT_LINEAR)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L904)

<a id="rule-bf3139a55b7e9"></a> `mxfp4_quantize_cute_dsl`。块配置 `num_sf_blocks_per_row` 取 `k // MXFP4_SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L932)

<a id="rule-3cb0d9e9940ac"></a> `mxfp4_quantize_cute_dsl`。分支 `sf_layout == SF_LAYOUT_LINEAR`。块配置 `total_sf_blocks` 取 `m * num_sf_blocks_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L948)

<a id="rule-ec756f5b0a0e8"></a> `mxfp4_quantize_cute_dsl`。分支 `非（sf_layout == SF_LAYOUT_LINEAR）`。尺寸 `row_tile_size` 取 `8 if sf_layout == SF_LAYOUT_8x4 else ROW_TILE_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L964)

<a id="rule-18ee8f5e81d62"></a> `mxfp4_quantize_cute_dsl`。分支 `非（sf_layout == SF_LAYOUT_LINEAR）`。缩放项 `scale_output_size` 取 `padded_m * padded_sf_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L967)

<a id="rule-8304bc6783bad"></a> `mxfp8_dequantize_host`。分支 `sf_swizzle_layout is None`。访存 swizzle `sf_swizzle_layout` 取 `SfLayout.layout_128x4 if is_sf_swizzled_layout else SfLayout.layout_linear`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L484)

<a id="rule-7720bb6e212af"></a> `mxfp8_quantize`。分支 `sf_swizzle_layout is None`。访存 swizzle `sf_swizzle_layout` 取 `SfLayout.layout_128x4 if is_sf_swizzled_layout else SfLayout.layout_linear`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp8_quantization.py#L229)

<a id="rule-17d959b166e6d"></a> `mxfp8_quantize_batches`。缩放项 `a_scales` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2324)

<a id="rule-fa624a0bd8255"></a> `mxfp8_quantize_cute_dsl`。块配置 `num_sf_blocks_per_row` 取 `padded_k // SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L928)

<a id="rule-7441bd1cffee6"></a> `mxfp8_quantize_cute_dsl`。块配置 `total_sf_blocks_for_dispatch` 取 `m * num_sf_blocks_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L933)

<a id="rule-4313f7c6776a4"></a> `mxfp8_quantize_cute_dsl`。分支 `is_sf_swizzled_layout`。坐标布局 `sf_layout` 取 `SF_LAYOUT_8x4 if is_sf_8x4_layout else SF_LAYOUT_128x4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L938)

<a id="rule-9dec99fcfd9b0"></a> `mxfp8_quantize_cute_dsl`。分支 `is_sf_swizzled_layout`。尺寸 `row_tile_size` 取 `8 if is_sf_8x4_layout else ROW_TILE_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L939)

<a id="rule-05666650faadb"></a> `mxfp8_quantize_cute_dsl`。分支 `is_sf_swizzled_layout`。缩放项 `scale_output_size` 取 `padded_m * padded_sf_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L942)

<a id="rule-0c7de2a8ae55d"></a> `mxfp8_quantize_cute_dsl`。分支 `非（is_sf_swizzled_layout）`。块配置 `total_sf_blocks` 取 `m * num_sf_blocks_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L958)

<a id="rule-36edc1e1ac173"></a> `mxint4_quantize`。缩放项 `scales` 取 `amax / 8.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_gen_fused_moe_autotuner.py#L56)

<a id="rule-e151a3b46fcf9"></a> `mxint4_quantize`。缩放项 `scales` 取 `amax / 8.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L685)

<a id="rule-0b08e677eb3e5"></a> `mxint4_quantize`。缩放项 `x_scaled` 取 `x_reshaped * scales.reciprocal()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_gen_fused_moe_autotuner.py#L57)

<a id="rule-970a6e078d13c"></a> `mxint4_quantize`。缩放项 `x_scaled` 取 `x_reshaped * scales.reciprocal()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L686)

<a id="rule-83db1540a86c7"></a> `my_policy_hub`。warp 配置 `WARP_LEVEL_THRESHOLD` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_batch_memcpy_custom_policy_hub.cu#L29)

<a id="rule-a8439f63737a1"></a> `my_policy_hub`。块配置 `BLOCK_LEVEL_THRESHOLD` 取 `8 * 1024`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_batch_memcpy_custom_policy_hub.cu#L30)

<a id="rule-5974cac3a022c"></a> `my_policy_hub`。线程布局 `BUFFERS_PER_THREAD` 取 `4U`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_batch_memcpy_custom_policy_hub.cu#L23)

<a id="rule-e1597a42add18"></a> `my_policy_hub`。线程布局 `LARGE_BUFFER_BYTES_PER_THREAD` 取 `32U`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_batch_memcpy_custom_policy_hub.cu#L27)

<a id="rule-7acca79bd4af6"></a> `my_policy_hub`。线程布局 `TLEV_BYTES_PER_THREAD` 取 `8U`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_batch_memcpy_custom_policy_hub.cu#L24)

<a id="rule-deb21aeacc7e2"></a> `my_policy_hub`。线程数 `BLOCK_THREADS` 取 `128U`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_batch_memcpy_custom_policy_hub.cu#L22)

<a id="rule-06331a0fa5711"></a> `my_policy_hub`。线程数 `LARGE_BUFFER_BLOCK_THREADS` 取 `256U`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_batch_memcpy_custom_policy_hub.cu#L26)

<a id="rule-35680369d70cc"></a> `my_policy_hub::MaxPolicy`。tile 配置 `SINGLE_TILE_RADIX_BITS` 取 `(sizeof(KeyT) > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_custom_policy_hub.cu#L23)

<a id="rule-d4bb30e380a5d"></a> `my_policy_hub::MaxPolicy`。tile 配置 `SINGLE_TILE_RADIX_BITS` 取 `(sizeof(KeyT) > 1) ? 6 : 5`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_custom_policy_hub.cu#L25)

<a id="rule-c552b0a31f372"></a> `my_policy_hub::MaxPolicy`。线程布局 `nominal_4b_items_per_thread` 取 `10`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if_custom_policy_hub.cu#L23)

<a id="rule-a4f609781d06f"></a> `my_policy_hub::MaxPolicy`。线程数 `BLOCK_THREADS` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_custom_policy_hub.cu#L25)

<a id="rule-bbe264410a7cd"></a> `my_policy_hub::MaxPolicy`。计数 `pdl_trigger_next_launch_in_init_kernel_max_bin_count` 取 `2048`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram_custom_policy_hub.cu#L26)

<a id="rule-c0310476bbbb6"></a> `naive_act_mul_and_blockwise_quant._quantize_blockwise_fp8`。块配置 `num_blocks` 取 `(num_features + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L150)

<a id="rule-47b82703be9eb"></a> `naive_act_mul_and_blockwise_quant._quantize_blockwise_fp8`。缩放项 `inv_scale` 取 `1.0 / (scale + 1e-08)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L170)

<a id="rule-2e53d83c4c05c"></a> `naive_act_mul_and_blockwise_quant._quantize_blockwise_fp8`。缩放项 `scale` 取 `block_abs_max / fp8_max`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L169)

<a id="rule-cb19dc5086647"></a> `naive_attn_varlen_func`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / head_dim ** 0.5`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_prefill_bf16.py#L89)

<a id="rule-832079a0f426e"></a> `naive_attn_with_kvcache_func`。块配置 `kvcache_blocks` 取 `(cache_seqlens + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L38)

<a id="rule-b50b5052f3d0c"></a> `naive_attn_with_kvcache_func`。块配置 `kvcache_blocks` 取 `(cache_seqlens + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L35)

<a id="rule-4592345a80c46"></a> `naive_attn_with_kvcache_func`。块配置 `kvcache_blocks` 取 `(cache_seqlens + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L35)

<a id="rule-683b615197ec3"></a> `naive_attn_with_kvcache_qkpv_sparse_fixed_pscale`。块配置 `kvcache_blocks` 取 `(cache_seqlens + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L50)

<a id="rule-2eebeabab5531"></a> `naive_attn_with_kvcache_qkpv_sparse_fixed_pscale`。缩放项 `vscale_eff` 取 `vscale_eff / 256.0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L103)

<a id="rule-c08e6a4254e1c"></a> `naive_attn_with_kvcache_sparse_fixed_pscale`。块配置 `kvcache_blocks` 取 `(cache_seqlens + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L62)

<a id="rule-85697641fd7b6"></a> `naive_chunk_linear_attn`。分支 `scale is None`。缩放项 `scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_linear_attn.py#L151)

<a id="rule-72058e4095734"></a> `naive_group_gemm`。tile 配置 `num_tile_k` 取 `k // 128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L111)

<a id="rule-9c691547d1e54"></a> `naive_group_gemm`。tile 配置 `num_tile_n` 取 `n // 128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L110)

<a id="rule-b897b803749ad"></a> `naive_recurrent_kda`。分支 `scale is None`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L54)

<a id="rule-21cc26c3433a7"></a> `naive_recurrent_linear_attn`。分支 `scale is None`。缩放项 `scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_linear_attn.py#L128)

<a id="rule-10d19e5b73390"></a> `ncclEpGroup`。屏障 `MAX_BARRIER_SESSIONS` 取 `32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L658)

<a id="rule-98f5c4c2986f5"></a> `ncclEpTensorTag_t`。缩放项 `NCCL_EP_TENSOR_TAG_SCALES` 取 `4`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/python/nccl_ep/nccl_wrapper.py#L101)

<a id="rule-c22208d8c0e2d"></a> `ncclEpTensorTag_t`。计数 `NCCL_EP_TENSOR_TAG_RECV_EXPERT_COUNTER_DEVICE` 取 `5`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/python/nccl_ep/nccl_wrapper.py#L102)

<a id="rule-8b91773ebd1e6"></a> `ncclEpTensorTag_t`。计数 `NCCL_EP_TENSOR_TAG_RECV_EXPERT_COUNTER_HOST` 取 `6`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/python/nccl_ep/nccl_wrapper.py#L103)

<a id="rule-abe9ccd26e281"></a> `nixl_agent.__init__`。所选模式 `default_sync_mode` 取 `nixl_thread_sync_t.NIXL_THREAD_SYNC_STRICT if nixl_conf.enable_listen else nixl_thread_sync_t.NIXL_THREAD_SYNC_NONE`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/api/python/_api.py#L201)

<a id="rule-edd5cbe4bccf5"></a> `normalize_and_store_qk_to_smem`。分支 `USE_QK_L2NORM == 1`。缩放项 `q_scale_factor` 取 `q_norm * scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L508)

<a id="rule-b454dae77a59b"></a> `nvfp4_quantize`。分支 `do_shuffle`。tile 配置 `epilogue_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1421)

<a id="rule-2646cf673ea28"></a> `nvfp4_quantize`。分支 `per_token_activation`。坐标布局 `sf_layout` 取 `SfLayout.layout_linear if do_shuffle else sfLayout`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1299)

<a id="rule-1ad3b521db5e7"></a> `nvfp4_quantize`。分支 `per_token_activation；backend == 'cuda'`。缩放项 `scale_inv` 取 `float(a_global_sf.item()) if isinstance(a_global_sf, torch.Tensor) else float(a_global_sf)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1304)

<a id="rule-efa7b47fb233d"></a> `nvfp4_quantize`。分支 `per_token_activation；非（backend == 'cuda'）；backend == 'cute-dsl'`。坐标布局 `_sf_layout_map` 取 `{SfLayout.layout_128x4: SF_LAYOUT_128x4, SfLayout.layout_8x4: SF_LAYOUT_8x4, SfLayout.layout_linear: SF_LAYOUT_LINEAR}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1345)

<a id="rule-be5def46bbbfd"></a> `nvfp4_quantize`。分支 `非（per_token_activation）；backend == 'cuda'；do_shuffle`。坐标布局 `is_sf_8x4_layout` 取 `False`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1370)

<a id="rule-248a7b50c6843"></a> `nvfp4_quantize`。分支 `非（per_token_activation）；backend == 'cuda'；do_shuffle`。访存 swizzle `is_sf_swizzled_layout` 取 `False`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1369)

<a id="rule-84b3ad5b3f883"></a> `nvfp4_quantize`。分支 `非（per_token_activation）；非（backend == 'cuda'）；backend == 'cute-dsl'`。坐标布局 `_sf_layout_map` 取 `{SfLayout.layout_128x4: SF_LAYOUT_128x4, SfLayout.layout_8x4: SF_LAYOUT_8x4, SfLayout.layout_linear: SF_LAYOUT_LINEAR}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1403)

<a id="rule-5b73e941d6d27"></a> `nvfp4_quantize_cute_dsl`。坐标布局 `_valid_sf_layouts` 取 `(SF_LAYOUT_128x4, SF_LAYOUT_8x4, SF_LAYOUT_LINEAR)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1608)

<a id="rule-43426264ae434"></a> `nvfp4_quantize_cute_dsl`。块配置 `num_sf_blocks_per_row` 取 `k // NVFP4_SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1651)

<a id="rule-c21efec35b2dd"></a> `nvfp4_quantize_cute_dsl`。数据类型 `_supported_dtypes` 取 `(torch.float16, torch.bfloat16, torch.float8_e4m3fn)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1612)

<a id="rule-7a6e9271c3381"></a> `nvfp4_quantize_cute_dsl`。数据类型 `_torch_to_dtype_key` 取 `{torch.float16: 'float16', torch.bfloat16: 'bfloat16', torch.float8_e4m3fn: 'float8_e4m3fn'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1633)

<a id="rule-4f52d52ed20f4"></a> `nvfp4_quantize_cute_dsl`。分支 `sf_layout == SF_LAYOUT_LINEAR`。块配置 `total_sf_blocks` 取 `m * num_sf_blocks_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1733)

<a id="rule-e0e0362ec0318"></a> `nvfp4_quantize_cute_dsl`。分支 `use_tma`。缩放项 `scale_output_size` 取 `padded_m * padded_sf_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1673)

<a id="rule-ce0d6eb4244a4"></a> `nvfp4_quantize_cute_dsl`。分支 `非（sf_layout == SF_LAYOUT_LINEAR）`。缩放项 `scale_output_size` 取 `padded_m * padded_sf_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1763)

<a id="rule-df450401f657c"></a> `nvfp4_quantize_cute_dsl`。分支 `非（sf_layout == SF_LAYOUT_LINEAR）；sf_layout == SF_LAYOUT_8x4`。尺寸 `row_tile_size` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1758)

<a id="rule-aeb77e1cba513"></a> `nvfp4_quantize_paged_kv_cache`。缩放项 `scale_dim` 取 `head_dim // 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1655)

<a id="rule-0c36734687680"></a> `nvfp4_quantize_paged_kv_cache`。分支 `kv_layout == 'NHD'`。几何形状 `out_shape_fp4` 取 `(num_pages, page_size, num_kv_heads, head_dim // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1691)

<a id="rule-c50885ceaa7db"></a> `nvfp4_quantize_paged_kv_cache`。分支 `kv_layout == 'NHD'`。几何形状 `out_shape_sf` 取 `(num_pages, page_size, num_kv_heads, scale_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1692)

<a id="rule-52cc5d6eee55a"></a> `nvfp4_quantize_paged_kv_cache`。分支 `kv_layout == 'NHD'`。访存 swizzle `swizzle_shape` 取 `(num_pages, page_size // 4, 4, num_kv_heads, 4, scale_dim // 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1718)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
