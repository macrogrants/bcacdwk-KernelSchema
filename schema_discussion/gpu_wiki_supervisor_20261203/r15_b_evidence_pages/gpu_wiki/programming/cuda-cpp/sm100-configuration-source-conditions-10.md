# SM100 · 内核配置如何取值（10）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f48cffe6ac94b"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L313)

<a id="rule-4395eb34b634f"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L317)

<a id="rule-7647d1375deb6"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L316)

<a id="rule-3b67604c5b35c"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L323)

<a id="rule-5a20ada63b25e"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L341)

<a id="rule-88b9fc7563f4d"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L276)

<a id="rule-bdab896c6910e"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L275)

<a id="rule-af112bd959350"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L285)

<a id="rule-edec2344f6085"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L275)

<a id="rule-3df6e0d18a28c"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L276)

<a id="rule-653663582bf8e"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L349)

<a id="rule-d4b07d0791a67"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L426)

<a id="rule-274f131cd7226"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L426)

<a id="rule-a4307776ddb0d"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L426)

<a id="rule-82c82e852b473"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L356)

<a id="rule-2f9b2b07b12bf"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L426)

<a id="rule-145ffcfe89ff2"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L330)

<a id="rule-4e463decc51cf"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L329)

<a id="rule-1d60298116b80"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L324)

<a id="rule-776307c084833"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L329)

<a id="rule-ea4af9962078a"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L330)

<a id="rule-5157173cf59c1"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L367)

<a id="rule-53a599239146f"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L368)

<a id="rule-57a2962dca5ff"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L367)

<a id="rule-68d51c0859df7"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L367)

<a id="rule-1ef83a1edc2cf"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L313)

<a id="rule-5a3ef7f524ca4"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L317)

<a id="rule-bdd9950cb609c"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L313)

<a id="rule-c7d2b678a70ed"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L314)

<a id="rule-b5094bd2f7de4"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L317)

<a id="rule-c79e838894d39"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L316)

<a id="rule-090435a76b630"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L317)

<a id="rule-29bf06d4e8e74"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L317)

<a id="rule-4d3d70a09fba3"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L316)

<a id="rule-5bad3482ecfdc"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L316)

<a id="rule-39727fc79d9fa"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L317)

<a id="rule-c3c9c4463cbb2"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L316)

<a id="rule-131d1a849c417"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L324)

<a id="rule-41a5e54b38796"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L323)

<a id="rule-7202cacf8bacc"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L323)

<a id="rule-8cd568fb8d5ba"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L341)

<a id="rule-75f1dcf341ec6"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L341)

<a id="rule-e4b31cb085180"></a> `::can_implement`。分支 `条件分支 (IsDynamicCluster)`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L342)

<a id="rule-9534b402f5d4b"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `min_tma_aligned_elements_scale` 取 `tma_alignment_bits_S / cutlass::sizeof_bits<ElementScale>::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L655)

<a id="rule-4a38f81710018"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `min_tma_aligned_elements_scale` 取 `tma_alignment_bits_S / cutlass::sizeof_bits<ElementScale>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L655)

<a id="rule-81ed2a7ed5f20"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `min_tma_aligned_elements_scale` 取 `tma_alignment_bits_S / cutlass::sizeof_bits<ElementScale>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L658)

<a id="rule-6a829fcdf1cc5"></a> `::can_implement`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `min_tma_aligned_elements_scale` 取 `tma_alignment_bits_S / cutlass::sizeof_bits<ElementScale>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L655)

<a id="rule-f3560075326f3"></a> `::can_implement`。分支 `条件分支 (is_grouped_wgrad)`。tile 配置 `Tile_N` 取 `size<1>(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L628)

<a id="rule-d2772de37b494"></a> `::can_implement`。分支 `条件分支 (is_grouped_wgrad)`。tile 配置 `Tile_N` 取 `size<1>(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L617)

<a id="rule-23723a258ce11"></a> `::can_implement`。分支 `条件分支 (is_grouped_wgrad)`。tile 配置 `Tile_N` 取 `size<1>(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L631)

<a id="rule-a0ed90a7f4afa"></a> `::can_implement`。分支 `条件分支 (is_grouped_wgrad)`。tile 配置 `Tile_N` 取 `size<1>(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L628)

