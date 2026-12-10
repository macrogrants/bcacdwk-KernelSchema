# SM120 · 内核配置如何取值（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-303b17e866c57"></a> `SM120BlockScaledGemmKernel`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L29)

<a id="rule-c15fb31727367"></a> `SM120BlockScaledGemmKernel`。线程数 `MaxThreadsPerBlock` 取 `kNumTMAThreads + kNumMathThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L28)

<a id="rule-b99d582c96763"></a> `SM120BlockScaledGemmKernel`。线程数 `kNumMathThreads` 取 `KT::MMAConfig::kNumMathThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L27)

<a id="rule-8c37b61c94ba9"></a> `SM120BlockScaledGemmKernel`。线程数 `kNumTMAThreads` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L26)

<a id="rule-3bc15ba0b89d8"></a> `SM120BlockScaledGemmKernel::mma`。块配置 `K_BLOCK_MAX` 取 `decltype(cute::size<2>(tCrA))::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L240)

<a id="rule-8d0efa84536e6"></a> `SM120BlockScaledGemmKernel::operator()`。分支 `条件分支 (warp_idx >= KT::MMAConfig::kNumMathWarps)`。warp 配置 `ab_warp_idx` 取 `epi_warp_idx + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L400)

<a id="rule-e0bcc4a740e51"></a> `SM120BlockScaledGemmKernel::operator()`。分支 `条件分支 (warp_idx >= KT::MMAConfig::kNumMathWarps)`。warp 配置 `epi_warp_idx` 取 `KT::MMAConfig::kNumMathWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L399)

<a id="rule-95e5969ceaf9f"></a> `SM120BlockScaledGemmKernel::operator()`。分支 `条件分支 (warp_idx >= KT::MMAConfig::kNumMathWarps)`。warp 配置 `sf_warp_idx` 取 `ab_warp_idx + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L401)

<a id="rule-cedffd8359006"></a> `SMTypeAdapter`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L228)

<a id="rule-1c254236be5a6"></a> `SMTypeAdapter`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L232)

<a id="rule-7c173aa2f60c2"></a> `SMTypeAdapter`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。C 以元素计的对齐数等于 128 除以 `OutElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L237)

<a id="rule-9e6557bff549a"></a> `Scheduler`。参与组或分组 `kNum1DBlocksPerGroup` 取 `get_num_1d_blocks_per_group<BlockM, BlockN>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/scheduler.cuh#L68)

<a id="rule-391218b27d6f4"></a> `Sm120BlockScaleFactorColStore`。warp 数 `NumSyncWarps` 取 `NumWarpsPerWarpGroup * NumWarpgroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L533)

<a id="rule-9be4034539caf"></a> `Sm120BlockScaleFactorColStore`。warp 数 `NumSyncWarps` 取 `NumWarpsPerWarpGroup * NumWarpgroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L533)

<a id="rule-f91181b84dd22"></a> `Sm120BlockScaleFactorColStore`。warp 配置 `NumSyncElementsCrossWarp` 取 `NumSyncWarps * NumThreadsPerQuad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L535)

<a id="rule-67c06bd5b0081"></a> `Sm120BlockScaleFactorColStore`。warp 配置 `NumSyncElementsCrossWarp` 取 `NumSyncWarps * NumThreadsPerQuad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L535)

<a id="rule-4c600f2591616"></a> `Sm120BlockScaleFactorColStore`。参与组或分组 `NumWarpgroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L532)

<a id="rule-d74fd994e4a8d"></a> `Sm120BlockScaleFactorColStore`。参与组或分组 `NumWarpgroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L532)

<a id="rule-4ef6b0f389279"></a> `Sm120BlockScaleFactorColStore`。线程数 `NumThreadsPerQuad` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L534)

<a id="rule-0554dd062365c"></a> `Sm120BlockScaleFactorColStore`。线程数 `NumThreadsPerQuad` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L534)

<a id="rule-5137e76c91830"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks`。参与组或分组 `NumCollaboratingWarpGroups` 取 `NumCollaboratingThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L659)

<a id="rule-1965d4b8983a6"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks`。参与组或分组 `NumCollaboratingWarpGroups` 取 `NumCollaboratingThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L659)

<a id="rule-36fbcef0aa37b"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks`。线程数 `NumCollaboratingThreads` 取 `decltype(size(TiledCopy_{}))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L657)

