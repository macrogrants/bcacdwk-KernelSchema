# make_tiled_copy_impl · 调用时的参数与作用域

按 impl 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ccef10f35b2d59"></a> `AdaBlockwiseGemmTraits`：copy atom为 `GmemCopyAtomScale{}`，目标分片/映射为 `GmemLayoutTVSFA{}`，值或线程布局为 `GmemTileShapeSFA{}`。 [sm89_utils.cuh 第 205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L205)

<a id="args-85b5c467166cf6"></a> `AdaBlockwiseGemmTraits`：copy atom为 `GmemCopyAtomScale{}`，目标分片/映射为 `GmemLayoutTVSFB{}`，值或线程布局为 `GmemTileShapeSFB{}`。 [sm89_utils.cuh 第 211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L211)

<a id="args-e0d6660d4440ea"></a> `AdaBlockwiseGemmTraits`：copy atom为 `SmemCopyAtomScale{}`，目标分片/映射为 `SmemLayoutTVSFA{}`，值或线程布局为 `SmemTileShapeSFA{}`。 [sm89_utils.cuh 第 219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L219)

<a id="args-29c33b22bf3a11"></a> `AdaBlockwiseGemmTraits`：copy atom为 `SmemCopyAtomScale{}`，目标分片/映射为 `SmemLayoutTVSFB{}`，值或线程布局为 `SmemTileShapeSFB{}`。 [sm89_utils.cuh 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L230)

<a id="args-7e95218d157cd8"></a> `BlockCoord`：copy atom为 `SmemCopyAtomSFA{}`，目标分片/映射为 `get_layoutSFA_TV(tiled_mma)`，值或线程布局为 `make_shape(size<0>(tile_shape_mnk), size<2>(tile_shape_mnk))`。 [sm120_blockscaled_mma_tma.hpp 第 777 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L777)

<a id="args-718114605c4ce6"></a> `BlockCoord`：copy atom为 `SmemCopyAtomSFB{}`，目标分片/映射为 `get_layoutSFB_TV(tiled_mma)`，值或线程布局为 `make_shape(size<1>(tile_shape_mnk), size<2>(tile_shape_mnk))`。 [sm120_blockscaled_mma_tma.hpp 第 787 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L787)

<a id="args-7b2aefc668fe99"></a> `ETensor`：copy atom为 `copy_atom`，目标分片/映射为 `get_layoutE_TV(mma)`，值或线程布局为 `make_shape(tile_size<0>(mma),tile_size<2>(mma))`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 739 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L739)

<a id="args-87118756e5b5bd"></a> `FrgTensorC`：copy atom为 `SmemCopyAtomSFA{}`，目标分片/映射为 `get_layoutSFA_TV(tiled_mma)`，值或线程布局为 `make_shape(size<0>(tile_shape_mnk), size<2>(tile_shape_mnk))`。 [sm120_blockscaled_mma_tma.hpp 第 751 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L751)

<a id="args-66b40d5cd77851"></a> `FrgTensorC`：copy atom为 `SmemCopyAtomSFB{}`，目标分片/映射为 `get_layoutSFB_TV(tiled_mma)`，值或线程布局为 `make_shape(size<1>(tile_shape_mnk), size<2>(tile_shape_mnk))`。 [sm120_blockscaled_mma_tma.hpp 第 761 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L761)

<a id="args-a790d04e170f34"></a> `KTileIterator`：copy atom为 `GmemCopyAtomeE{}`，目标分片/映射为 `get_layoutE_TV(tiled_mma)`，值或线程布局为 `make_shape(size<0>(tile_shape_mnk), size<2>(tile_shape_mnk))`。 [sm120_sparse_mma_tma.hpp 第 666 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L666)

<a id="args-6584e295b9e4d0"></a> `NoOpRefill`：copy atom为 `SmemCopyAtomSF{}`，目标分片/映射为 `get_layoutSFA_TV(tiled_mma_qk_full)`，值或线程布局为 `make_shape(size<0>(tile_shape_mnk_full), size<2>(tile_shape_mnk_full))`。 [mainloop.cuh 第 577 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L577)

<a id="args-531b449dcb8544"></a> `NoOpRefill`：copy atom为 `SmemCopyAtomSF{}`，目标分片/映射为 `get_layoutSFB_TV(tiled_mma_pv)`，值或线程布局为 `make_shape(size<1>(tile_shape_mnk), size<2>(tile_shape_mnk))`。 [mainloop.cuh 第 593 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L593)

<a id="args-ce2209977de36a"></a> `NoOpRefill`：copy atom为 `SmemCopyAtomSF{}`，目标分片/映射为 `get_layoutSFB_TV(tiled_mma_qk)`，值或线程布局为 `make_shape(size<1>(tile_shape_mnk), size<2>(tile_shape_mnk))`。 [mainloop.cuh 第 586 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L586)

