# SM90 · 类型如何绑定到实现（5）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-a30d41119553fe"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L165)

<a id="body-0d1f6420d32a32"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L165)

<a id="body-4f42a3c9e28b9d"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L151)

<a id="body-61cd0973b29b36"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L157)

<a id="body-7886c8dc09d734"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L233)

<a id="body-e491bb034ff390"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L156)

<a id="body-877fbea16249ac"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L156)

<a id="body-eaea4012d53eb4"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L173)

<a id="body-028a5b32c72758"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L132)

<a id="body-7355bf3e35276f"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L134)

<a id="body-1221406b209556"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L173)

<a id="body-88cbd5b0bec3d8"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L130)

<a id="body-71eba64eda21ee"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L131)

<a id="body-c98eca7a621e22"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L173)

<a id="body-702da8eebc7c41"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L171)

<a id="body-89280b5fbfd112"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L151)

<a id="body-8ea23925cb743b"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L136)

<a id="body-e24c5a4520dc90"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L136)

<a id="body-80131a6a8bf730"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L134)

<a id="body-6214546d53a09a"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L134)

<a id="body-1d7750e5440d0a"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L134)

<a id="body-b19d8c74188a3a"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L134)

<a id="body-0eb5b37e64f7a3"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L129)

<a id="body-f2f688b42875e7"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L128)

<a id="body-f53a7c836c8a99"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L136)

<a id="body-fcb90c1b8a6ce9"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L129)

<a id="body-ad9590388afd68"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L151)

<a id="body-2eec3afe5b4102"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L152)

<a id="body-8c1e11af41ad85"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L173)

<a id="body-301f3fc1c6634f"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L130)

<a id="body-9c32bc97b5dd8d"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L173)

<a id="body-49dfb3e38d27e6"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L134)

<a id="body-aa77c5a56696a5"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L133)

<a id="body-178e35b21a6b9b"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L135)

<a id="body-f98577a8cda188"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L147)

<a id="body-46d5ce13089f50"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L132)

<a id="body-64a76224da9975"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L173)

<a id="body-4c1806e5f59795"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L173)

<a id="body-29270295a26837"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L171)

<a id="body-96085c631f2b5f"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L172)

<a id="body-83fe7f17935167"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L171)

<a id="body-0c5f010ad32efd"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L172)

<a id="body-0f10191c5c63e6"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L172)

<a id="body-4738d505d8ef6c"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L172)

<a id="body-fcef237a92913f"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L155)

<a id="body-8dfaef9c3189da"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L161)

<a id="body-ab14d2472e5f85"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L237)

<a id="body-6e10e1cee115ef"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L160)

<a id="body-a9f71d0aa1e7e5"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L160)

<a id="body-b742745a5ff628"></a> `CollectiveMma`。`SmemLayoutScale` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomScale`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L223)

<a id="body-97e55f001660e5"></a> `CollectiveMma`。`SmemLayoutScale` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomScale`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L238)

<a id="body-c86f362101e08a"></a> `CollectiveMma`。`SmemLayoutScale` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomScale`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L238)

<a id="body-f7277344ddc2e6"></a> `CollectiveMma`。`SmemLayoutScale` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomScale`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L243)

<a id="body-5a1a53162ff5ca"></a> `CollectiveMma`。`SmemLayoutScale` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomScale`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L243)

<a id="body-4a66a6b79a1c75"></a> `CollectiveMma`。`SmemLayoutScale` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomScale`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L223)

<a id="body-76859105b66afb"></a> `CollectiveMmaArrayMixedInput`。`SmemLayoutScale` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomScale`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L215)

<a id="body-3f03579d646524"></a> `CollectiveMmaGated`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L94)

<a id="body-e579ccea0c6432"></a> `CollectiveMmaGated`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized_fp8.hpp#L97)

<a id="body-c0efcd36d83b82"></a> `CollectiveMmaGated`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L99)

<a id="body-dcd1ac82d658be"></a> `CollectiveMmaGated`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized_fp8.hpp#L102)

<a id="body-7f36f2ce2feecf"></a> `CollectiveMmaInterleaved`。`SmemLayoutA_mma_interleave` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Layout_Interleave`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L231)

<a id="body-b706119b030126"></a> `CollectiveMmaInterleaved`。`SmemLayoutA_mma` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `TileShape`, `Stages`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L236)

