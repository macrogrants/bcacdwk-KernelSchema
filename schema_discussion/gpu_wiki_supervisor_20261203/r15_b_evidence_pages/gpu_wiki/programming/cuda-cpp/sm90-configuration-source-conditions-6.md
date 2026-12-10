# SM90 · 内核配置如何取值（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-98779766a2667"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L476)

<a id="rule-5c6671c990d9d"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L414)

<a id="rule-923ac7d1e8a82"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L413)

<a id="rule-a47138832ed33"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L413)

<a id="rule-683860b4e52c7"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L328)

<a id="rule-a3bdc64252235"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L328)

<a id="rule-b538b6b404d12"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L328)

<a id="rule-4f0d82b910b47"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L329)

<a id="rule-8f5f5ba17a909"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L380)

<a id="rule-c93a56d1a50db"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L313)

<a id="rule-65b810ae29208"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L336)

<a id="rule-732420368c190"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L384)

<a id="rule-da07bcda59a84"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L384)

<a id="rule-8b0ed7e455d3d"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L385)

<a id="rule-af0fcfc689d20"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L380)

<a id="rule-a91ecc35dd7bb"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L380)

<a id="rule-7f27814affcbd"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L378)

<a id="rule-fa5918909ca26"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L378)

<a id="rule-2b3d7ab21b391"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L378)

<a id="rule-f0d7cc40e61d5"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L330)

<a id="rule-2316711515ae6"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L331)

<a id="rule-462d67e8a7b1a"></a> `::load`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L330)

<a id="rule-c7633106f7beb"></a> `::load`。分支 `条件分支 (lane_predicate)，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_load_k` 取 `*k_tile_iter / ReloadFactor`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L780)

<a id="rule-ae30e72c1ed3d"></a> `::load_MK`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L490)

<a id="rule-d2054e9665ee3"></a> `::load_MK`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L490)

<a id="rule-903ffb0326cf9"></a> `::load_MK`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L491)

<a id="rule-21ee2d14320d8"></a> `::load_NK`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L574)

<a id="rule-11dfbf5b7e80f"></a> `::load_NK`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L574)

<a id="rule-b22c5bfa81c96"></a> `::load_NK`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L575)

<a id="rule-86b9f40e940e3"></a> `::load_init`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_mn` 取 `SwapAB ? N : M`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L660)

<a id="rule-808712e4cca79"></a> `::load_init`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_mn` 取 `SwapAB ? N : M`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L660)

<a id="rule-e53e17dcd80ef"></a> `::make_cp_async_gmem_tiled_copy`。尺寸 `TileSizeK` 取 `cute::size(TileK{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L128)

<a id="rule-5d39f5ed185e0"></a> `::make_cp_async_gmem_tiled_copy`。尺寸 `TileSizeMN` 取 `cute::size(TileMN{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L127)

<a id="rule-e2f75b3d66bce"></a> `::make_cp_async_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())`。线程数 `threads_major` 取 `TileSizeK / Alignment`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L135)

<a id="rule-cf9c56ee08988"></a> `::make_cp_async_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())`。线程数 `threads_minor` 取 `ThreadCount / threads_major`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L136)

<a id="rule-de54dbb27dcd9"></a> `::make_cp_async_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())`。线程数 `threads_major` 取 `TileSizeMN / Alignment`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L148)

<a id="rule-9e308bd7578af"></a> `::make_cp_async_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())`。线程数 `threads_minor` 取 `ThreadCount / threads_major`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L149)

<a id="rule-3b6b7a030026c"></a> `::make_simt_gmem_tiled_copy`。尺寸 `TileSizeK` 取 `cute::size(TileK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L134)

<a id="rule-90c10c5791a59"></a> `::make_simt_gmem_tiled_copy`。尺寸 `TileSizeK` 取 `cute::size(TileK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L134)

<a id="rule-352f6db40e11f"></a> `::make_simt_gmem_tiled_copy`。尺寸 `TileSizeK` 取 `cute::size(TileK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L134)

<a id="rule-df03014f290e8"></a> `::make_simt_gmem_tiled_copy`。尺寸 `TileSizeK` 取 `cute::size(TileK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L134)

<a id="rule-9bd0613c328b0"></a> `::make_simt_gmem_tiled_copy`。尺寸 `TileSizeMN` 取 `cute::size(TileMN{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L133)

<a id="rule-8c1bbea109402"></a> `::make_simt_gmem_tiled_copy`。尺寸 `TileSizeMN` 取 `cute::size(TileMN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L133)

<a id="rule-9ca06fe5895fd"></a> `::make_simt_gmem_tiled_copy`。尺寸 `TileSizeMN` 取 `cute::size(TileMN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L133)

<a id="rule-cbf816a78ff1b"></a> `::make_simt_gmem_tiled_copy`。尺寸 `TileSizeMN` 取 `cute::size(TileMN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L133)

<a id="rule-09678e1c336d8"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())`。线程数 `threads_major` 取 `(ThreadCount >= TileSizeK / Alignment) ? (TileSizeK / Alignment) : ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L141)

