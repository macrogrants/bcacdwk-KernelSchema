# PORTABLE · 内核配置如何取值（105）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2cde432154bd1"></a> `cutlass`。线程数 `NumThreadsPerHalfWarp` 取 `NumThreadsPerWarp / 2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/cutlass.h#L107)

<a id="rule-2ea4d8071f4f9"></a> `cutlass`。线程数 `NumThreadsPerHalfWarp` 取 `NumThreadsPerWarp / 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cutlass.h#L99)

<a id="rule-c2ed6e19c8809"></a> `cutlass`。线程数 `NumThreadsPerHalfWarp` 取 `NumThreadsPerWarp / 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/cutlass.h#L103)

<a id="rule-594162e40bbf9"></a> `cutlass`。线程数 `NumThreadsPerHalfWarp` 取 `NumThreadsPerWarp / 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cutlass.h#L103)

<a id="rule-e1231a6f96c1c"></a> `cutlass`。线程数 `NumThreadsPerHalfWarp` 取 `NumThreadsPerWarp / 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cutlass.h#L98)

<a id="rule-071989a8daea4"></a> `cutlass`。线程数 `NumThreadsPerQuadPair` 取 `NumThreadsPerQuad * 2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/cutlass.h#L109)

<a id="rule-efcba9d5be833"></a> `cutlass`。线程数 `NumThreadsPerQuadPair` 取 `NumThreadsPerQuad * 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cutlass.h#L101)

<a id="rule-74a827ebe42df"></a> `cutlass`。线程数 `NumThreadsPerQuadPair` 取 `NumThreadsPerQuad * 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/cutlass.h#L105)

<a id="rule-68b13fe6393a3"></a> `cutlass`。线程数 `NumThreadsPerQuadPair` 取 `NumThreadsPerQuad * 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cutlass.h#L105)

<a id="rule-d3adf238bb940"></a> `cutlass`。线程数 `NumThreadsPerQuadPair` 取 `NumThreadsPerQuad * 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cutlass.h#L100)

<a id="rule-0b233ab954666"></a> `cutlass`。线程数 `NumThreadsPerQuad` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/cutlass.h#L108)

<a id="rule-b23bcd7d711a7"></a> `cutlass`。线程数 `NumThreadsPerQuad` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cutlass.h#L100)

<a id="rule-b3c61ac61ebb5"></a> `cutlass`。线程数 `NumThreadsPerQuad` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/cutlass.h#L104)

<a id="rule-1e0ef009c488b"></a> `cutlass`。线程数 `NumThreadsPerQuad` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cutlass.h#L104)

<a id="rule-d01d1c68626f7"></a> `cutlass`。线程数 `NumThreadsPerQuad` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cutlass.h#L99)

<a id="rule-7e99b7e7def98"></a> `cutlass`。线程数 `NumThreadsPerWarpGroup` 取 `128`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/cutlass.h#L105)

<a id="rule-b61f04e54a048"></a> `cutlass`。线程数 `NumThreadsPerWarpGroup` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cutlass.h#L97)

<a id="rule-151bf828a3439"></a> `cutlass`。线程数 `NumThreadsPerWarpGroup` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/cutlass.h#L101)

<a id="rule-32baa3c891e39"></a> `cutlass`。线程数 `NumThreadsPerWarpGroup` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cutlass.h#L101)

<a id="rule-bb4374f603ec8"></a> `cutlass`。线程数 `NumThreadsPerWarpGroup` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cutlass.h#L96)

<a id="rule-fd36930898a29"></a> `cutlass`。线程数 `NumThreadsPerWarp` 取 `32`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/cutlass.h#L104)

<a id="rule-21818394d5abc"></a> `cutlass`。线程数 `NumThreadsPerWarp` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cutlass.h#L96)

<a id="rule-947233a1a48d7"></a> `cutlass`。线程数 `NumThreadsPerWarp` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/cutlass.h#L100)

<a id="rule-d8e11bbae04e8"></a> `cutlass`。线程数 `NumThreadsPerWarp` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cutlass.h#L100)

<a id="rule-7d8523410dd83"></a> `cutlass`。线程数 `NumThreadsPerWarp` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cutlass.h#L95)

<a id="rule-0568772df557c"></a> `cutlass_fused_moe`。几何形状 `output_shape` 取 `(num_rows, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L1009)

