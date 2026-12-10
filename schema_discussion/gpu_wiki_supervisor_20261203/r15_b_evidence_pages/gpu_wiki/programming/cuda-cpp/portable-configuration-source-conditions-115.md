# PORTABLE · 内核配置如何取值（115）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8eb76bca8f03c"></a> `nvfp4_quantize_paged_kv_cache`。分支 `非（kv_layout == 'NHD'）`。几何形状 `out_shape_fp4` 取 `(num_pages, num_kv_heads, page_size, head_dim // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1694)

<a id="rule-d91e954c96fec"></a> `nvfp4_quantize_paged_kv_cache`。分支 `非（kv_layout == 'NHD'）`。几何形状 `out_shape_sf` 取 `(num_pages, num_kv_heads, page_size, scale_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1695)

<a id="rule-2c5427cc9ece1"></a> `nvfp4_quantize_paged_kv_cache`。分支 `非（kv_layout == 'NHD'）`。访存 swizzle `swizzle_shape` 取 `(num_pages, num_kv_heads, page_size // 4, 4, 4, scale_dim // 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L1728)

<a id="rule-3f3e45d7c30dd"></a> `nvfp4_quantize_per_token_cute_dsl`。坐标布局 `_valid_sf_layouts` 取 `(SF_LAYOUT_128x4, SF_LAYOUT_8x4, SF_LAYOUT_LINEAR)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1848)

<a id="rule-da71fdb4995e5"></a> `nvfp4_quantize_per_token_cute_dsl`。块配置 `num_sf_blocks_per_row` 取 `k // NVFP4_SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1881)

<a id="rule-4d18be5dc999a"></a> `nvfp4_quantize_per_token_cute_dsl`。数据类型 `_supported_dtypes` 取 `(torch.float16, torch.bfloat16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1852)

<a id="rule-d02ab916ca326"></a> `nvfp4_quantize_per_token_cute_dsl`。数据类型 `_torch_to_dtype_key` 取 `{torch.float16: 'float16', torch.bfloat16: 'bfloat16'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1866)

<a id="rule-bfa6e6c22577c"></a> `online_attn_with_paged_kvcache_func`。tile 配置 `num_tile_causal` 取 `num_tile_kv - num_tile_full`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L168)

<a id="rule-e79c68e94aa0a"></a> `online_attn_with_paged_kvcache_func`。tile 配置 `num_tile_full` 取 `num_seq_kvcache[bi] // 64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L166)

<a id="rule-b90d8632a4162"></a> `online_attn_with_paged_kvcache_func`。tile 配置 `num_tile_kv` 取 `(seqlen + 63) // 64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L167)

<a id="rule-e275ed39d65a5"></a> `pack_mxfp8_scales_u8_to_int32_batches`。缩放项 `aligned_k_scales` 取 `ceil_div(k_scales, 4) * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1374)

<a id="rule-3ba857e637977"></a> `pack_mxfp8_scales_u8_to_int32_batches`。缩放项 `k_scales` 取 `cols // 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1373)

<a id="rule-eda959936cd45"></a> `pack_topk_ids_triton`。块配置 `BLOCK_SIZE` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_utils.py#L443)

<a id="rule-1722cf9452ff9"></a> `packed_as`。分支 `编译分支 FLASHINFER_FUSED_QK_RMSNORM_ROPE_CUH_`。线程数 `THREADS_PER_WARP` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L318)

<a id="rule-53c87134d529b"></a> `parameter_mapping<cccl_iterator_t>`。分支 `编译分支 _CCCL_C_PARALLEL_JIT_TEMPLATES_PREPROCESS`。类型 `archetype` 取 `cccl_iterator_t_mapping<int>{}`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/jit_templates/mappings/iterator.h#L38)

<a id="rule-9cf478b742640"></a> `parameter_mapping<cccl_op_t>`。分支 `编译分支 _CCCL_C_PARALLEL_JIT_TEMPLATES_PREPROCESS`。类型 `archetype` 取 `cccl_op_t_mapping{}`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/jit_templates/mappings/operation.h#L33)

<a id="rule-835edc93b5177"></a> `parameter_mapping<cccl_type_info>`。分支 `编译分支 _CCCL_C_PARALLEL_JIT_TEMPLATES_PREPROCESS`。类型 `archetype` 取 `cccl_type_info_mapping<int>{}`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/jit_templates/mappings/type_info.h#L25)

