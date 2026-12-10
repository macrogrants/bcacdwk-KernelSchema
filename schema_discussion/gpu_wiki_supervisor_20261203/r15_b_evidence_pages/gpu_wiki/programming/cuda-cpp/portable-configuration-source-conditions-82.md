# PORTABLE · 内核配置如何取值（82）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-bda1b7ccc7811"></a> `HostCollectiveEpilogue`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1179)

<a id="rule-2d75791403779"></a> `HostCollectiveEpilogue`。缩放项 `IsPerColScaleEnabled` 取 `FusionOp::IsPerColScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1924)

<a id="rule-a1d4c3e374abf"></a> `HostCollectiveEpilogue`。缩放项 `IsPerColScaleEnabled` 取 `FusionOp::IsPerColScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1924)

<a id="rule-980db795c5a0b"></a> `HostCollectiveEpilogue`。缩放项 `IsPerColScaleEnabled` 取 `FusionOp::IsPerColScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1924)

<a id="rule-1d34442ac65a5"></a> `HostCollectiveEpilogue`。缩放项 `IsPerColScaleEnabled` 取 `FusionOp::IsPerColScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1419)

<a id="rule-b24ad41670c51"></a> `HostCollectiveEpilogue`。缩放项 `IsPerRowScaleEnabled` 取 `FusionOp::IsPerRowScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1923)

<a id="rule-3eaee2927f916"></a> `HostCollectiveEpilogue`。缩放项 `IsPerRowScaleEnabled` 取 `FusionOp::IsPerRowScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1923)

<a id="rule-47d47fda0f00a"></a> `HostCollectiveEpilogue`。缩放项 `IsPerRowScaleEnabled` 取 `FusionOp::IsPerRowScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1923)

<a id="rule-f25954f77b1b7"></a> `HostCollectiveEpilogue`。缩放项 `IsPerRowScaleEnabled` 取 `FusionOp::IsPerRowScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1418)

<a id="rule-8806f59f7895c"></a> `HostCollectiveEpilogue`。缩放项 `IsPerRowScaleEnabled` 取 `FusionOp::IsPerRowScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1204)

<a id="rule-36a6885c7f889"></a> `HostCollectiveEpilogue`。缩放项 `IsPerRowScaleEnabled` 取 `FusionOp::IsPerRowScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1134)

<a id="rule-d5fbd393f7467"></a> `HostCollectiveEpilogue`。缩放项 `IsPerRowScaleEnabled` 取 `FusionOp::IsPerRowScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1204)

<a id="rule-0f03606cb6544"></a> `HostCollectiveEpilogue`。缩放项 `IsPerRowScaleEnabled` 取 `FusionOp::IsPerRowScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1204)

<a id="rule-9f75726694255"></a> `HostCollectiveEpilogue`。缩放项 `IsScaleFactorEnabled` 取 `FusionOp::IsScaleFactorSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1925)

<a id="rule-80a42ab5d17a6"></a> `HostCollectiveEpilogue`。缩放项 `IsScaleFactorEnabled` 取 `FusionOp::IsScaleFactorSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1925)

<a id="rule-14614d2f65923"></a> `HostCollectiveEpilogue`。缩放项 `IsScaleFactorEnabled` 取 `FusionOp::IsScaleFactorSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1925)

<a id="rule-aa156954c6c64"></a> `HostCollectiveEpilogue`。缩放项 `IsScaleFactorEnabled` 取 `FusionOp::IsScaleFactorSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1420)

<a id="rule-26d5ddbd4a0d6"></a> `HostCollectiveEpilogue`。缩放项 `IsScaleFactorEnabled` 取 `FusionOp::IsScaleFactorSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1205)

<a id="rule-b4c870cba1f59"></a> `HostCollectiveEpilogue`。缩放项 `IsScaleFactorEnabled` 取 `FusionOp::IsScaleFactorSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1135)

<a id="rule-8e91d2eaf10c9"></a> `HostCollectiveEpilogue`。缩放项 `IsScaleFactorEnabled` 取 `FusionOp::IsScaleFactorSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1205)

<a id="rule-0b5e8f544ba34"></a> `HostCollectiveEpilogue`。缩放项 `IsScaleFactorEnabled` 取 `FusionOp::IsScaleFactorSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1205)

<a id="rule-466966fcca410"></a> `HostColumnReduce`。tile 配置 `TileM` 取 `cute::get<0>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L750)

<a id="rule-b29202be6a1d7"></a> `HostColumnReduce`。tile 配置 `TileM` 取 `cute::get<0>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L754)