<a id="body-d05748132e7433"></a> `CollectiveMmaInterleaved`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L222)

<a id="body-f24b433e8df994"></a> `CollectiveMmaInterleaved`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L247)

<a id="body-8748a80e760ca6"></a> `CollectiveMmaInterleaved`。`SmemLayoutScale` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomScale`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L254)

<a id="body-45ecca8685b434"></a> `DefaultOptions`。运算类型 `DefaultOptions` 在此特化采用 `std::tuple<>`。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/options.hpp#L29)

<a id="body-0475517d2e53e2"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。同步对象 `OrderedMathBarriers` 在此特化采用 `std::conditional_t< NumStateMmaWarpGroups == 2, OrderedNamedBarriers<true, OrderedBarrierId0, OrderedBarrierId1>, OrderedNamedBarriers<true, OrderedBarrierId0>>`。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L115)

<a id="body-465ffea774eec0"></a> `MetadataOneChunk2to4`。`ValueShape` 通过 `conditional_t` 构造层级的形状，模板实参按此版声明的顺序为 `IsRowMajor`, `Shape<Int<1>, Int<128 / sizeof_bits_v<Element>>>`, `Shape<Int<128 / sizeof_bits_v<Element>>, Int<1>>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L499)

<a id="body-a3b57f3985b00c"></a> `MetadataOneChunk2to4`。`cACsAC_layout` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ElementASparsity`, `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L324)

<a id="body-05b086d83eb513"></a> `MetadataOneChunk2to4`。`cACsAC_layout` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ElementASparsity`, `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L324)

<a id="body-ea681707d197ae"></a> `MetadataOneChunk2to4`。`cACsAC_layout` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ElementASparsity`, `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L323)

<a id="body-61c445be49cdd1"></a> `MetadataOneChunk2to4`。`cACsAC_layout` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ElementASparsity`, `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L324)

<a id="body-ea8ee8c80d91f2"></a> `MetadataOneChunk2to4`。`cACsAC_layout` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ElementASparsity`, `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L324)

<a id="body-c82bbe90e0b56a"></a> `MetadataOneChunk2to4`。`cAsA_layout_col` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `LayoutLeft`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L322)

<a id="body-99ee5ec0235128"></a> `MetadataOneChunk2to4`。`cAsA_layout_col` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `LayoutLeft`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L322)

<a id="body-5ca0dbb494592e"></a> `MetadataOneChunk2to4`。`cAsA_layout_col` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `LayoutLeft`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L321)

<a id="body-fe153e364eecfa"></a> `MetadataOneChunk2to4`。`cAsA_layout_col` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `LayoutLeft`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L322)

<a id="body-782cadd2a6ca1d"></a> `MetadataOneChunk2to4`。`cAsA_layout_col` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `LayoutLeft`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L322)

<a id="body-27faa0e27116dc"></a> `MetadataOneChunk2to4`。`cAsA_layout_row` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L321)

<a id="body-8df482f8ebf3bc"></a> `MetadataOneChunk2to4`。`cAsA_layout_row` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L321)

<a id="body-c226ff3129f64d"></a> `MetadataOneChunk2to4`。`cAsA_layout_row` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L320)

<a id="body-c524c1424d6fb0"></a> `MetadataOneChunk2to4`。`cAsA_layout_row` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L321)

<a id="body-342cfebb88906b"></a> `MetadataOneChunk2to4`。`cAsA_layout_row` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L321)

<a id="body-dde2a12595e896"></a> `MetadataOneChunk2to4`。`cEsE_layout` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ElementEMmaSparsity`, `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L325)

<a id="body-ca4220400eaf70"></a> `MetadataOneChunk2to4`。`cEsE_layout` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ElementEMmaSparsity`, `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L325)

<a id="body-c4688b65863c04"></a> `MetadataOneChunk2to4`。`cEsE_layout` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ElementEMmaSparsity`, `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L324)

<a id="body-49cbd3323731ca"></a> `MetadataOneChunk2to4`。`cEsE_layout` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ElementEMmaSparsity`, `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L325)

<a id="body-98ceb0f9880a06"></a> `MetadataOneChunk2to4`。`cEsE_layout` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ElementEMmaSparsity`, `LayoutRight`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L325)

<a id="body-1c74c5f31c072b"></a> `Params`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L325)

<a id="body-058eeacc5fc7fd"></a> `Params`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L331)

[返回SM90 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