<a id="rule-44fc9f8513680"></a> `params_t`。warp 数 `total_warps` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L375)

<a id="rule-c91c8df84883d"></a> `params_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange_shfl.cu#L20)

<a id="rule-84a6f56d11b2e"></a> `params_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange_smem.cu#L36)

<a id="rule-913a13878906c"></a> `params_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L212)

<a id="rule-7910a61d0c53f"></a> `params_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L340)

<a id="rule-989526b12781b"></a> `params_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L584)

<a id="rule-47417bc5eb5ef"></a> `params_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L634)

<a id="rule-75829b278789c"></a> `params_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_helper.cuh#L188)

<a id="rule-bf1079f417195"></a> `params_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_store.cu#L167)

<a id="rule-e120d9b0f4be6"></a> `params_t`。warp 数 `total_warps` 取 `total_warps_t<logical_warp_threads>::value()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_segmented_reduce.cu#L261)

<a id="rule-6fdf91ea9d26b"></a> `params_t`。warp 配置 `logical_warp_items` 取 `logical_warp_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L374)

<a id="rule-eab591f4058dc"></a> `params_t`。块配置 `block_dim_x` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L440)

<a id="rule-00a71874c8e15"></a> `params_t`。块配置 `block_dim_x` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L464)

<a id="rule-49e5c9ccb136a"></a> `params_t`。块配置 `block_dim_x` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L488)

<a id="rule-6b1fd53db9c9e"></a> `params_t`。块配置 `block_dim_x` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L518)

<a id="rule-ae3154d6c9341"></a> `params_t`。块配置 `block_dim_x` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L546)

<a id="rule-fa8ef7e00d112"></a> `params_t`。块配置 `block_dim_x` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L584)

<a id="rule-16ebfc3e979c6"></a> `params_t`。块配置 `block_dim_x` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L622)

<a id="rule-9d4aea1c3bd58"></a> `params_t`。块配置 `block_dim_x` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L664)

<a id="rule-bcb2eb2af4fef"></a> `params_t`。块配置 `block_dim_x` 取 `BlockDimX`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L468)

<a id="rule-5e5ec0fdac5f5"></a> `params_t`。块配置 `block_dim_x` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L263)

<a id="rule-b92141d5f7451"></a> `params_t`。块配置 `block_dim_x` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L291)

<a id="rule-86fb3a0f899f5"></a> `params_t`。块配置 `block_dim_x` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L383)

<a id="rule-ed000962d448d"></a> `params_t`。块配置 `block_dim_x` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L131)

<a id="rule-63228c2558b42"></a> `params_t`。块配置 `block_dim_x` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_shuffle.cu#L177)

<a id="rule-434d63abcf38f"></a> `params_t`。块配置 `block_dim_y` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L441)

<a id="rule-2c3dc4a09dc5d"></a> `params_t`。块配置 `block_dim_y` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L465)

<a id="rule-3a94aea001b22"></a> `params_t`。块配置 `block_dim_y` 取 `BlockDimY`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L469)

<a id="rule-0bdcbb9d833dd"></a> `params_t`。块配置 `block_dim_y` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L264)

<a id="rule-bf6eb3dbaec3c"></a> `params_t`。块配置 `block_dim_y` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L292)

<a id="rule-41e44ba5b859f"></a> `params_t`。块配置 `block_dim_y` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L384)

<a id="rule-4acf5b2e982fe"></a> `params_t`。块配置 `block_dim_y` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L489)

<a id="rule-ff33429bd02a1"></a> `params_t`。块配置 `block_dim_y` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L519)

<a id="rule-ea33e7e6a62ef"></a> `params_t`。块配置 `block_dim_y` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L547)

<a id="rule-af19eba646cdf"></a> `params_t`。块配置 `block_dim_y` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L585)

<a id="rule-7097baad1f0a5"></a> `params_t`。块配置 `block_dim_y` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L623)

<a id="rule-110ef6ca7ddfe"></a> `params_t`。块配置 `block_dim_y` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L665)

<a id="rule-a1cb49e973698"></a> `params_t`。块配置 `block_dim_y` 取 `c2h::get<3, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L132)

<a id="rule-22a7cc5e440cd"></a> `params_t`。块配置 `block_dim_y` 取 `c2h::get<3, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_shuffle.cu#L178)