<a id="rule-8871356e9827b"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks`。线程数 `NumCollaboratingThreads` 取 `decltype(size(TiledCopy_{}))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L657)

<a id="rule-349bd39a746ff"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks::reduce`。warp 数 `WarpsPerSF` 取 `SFVecSize / NumThreadsPerCol / ColsPerThreadAccFrag`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L715)

<a id="rule-9c63b08ff08a1"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks::reduce`。warp 数 `WarpsPerSF` 取 `SFVecSize / NumThreadsPerCol / ColsPerThreadAccFrag`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L715)

<a id="rule-213e1bb568f56"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks::reduce`。线程布局 `ColsPerThreadAccFrag` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L711)

<a id="rule-8b7daede1ac07"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks::reduce`。线程布局 `ColsPerThreadAccFrag` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L711)

<a id="rule-589f309db6e4b"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks::reduce`。线程布局 `RowsPerThreadAccFrag` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L710)

<a id="rule-a21a02646a4b3"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks::reduce`。线程布局 `RowsPerThreadAccFrag` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L710)

<a id="rule-546bb1cad2466"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks::reduce`。线程数 `NumThreadsPerCol` 取 `NumThreadsPerWarp / NumThreadsPerQuad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L714)

<a id="rule-597da5e81f3d3"></a> `Sm120BlockScaleFactorColStore::ConsumerStoreCallbacks::reduce`。线程数 `NumThreadsPerCol` 取 `NumThreadsPerWarp / NumThreadsPerQuad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L714)

<a id="rule-9725dee4302ea"></a> `Sm120BlockScaleFactorRowStore`。warp 数 `NumSyncWarps` 取 `NumWarpsPerWarpGroup * NumWarpgroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L80)

<a id="rule-f8dd8c7824a1c"></a> `Sm120BlockScaleFactorRowStore`。warp 数 `NumSyncWarps` 取 `NumWarpsPerWarpGroup * NumWarpgroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L80)

<a id="rule-0b1590b6ce364"></a> `Sm120BlockScaleFactorRowStore`。warp 配置 `NumQuadsPerWarp` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L81)

<a id="rule-c050f2a0596ff"></a> `Sm120BlockScaleFactorRowStore`。warp 配置 `NumQuadsPerWarp` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L81)

<a id="rule-15e264e50daf5"></a> `Sm120BlockScaleFactorRowStore`。参与组或分组 `NumWarpgroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L79)

<a id="rule-797f1f9dc2d64"></a> `Sm120BlockScaleFactorRowStore`。参与组或分组 `NumWarpgroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L79)

<a id="rule-8b23885efca89"></a> `Sm120BlockScaleFactorRowStore`。数量 `NumSyncQuads` 取 `NumSyncWarps * NumQuadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L82)

<a id="rule-1ee0e6b03076c"></a> `Sm120BlockScaleFactorRowStore`。数量 `NumSyncQuads` 取 `NumSyncWarps * NumQuadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L82)

<a id="rule-e0137e1caf581"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks`。参与组或分组 `NumCollaboratingWarpGroups` 取 `NumCollaboratingThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L205)

<a id="rule-a07eb246f87cf"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks`。参与组或分组 `NumCollaboratingWarpGroups` 取 `NumCollaboratingThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L205)

<a id="rule-6fef2331675d3"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks`。线程数 `NumCollaboratingThreads` 取 `decltype(size(TiledCopy_{}))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L203)

<a id="rule-9bc2c316d0e31"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks`。线程数 `NumCollaboratingThreads` 取 `decltype(size(TiledCopy_{}))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L203)

<a id="rule-2b8a95e4e3d90"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks::reduce`。warp 数 `WarpsPerSF` 取 `SFVecSize / 16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L295)

<a id="rule-f4beb6050cecb"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks::reduce`。warp 数 `WarpsPerSF` 取 `SFVecSize / 16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L295)

<a id="rule-4a3d7952b0562"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks::reduce`。warp 配置 `IsInterWarpReductionNeeded` 取 `(WarpsPerSF != 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L298)

<a id="rule-e97f0c2306016"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks::reduce`。warp 配置 `IsInterWarpReductionNeeded` 取 `(WarpsPerSF != 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L298)

<a id="rule-a6e7c84624f70"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks::reduce`。线程布局 `ColsPerThreadAccFrag` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L287)

