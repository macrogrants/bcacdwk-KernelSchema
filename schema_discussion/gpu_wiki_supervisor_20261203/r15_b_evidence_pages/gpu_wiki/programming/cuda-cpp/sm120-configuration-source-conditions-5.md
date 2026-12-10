# SM120 · 内核配置如何取值（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-05245c6463927"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L333)

<a id="rule-236c56b195861"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L389)

<a id="rule-e278cdfb37ad3"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L389)

<a id="rule-cd76b1ab31eab"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L389)

<a id="rule-2277fdc2e822c"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L285)

<a id="rule-94eecb8751a9f"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L285)

<a id="rule-63f7b7b447433"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L333)

<a id="rule-b42483b06c712"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L333)

<a id="rule-69821cd850ae5"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L333)

<a id="rule-9a97832f910e3"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L368)

<a id="rule-bc18c6af4a267"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L368)

<a id="rule-55042d66658a7"></a> `::can_implement`。对齐要求 `tma_alignment_bits_B` 取 `cutlass::detail::get_input_alignment_bits<ElementB, IsF8F6F4>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L368)

<a id="rule-f2475b8a6abd7"></a> `::compute`。tile 配置 `tileNbAtomBx2` 取 `exactDiv(tokensPerTile, kernelQmmaShape.n * 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L603)

<a id="rule-94ca12a83e1ec"></a> `::compute_sm120_cutlass_group_gemm_args`。分支 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_`。对齐要求 `alignment_swizzled_k` 取 `static_cast<size_t>(ScaleGranularity) * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L60)

<a id="rule-747c38f5b52c8"></a> `::compute_sm120_cutlass_group_gemm_args`。分支 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_`。对齐要求 `alignment_swizzled_mn` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L59)

<a id="rule-80d914282dbbe"></a> `::compute_sm120_cutlass_nvfp4_group_gemm_args`。分支 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_`。对齐要求 `alignment_swizzled_k` 取 `static_cast<size_t>(ScaleGranularity) * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L60)

<a id="rule-89101e4f16bbd"></a> `::compute_sm120_cutlass_nvfp4_group_gemm_args`。分支 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_`。对齐要求 `alignment_swizzled_mn` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L59)

<a id="rule-b6a804d7f38c0"></a> `::convert_to_conversion_layout`。MMA 组织 `MmaAtomM` 取 `size<0, 1>(mma_layout)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/layout.cuh#L40)

<a id="rule-fed7dbf9cc0c7"></a> `::convert_to_conversion_layout`。MMA 组织 `MmaAtomN` 取 `size<0, 0>(mma_layout)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/layout.cuh#L39)

<a id="rule-e3caa76d812e6"></a> `::convert_to_conversion_layout`。MMA 组织 `MmaM` 取 `size<1>(mma_layout)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/layout.cuh#L41)

<a id="rule-3fbc44c34932a"></a> `::convert_to_conversion_layout`。MMA 组织 `MmaN` 取 `size<2>(mma_layout)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/layout.cuh#L42)

<a id="rule-28b46e0e55600"></a> `::epi_r2s`。MMA 组织 `kMmaMPerEpiM` 取 `KT::TmaStoreConfig::kEpiTileM / kMmaTileM`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L412)

<a id="rule-49282c84f69b5"></a> `::epi_r2s`。MMA 组织 `kMmaNPerEpiN` 取 `KT::TmaStoreConfig::kEpiTileN / kMmaTileN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L413)

<a id="rule-6468900210a3b"></a> `::epi_r2s`。tile 配置 `kMmaTileM` 取 `KT::kTileM / kMmaTilesM`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L410)

<a id="rule-80eadc0299df9"></a> `::epi_r2s`。tile 配置 `kMmaTileN` 取 `KT::kTileN / kMmaTilesN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L411)

<a id="rule-e70150600a248"></a> `::epi_r2s`。tile 配置 `kMmaTilesM` 取 `decltype(size<1>(tRS_rEpi))::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L408)

<a id="rule-19ccd5bbd01c0"></a> `::epi_r2s`。tile 配置 `kMmaTilesN` 取 `decltype(size<2>(tRS_rEpi))::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L409)

