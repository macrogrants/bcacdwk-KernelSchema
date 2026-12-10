# make_tiled_copy_S · 调用时的参数与作用域

按 S 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-440548c4f2560d"></a> copy atom为 `cute::Copy_Atom<typename KT::TmaStoreConfig::CopyOpR2S`，目标分片/映射为 `typename KT::ElementD>{}`，值或线程布局为 `tiled_copy_C_atom`。 [utils.cuh 第 391 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L391)

<a id="args-43ef4f67ca48a5"></a> `ConsumerStoreCallbacks`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `Element>{}`，值或线程布局为 `args.tiled_copy`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 303 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L303)

<a id="args-cf997630dfa391"></a> `ConsumerStoreCallbacks`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `ElementOutput>{}`，值或线程布局为 `args.tiled_copy`。 [sm90_visitor_scatter.hpp 第 283 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L283)

<a id="args-57e87bed7c5199"></a> `ConsumerStoreCallbacks`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `ElementT>{}`，值或线程布局为 `args.tiled_copy`。 [sm90_visitor_allreduce_tma_warpspecialized.hpp 第 280 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L280)

<a id="args-97c3fa6c961225"></a> `ConsumerStoreCallbacks`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `args.tiled_copy`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 430 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L430)

<a id="args-59f0fc1d227b8e"></a> `FrgLayout`：copy atom为 `CopyAtomR2S{}`，目标分片/映射为 `tiled_copy_C_atom`。 [epilogue_moe_finalize.hpp 第 268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L268)

<a id="args-26f3ec7018e9ec"></a> `FusionTensorMaps`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementCompute>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 723 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L723)

<a id="args-6bcbdc83aa5eb7"></a> `FusionTensorMaps`：copy atom为 `Copy_Atom<CopyOpR2R`，目标分片/映射为 `ElementCompute>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 720 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L720)

<a id="args-3017c16ca65be1"></a> `FusionTensorMaps`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `SmemElementD>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 735 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L735)

<a id="args-bc087347413c0d"></a> `FusionTensorMaps`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `SmemElementC>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 758 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L758)

<a id="args-f80a49bfe588d8"></a> `GTensorA`：copy atom为 `Copy_Atom<DefaultCopy`，目标分片/映射为 `ElementA>{}`，值或线程布局为 `r2t_tiled_copy`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 1115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L1115)

<a id="args-5c55f9c5e7cbaa"></a> `GTensorA`：copy atom为 `Copy_Atom<DefaultCopy`，目标分片/映射为 `ElementScale>{}`，值或线程布局为 `r2t_tiled_copy`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 1141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L1141)

<a id="args-d7e88abf980a1b"></a> `GTensorA`：copy atom为 `input_copy_atom`，目标分片/映射为 `r2s_tiled_copy`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 1123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L1123)

<a id="args-3e744af735850b"></a> `GTensorB`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementAMma>{}`，值或线程布局为 `reg2tmem_tiled_copy`。 [sm100_mma_warpspecialized_interleaved_complex_tf32.hpp 第 713 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L713)

<a id="args-fdf34d97b9a967"></a> `GTensorB`：copy atom为 `input_copy_atom`，目标分片/映射为 `reg2smem_tiled_copy`。 [sm100_mma_warpspecialized_interleaved_complex_tf32.hpp 第 723 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L723)

<a id="args-4d4a112bbb0db3"></a> `TensorMapD`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementCompute>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 687 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L687)

<a id="args-f6bd607984a036"></a> `TensorMapD`：copy atom为 `Copy_Atom<CopyOpR2R`，目标分片/映射为 `ElementCompute>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 684 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L684)

<a id="args-4878677a4fb555"></a> `TensorMapD`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `SmemElementD>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 699 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L699)

<a id="args-5b04d7c0d175d6"></a> `TensorMapD`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `SmemElementC>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 722 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L722)

<a id="args-73530884221d30"></a> `TensorStorage`：copy atom为 `Copy_Atom<CoptAtomS2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_s2t`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 863 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L863)

<a id="args-e031853df48b09"></a> `TensorStorage`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_r2s_atom`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 970 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L970)

<a id="args-0e2dad08fac8cd"></a> `TensorStorage`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `ElementY>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_ssd_epilogue.hpp 第 389 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L389)

<a id="args-06899852c3dae2"></a> `TensorStorage`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `ElementX>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_ssd_epilogue.hpp 第 549 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L549)

<a id="args-39738db6951254"></a> `TensorStorage`：copy atom为 `Copy_Atom<CopyOpS2R_Z`，目标分片/映射为 `ElementZ>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_ssd_epilogue.hpp 第 557 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L557)

<a id="args-933a0f5ba35a5c"></a> `TiledCopy`：copy atom为 `Copy_Atom<Args...> const& copy_atom`，目标分片/映射为 `TiledCopy          const& tiled_copy`。 [copy_atom.hpp 第 575 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L575)

<a id="args-a645ca706579bd"></a> `TiledMma`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementCompute>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_tma_warpspecialized.hpp 第 594 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L594)

<a id="args-e10ab2df69fbd0"></a> `TiledMma`：copy atom为 `Copy_Atom<CopyOpR2R`，目标分片/映射为 `ElementCompute>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_tma_warpspecialized.hpp 第 591 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L591)

<a id="args-ab35ac8a9aaef3"></a> `TiledMma`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `SmemElementC>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_tma_warpspecialized.hpp 第 655 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L655)

<a id="args-9dc6dc5ebdb3e9"></a> `TiledMma`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `SmemElementD>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_tma_warpspecialized.hpp 第 606 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L606)

<a id="args-d23837df016736"></a> `TiledMma`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `SmemElementC>{}`，值或线程布局为 `tiled_copy_C_atom`。 [sm90_epilogue_tma_warpspecialized.hpp 第 629 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L629)

[返回make_tiled_copy_S 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
