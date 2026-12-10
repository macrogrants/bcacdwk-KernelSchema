# SM100 · 读具名调用的输入（6）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-a10436eddb1768"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `arg`。 [sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp 第 744 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L744)

<a id="read-ac4b0f60b0f3ec"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `arg`。 [sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp 第 825 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L825)

<a id="read-4bac331ce2e978"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB_real`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB_imag`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 622 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L622)

<a id="read-e54109b70abd91"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB_real`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB_imag`。 [sm100_mma_array_warpspecialized_planar_complex.hpp 第 605 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L605)

<a id="read-7aca5e0a6be461"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB_real`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB_imag`。 [sm100_mma_array_warpspecialized_planar_complex.hpp 第 610 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L610)

<a id="read-106717242c7122"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB_real`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB_imag`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 625 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L625)

<a id="read-25c3faeefdef08"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 763 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L763)

<a id="read-7de6a0e55d51b0"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_warpspecialized.hpp 第 812 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L812)

<a id="read-2dee3ee22e7ca6"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_array_warpspecialized_rcggemm.hpp 第 573 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L573)

<a id="read-0fac21ab7aba56"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp 第 660 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L660)

<a id="read-585a58d5a4ca1a"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_sparse_mma_warpspecialized.hpp 第 717 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L717)

<a id="read-1c4a8ea5d9e4e5"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 815 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L815)

<a id="read-fdce7f4ff4a9cf"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 761 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L761)

<a id="read-87de57d3743ac2"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_mixed_tma_cpasync_warpspecialized.hpp 第 482 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L482)

<a id="read-d1939f27758429"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_array_warpspecialized.hpp 第 588 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L588)

<a id="read-50548154d3ecda"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_warpspecialized.hpp 第 562 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L562)

<a id="read-cf9cfba7bf3aea"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 764 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L764)

<a id="read-1a82fcfac1cf24"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp 第 669 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L669)

<a id="read-aad6c0b5e990b2"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 763 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L763)

<a id="read-723f3d80096315"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_warpspecialized.hpp 第 559 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L559)

<a id="read-b76f2c7a6496cb"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_cpasync_warpspecialized.hpp 第 362 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L362)

<a id="read-c3dc83fce5ba0d"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 766 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L766)

<a id="read-038db97a8d265e"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_warpspecialized.hpp 第 812 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L812)

<a id="read-517d7bf2eca8c7"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 778 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L778)

<a id="read-8aa4a49ccf12e9"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 761 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L761)

<a id="read-7d59f5409d068b"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp 第 660 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L660)

<a id="read-23fd0550efb0bb"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp 第 801 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L801)

<a id="read-882e60d8837445"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_mixed_tma_cpasync_warpspecialized.hpp 第 485 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L485)

<a id="read-ca7a8cb7b7d7f3"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_array_warpspecialized_rcggemm.hpp 第 573 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L573)

<a id="read-f0c322ce25d468"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 830 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L830)

<a id="read-1249dfdb448b19"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp 第 798 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L798)

<a id="read-be83c607ca679e"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_mixed_tma_cpasync_warpspecialized.hpp 第 490 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L490)

<a id="read-113bb8bc763927"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_array_warpspecialized_rcggemm.hpp 第 576 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L576)

<a id="read-bc9a6ff6a7f517"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp 第 798 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L798)

<a id="read-fd1bb95013aef9"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_array_warpspecialized.hpp 第 550 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L550)

<a id="read-f1311a9ef01783"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_sparse_mma_warpspecialized.hpp 第 1006 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1006)

<a id="read-2ad9917c3e1b63"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_sparse_mma_warpspecialized.hpp 第 720 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L720)

<a id="read-be9b539b89e814"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 833 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L833)

<a id="read-2478b2daaaf76b"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp 第 663 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L663)

<a id="read-f77a395e9b453f"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_sparse_mma_warpspecialized.hpp 第 1006 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1006)

<a id="read-156e99c1f7dc76"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_sparse_mma_warpspecialized.hpp 第 1009 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1009)

<a id="read-adf37237806b27"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_mixed_tma_cpasync_warpspecialized.hpp 第 480 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L480)

<a id="read-0366eefef37c54"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_array_warpspecialized.hpp 第 591 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L591)

<a id="read-558e3b6215a47d"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_warpspecialized.hpp 第 816 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L816)

<a id="read-b58c64f229c21c"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_mixed_tma_cpasync_warpspecialized.hpp 第 482 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L482)

<a id="read-648622528e90dd"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_sparse_mma_warpspecialized.hpp 第 717 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L717)

<a id="read-cdd21f8dcb081d"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_array_warpspecialized.hpp 第 576 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L576)

<a id="read-8c64c3a20c4567"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_sparse_mma_warpspecialized.hpp 第 1006 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1006)

<a id="read-ef651d7ebd6d80"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_cpasync_warpspecialized.hpp 第 359 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L359)

<a id="read-9933b8be4f9781"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_array_warpspecialized.hpp 第 588 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L588)

<a id="read-eb4c26c9153599"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_warpspecialized.hpp 第 813 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L813)

<a id="read-f5226259a269ca"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 830 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L830)

<a id="read-b2374f79eea097"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_warpspecialized.hpp 第 560 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L560)

