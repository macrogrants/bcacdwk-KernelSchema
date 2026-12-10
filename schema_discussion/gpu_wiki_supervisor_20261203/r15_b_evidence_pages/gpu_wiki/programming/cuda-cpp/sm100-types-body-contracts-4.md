# SM100 · 类型如何绑定到实现（4）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-22a6050538c19e"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L497)

<a id="body-42b52559b2701f"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L399)

<a id="body-0353bb40ee6271"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L341)

<a id="body-3e59d7e24d2f26"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L401)

<a id="body-f75e8b7af632c8"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L428)

<a id="body-fd248e8f535a87"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L395)

<a id="body-25ed0397f42270"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L310)

<a id="body-1366a06390da00"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L269)

<a id="body-ec57ace6bfba03"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L315)

<a id="body-5752c4da5dde94"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L375)

<a id="body-f6ecb2f40e307e"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L323)

<a id="body-470979f2d333f0"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L320)

<a id="body-66cb2fe6954fce"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L333)

<a id="body-86fbb003590b75"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L340)

<a id="body-653d71b59b8ae3"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L272)

<a id="body-5819fc7fa1a7a8"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L283)

<a id="body-168283adb811c4"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L305)

<a id="body-52a12e73c48967"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L343)

<a id="body-a30051c225b263"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L300)

<a id="body-dc67947b938994"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L428)

<a id="body-398a74bf259888"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L253)

<a id="body-6db3590e9c335a"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L325)

<a id="body-e8007b6339350d"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L302)

<a id="body-570d7c644e8e59"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L321)

<a id="body-20b98a1000a064"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L315)

<a id="body-971d2c74949979"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L315)

<a id="body-168d909d8619fd"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L458)

<a id="body-552067dc895c25"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L312)

<a id="body-45df5f05f3d381"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L431)

<a id="body-ddbbb0810e1295"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L316)

<a id="body-9df862a85fded4"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L318)

<a id="body-34bce9b9002e41"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L324)

<a id="body-ce9eab12cbab29"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L395)

<a id="body-7da8375b438322"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L334)

<a id="body-4f8d7b92120c4d"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L340)

<a id="body-b2fe3629e02b1e"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L318)

<a id="body-c90d78ed94deb1"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L460)

<a id="body-5c27c07c095415"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L337)

<a id="body-7214604bf501b3"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L457)

<a id="body-b0529a621bcfe8"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L269)

<a id="body-123cf80b1ea7a0"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L338)

<a id="body-bb6ff50b9f1b18"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L334)

<a id="body-5e733a0bffc00c"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L288)

<a id="body-ccdc9c5e9fdd25"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L315)

<a id="body-8a0a9517a82951"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L272)

<a id="body-14c6f273aa9f1e"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L334)

<a id="body-10fb4b78e40f47"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L311)

<a id="body-a8968e98d204e7"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L263)

<a id="body-f6ccc354ecea05"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L457)

<a id="body-2b70983c47771b"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L493)

<a id="body-a3cbe953a6ce99"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L378)

<a id="body-439cf7551f9a5e"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L341)

<a id="body-8a2b3f656e22b2"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L258)

<a id="body-6a9595ccfde3f2"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L493)

<a id="body-d724c87cca4ccf"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L496)

<a id="body-7f7e653edc948c"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L310)

<a id="body-733919bc6d2f42"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L291)

<a id="body-74bf9229d29b70"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L275)

<a id="body-65d2fcdf6d781a"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L398)

<a id="body-d50405324e13a4"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L375)

<a id="body-6133a41d045b06"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L321)

<a id="body-e20bb1f536df7e"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L267)

<a id="body-e6bbc6e0dec6ae"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L286)

<a id="body-8c86ca3afb2d2b"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L493)

<a id="body-17995969877f8b"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L328)

<a id="body-b42e2f72d89e59"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L272)

<a id="body-110e9158ab0931"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L395)

<a id="body-2b24f57ad5a8a4"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L303)

<a id="body-690e8589c9a735"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L338)

<a id="body-d5d67651715d6f"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L304)

<a id="body-b254dee9846923"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L302)

<a id="body-9303fa2bef066f"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L397)

<a id="body-502df259592ff3"></a> `Params`。`TensorD` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `ElementD`, `LayoutD`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L141)

<a id="body-1dffa34937ab88"></a> `Params`。`TensorDeltaA` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `ElementDA`, `LayoutDelta`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L242)

<a id="body-0ea109d90b8af6"></a> `Params`。`TensorDelta` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `Element`, `LayoutDelta`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L239)

<a id="body-569cf1a28a8120"></a> `Params`。`TensorShapeA` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L326)

<a id="body-f8c65d77b7418c"></a> `Params`。`TensorShapeA` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L317)

<a id="body-1b229828e0ee07"></a> `Params`。`TensorShapeA` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L329)

<a id="body-c99061c9286764"></a> `Params`。`TensorShapeA` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L326)

<a id="body-350ce02a938c70"></a> `Params`。`TensorShapeB` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L330)

<a id="body-e1ba464f87f1c7"></a> `Params`。`TensorShapeB` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L321)

<a id="body-caca94586891f5"></a> `Params`。`TensorShapeB` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L333)

<a id="body-bfe697c1da988f"></a> `Params`。`TensorShapeB` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L330)

<a id="body-009f9110bd0223"></a> `SMTypeAdapter`。`Arch` 在编译时由 `cutlass::arch` 的 `Sm100` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L108)

<a id="body-91146ff9cc8af2"></a> `SMTypeAdapter`。`Arch` 在编译时由 `cutlass::arch` 的 `Sm100` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L108)

<a id="body-60ce53139073ec"></a> `Sm100BlockScaledConfig`。`mma_SFA_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `MMA_M`, `Blk_MN`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L135)

<a id="body-b543ee1add6e60"></a> `Sm100BlockScaledConfig`。`mma_SFB_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `MMA_N_SFB`, `Blk_MN`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L173)

<a id="body-6850a53cd787ed"></a> `Sm100BlockScaledConfig`。`sSFA_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `_1`, `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L137)

<a id="body-eeaf01c29fbbd8"></a> `Sm100BlockScaledConfig`。`sSFB_shape` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `_1`, `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L175)

<a id="body-81a4463f6c15ea"></a> `Sm100SsdBuilder`。`CollectiveEpilogue` 通过 `SsdEpilogue` 控制回写和归约，模板实参按此版声明的顺序为 `ElementAcc`, `Element`, `ElementDA`, `TileShape`, `EpilogueTile`, `SmemLayoutY`, `SmemLayoutStoreP`, `SmemLayoutXT`, `StagesInput`, `StagesOutput`, `HAS_D_`, `D_HAS_HDIM_`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L250)

[返回SM100 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