<a id="rule-8948057f13835"></a> `decode_attention`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(q.shape[-1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/tutorials/jax_tvm_ffi/flashinfer_jax_tvm_ffi.py#L891)

<a id="rule-bcf803f314a9c"></a> `decode_tag`。参与组或分组 `block_group_idx` 取 `tag >> 12 & 4095`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/profiler/__init__.py#L44)

<a id="rule-3aeb8ab12c41b"></a> `decode_tag`。块配置 `block_idx` 取 `block_group_idx // num_groups`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/profiler/__init__.py#L47)

<a id="rule-f065bd9745436"></a> `deep_gemm`。块配置 `kLCMCandidateBlockM` 取 `384`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mega_moe.cuh#L14)

<a id="rule-7d692065de135"></a> `deep_gemm`。块配置 `kMaxCandidateBlockM` 取 `192`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mega_moe.cuh#L12)

<a id="rule-1424eccf7fe1a"></a> `deep_gemm`。块配置 `kMinCandidateBlockM` 取 `8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mega_moe.cuh#L13)

<a id="rule-06045fb26cff9"></a> `deep_gemm`。块配置 `kNumCandidateBlockMs` 取 `7`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mega_moe.cuh#L10)

<a id="rule-9712f9213472f"></a> `default_check`。分支 `ref_is_float or actual_is_float`。数据类型 `tolerance_dtype` 取 `actual.dtype if actual_is_float else ref.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L195)

<a id="rule-1afbbe31b2564"></a> `dequant_fp8_block_scaled`。块配置 `BLOCK` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_dpsk_fused_moe_fp8.py#L33)

<a id="rule-94404f233d7a4"></a> `dequant_fp8_block_scaled`。块配置 `num_gemm1_out_blocks` 取 `2 * I // BLOCK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_dpsk_fused_moe_fp8.py#L43)

<a id="rule-8ee1d101ef6f5"></a> `dequant_fp8_block_scaled`。块配置 `num_hidden_blocks` 取 `H // BLOCK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_dpsk_fused_moe_fp8.py#L41)

<a id="rule-c901ba5879a48"></a> `dequant_fp8_block_scaled`。块配置 `num_intermediate_blocks` 取 `I // BLOCK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_dpsk_fused_moe_fp8.py#L42)

<a id="rule-343aa1e6e3f94"></a> `dequant_reference_dsfp8`。tile 配置 `m_tile` 取 `128 if block_m else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2302)

<a id="rule-fe81717ec1ba8"></a> `dequant_reference_dsfp8`。tile 配置 `n_tile` 取 `128 if block_n else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2303)

<a id="rule-305be9689780d"></a> `dequantize_block`。分支 `x_quant.dim() == 2`。块配置 `num_blocks` 取 `(hidden_size + 127) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1209)

<a id="rule-1a135b753787a"></a> `dequantize_block`。分支 `x_quant.dim() == 2`。缩放项 `scales` 取 `scales[:, :, :hidden_size % 128] if hidden_size % 128 != 0 else scales`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1211)

<a id="rule-892aea6bee094"></a> `dequantize_e2m1`。缩放项 `m_scale` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L123)

<a id="rule-8fcbea14a1422"></a> `dequantize_e2m1`。缩放项 `x_quant_m_scaled_fp32` 取 `x_quant_data_raw_m + mask * m_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L128)

<a id="rule-8ad519b61381f"></a> `dequantize_fp8_block_scale`。块配置 `num_blocks` 取 `hidden_size // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_utils.py#L339)

<a id="rule-4a0763f42b6bf"></a> `dequantize_nvfp4`。块配置 `BLOCK_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L114)

<a id="rule-ee68125e73cfd"></a> `dequantize_nvfp4`。块配置 `block` 取 `col // BLOCK_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L120)

<a id="rule-8c35a19299c76"></a> `dequantize_nvfp4`。数据类型 `tensor_sf_dtype` 取 `tensor_sf.to(torch.float32) / global_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_utils.py#L222)

<a id="rule-6c5f6983a53a6"></a> `dequantize_nvfp4_to_dtype`。数据类型 `tensor_sf_dtype` 取 `tensor_sf.to(torch.float32) / global_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L97)

<a id="rule-b7a0f01aef653"></a> `detail`。warp 配置 `warp_offset` 取 `wid * detail::warp_threads * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load.cuh#L480)

<a id="rule-ea571587a3a08"></a> `detail`。warp 配置 `warp_offset` 取 `wid * detail::warp_threads * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load.cuh#L532)