<a id="args-26bddb0a988b60"></a> `ProblemShape_MNKL`：copy atom为 `SmemCopyAtomE{}`，目标分片/映射为 `get_layoutE_TV(tiled_mma)`，值或线程布局为 `make_shape(size<0>(tile_shape_mnk), size<2>(tile_shape_mnk))`。 [sm120_sparse_mma_tma.hpp 第 773 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L773)

<a id="args-3dbb0fc6f8a082"></a> `ProblemShape_MNKL`：copy atom为 `SmemCopyAtomSFA{}`，目标分片/映射为 `get_layoutSFA_TV(tiled_mma)`，值或线程布局为 `make_shape(size<0>(tile_shape_mnk), size<2>(tile_shape_mnk))`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 1065 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1065)

<a id="args-8bf21bdadc6537"></a> `ProblemShape_MNKL`：copy atom为 `SmemCopyAtomSFB{}`，目标分片/映射为 `get_layoutSFB_TV(tiled_mma)`，值或线程布局为 `make_shape(size<1>(tile_shape_mnk), size<2>(tile_shape_mnk))`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 1075 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1075)

<a id="args-0dd56151853908"></a> `SharedStorage`：copy atom为 `typename KT::SFConfig::SmemCopyAtomSF{}`，目标分片/映射为 `KT::SFConfig::get_layoutSFA_TV(mma)`，值或线程布局为 `make_shape(size<0>(tile_shape(mma)), _1{})`。 [kernel_impl.cuh 第 251 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L251)

<a id="args-3aa41dd20e1f68"></a> `SharedStorage`：copy atom为 `typename KT::SFConfig::SmemCopyAtomSF{}`，目标分片/映射为 `KT::SFConfig::get_layoutSFB_TV(mma)`，值或线程布局为 `make_shape(size<1>(tile_shape(mma)), _1{})`。 [kernel_impl.cuh 第 260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L260)

<a id="args-33c32c84a63387"></a> `TiledCopy`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_copy.get_layoutD_TV()`，值或线程布局为 `typename TiledCopy::Tiler_MN{}`。 [copy_atom.hpp 第 589 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L589)

<a id="args-1d9668fce3753f"></a> `TiledCopy`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_copy.get_layoutS_TV()`，值或线程布局为 `typename TiledCopy::Tiler_MN{}`。 [copy_atom.hpp 第 578 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L578)

<a id="args-6fa052601df0b6"></a> `TiledMMA`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma.get_layoutB_TV()`，值或线程布局为 `t`。 [flash_bwd_kernel.h 第 52 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L52)

<a id="args-6b4ff3a8f4780a"></a> `TiledMMA`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma.get_layoutC_TV()`，值或线程布局为 `t`。 [flash_bwd_kernel.h 第 75 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L75)

<a id="args-e9b60878fd0269"></a> `Tiler`：copy atom为 `Copy_Atom<Args...> const& atom`，目标分片/映射为 `LayoutCopy_TV      const&`，值或线程布局为 `Tiler              const&`。 [copy_atom.hpp 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L410)

<a id="args-29ce754e4b4056"></a> `Tiler`：copy atom为 `copy_atom`，目标分片/映射为 `layout_tv`，值或线程布局为 `tiler`。 [copy_atom.hpp 第 481 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L481)

<a id="args-0a64512cea8aeb"></a> `Tiler`：copy atom为 `copy_atom`，目标分片/映射为 `mma.get_layoutA_TV()`，值或线程布局为 `make_shape(tile_size<0>(mma),tile_size<2>(mma))`。 [copy_atom.hpp 第 427 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L427)

<a id="args-b3db72b5cf1cc5"></a> `Tiler`：copy atom为 `copy_atom`，目标分片/映射为 `mma.get_layoutB_TV()`，值或线程布局为 `make_shape(tile_size<1>(mma),tile_size<2>(mma))`。 [copy_atom.hpp 第 436 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L436)

<a id="args-e935be8c0a63d5"></a> `Tiler`：copy atom为 `copy_atom`，目标分片/映射为 `mma.get_layoutC_TV()`，值或线程布局为 `make_shape(tile_size<0>(mma),tile_size<1>(mma))`。 [copy_atom.hpp 第 445 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L445)

<a id="args-ae154148b8aabb"></a> `ValLayout`：copy atom为 `copy_atom`，目标分片/映射为 `layout_tv`，值或线程布局为 `tiler`。 [copy_atom.hpp 第 516 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L516)

<a id="args-d33f0168afc575"></a> `traits_vec_t`：copy atom为 `copy_atom`，目标分片/映射为 `layout_tv`，值或线程布局为 `tiler`。 [utils.cuh 第 633 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L633)

[返回make_tiled_copy_impl 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