<a id="rule-778e48c887661"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L285)

<a id="rule-a3339d3e31edc"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L285)

<a id="rule-57f47048df6fe"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L286)

<a id="rule-23e65749d57b6"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L447)

<a id="rule-bd5f42424f8b8"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L372)

<a id="rule-e5c11a359baf5"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L447)

<a id="rule-9be46c56a46bd"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L447)

<a id="rule-4cb5c2b725546"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L458)

<a id="rule-2d47cfffed626"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L318)

<a id="rule-8631ab30e2cc0"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L372)

<a id="rule-1fea9df3d7462"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L372)

<a id="rule-1197d552a77dc"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L372)

<a id="rule-8063e1c6c122d"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L446)

<a id="rule-d6367854c99fd"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L446)

<a id="rule-faf5a03669e3e"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L446)

<a id="rule-cd07e779760fd"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L457)

<a id="rule-75252543c8aab"></a> `::get_workspace_size`。数量 `NumInputTmaTensors` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L371)

<a id="rule-a72d80132494f"></a> `::get_workspace_size`。数量 `NumInputTmaTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L317)

<a id="rule-6abfd359808cf"></a> `::get_workspace_size`。数量 `NumInputTmaTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L371)

<a id="rule-00b5aba235d0f"></a> `::get_workspace_size`。数量 `NumInputTmaTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L371)

<a id="rule-f1c0e87abf31e"></a> `::get_workspace_size`。数量 `NumInputTmaTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L371)

<a id="rule-77ec7614c5b14"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L303)

<a id="rule-f9f09972f7fa3"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L303)

<a id="rule-05496a3859b7c"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L304)

<a id="rule-5b04bd84ca102"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L304)

<a id="rule-3b9a5420f8f32"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L304)

<a id="rule-aae27959a8c24"></a> `::initialize_workspace`。数量 `NumAccumulatorMtxs` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L305)

<a id="rule-4fda1c1f78d03"></a> `::io_bulk_gather_tile`。步幅 `SMEM_STRIDE` 取 `KV::KV_SMEM_STRIDE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/kv_cache_io.cuh#L71)

<a id="rule-c1b3ec540b678"></a> `::io_gather_scales`。缩放项 `SCALE_BYTES` 取 `KV::SCALE_BYTES_PER_TOKEN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/kv_cache_io.cuh#L105)

<a id="rule-05f398b6ac5f7"></a> `::launch_decode_dsv3_2_impl`。块配置 `H_BLOCKS` 取 `(NUM_HEADS + HPB - 1) / HPB`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv3_2.cu#L42)

<a id="rule-95b5ea48a9820"></a> `::launch_decode_dsv3_2_impl`。线程布局 `MERGE_DIMS_PER_THREAD` 取 `KV::D_V / MERGE_BLOCK_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv3_2.cu#L115)

<a id="rule-382c238f1a412"></a> `::launch_decode_dsv3_2_impl`。线程数 `MERGE_BLOCK_THREADS` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv3_2.cu#L114)

<a id="rule-5507840f376fb"></a> `::launch_decode_dsv4_impl`。块配置 `H_BLOCKS` 取 `(NUM_HEADS + HPB - 1) / HPB`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv4.cu#L34)

<a id="rule-56f2d9954ba11"></a> `::launch_decode_dsv4_impl`。线程布局 `MERGE_DIMS_PER_THREAD` 取 `KV::D_V / MERGE_BLOCK_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv4.cu#L122)

<a id="rule-d4871b4dba070"></a> `::launch_decode_dsv4_impl`。线程数 `MERGE_BLOCK_THREADS` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/sparse_mla_sm120_decode_dsv4.cu#L121)

<a id="rule-41069a0725717"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L489)

<a id="rule-aabe8f2a812dd"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L421)

<a id="rule-92269ba5066c1"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L489)

<a id="rule-504648fa7ad82"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L489)

<a id="rule-ee14283893a14"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L489)

<a id="rule-36861c1e5ead4"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L421)