<a id="rule-18e31908c611c"></a> `detail`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。线程数 `log2_warp_threads` 取 `CUB_PTX_LOG_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_arch.cuh#L106)

<a id="rule-a0c74d0d0ce0a"></a> `detail`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。线程数 `warp_threads` 取 `CUB_PTX_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_arch.cuh#L105)

<a id="rule-148b759e78860"></a> `details`。cluster 配置 `kClusterMaxSize` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L44)

<a id="rule-95285b67d3932"></a> `details`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L42)

<a id="rule-8955e1a09d4a6"></a> `details`。屏障 `kBarrierFlagCount` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L32)

<a id="rule-5d08ed20e4e0f"></a> `details`。屏障 `kBarrierFlagCount` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L30)

<a id="rule-ede280114cc5e"></a> `details`。线程布局 `CVT_FP4_ELTS_PER_THREAD` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L28)

<a id="rule-afa85d6c129fb"></a> `details`。线程布局 `CVT_FP4_ELTS_PER_THREAD` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L26)

<a id="rule-fb1839cf1055d"></a> `device_dummy_algorithm_policy_t`。线程数 `FALLBACK_BLOCK_THREADS` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L174)

<a id="rule-ac413a492421c"></a> `device_rle_policy_hub`。线程数 `threads` 取 `96`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_run_length_encode_non_trivial_runs.cu#L252)

<a id="rule-060557d3b1cc3"></a> `device_seg_sort_policy_hub::Policy500`。分支 `编译分支 !TUNE_BASE`。线程布局 `ITEMS_PER_MEDIUM_THREAD` 取 `TUNE_M_ITEMS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_sort/keys.cu#L105)

<a id="rule-c4ee5aeb4068f"></a> `device_seg_sort_policy_hub::Policy500`。分支 `编译分支 !TUNE_BASE`。线程布局 `ITEMS_PER_SMALL_THREAD` 取 `TUNE_S_ITEMS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_sort/keys.cu#L104)

<a id="rule-49f78637c8b23"></a> `device_seg_sort_policy_hub::Policy500`。分支 `编译分支 !TUNE_BASE`。线程数 `BLOCK_THREADS` 取 `TUNE_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_sort/keys.cu#L90)

<a id="rule-0c9354c0594d7"></a> `dispatch_dummy_algorithm_t::Invoke`。尺寸 `tile_size` 取 `block_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L276)

<a id="rule-eddbaf491053e"></a> `dispatch_dummy_algorithm_t::Invoke`。线程布局 `items_per_thread` 取 `vsmem_helper_t::agent_policy_t::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L275)

<a id="rule-76447560d8f4f"></a> `dispatch_dummy_algorithm_t::Invoke`。线程数 `block_threads` 取 `vsmem_helper_t::agent_policy_t::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L274)

<a id="rule-4ceb3a900184c"></a> `dispatch_histogram::Invoke`。线程布局 `pixels_per_thread` 取 `wrapped_policy.PixelsPerThread()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_histogram.cuh#L210)

<a id="rule-66e70e75c5c52"></a> `dispatch_histogram::Invoke`。线程数 `block_threads` 取 `wrapped_policy.BlockThreads()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_histogram.cuh#L209)

<a id="rule-9248d1febd32c"></a> `dispatch_t::Invoke`。tile 配置 `num_tiles` 取 `static_cast<int>(::cuda::ceil_div(num_items, tile_size))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_find.cuh#L121)

<a id="rule-b8d656f03fdc2"></a> `dispatch_t::Invoke`。块配置 `max_blocks` 取 `find_if_sm_occupancy * sm_count`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_find.cuh#L142)

<a id="rule-c42affda71fb7"></a> `dispatch_t::Invoke`。尺寸 `tile_size` 取 `Policy::BLOCK_THREADS * Policy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_find.cuh#L120)

<a id="rule-963c2573493b8"></a> `dispatch_t::Invoke`。线程数 `threads_per_partition_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_merge.cuh#L233)

<a id="rule-10809bbf514b7"></a> `dispatch_t::InvokePasses`。块配置 `max_blocks` 取 `reduce_device_occupancy * CUB_SUBSCRIPTION_FACTOR(0)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_deterministic.cuh#L253)