<a id="rule-884f6d023ef60"></a> `params_t`。块配置 `block_dim_z` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L442)

<a id="rule-26f260c7fa3c8"></a> `params_t`。块配置 `block_dim_z` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L466)

<a id="rule-077b0daa96155"></a> `params_t`。块配置 `block_dim_z` 取 `BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L470)

<a id="rule-986d6a0a23b7a"></a> `params_t`。块配置 `block_dim_z` 取 `block_dim_y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L133)

<a id="rule-98e82e53ca4b7"></a> `params_t`。块配置 `block_dim_z` 取 `block_dim_y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L265)

<a id="rule-b2b4a7253d548"></a> `params_t`。块配置 `block_dim_z` 取 `block_dim_y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L293)

<a id="rule-fc6960a2ad98d"></a> `params_t`。块配置 `block_dim_z` 取 `block_dim_y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L385)

<a id="rule-fcdb1ac7c7115"></a> `params_t`。块配置 `block_dim_z` 取 `block_dim_y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L490)

<a id="rule-f30048fac7046"></a> `params_t`。块配置 `block_dim_z` 取 `block_dim_y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L520)

<a id="rule-4add2290e4a63"></a> `params_t`。块配置 `block_dim_z` 取 `block_dim_y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L548)

<a id="rule-bea38a73e614e"></a> `params_t`。块配置 `block_dim_z` 取 `block_dim_y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L586)

<a id="rule-451e1452ec2e7"></a> `params_t`。块配置 `block_dim_z` 取 `block_dim_y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L624)

<a id="rule-e469a75ecfeb8"></a> `params_t`。块配置 `block_dim_z` 取 `block_dim_y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L666)

<a id="rule-2e98c018ef411"></a> `params_t`。块配置 `block_dim_z` 取 `block_dim_y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_shuffle.cu#L179)

<a id="rule-9f871a4adb7c6"></a> `params_t`。尺寸 `tile_size` 取 `block_dim_x * block_dim_y * block_dim_z * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L268)

<a id="rule-4ee4eda90ecb6"></a> `params_t`。尺寸 `tile_size` 取 `block_dim_x * block_dim_y * block_dim_z * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L296)

<a id="rule-2e484263d5273"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * block_dim_x * block_dim_y * block_dim_z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L134)

<a id="rule-c9da577f4ae31"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * block_dim_x * block_dim_y * block_dim_z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L387)

<a id="rule-9d3d18eb87c50"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * block_dim_x * block_dim_y * block_dim_z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L443)

<a id="rule-8fb529b68a079"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * block_dim_x * block_dim_y * block_dim_z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L467)

<a id="rule-afcd4810423f9"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_adjacent_difference.cu#L216)

<a id="rule-c04936d0bccd0"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L121)

<a id="rule-10a8ad986ae71"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L178)

<a id="rule-5262bc25f8487"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L191)

<a id="rule-10322707c5e20"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L201)

<a id="rule-be4426ab95859"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L232)

<a id="rule-93f87b5ad2a2d"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L244)

<a id="rule-f7933d9853024"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L181)

<a id="rule-7fbce89b240bf"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L323)

<a id="rule-7345d18d5f097"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_keys.cu#L56)

<a id="rule-d7bc421f2b804"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L59)

<a id="rule-52f13c0d31ced"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L492)

<a id="rule-677dcb421992a"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L522)

<a id="rule-88d7dd5aa5643"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L550)

<a id="rule-a652d2a1fac87"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L588)

<a id="rule-033cb320058fb"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L626)

<a id="rule-051c4113223e7"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L668)

<a id="rule-00d39fcf1f1bc"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_shuffle.cu#L181)

<a id="rule-9810578755ac6"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L135)

<a id="rule-e114fe3a99b1b"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L216)

<a id="rule-7f3511efd4925"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L237)

<a id="rule-e63aeb0a85e25"></a> `params_t`。尺寸 `tile_size` 取 `items_per_thread * total_warps * logical_warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L376)

<a id="rule-a5881242a9084"></a> `params_t`。尺寸 `tile_size` 取 `logical_warp_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange_shfl.cu#L21)

<a id="rule-82a906f21d242"></a> `params_t`。尺寸 `tile_size` 取 `logical_warp_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange_smem.cu#L37)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
