# make_tiled_copy_C_atom · 调用时的参数与作用域

按 C_atom 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-326bfb083bfff4"></a> copy atom为 `typename KT::TmaStoreConfig::CopyAtomC{}`，目标分片/映射为 `mma`。 [utils.cuh 第 390 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L390)

<a id="args-e3c9392e1f04d7"></a> `FrgLayout`：copy atom为 `Copy_Atom<SM90_U32x4_STSM_N`，目标分片/映射为 `cutlass::half_t>{}`，值或线程布局为 `tiled_mma`。 [epilogue_moe_finalize.hpp 第 267 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L267)

<a id="args-c618e77a825d66"></a> `FusionTensorMaps`：copy atom为 `CopyAtomC{}`，目标分片/映射为 `tiled_mma`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 715 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L715)

<a id="args-354c4b5aab9f5e"></a> `TensorMapD`：copy atom为 `CopyAtomC{}`，目标分片/映射为 `tiled_mma`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 679 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L679)

<a id="args-72b953d39d0c42"></a> `TensorStorage`：copy atom为 `CopyAtomC{}`，目标分片/映射为 `tiled_mma`。 [sm90_ssd_epilogue.hpp 第 387 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L387)

<a id="args-2d305dee1db4f4"></a> `TiledMma`：copy atom为 `CopyAtomC{}`，目标分片/映射为 `tiled_mma`。 [sm90_epilogue_tma_warpspecialized.hpp 第 586 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L586)

<a id="args-49e90ab37ff211"></a> `Tiler`：copy atom为 `Copy_Atom<CArgs...> const& copy_atom`，目标分片/映射为 `TiledMMA<MArgs...>  const& mma`。 [copy_atom.hpp 第 453 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L453)

[返回make_tiled_copy_C_atom 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
