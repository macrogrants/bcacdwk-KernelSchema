# make_tiled_copy_D · 调用时的参数与作用域

按 D 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b240112bfd00c3"></a> `AccEngine`：copy atom为 `Copy_Atom<SM100_LOAD_256bit_CACHE_NOALLOCATION`，目标分片/映射为 `ElementC>{}`，值或线程布局为 `tiled_t2r`。 [sm100_epilogue_nosmem.hpp 第 735 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L735)

<a id="args-c436315df0c14b"></a> `AccEngine`：copy atom为 `Copy_Atom<SM100_STORE_256bit_CACHE_NOALLOCATION`，目标分片/映射为 `ElementD>{}`，值或线程布局为 `tiled_t2r`。 [sm100_epilogue_nosmem.hpp 第 785 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L785)

<a id="args-a92232cb560ca6"></a> `AccLayout`：copy atom为 `Copy_Atom<CopyOpR2R`，目标分片/映射为 `RegisterElementD>{}`，值或线程布局为 `tiled_t2r`。 [sm100_epilogue_tma_warpspecialized.hpp 第 666 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L666)

<a id="args-53061f5fce4fe0"></a> `AccLayout`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `SmemElementD>{}`，值或线程布局为 `tiled_r2r`。 [sm100_epilogue_tma_warpspecialized.hpp 第 672 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L672)

<a id="args-9226f73f475c4b"></a> `AccLayout`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `SmemElementD>{}`，值或线程布局为 `tiled_t2r`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 636 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L636)

<a id="args-df71756ba19cda"></a> `AccLayout`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `SmemElementC>{}`，值或线程布局为 `tiled_t2r`。 [sm100_epilogue_tma_warpspecialized.hpp 第 651 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L651)

<a id="args-6d73ec1ba0ddb4"></a> `ConsumerStoreCallbacks`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `Element>{}`，值或线程布局为 `args.tiled_copy`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 304 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L304)

<a id="args-052ad5a41292ed"></a> `ConsumerStoreCallbacks`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `ElementOutput>{}`，值或线程布局为 `args.tiled_copy`。 [sm90_visitor_scatter.hpp 第 284 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L284)

<a id="args-1b113f7858cdf0"></a> `ConsumerStoreCallbacks`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `ElementT>{}`，值或线程布局为 `args.tiled_copy`。 [sm90_visitor_allreduce_tma_warpspecialized.hpp 第 281 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L281)

<a id="args-dbe65735e8f98e"></a> `ConsumerStoreCallbacks`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `args.tiled_copy`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 431 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L431)

<a id="args-d4cad83c370f7b"></a> `FusionTensorMaps`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `SmemElementD>{}`，值或线程布局为 `tiled_r2r`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 732 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L732)

<a id="args-914cb9ca6f0918"></a> `MainloopStorage`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_t2r`。 [sm100_ssd_epilogue.hpp 第 305 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L305)

<a id="args-f8807e1c7c4b66"></a> `MainloopStorage`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_t2r`。 [sm100_ssd_epilogue.hpp 第 313 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L313)

<a id="args-fb7a6baa248a7d"></a> `TensorMapD`：copy atom为 `Copy_Atom<CopyOpR2R`，目标分片/映射为 `RegisterElementD>{}`，值或线程布局为 `tiled_t2r`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 734 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L734)

<a id="args-3a87ed8ea9efd9"></a> `TensorMapD`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `SmemElementD>{}`，值或线程布局为 `tiled_r2r`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 740 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L740)

<a id="args-0304b7aa948827"></a> `TensorMapD`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `SmemElementD>{}`，值或线程布局为 `tiled_t2r`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 1127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1127)

<a id="args-9dd05a85c86085"></a> `TensorMapD`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `SmemElementC>{}`，值或线程布局为 `tiled_t2r`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 719 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L719)

<a id="args-345a80240e50a1"></a> `TensorStorage`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_t2r`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 813 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L813)

<a id="args-beabe932b6ce9a"></a> `TiledCopy`：copy atom为 `Copy_Atom<Args...> const& copy_atom`，目标分片/映射为 `TiledCopy          const& tiled_copy`。 [copy_atom.hpp 第 586 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L586)

<a id="args-5fef75fbcd62db"></a> `TiledCopyT2R`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `SmemElementD>{}`，值或线程布局为 `tiled_t2r`。 [sm100_epilogue_tma_warpspecialized.hpp 第 1052 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1052)

<a id="args-ec371e66885cc8"></a> `TiledCopyT2R`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `SmemElementC>{}`，值或线程布局为 `tiled_t2r`。 [sm100_epilogue_tma_warpspecialized.hpp 第 1037 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1037)

<a id="args-1a310cfcd00d41"></a> `TiledMma`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `SmemElementD>{}`，值或线程布局为 `tiled_r2r`。 [sm90_epilogue_tma_warpspecialized.hpp 第 603 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L603)

[返回make_tiled_copy_D 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