<a id="rule-addf38dbac459"></a> `HostColumnReduce`。tile 配置 `TileM` 取 `cute::get<0>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L750)

<a id="rule-78f296c40bbaa"></a> `HostColumnReduce`。tile 配置 `TileN` 取 `cute::get<1>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L751)

<a id="rule-da1e69f3e9605"></a> `HostColumnReduce`。tile 配置 `TileN` 取 `cute::get<1>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L755)

<a id="rule-5283d830c121b"></a> `HostColumnReduce`。tile 配置 `TileN` 取 `cute::get<1>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L751)

<a id="rule-f40e9e4ec0f1e"></a> `HostRowReduce`。tile 配置 `TileM` 取 `cute::get<0>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L632)

<a id="rule-c9cdffad8c1ee"></a> `HostRowReduce`。tile 配置 `TileM` 取 `cute::get<0>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L633)

<a id="rule-b9f2cef685457"></a> `HostRowReduce`。tile 配置 `TileM` 取 `cute::get<0>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L632)

<a id="rule-a9ca21fed09a8"></a> `HostRowReduce`。tile 配置 `TileN` 取 `cute::get<1>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L633)

<a id="rule-8488b20c3c911"></a> `HostRowReduce`。tile 配置 `TileN` 取 `cute::get<1>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L634)

<a id="rule-f46d27794dc06"></a> `HostRowReduce`。tile 配置 `TileN` 取 `cute::get<1>(CtaTileShapeMNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L633)

<a id="rule-c8955cf4297ee"></a> `HostTensor`。类型 `kContainerTypeNumLogicalElements` 取 `StorageContainerCalculator::kContainerTypeNumLogicalElements`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor.h#L113)

<a id="rule-8e504181cfcf6"></a> `HostTensor`。类型 `kContainerTypeNumLogicalElements` 取 `StorageContainerCalculator::kContainerTypeNumLogicalElements`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor.h#L113)

<a id="rule-8fa503165f3a8"></a> `HpcOpsHighThroughput.__init__`。块配置 `(self.ws, self.rank, self.num_max_blocks, self.eps)` 取 `(ws, rank, num_max_blocks, eps)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L194)

<a id="rule-4bd09b25b50dd"></a> `HpcOpsLowLatency.__init__`。块配置 `(self.ws, self.rank, self.num_max_blocks, self.eps)` 取 `(ws, rank, num_max_blocks, eps)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L239)

<a id="rule-a88fae4fd52e6"></a> `ImplBase.get_non_constant_stride`。步幅 `non_constant_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L115)

<a id="rule-258c501f30197"></a> `ImplBase.get_non_constant_stride`。步幅 `non_constant_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L128)

<a id="rule-827deecbfdf09"></a> `ImplBase.get_non_constant_stride`。步幅 `non_constant_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L128)

<a id="rule-097a705bfdf98"></a> `InstInMat`。tile 配置 `nbPagesPerCtaTile` 取 `exactDiv(ctaTile.x, tokensPerPage)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1747)

<a id="rule-8780b20f6205a"></a> `InstInMat`。tile 配置 `nbXItersPerCtaTile` 取 `exactDiv(ctaShapeInWarps.x, nbXTilesPerXIter)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1630)

<a id="rule-009229f6f64cd"></a> `InstInMat`。warp 配置 `nbWarpGrpsPerXTile` 取 `mha::min(nbCacheVTilesPerXTile, gemm1NbWarpGrps)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1633)

<a id="rule-7c4888cc06455"></a> `InstInMat`。步幅 `cacheVTileSeqStride` 取 `cacheVTileSeqLen * gemm1NbWarpGrps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1627)

<a id="rule-30b4dfe7bf4cb"></a> `InstInMat`。分支 `条件分支 (warpIdx.z == 0)，前项的 else 分支`。步幅 `xIterSeqStride` 取 `cacheVTileSeqStride * nbVItersPerXIter`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2239)

<a id="rule-c8dbd314c4fac"></a> `InstInMat`。分支 `条件分支 (warpIdx.z == 0)，前项的 else 分支，条件分支 (isMultiBlock)`。缓冲区 `nbTileBuffers` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2602)

<a id="rule-bfcf2750e6544"></a> `InstInMat`。分支 `编译分支 SPEC_DEC，前项的 else 分支，条件分支 (warpIdx.z == 0)`。tile 配置 `isFullTile` 取 `(nbValidRows == warpTile.y)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1727)