<a id="rule-aa476eea83646"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks::reduce`。线程布局 `ColsPerThreadAccFrag` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L287)

<a id="rule-f31115811ab76"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks::reduce`。线程布局 `RowsPerThreadAccFrag` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L288)

<a id="rule-7a029a3ebf406"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks::reduce`。线程布局 `RowsPerThreadAccFrag` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L288)

<a id="rule-964b1713cf122"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks::reduce`。线程数 `NumThreadsPerQuad` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L292)

<a id="rule-cfe7a4c8fea34"></a> `Sm120BlockScaleFactorRowStore::ConsumerStoreCallbacks::reduce`。线程数 `NumThreadsPerQuad` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L292)

<a id="rule-b3ccd2c97a6b4"></a> `Sm120BlockScaledABLoadConfig`。warp 配置 `kNumMathWarpN` 取 `(kTileN >= 32) ? 4 : (kTileN / 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L363)

<a id="rule-de378aebe0be4"></a> `Sm120BlockScaledABLoadConfig`。warp 配置 `kPerWarpN` 取 `kTileN / kNumMathWarpN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L364)

<a id="rule-1f70ebfece0fe"></a> `Sm120BlockScaledMMAConfig`。MMA 组织 `kNumMathWG` 取 `kNumMathThreads / 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L342)

<a id="rule-94ffac42b3b2f"></a> `Sm120BlockScaledMMAConfig`。warp 数 `kNumMathWarps` 取 `kNumMathWarpM * kNumMathWarpN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L340)

<a id="rule-169725781dd20"></a> `Sm120BlockScaledMMAConfig`。warp 配置 `kNumMathWarpM` 取 `8 / kNumMathWarpN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L339)

<a id="rule-15cab71b16373"></a> `Sm120BlockScaledMMAConfig`。warp 配置 `kNumMathWarpN` 取 `(kTileN >= 32) ? 4 : (kTileN / 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L338)

<a id="rule-7bfff9e3318f2"></a> `Sm120BlockScaledMMAConfig`。线程数 `kNumMathThreads` 取 `kNumMathWarps * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L341)

<a id="rule-77c4068ff0558"></a> `Sm120BlockScaledSFConfig`。MMA 组织 `MMA_K` 取 `SFVecSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L89)

<a id="rule-b36f21c3bca84"></a> `Sm120BlockScaledSFConfig`。MMA 组织 `MMA_NSF` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L90)

<a id="rule-32ec7c276cad6"></a> `Sm120BlockScaledSFConfig`。MMA 组织 `kNumMMAPerSF` 取 `kGranK / MMA_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L94)

<a id="rule-5994669df403d"></a> `Sm120BlockScaledSFConfig`。tile 配置 `kAtomsPerSfPerTileK` 取 `(kGranK < kTileK ? kGranK : kTileK) / MMA_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L95)

<a id="rule-f941412085879"></a> `Sm120BlockScaledSFConfig`。tile 配置 `kNumSFPerTileK` 取 `(kTileK >= kGranK) ? (kTileK / kGranK) : 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L96)

<a id="rule-732127f1d37a6"></a> `Sm120BlockScaledSFConfig`。tile 配置 `kNumTileKPerPackSF` 取 `PACK_NK / kTileK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L98)

<a id="rule-19dfdb3ece634"></a> `Sm120BlockScaledSFConfig`。tile 配置 `kNumTileKPerSF` 取 `(kGranK > kTileK) ? (kGranK / kTileK) : 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L97)

<a id="rule-74ce86b77f849"></a> `Sm120BlockScaledSFConfig`。tile 配置 `kTileK` 取 `TileK_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L84)

<a id="rule-eba7326248cc7"></a> `Sm120BlockScaledSFConfig`。tile 配置 `kTileM` 取 `TileM_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L82)

<a id="rule-d5cd2d30334ef"></a> `Sm120BlockScaledSFConfig`。tile 配置 `kTileN` 取 `TileN_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L83)

<a id="rule-95683e251e9da"></a> `Sm120BlockScaledSFConfig`。tile 配置 `kTileSF` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L91)