<a id="rule-b380498b2347a"></a> `dispatch_t::InvokePasses`。尺寸 `chunk_tile_grid_size` 取 `::cuda::ceil_div(num_items_per_chunk, tile_size)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_deterministic.cuh#L258)

<a id="rule-81cf92cba77cf"></a> `dispatch_t::InvokePasses`。尺寸 `last_chunk_tile_grid_size` 取 `::cuda::ceil_div(partial_chunk_size, tile_size)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_deterministic.cuh#L263)

<a id="rule-fdc04e3af8df1"></a> `dispatch_t::invoke_dynamic_block_size`。线程布局 `items_per_thread` 取 `ActivePolicyT::for_policy_t::items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_for.cuh#L63)

<a id="rule-d1284a60d667c"></a> `dispatch_t::invoke_static_block_size`。尺寸 `tile_size` 取 `static_cast<OffsetT>(block_threads * items_per_thread1)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_for.cuh#L104)

<a id="rule-bd6dee201a66c"></a> `dispatch_t::invoke_static_block_size`。线程布局 `items_per_thread1` 取 `ActivePolicyT::for_policy_t::items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_for.cuh#L103)

<a id="rule-abb0fe0cfda60"></a> `dispatch_t::invoke_static_block_size`。线程数 `block_threads` 取 `ActivePolicyT::for_policy_t::block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_for.cuh#L102)

<a id="rule-82392eee344ba"></a> `dynamic_per_tensor_fp8_quant`。缩放项 `iscale` 取 `one / scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L59)

<a id="rule-0f4088c11608a"></a> `dynamic_per_tensor_fp8_quant`。缩放项 `scale` 取 `x_max / fp8_max`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L58)

<a id="rule-a99faa6ee29d9"></a> `ell`。共享内存配置 `SmemMask` 取 `(SmemSize*SmemStages-1)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_iterator.h#L46)

<a id="rule-366aae47fd59e"></a> `ell`。共享内存配置 `SmemMask` 取 `(SmemSize*SmemStages-1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_iterator.h#L46)

<a id="rule-1fe215a68f883"></a> `ell`。共享内存配置 `SmemMask` 取 `(SmemSize*SmemStages-1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_iterator.h#L46)

<a id="rule-23a86f32d1797"></a> `ell`。流水级数 `SmemStages` 取 `2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_iterator.h#L44)

<a id="rule-4323aed8ea1af"></a> `ell`。流水级数 `SmemStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_iterator.h#L44)

<a id="rule-8f97b2ad3aa3e"></a> `ell`。流水级数 `SmemStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_iterator.h#L44)

<a id="rule-d6ff0f15f650d"></a> `embedded_device_failure`。几何形状 `shapes` 取 `data.get('shapes') if isinstance(data, dict) else None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/device_failures.py#L121)

<a id="rule-14d6a9881beb1"></a> `emit_gemm_kernel_testlist`。MMA 组织 `ctas_per_mma_instruction` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L676)

<a id="rule-197092df8df0b"></a> `emit_gemm_kernel_testlist`。MMA 组织 `ctas_per_mma_instruction` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L613)

<a id="rule-3594065aff3fb"></a> `emit_gemm_kernel_testlist`。MMA 组织 `ctas_per_mma_instruction` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L676)

<a id="rule-b7d2740130ea6"></a> `emit_gemm_kernel_testlist`。MMA 组织 `ctas_per_mma_instruction` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L621)

<a id="rule-b3e90acfb8455"></a> `emit_gemm_kernel_testlist`。MMA 组织 `ctas_per_mma_instruction` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L621)

<a id="rule-c3fb7ef8eec98"></a> `emit_gemm_kernel_testlist`。MMA 组织 `ctas_per_mma_instruction` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L622)

<a id="rule-4fa7e7fbb9bb8"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_k_fallback` 取 `1 if dynamic_cluster else cluster_shape_k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L794)

<a id="rule-cbf1eca89bbab"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_k_fallback` 取 `1 if dynamic_cluster else cluster_shape_k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L723)

<a id="rule-b1a35252b43dc"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_k_fallback` 取 `1 if dynamic_cluster else cluster_shape_k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L739)

<a id="rule-8e842203ffc76"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_k_fallback` 取 `1 if dynamic_cluster else cluster_shape_k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L739)

<a id="rule-c2b25c2899789"></a> `emit_gemm_kernel_testlist`。cluster 配置 `cluster_k_fallback` 取 `1 if dynamic_cluster else cluster_shape_k`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L740)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