<a id="rule-62a7e36cab003"></a> `IsFloatLike`。块配置 `kBlockSize` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/api_log_stats.cu#L57)

<a id="rule-5e486e423f707"></a> `IteratorAlgorithm`。步幅 `FixedStrideDilation` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L1169)

<a id="rule-001b19b427db0"></a> `IteratorAlgorithm`。步幅 `FixedStrideDilation` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L1025)

<a id="rule-366dfeec2dd2f"></a> `IteratorAlgorithm`。步幅 `FixedStrideDilation` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1281)

<a id="rule-fe32901c05c6b"></a> `IteratorAlgorithm`。步幅 `FixedStrideDilation` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1366)

<a id="rule-baa72af887cf2"></a> `IteratorAlgorithm`。步幅 `FixedStrideDilation` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1366)

<a id="rule-a6de662c242dd"></a> `IteratorAlgorithm`。步幅 `FixedStrideDilation` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1390)

<a id="rule-25ec34bde65e7"></a> `JitSpec.get_compile_commands`。MMA 组织 `command_parts` 取 `[compiler, '-c', str(source.resolve())]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/core.py#L389)

<a id="rule-3e9888a8587a7"></a> `JitSpec.get_compile_commands`。MMA 组织 `compile_commands` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/core.py#L372)

<a id="rule-9de4475f44f7a"></a> `KVScope.quant_and_dequant_`。坐标布局 `fp8_kvcache_layout` 取 `None`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/lib.py#L183)

<a id="rule-c381247e2ca76"></a> `KernelImplicitTmaWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/dispatch_policy.hpp#L91)

<a id="rule-a3566003aed8c"></a> `KernelImplicitTmaWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/dispatch_policy.hpp#L91)

<a id="rule-c4af3830870e2"></a> `KernelImplicitTmaWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/dispatch_policy.hpp#L91)

<a id="rule-6d418ff28aa97"></a> `KernelImplicitTmaWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/dispatch_policy.hpp#L90)

<a id="rule-caadc8f7f7feb"></a> `KernelImplicitTmaWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/dispatch_policy.hpp#L90)

<a id="rule-b02c0f89bc09f"></a> `KernelImplicitTmaWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/dispatch_policy.hpp#L90)

<a id="rule-0e62d67d2fe54"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L454)

<a id="rule-1b8fac0a20490"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L454)

<a id="rule-15333acb836f8"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L454)

<a id="rule-30029b16efb9c"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L454)

<a id="rule-2662abc464505"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L454)

<a id="rule-ce9714223e1f8"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L454)

<a id="rule-ba4ac962d9f91"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L453)

<a id="rule-be139d6780973"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L453)

<a id="rule-6163833ea9fb0"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L453)

<a id="rule-56077328f0b97"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L453)

<a id="rule-35fd020723206"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L453)

<a id="rule-d236b93a34c18"></a> `KernelMixedTmaCpAsyncWarpSpecializedSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L453)

<a id="rule-16858bb112155"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L569)

<a id="rule-ce99de1a1f817"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L569)

<a id="rule-ad02fd0cf126a"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L569)

<a id="rule-04c61fe967f64"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L569)

<a id="rule-b0e826ae2d2ea"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L569)

<a id="rule-8adfb5b39eef3"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L569)

<a id="rule-7ed7be4f219d3"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L568)

<a id="rule-b9b6d1776114e"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L568)

<a id="rule-9d8eabfe5d26a"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L568)

<a id="rule-2d1f6d6c206ae"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L568)

<a id="rule-d1603ced393b6"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L568)

<a id="rule-5b7244718ea35"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm100`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L568)

<a id="rule-9af90024da232"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L509)

<a id="rule-794b17051aed7"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L509)

<a id="rule-4a422830d6cb4"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L509)

<a id="rule-6e049343c6026"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L509)

<a id="rule-3e80b4226ce75"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L509)

<a id="rule-ea6427e852bc8"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L509)

<a id="rule-a5e0fc47d2558"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L508)

<a id="rule-86980260513de"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L508)

<a id="rule-f7986c8b5fff8"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L508)

<a id="rule-c1895a1a93f45"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L508)

<a id="rule-b9fbcdcea6ebb"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L508)

<a id="rule-fa67923b601f9"></a> `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L508)

<a id="rule-e1e54444577a2"></a> `KernelPtrArrayTmaWarpSpecializedCooperativeBlockScaledSm120`。流水级数 `SchedulerPipelineStageCount` 取 `SchedulerPipelineStageCount_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L618)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