<a id="rule-10d4086ccdc27"></a> `Sm120BlockScaledSFConfig`。参与组或分组 `kNumTileKGroupsPerPackSF` 取 `kNumTileKPerPackSF / kNumTileKPerSF`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L99)

<a id="rule-4ea337f15222b"></a> `Sm120BlockScaledSFConfig`。数量 `kNumStagePerSF` 取 `kNumTileKPerPackSF / AB_Stages`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L100)

<a id="rule-425872f62213f"></a> `Sm120BlockScaledSFConfig`。流水级数 `AB_Stages` 取 `Stages_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L85)

<a id="rule-9c41580196936"></a> `Sm120BlockScaledSFConfig`。流水级数 `kSfStageStrideElems` 取 `128 / int(sizeof(ElementSFLoad))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L288)

<a id="rule-53ffb39adc9c3"></a> `Sm120BlockScaledSFConfig::get_tma_aligned_size`。B 的元素对齐 `kNumTMAAlignmentBytes` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L120)

<a id="rule-3d3478ab5f94c"></a> `Sm120BlockScaledSwapABTmaStoreConfig`。tile 配置 `kEpiTileM` 取 `kTileM`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L463)

<a id="rule-a0a8003c95db0"></a> `Sm120BlockScaledSwapABTmaStoreConfig`。tile 配置 `kEpiTileN` 取 `kTileN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L464)

<a id="rule-d9d19bc926d4f"></a> `Sm120BlockScaledSwapABTmaStoreConfig`。流水级数 `StagesD` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L465)

<a id="rule-798a5bb90a332"></a> `Sm120BlockScaledSwapABTmaStoreConfig<kTileM, kTileN, ElementD, /*kEnabled=*/false>`。流水级数 `StagesD` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L494)

<a id="rule-89fb4d41e09db"></a> `Sm120BlockScaledTmaStoreConfig`。tile 配置 `kEpiTileM` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L406)

<a id="rule-9086362a4ce60"></a> `Sm120BlockScaledTmaStoreConfig`。tile 配置 `kEpiTileN` 取 `kTileN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L407)

<a id="rule-4480c98b75c78"></a> `Sm120BlockScaledTmaStoreConfig`。流水级数 `StagesD` 取 `kTileM / kEpiTileM`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L408)

<a id="rule-fef2f91474e50"></a> `Sm120BlockScaledTmaStoreConfig<kTileM, kTileN, ElementD, /*kEnabled=*/false>`。流水级数 `StagesD` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L435)

<a id="rule-99210736b0412"></a> `SmemLayout`。缩放项 `SMEM_KV_SCALE_BUF` 取 `NEED_SCALE_BUF ? BI * KV::SCALE_BYTES_PER_TOKEN : 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/smem_layout.cuh#L63)

<a id="rule-4998a73313d93"></a> `SmemPtrsMG`。步幅 `ML_GRP_STRIDE` 取 `HPB`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/smem_layout.cuh#L159)

<a id="rule-dbd92e43e387b"></a> `SmemPtrsMG`。步幅 `REDUCE_GRP_STRIDE` 取 `N_MATH_WARPS * HPB`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/smem_layout.cuh#L158)

<a id="rule-155178ef84de0"></a> `SmemPtrsMG`。步幅 `WFP8_PARITY_STRIDE` 取 `LMG::N_HG * WFP8_GRP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/smem_layout.cuh#L163)

<a id="rule-6406911e319a0"></a> `SmemPtrsMG`。步幅 `WSC_GRP_STRIDE` 取 `CT::N_V_CHUNKS * HPB`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/smem_layout.cuh#L160)

<a id="rule-5f1f9df1398e4"></a> `SoftmaxFused::chunked_softmax_fixed`。MMA 组织 `MmaN` 取 `decltype(size<1, 1>(acc_rv))::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/softmax.cuh#L564)

<a id="rule-60635f82464b1"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L281)

<a id="rule-08eda72965185"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L253)

<a id="rule-26b5476c10afb"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L281)

<a id="rule-1c391b654813d"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L281)

<a id="rule-1c590bd0234b2"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L292)

<a id="rule-7c72e122e0738"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L215)

<a id="rule-24d7ebc0a6190"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L253)

<a id="rule-9c113823c6d43"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L253)

<a id="rule-c3ccc587b2473"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L253)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
