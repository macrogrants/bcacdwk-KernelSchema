# SM100 · 类型如何绑定到实现（3）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-fdd2cb6fa1c9c1"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L234)

<a id="body-ce1392f465e6aa"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L248)

<a id="body-3b4ad1f95aecaa"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L245)

<a id="body-82c0ab5e6a0162"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L216)

<a id="body-3112bec173db54"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L244)

<a id="body-9a15e45c9837a4"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L240)

<a id="body-923486f59b25b7"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L240)

<a id="body-71197be5b427f5"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L322)

<a id="body-0eb65ef6773be2"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L241)

<a id="body-86201455ae7a23"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L237)

<a id="body-156eb3482b5276"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L243)

<a id="body-936596e8d95864"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L323)

<a id="body-b108c878b6246b"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L320)

<a id="body-1dd9cc2ee9ad15"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L227)

<a id="body-b594cae3d329de"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L240)

<a id="body-257cb48abb41bc"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L230)

<a id="body-d4ef918eed0c6d"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L320)

<a id="body-aff80756dbe66e"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L229)

<a id="body-387d25c85e087d"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L230)

<a id="body-2028e9887c1f56"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L219)

<a id="body-1abe6a48d4b2d6"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShapeB_NK`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L247)

<a id="body-7d5ed363bdf78c"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L239)

<a id="body-d104e458e3caaa"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L222)

<a id="body-2995367b174090"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L220)

<a id="body-058c619c633d99"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L186)

<a id="body-a88bfeeb5862c6"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L182)

<a id="body-ffae0632a2c774"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L239)

<a id="body-4d38ef8fa562c9"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L183)

<a id="body-dea980563caf4a"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L183)

<a id="body-38be4839333949"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L242)

<a id="body-7a75eea7964a66"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L222)

<a id="body-b636f7937a3ff8"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L273)

<a id="body-29cf5268671f30"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L223)

<a id="body-04a768e8000d6d"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L188)

<a id="body-e4071ff13000ad"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L273)

<a id="body-7985a615a90ea0"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L276)

<a id="body-e73d1d15fdb0ac"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L225)

<a id="body-cc0a10021911d0"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L220)

<a id="body-5287cacb2186b3"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L273)

<a id="body-584f4af99e4bc5"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L222)

<a id="body-0e7b7d389c73ad"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L185)

<a id="body-f3f741cbdecde3"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L185)

<a id="body-69a413eefcda37"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L183)

<a id="body-5938d0a75985dd"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L224)

<a id="body-261f4ccf4f1ffd"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L193)

<a id="body-ce62542f2ca0eb"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L227)

<a id="body-547ad65486bcab"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L242)

<a id="body-0c5ec05d07f887"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L191)

<a id="body-463672ac3a3fa8"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L245)

<a id="body-ce152b06d01fe3"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L235)

<a id="body-514fbac73bbcbb"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L242)

<a id="body-ad61f802082475"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L237)

<a id="body-5630211ee587f2"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L193)

<a id="body-612da51c513b34"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L232)

<a id="body-9e9ce10738e2ea"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L234)

<a id="body-f685aa578fc3a7"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L196)

<a id="body-7bbb8fdb242b99"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L234)

<a id="body-57258d220f8828"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L187)

<a id="body-eaa9913ac75c31"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L230)

<a id="body-fb102e3cea26b3"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L189)

<a id="body-3cd31824d96b52"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L186)

<a id="body-23148eb33b98fb"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L191)

<a id="body-eafbcfa437f8a2"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L232)

<a id="body-5b57c6aed43d9f"></a> `CollectiveMma`。`SmemLayoutScale` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomScale`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L327)

<a id="body-0d54879ff2fc87"></a> `CollectiveMma`。`SmemLayoutScale` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomScale`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L328)

<a id="body-5b6ad2a199de9b"></a> `CollectiveMma`。`SmemLayoutScale` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomScale`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L325)