<a id="rule-e2b1bdcc0aa9e"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L421)

<a id="rule-0789abe64d6e1"></a> `::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L421)

<a id="rule-839814900cf6f"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L358)

<a id="rule-06ef3af5efca8"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L400)

<a id="rule-88a3068495d79"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L358)

<a id="rule-86584a06df737"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L358)

<a id="rule-69956d8b12b40"></a> `::mergePartialOutputs`。分支 `条件分支 (warpIdx.y == 2)，前项的 else 分支`。warp 数 `nbMathWarps` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1544)

<a id="rule-ee480aecf2eb2"></a> `::mergePartialOutputs`。分支 `条件分支 (warpIdx.y == 2)，前项的 else 分支`。warp 配置 `rowsPerWarp` 取 `exactDiv(PartialResult::nbRowsPerChunk, nbMathWarps)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1545)

<a id="rule-e4306f41f846b"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1181)

<a id="rule-e18cd2cd9a7c8"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1182)

<a id="rule-cd91b26b4d329"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1182)

<a id="rule-4ebd0d5921bd7"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1182)

<a id="rule-ce33f276b5fb8"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L857)

<a id="rule-bf86e2016eef0"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L857)

<a id="rule-dde382f4d99e8"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L857)

<a id="rule-b439b43868ee4"></a> `::mma`。块配置 `K_BLOCK_STEP` 取 `K_BLOCK_MAX / Int<AsymmetricKRatio>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1182)

<a id="rule-d480cfd7dee6b"></a> `::mma`。块配置 `K_BLOCK_STEP` 取 `K_BLOCK_MAX / Int<AsymmetricKRatio>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1183)

<a id="rule-c7a6467b06576"></a> `::mma`。块配置 `K_BLOCK_STEP` 取 `K_BLOCK_MAX / Int<AsymmetricKRatio>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1183)

<a id="rule-f1ffa35d70b1b"></a> `::mma`。块配置 `K_BLOCK_STEP` 取 `K_BLOCK_MAX / Int<AsymmetricKRatio>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1183)

<a id="rule-70b566be16113"></a> `::mma`。块配置 `K_BLOCK_STEP` 取 `K_BLOCK_MAX / Int<AsymmetricKRatio>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L858)

<a id="rule-2b1063d3fca01"></a> `::mma`。块配置 `K_BLOCK_STEP` 取 `K_BLOCK_MAX / Int<AsymmetricKRatio>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L858)

<a id="rule-17fdc243db517"></a> `::mma`。块配置 `K_BLOCK_STEP` 取 `K_BLOCK_MAX / Int<AsymmetricKRatio>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L858)

<a id="rule-4f55c77eedcb4"></a> `::mma`。块配置 `M_BLOCK_MAX` 取 `size<1>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1179)

<a id="rule-2389ae2f6c4e1"></a> `::mma`。块配置 `M_BLOCK_MAX` 取 `size<1>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1180)

<a id="rule-9bfd779694807"></a> `::mma`。块配置 `M_BLOCK_MAX` 取 `size<1>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1180)

<a id="rule-8b0edaff26bab"></a> `::mma`。块配置 `M_BLOCK_MAX` 取 `size<1>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1180)

<a id="rule-25a8a9df5bc9f"></a> `::mma`。块配置 `M_BLOCK_MAX` 取 `size<1>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L855)

<a id="rule-54e7aa399f6e3"></a> `::mma`。块配置 `M_BLOCK_MAX` 取 `size<1>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L855)

<a id="rule-6172525146b20"></a> `::mma`。块配置 `M_BLOCK_MAX` 取 `size<1>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L855)

<a id="rule-b68cf3bb994a6"></a> `::mma`。块配置 `N_BLOCK_MAX` 取 `size<1>(tCrB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1180)

<a id="rule-5077a4d059afe"></a> `::mma`。块配置 `N_BLOCK_MAX` 取 `size<1>(tCrB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1181)

<a id="rule-83eb6a53bca62"></a> `::mma`。块配置 `N_BLOCK_MAX` 取 `size<1>(tCrB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1181)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