<a id="rule-1f24eb7111370"></a> `::can_implement`。分支 `条件分支 (is_grouped_wgrad)`。参与组或分组 `GroupsPerTile` 取 `size<3>(TileShapeMNKL_{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L629)

<a id="rule-9e24b183abe0d"></a> `::can_implement`。分支 `条件分支 (is_grouped_wgrad)`。参与组或分组 `GroupsPerTile` 取 `size<3>(TileShapeMNKL_{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L618)

<a id="rule-da80767ba32d2"></a> `::can_implement`。分支 `条件分支 (is_grouped_wgrad)`。参与组或分组 `GroupsPerTile` 取 `size<3>(TileShapeMNKL_{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L632)

<a id="rule-c47510f0227a0"></a> `::can_implement`。分支 `条件分支 (is_grouped_wgrad)`。参与组或分组 `GroupsPerTile` 取 `size<3>(TileShapeMNKL_{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L629)

<a id="rule-f6fff7089e2e7"></a> `::can_implement`。分支 `条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_c` 取 `cutlass::detail::get_output_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L354)

<a id="rule-7ffb5276ecc23"></a> `::can_implement`。分支 `条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_c` 取 `cutlass::detail::get_output_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L354)

<a id="rule-394f483b0e896"></a> `::can_implement`。分支 `条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_c` 取 `cutlass::detail::get_output_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L349)

<a id="rule-d5d9e82ac9ddc"></a> `::can_implement`。分支 `条件分支 (not cute::is_void_v<ElementC>)`。对齐要求 `tma_alignment_bits_c` 取 `cutlass::detail::get_output_alignment_bits<ElementC>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L342)

<a id="rule-beb1e54f328a9"></a> `::can_implement`。分支 `条件分支 (not cute::is_void_v<ElementC>)`。对齐要求 `tma_alignment_bits_c` 取 `cutlass::detail::get_output_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L344)

<a id="rule-9f70e5cdd252e"></a> `::can_implement`。分支 `条件分支 (not cute::is_void_v<ElementC>)`。对齐要求 `tma_alignment_bits_c` 取 `cutlass::detail::get_output_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L304)

<a id="rule-49aae8c96b651"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L360)

<a id="rule-41e02f0ed34cd"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L383)

<a id="rule-46028b2623bf3"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L383)

<a id="rule-7803fbe9e54c8"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L383)

<a id="rule-288f9d54492a2"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L373)

<a id="rule-b0f0b2a144702"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_destination_supported)`。对齐要求 `tma_alignment_bits_D` 取 `cutlass::detail::get_output_alignment_bits<ElementD>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L383)

<a id="rule-24df38341a971"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L389)

<a id="rule-d04e8fa25c6aa"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L389)

<a id="rule-8321309d8db76"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L365)

<a id="rule-3f6428be23281"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L389)

<a id="rule-77be66820f681"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L379)

<a id="rule-dd538c58a357e"></a> `::can_implement`。分支 `条件分支 (problem_shape.is_host_problem_shape_available())，条件分支 (is_source_supported)`。对齐要求 `tma_alignment_bits_C` 取 `cutlass::detail::get_input_alignment_bits<ElementC>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L389)

<a id="rule-0be4133d066ea"></a> `::compute_sm100_cutlass_group_gemm_args`。分支 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM100_CUH_`。对齐要求 `alignment_swizzled_k` 取 `ScaleGranularity * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L55)

<a id="rule-bdf0487c53671"></a> `::compute_sm100_cutlass_group_gemm_args`。分支 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM100_CUH_`。对齐要求 `alignment_swizzled_mn` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L54)

<a id="rule-63f35e68d18ae"></a> `::cute::UMMA::SmemDescriptor make_umma_desc`。分支 `条件分支 (kMajorMode == cute::UMMA::Major::K)，前项的 else 分支`。块配置 `BLOCK_MN_ATOM` 取 `tma::get_inner_block_atom_size<BLOCK_MN, kSwizzleMode, dtype_t>()`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/mma/sm100.cuh#L114)

<a id="rule-083f9f91e060f"></a> `::cutlass`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L332)

<a id="rule-4a7b85ef4ee21"></a> `::cutlass`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L328)

<a id="rule-031cbaacc12a5"></a> `::cutlass`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L331)

<a id="rule-2273b23ee250e"></a> `::cutlass`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L328)

<a id="rule-41c34ee451d76"></a> `::cutlass`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L331)

<a id="rule-a42c09bc6890c"></a> `::cutlass`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L328)

<a id="rule-d05458da28501"></a> `::genericBf16GemmKernelLauncherSm100`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L76)

<a id="rule-4be000d78c3aa"></a> `::genericBf16GemmKernelLauncherSm100`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L80)

<a id="rule-1865e000da9e2"></a> `::genericBf16GemmKernelLauncherSm100`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L95)

<a id="rule-309a860384c62"></a> `::genericBf16GemmKernelLauncherSm100`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L99)

<a id="rule-bdac73e984751"></a> `::genericFp8GemmKernelLauncherSm100`。D 的对齐常量 `AlignmentD` 取 `AlignmentC`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp8_gemm_template_sm100.h#L115)

<a id="rule-a3924f334a9be"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L312)

<a id="rule-3bc6e64903543"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L457)

<a id="rule-45660a894eabe"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L341)

<a id="rule-ad93f88ab96f8"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L398)

<a id="rule-cc91d29922c0b"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L299)

<a id="rule-a5c7e8e96c3e4"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L328)

<a id="rule-5364d86367c43"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L327)

<a id="rule-389f903bde168"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L308)

<a id="rule-de1c2547c3abc"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L311)

<a id="rule-9748cfea88f42"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L308)

<a id="rule-3870cc4bb2fe7"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L311)

<a id="rule-b7038591adab9"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L308)

<a id="rule-467c238effde4"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L380)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