<a id="rule-e27d638945d65"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())`。线程数 `threads_major` 取 `(ThreadCount >= TileSizeK / Alignment) ? (TileSizeK / Alignment) : ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L141)

<a id="rule-5230c51b42657"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())`。线程数 `threads_major` 取 `(ThreadCount >= TileSizeK / Alignment) ? (TileSizeK / Alignment) : ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L141)

<a id="rule-5341e926e7736"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())`。线程数 `threads_major` 取 `(ThreadCount >= TileSizeK / Alignment) ? (TileSizeK / Alignment) : ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L141)

<a id="rule-8cc1b8e74c2eb"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())`。线程数 `threads_minor` 取 `ThreadCount / threads_major`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L142)

<a id="rule-4fa52c9755514"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())`。线程数 `threads_minor` 取 `ThreadCount / threads_major`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L142)

<a id="rule-f8887a65cad55"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())`。线程数 `threads_minor` 取 `ThreadCount / threads_major`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L142)

<a id="rule-bc9a69db5cb26"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())`。线程数 `threads_minor` 取 `ThreadCount / threads_major`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L142)

<a id="rule-cfba0f9bee232"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())`。线程数 `threads_major` 取 `(ThreadCount >= TileSizeMN / Alignment) ? (TileSizeMN / Alignment) : ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L154)

<a id="rule-2bbe2d2de2b25"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())`。线程数 `threads_major` 取 `(ThreadCount >= TileSizeMN / Alignment) ? (TileSizeMN / Alignment) : ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L154)

<a id="rule-04f956ce22fdb"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())`。线程数 `threads_major` 取 `(ThreadCount >= TileSizeMN / Alignment) ? (TileSizeMN / Alignment) : ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L154)

<a id="rule-62981ac9a4d16"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())`。线程数 `threads_major` 取 `(ThreadCount >= TileSizeMN / Alignment) ? (TileSizeMN / Alignment) : ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L154)

<a id="rule-57abd82d3e841"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())`。线程数 `threads_minor` 取 `ThreadCount / threads_major`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L155)

<a id="rule-bf58b7320168c"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())`。线程数 `threads_minor` 取 `ThreadCount / threads_major`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L155)

<a id="rule-1df790532691f"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())`。线程数 `threads_minor` 取 `ThreadCount / threads_major`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L155)

<a id="rule-b03e8921f482c"></a> `::make_simt_gmem_tiled_copy`。分支 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())`。线程数 `threads_minor` 取 `ThreadCount / threads_major`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L155)

<a id="rule-a3817136cb7ea"></a> `::mma`。MMA 组织 `NumMMAsPerChunk` 取 `ScalingGroupSize / cute::get<0, 1>(tCsB.shape())()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1003)

<a id="rule-9d823a9e6e837"></a> `::mma`。tile 配置 `NumChunksPerTileK` 取 `cute::size<1>(sA.shape())() / ScalingGroupSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1004)

<a id="rule-06a402db2db89"></a> `::mma`。warp 配置 `kNumKIterationsPerWarpBLoad` 取 `type_factor / 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L978)

<a id="rule-1322c2ad69b2b"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L497)

<a id="rule-f32a1a13f30c3"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L920)

<a id="rule-603300f505646"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L899)

<a id="rule-a2e93657eaa9a"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L889)

<a id="rule-6778ca8cef37f"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L889)

<a id="rule-b67193c7427d7"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L497)

<a id="rule-d82ee0ca4d875"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L497)

<a id="rule-5c50a5b92a539"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L498)

<a id="rule-0a6656c4a16f2"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L498)

<a id="rule-6fa5ead6b0d9b"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L498)

<a id="rule-40205e3930182"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L786)

<a id="rule-d1f9974c36473"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L785)

<a id="rule-f396aa89816aa"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L781)

<a id="rule-1f35448d60e34"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L785)

<a id="rule-91a247685fc57"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L453)

<a id="rule-0541a536883bb"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L453)

<a id="rule-902fff4940855"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L454)

<a id="rule-929de4a9fecb7"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L371)

<a id="rule-4c6ecc1505886"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L371)

<a id="rule-107a43ed57c6a"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L372)

<a id="rule-bdff6ad0ee9cb"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L543)

<a id="rule-fdc964ba1adba"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L542)

<a id="rule-02ef52d654896"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L542)

<a id="rule-a23e54bd85f57"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L793)

<a id="rule-d664c222ed1ec"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L793)

<a id="rule-50c0c4af17ea8"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L798)

<a id="rule-c3571e485aa4b"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L447)

<a id="rule-9d666a78c9118"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L448)

<a id="rule-514177de514ec"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L447)

<a id="rule-1137b51c17486"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L448)

<a id="rule-817ec3a3783f1"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L448)

<a id="rule-6db309463b907"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L448)

<a id="rule-27a5119b5fd0f"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L449)

<a id="rule-8a280fea4a5de"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L603)

<a id="rule-870f5c07e71d3"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L531)

<a id="rule-3d49a99651da7"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L531)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