<a id="read-74dd6bde19a19f"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_cpasync_warpspecialized.hpp 第 359 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L359)

<a id="read-c13dcaf597fe2c"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp 第 689 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L689)

<a id="read-a0aa34100f2af7"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_mma_warpspecialized.hpp 第 559 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L559)

<a id="read-94977f20afefe0"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sB`。 [sm100_blockscaled_mma_warpspecialized.hpp 第 807 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L807)

<a id="read-370b8b77a9e4ca"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKC`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sVC`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1503 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1503)

<a id="read-a6b45388dffbac"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKC`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sVC`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1502 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1502)

<a id="read-b793a60fe1b439"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKC`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sVC`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1386 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1386)

<a id="read-3a5b36a47205a0"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKC`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sVC`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1502 行等 2 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1502)

<a id="read-bd06fb6dedb4cf"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKC`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sVC`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1386 行等 2 处](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1386)

<a id="read-a3901c62984bb0"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKC`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sVC`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1499 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1499)

<a id="read-61ae2b1a000520"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sK`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sV`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 704 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L704)

<a id="read-afb1be8994e69c"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sK`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sV`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 705 行等 5 处](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L705)

<a id="read-dbb20c85b8e6ef"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sK`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sV`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 704 行等 5 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L704)

<a id="read-ff48a1c1aeb28f"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sK`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sV`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 704 行等 5 处](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L704)

<a id="read-37865af7d4031c"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sK`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sV`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 704 行等 5 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L704)

<a id="read-2a7a27643946cc"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sK`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sV`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 704 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L704)

<a id="read-2f2bdf0c4b57aa"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQ`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDO`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 711 行等 5 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L711)

<a id="read-7b270e213446ea"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQ`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDO`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 711 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L711)

<a id="read-56f0cafe1bd5cc"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQ`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDO`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 700 行等 5 处](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L700)

<a id="read-1429dc4a3d745a"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQ`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDO`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 711 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L711)

<a id="read-d8bd307cbc1be9"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQ`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDO`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 711 行等 5 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L711)

<a id="read-3f62bbbd4d10f6"></a> `make_fragment_B`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQ`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDO`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sKT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sQT`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `sDOT`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 699 行等 5 处](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L699)

<a id="read-2c4cbca842a12a"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `acc_shape`。 [sm100_implicit_gemm_tma_warpspecialized.hpp 第 562 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L562)

<a id="read-e4fd2325578d43"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `acc_shape`。 [sm100_implicit_gemm_tma_warpspecialized.hpp 第 566 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L566)

<a id="read-576cb907907a38"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `acc_shape`。 [sm100_implicit_gemm_tma_warpspecialized.hpp 第 565 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L565)

<a id="read-178a86d61d6a34"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `acc_shape`。 [sm100_implicit_gemm_tma_warpspecialized.hpp 第 581 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L581)

<a id="read-c6a25087d06d33"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `acc_shape`。 [sm100_implicit_gemm_tma_warpspecialized.hpp 第 565 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L565)

<a id="read-159f3addaa4bab"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `acc_shape`。 [sm100_implicit_gemm_tma_warpspecialized.hpp 第 562 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L562)

<a id="read-92450ac17fef29"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `append(acc_shape, Int<2>{})`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `append( acc_shape, Int<AccumulatorPipelineStageCount>{})`。 [sm100_tmem_helper.hpp 第 63 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_tmem_helper.hpp#L63)

<a id="read-6cf714fc1cc30b"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `append(acc_shape, Int<2>{})`。 构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `append( acc_shape, Int<AccumulatorPipelineStageCount>{})`。 [sm100_tmem_helper.hpp 第 63 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_tmem_helper.hpp#L63)

<a id="read-482982d00ba73c"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `append(acc_shape, Int<AccumulatorPipelineStageCount>{})`。 [sm100_gemm_array_tma_warpspecialized_input_transform.hpp 第 685 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L685)

<a id="read-ca2c639aa0c82d"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `append(acc_shape, Int<AccumulatorPipelineStageCount>{})`。 [sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp 第 661 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L661)

<a id="read-ef1b889f268c8a"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `append(acc_shape, Int<AccumulatorPipelineStageCount>{})`。 [sm100_gemm_cpasync_warpspecialized.hpp 第 520 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L520)

<a id="read-ed65965090b47d"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `append(acc_shape, Int<AccumulatorPipelineStageCount>{})`。 [sm100_gemm_tma_warpspecialized_input_transform.hpp 第 628 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L628)

<a id="read-67b333d2135268"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `append(acc_shape, Int<AccumulatorPipelineStageCount>{})`。 [sm100_gemm_array_tma_warpspecialized_input_transform.hpp 第 685 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L685)

<a id="read-88d3f8086a54f0"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `append(acc_shape, Int<AccumulatorPipelineStageCount>{})`。 [sm100_gemm_array_tma_warpspecialized_input_transform.hpp 第 668 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L668)

<a id="read-667205d7f8d4c2"></a> `make_fragment_C`。构造矩阵 atom、tiled MMA 或片段；取实际 atom 的类型和 TV layout 核操作数覆盖。。实际传入 `append(acc_shape, Int<AccumulatorPipelineStageCount>{})`。 [sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp 第 661 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L661)

[返回SM100 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