<a id="body-d65dc9e6321748"></a> `CollectiveMma`。`SmemLayoutScale` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomScale`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L325)

<a id="body-1ef06c1485853f"></a> `FwdRunner`。`MainloopFmha` 通过 `Sm100FmhaFwdMainloopTmaWarpspecialized` 控制乘加主循环，模板实参按此版声明的顺序为 `Element`, `ElementAccumulatorQK`, `ElementAccumulatorPV`, `TileShapeFmha`, `StrideQ`, `StrideK`, `StrideV`, `ActiveMask`。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L108)

<a id="body-7376895c91d438"></a> `FwdRunner`。`MainloopMla` 通过 `Sm100MlaFwdMainloopTmaWarpspecialized` 控制乘加主循环，模板实参按此版声明的顺序为 `Element`, `ElementAccumulatorQK`, `ElementAccumulatorPV`, `TileShapeMla`, `StrideQ`, `StrideK`, `StrideV`, `ActiveMask`, `Shape<_2, _1, _1>`, `OrderLoadEpilogue`。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L96)

<a id="body-6c651fcbc26b87"></a> `FwdRunner`。`Mainloop` 通过 `Sm100FmhaFwdMainloopTmaWarpspecialized` 控制乘加主循环，模板实参按此版声明的顺序为 `Element`, `ElementAccumulatorQK`, `ElementAccumulatorPV`, `TileShapeQK`, `TileShapePV`, `StrideQ`, `StrideK`, `StrideV`, `ActiveMask`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/fmha_cutlass_sm100.cuh#L60)

<a id="body-30fb7a181c60a7"></a> `FwdRunner`。`ProblemShapeRegular` 通过 `conditional_t` 构造层级的形状，模板实参按此版声明的顺序为 `kIsMla`, `cute::tuple<int, int, cute::tuple<int, int>, cute::tuple<cute::tuple<int, int>, int>>`, `cute::tuple<int, int, int, cute::tuple<cute::tuple<int, int>, int>>`。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L58)

<a id="body-a459497138eeae"></a> `MLA`。`ReductionArguments` 在编译时由 `ReductionKernel` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L81)

<a id="body-cf2d8d3f2a9b81"></a> `MLA`。`ReductionArguments` 在编译时由 `ReductionKernel` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/device/sm100_mla.hpp#L73)

<a id="body-8936b8b99bf7b8"></a> `MLA`。`ReductionKernel` 通过 `Sm100FmhaMlaReductionKernel` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `Kernel::ElementOut`, `Kernel::ElementAcc`, `Kernel::ElementAcc`, `Kernel::TileShapeH::value`, `Kernel::TileShapeL::value`, `256`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L70)

<a id="body-76cb72f49a991f"></a> `MLA`。`ReductionKernel` 通过 `Sm100FmhaMlaReductionKernel` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `Kernel::ElementOut`, `Kernel::ElementAcc`, `Kernel::ElementAcc`, `Kernel::TileShapeH::value`, `Kernel::TileShapeL::value`, `256`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/device/sm100_mla.hpp#L66)

<a id="body-82725d271a174a"></a> `MLA`。`ReductionParams` 在编译时由 `ReductionKernel` 的 `Params` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L87)

<a id="body-2ee78bf4c09cd4"></a> `MLA`。`ReductionParams` 在编译时由 `ReductionKernel` 的 `Params` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/device/sm100_mla.hpp#L79)

<a id="body-fbff9758871290"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L399)

<a id="body-8166dfff6fdccf"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L336)

<a id="body-45d6c500a0cfac"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L399)

<a id="body-016fe40bb912c5"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L337)

<a id="body-707332ea82298b"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L340)

<a id="body-8caeaf2a8a4689"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L341)

<a id="body-9f63ccf72eec13"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L337)

<a id="body-72f8a22689aa48"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L337)

<a id="body-ff8d15058f3b6b"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L497)

<a id="body-a811eb949a83a1"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L344)

<a id="body-d3a76f4a41afce"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L497)

<a id="body-21e17a09453b20"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L500)

<a id="body-560cd9e99b6fbe"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L402)

[返回SM100 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
