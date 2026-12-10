# SM100 · 类型如何绑定到实现（5）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-9ff83a53c24fb0"></a> `Sm100SsdBuilder`。`CollectiveMainloop` 通过 `SsdMainloopTmaWarpSpecialized` 控制乘加主循环，模板实参按此版声明的顺序为 `Element`, `ElementDA`, `ElementAcc`, `ElementY`, `TileShape`, `StagesInput`, `StagesOutput`, `TiledMmaIntra1`, `TiledMmaIntra2`, `TiledMmaInter1`, `TiledMmaInter2`, `SmemLayoutX`, `SmemLayoutB`, `SmemLayoutC`, `SmemLayoutP`, `SmemLayoutBT`, `SmemLayoutPT`, `SmemLayoutQ`, `TmemLayoutB`, `TmemLayoutQ`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L242)

<a id="body-cdcb033726f853"></a> `Sm1xxBlockScaledConfig`。`mma_SFA_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `MMA_M`, `Blk_MN`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L133)

<a id="body-4da99ac1b4d896"></a> `Sm1xxBlockScaledConfig`。`mma_SFA_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `MMA_M`, `Blk_MN`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L143)

<a id="body-cee129fc9bf703"></a> `Sm1xxBlockScaledConfig`。`mma_SFA_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `MMA_M`, `Blk_MN`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L133)

<a id="body-b58232cd88167f"></a> `Sm1xxBlockScaledConfig`。`mma_SFB_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `MMA_N_SFB`, `Blk_MN`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L171)

<a id="body-8274f157f195c2"></a> `Sm1xxBlockScaledConfig`。`mma_SFB_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `MMA_N_SFB`, `Blk_MN`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L181)

<a id="body-2dc27554af47b3"></a> `Sm1xxBlockScaledConfig`。`mma_SFB_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `MMA_N_SFB`, `Blk_MN`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L171)

<a id="body-4d55d1443839c2"></a> `Sm1xxBlockScaledConfig`。`sSFA_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `_1`, `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L135)

<a id="body-c3b6c8212839f5"></a> `Sm1xxBlockScaledConfig`。`sSFA_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `_1`, `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L145)

<a id="body-ba223854f6b43f"></a> `Sm1xxBlockScaledConfig`。`sSFA_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `_1`, `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L135)

<a id="body-ad73fea9298a06"></a> `Sm1xxBlockScaledConfig`。`sSFB_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `_1`, `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L173)

<a id="body-a06f0a5b23dd79"></a> `Sm1xxBlockScaledConfig`。`sSFB_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `_1`, `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L183)

<a id="body-a7174d93d6966d"></a> `Sm1xxBlockScaledConfig`。`sSFB_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `_1`, `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L173)

<a id="body-b60d7225043710"></a> `TMAScaleParams`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L437)

<a id="body-65e19a5bec0e48"></a> `TMAScaleParams`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L438)

<a id="body-0b21e5f6451c1d"></a> `TMAScaleParams`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L435)

<a id="body-259a536c1fec26"></a> `TMAScaleParams`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L435)

<a id="body-4f1ed085e54834"></a> `TMAScaleParams`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `LayoutScale`, `ClusterLayout_VMNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L440)

<a id="body-eb1799d78c6ce8"></a> `TMAScaleParams`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `LayoutScale`, `TileShape`, `TiledMma`, `ClusterLayout_VMNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L441)

<a id="body-d1ccce35bdc5e5"></a> `TMAScaleParams`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `LayoutScale`, `TileShape`, `TiledMma`, `ClusterLayout_VMNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L438)

<a id="body-8bd9318517d191"></a> `TMAScaleParams`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `LayoutScale`, `TileShape`, `TiledMma`, `ClusterLayout_VMNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L438)

<a id="body-db2a2f2663bb5f"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L275)

<a id="body-89aa46d2b4ec23"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L280)

<a id="body-6264a33bff5b62"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L294)

<a id="body-1ebe3dc72a75ca"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L291)

<a id="body-a3fffc7f6bfe14"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L290)

<a id="body-ca5d35f27ff1c2"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L286)

<a id="body-fbf15f099b720d"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L286)

<a id="body-e35514faf3a8b4"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L406)

<a id="body-ddeda1c74ccddd"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L287)

<a id="body-5059a8cb2d566b"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L283)

<a id="body-e9bf4f792875ee"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L289)

<a id="body-51c14be3368de6"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L407)

<a id="body-4626947e0b29d1"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L404)

<a id="body-8081b346091869"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L286)

<a id="body-75145df648a419"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L276)

<a id="body-a428c7139fa706"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L404)

<a id="body-6ce477ed580280"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L275)

<a id="body-cd25f9508d2276"></a> `TensorStorageTransformedAinSmem`。`TensorStorageTransformed` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::is_base_of<cute::UMMA::DescriptorIterator, TiledMma::FrgTypeA>::value`, `TensorStorageTransformedAinSmem`, `TensorStorageTransformedAinTmem`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L293)

<a id="body-4004944df6cc45"></a> `deep_gemm`。`a_dtype_t` 在编译时由 `cutlass` 的 `bfloat16_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L128)

<a id="body-7790d8fe8b3de4"></a> `deep_gemm`。`a_dtype_t` 在编译时由 `cutlass` 的 `float_e4m3_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L165)

<a id="body-e0a4c3263c9a35"></a> `deep_gemm`。`b_dtype_t` 在编译时由 `cutlass::detail` 的 `float_e2m1_unpacksmem_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L166)

<a id="body-18695e58764641"></a> `deep_gemm`。`b_dtype_t` 在编译时由 `cutlass` 的 `bfloat16_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L129)

<a id="body-d227a2d2ef9f00"></a> `deep_gemm`。`d_dtype_t` 在编译时由 `cutlass` 的 `bfloat16_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L130)

<a id="body-87b50372b4305d"></a> `sm100`。在 `run_flash_splitkv_mla_fp8_sparse_kernel` 实例中显式绑定 `ModelType::MODEL1`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/instantiations/model1.cu#L6)

<a id="body-6fc17e7a315d21"></a> `sm100`。在 `run_flash_splitkv_mla_fp8_sparse_kernel` 实例中显式绑定 `ModelType::V32`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/instantiations/v32.cu#L6)

<a id="body-a6b5622c32d580"></a> `sm100`。在 `run_fwd_for_small_topk_phase1_kernel` 实例中显式绑定 `SparseAttnFwdMode::DecodeWithSplitKV, 512`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/instantiations/phase1_decode_k512.cu#L6)

<a id="body-4eb1e9bc078524"></a> `sm100`。在 `run_fwd_for_small_topk_phase1_kernel` 实例中显式绑定 `SparseAttnFwdMode::Prefill, 512`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/instantiations/phase1_prefill_k512.cu#L6)

<a id="body-27f95adcaa1a68"></a> `sm100`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `512`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/instantiations/phase1_k512.cu#L6)

<a id="body-9d9aaeebd261c1"></a> `sm100`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `512`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/instantiations/phase1_k512.cu#L6)

<a id="body-f9d29ab1d94a37"></a> `sm100`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `576`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/instantiations/phase1_k576.cu#L6)

<a id="body-24664b18d10d47"></a> `sm100`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `576`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/instantiations/phase1_k576.cu#L6)

[返回SM100 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
