# SM100 · 类型如何绑定到实现（2）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-09160fb4ea04e1"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L243)

<a id="body-b53c552f577836"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L220)

<a id="body-78240ec831497e"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L225)

<a id="body-0e9256f736d39e"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L239)

<a id="body-7156a07bc36b81"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L236)

<a id="body-d867ef7f590074"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L207)

<a id="body-5cdf486ce1d363"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L235)

<a id="body-828371a0db16b8"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L231)

<a id="body-a5995bc95942ab"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L231)

<a id="body-65c3e7dbf4332a"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L312)

<a id="body-f33118ca274bab"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L232)

<a id="body-372393632e66ed"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L228)

<a id="body-64ca6368fb3493"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L234)

<a id="body-1b2731ab2b0f20"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L313)

<a id="body-581e619f470b59"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L310)

<a id="body-af0d5ace486952"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L218)

<a id="body-46a207697eadf6"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L231)

<a id="body-d934b65ce276b7"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L221)

<a id="body-0bae0685f24011"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L310)

<a id="body-3de1864ce2245c"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L220)

<a id="body-d9fc10953a935e"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L221)

<a id="body-731852f223ed68"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L210)

<a id="body-10fbb962f32ca4"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L238)

<a id="body-c2f6c29d8d706d"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L234)

<a id="body-252077d01bdb97"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L217)

<a id="body-3888188b7b33a9"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L225)

<a id="body-97e542de5ef73b"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L184)

<a id="body-fb29aad52f595e"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L181)

<a id="body-f5fd3b65d38c57"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L225)

<a id="body-932ae1567738a3"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L178)

<a id="body-069c524cf4b7a9"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L234)

<a id="body-ca9c97d299d9e8"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L179)

<a id="body-c7f9b385e53367"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L178)

<a id="body-2d260582e59511"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L237)

<a id="body-7c82c99d22440b"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L217)

<a id="body-14301eaafee4d1"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L225)

<a id="body-4b1a70fb1decba"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L187)

<a id="body-c0d1194ab57a15"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L184)

<a id="body-8c9ec4023f4d2e"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L184)

<a id="body-571eaa32501c36"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L228)

<a id="body-d8fc5bb8d0c558"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L184)

<a id="body-0beba858be722a"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L220)

<a id="body-0ec9dd8b2891e7"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L184)

<a id="body-63199a5ae9284a"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L217)

<a id="body-125c5548885ca3"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L181)

<a id="body-1a256f818caa1f"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L180)

<a id="body-166f467ebe5d83"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L226)

<a id="body-e679462c155bda"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L178)

<a id="body-b394ffe24d2497"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L219)

<a id="body-1a44d9a6833efa"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L188)

<a id="body-2b713963ecec20"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L211)

<a id="body-3ec15cc12cb1f9"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L222)

<a id="body-85b37aafa7a4be"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L237)

<a id="body-34abd5ac1df30d"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L186)

<a id="body-cbb89bd51a84f3"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L240)

<a id="body-6948eb39c27859"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L230)

<a id="body-345cf2741dddcf"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L237)

<a id="body-0d24673cfa62ee"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L232)

<a id="body-2b7c3f038a6bc1"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L188)

<a id="body-f3bf505c2d400e"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L227)

<a id="body-46c41252414311"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L229)

<a id="body-afe3ad6ffea849"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L191)

<a id="body-89f67751463153"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L229)

<a id="body-60f9151acff4a4"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L182)

<a id="body-612a81e267735f"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L264)

<a id="body-462617ccb041ab"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L214)

<a id="body-b6b85d898d920c"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L225)

<a id="body-a5d6d89b4c1138"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L264)

<a id="body-8aef3e499c6e35"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L267)

<a id="body-1d4df5d1865abf"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L184)

<a id="body-8fc1fbae8d78c1"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L211)

<a id="body-cd30392342fe72"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L181)

<a id="body-4bc46b0ec10cea"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L264)

<a id="body-8d94e9f30d9b38"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L186)

<a id="body-99cf178f510fba"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L227)

<a id="body-6631a1c319531b"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L234)

<a id="body-6f067cb78c0059"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L239)

<a id="body-1605a5114ef715"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L253)

<a id="body-c9ee67236def83"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L250)

<a id="body-cf1e85577aedb7"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L249)

<a id="body-3d879dae53e6ad"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L245)

<a id="body-1a9929ae5a960f"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L245)

<a id="body-f9e0fd087187b8"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L246)

<a id="body-4b58966d1a5f7d"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L242)

<a id="body-3208d4ef443352"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L248)

<a id="body-e99b93e6ddcf2d"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L245)

<a id="body-3d43ba3a6ef598"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L235)

<a id="body-7c2926ef015920"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L234)

<a id="body-2c8617dd26ccbb"></a> `CollectiveMma`。`SmemLayoutBCompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomBCompute`, `CtaShapeB_NK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L252)

<a id="body-60539c53e8caa3"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L229)

[返回SM100 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
