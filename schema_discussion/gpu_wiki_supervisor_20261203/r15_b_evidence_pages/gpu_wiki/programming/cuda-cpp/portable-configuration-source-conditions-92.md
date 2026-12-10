# PORTABLE · 内核配置如何取值（92）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-84293fa23e400"></a> `ScanTileState<T, true>`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。tile 配置 `TILE_STATUS_PADDING` 取 `detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/single_pass_scan_operators.cuh#L679)

<a id="rule-2bedb8398c28f"></a> `ScanTileState<T, true>`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。tile 配置 `description_bytes_per_tile` 取 `sizeof(TxnWord)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/single_pass_scan_operators.cuh#L684)

<a id="rule-35dd4aa385f69"></a> `ScanTileState<T, true>`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。tile 配置 `payload_bytes_per_tile` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/single_pass_scan_operators.cuh#L685)

<a id="rule-a0350cc7fb786"></a> `ScatterLaunchPolicy`。块配置 `kMinBlocks` 取 `5`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L311)

<a id="rule-4789dd3fe3a1c"></a> `ScatterLaunchPolicy<48, kTileK, 2, kUseTaskMap>`。块配置 `kMinBlocks` 取 `7`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L315)

<a id="rule-f5c7d80f98e77"></a> `Scheduler::get_aligned_effective_m_in_block`。MMA 组织 `UMMA_STEP_N` 取 `16`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/scheduler/gemm.cuh#L190)

<a id="rule-c26258a6b8cd6"></a> `SetOpAgent::namespace`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程布局 `ITEMS_PER_THREAD` 取 `ptx_plan::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/set_operations.h#L321)

<a id="rule-802245bda1f2f"></a> `SetOpAgent::namespace`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程数 `BLOCK_THREADS` 取 `ptx_plan::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/set_operations.h#L322)

<a id="rule-009c2a3971e69"></a> `SharedMem`。分支 `编译分支 GRP_LOAD_V`。屏障 `nbOtherBarriers` 取 `nbVBuffers * gemm1NbWarpGrps + gemm1NbWarpGrps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L388)

<a id="rule-755233a04ca60"></a> `SharedStorage`。块配置 `kAccumBlockN` 取 `2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L211)

<a id="rule-da07a5dff4804"></a> `SharedStorage`。块配置 `kAccumBlockN` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L211)

<a id="rule-c1e22fa8ebb27"></a> `SharedStorage`。块配置 `kAccumBlockN` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L211)

<a id="rule-b3e65e5a9cc85"></a> `SharedStorage`。块配置 `kBlockM` 取 `WarpShape::kM / kThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L214)

<a id="rule-fcc425d21c92b"></a> `SharedStorage`。块配置 `kBlockM` 取 `WarpShape::kM / kThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L214)

<a id="rule-9f286cc8e2569"></a> `SharedStorage`。块配置 `kBlockM` 取 `WarpShape::kM / kThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L214)

<a id="rule-5e5e6c6c95912"></a> `SharedStorage`。线程数 `kThreadsM` 取 `8`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L212)

<a id="rule-2f3c06c7c4633"></a> `SharedStorage`。线程数 `kThreadsM` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L212)

<a id="rule-afdd470be0003"></a> `SharedStorage`。线程数 `kThreadsM` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L212)

<a id="rule-ec6445215811f"></a> `SharedStorage`。线程数 `kThreadsN` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L213)

<a id="rule-6da3d53d24c7f"></a> `SharedStorage`。线程数 `kThreadsN` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L213)

<a id="rule-13efebce7efea"></a> `SharedStorage`。线程数 `kThreadsN` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L213)

<a id="rule-e0b08f57fcec0"></a> `SharedStorageAfterMM0`。分支 `编译分支 HAS_PYTORCH，条件分支 (kSupportsDropout && p.use_dropout)`。线程布局 `thread_i` 取 `thread_id() / threads_per_row`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L942)

<a id="rule-66575217ebf7f"></a> `SharedStorageAfterMM0`。分支 `编译分支 HAS_PYTORCH，条件分支 (kSupportsDropout && p.use_dropout)`。线程布局 `thread_i` 取 `thread_id() / threads_per_row`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L942)

<a id="rule-57f6352678c66"></a> `SharedStorageAfterMM0`。分支 `编译分支 HAS_PYTORCH，条件分支 (kSupportsDropout && p.use_dropout)`。线程数 `num_threads` 取 `blockDim.x * blockDim.y * blockDim.z`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L936)

<a id="rule-4772e297a87e6"></a> `SharedStorageAfterMM0`。分支 `编译分支 HAS_PYTORCH，条件分支 (kSupportsDropout && p.use_dropout)`。线程数 `num_threads` 取 `blockDim.x * blockDim.y * blockDim.z`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L936)

<a id="rule-470249782b38b"></a> `SharedStorageNoPrologue::computeDelta`。流水模式 `kPipelineStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L2472)

<a id="rule-826e74196c0c5"></a> `SharedStorageNoPrologue::computeDelta`。流水模式 `kPipelineStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L2472)

<a id="rule-57f336ab4008d"></a> `SharedStorageNoPrologue::computeDelta`。线程数 `kNumThreadsPerLine` 取 `kNumThreads / kBlockSizeI`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L2451)

<a id="rule-a62cf3036eb74"></a> `SharedStorageNoPrologue::computeDelta`。线程数 `kNumThreadsPerLine` 取 `kNumThreads / kBlockSizeI`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L2451)

<a id="rule-889418048f24d"></a> `SharedStorageNoPrologue::processBlockIJ`。分支 `条件分支 (kApplyDropout)`。块配置 `kQueriesPerBlock` 取 `kBlockSizeI`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L1690)

<a id="rule-a37a0416f2edc"></a> `SharedStorageNoPrologue::processBlockIJ`。分支 `条件分支 (kApplyDropout)`。块配置 `kQueriesPerBlock` 取 `kBlockSizeI`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L1690)

<a id="rule-3f38907fa652a"></a> `SharedStorageNoPrologue::processBlockIJ`。分支 `条件分支 (kApplyDropout)`。线程布局 `thread_i` 取 `thread_id / threads_per_row`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L1696)

<a id="rule-2ae11b88048db"></a> `SharedStorageNoPrologue::processBlockIJ`。分支 `条件分支 (kApplyDropout)`。线程布局 `thread_i` 取 `thread_id / threads_per_row`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L1696)

<a id="rule-dd7238b313110"></a> `SharedStorageNoPrologue::zfillGradKV`。线程数 `kThreadsPerKey` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L1408)

<a id="rule-450e92be00ab7"></a> `SharedStorageNoPrologue::zfillGradKV`。线程数 `kThreadsPerKey` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L1408)

<a id="rule-6b9e8a9b348c7"></a> `SharedStorageSimple`。缩放项 `scaleState` 取 `!std::is_same_v<state_scale_t, void>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L63)

<a id="rule-a43cea129ad13"></a> `SharedStorageVertical`。缩放项 `scaleState` 取 `!std::is_same_v<state_scale_t, void>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L312)

<a id="rule-ac69ca179c122"></a> `SigmoidBiasPreprocess`。块配置 `kSupportsBlockPerToken` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L206)

<a id="rule-9bee8bc1c1948"></a> `SigmoidPreprocess`。块配置 `kSupportsBlockPerToken` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L164)

<a id="rule-6700f794227c3"></a> `Sm100TmaWarpSpecializedAdapter`。数量 `NumAccumulatorMtxs` 取 `Sm100EpilogueOpNumAccumulatorMtxs<EpilogueOp>::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/detail.hpp#L569)

<a id="rule-912ee302d7b9b"></a> `Sm100TmaWarpSpecializedAdapter`。数量 `NumAccumulatorMtxs` 取 `Sm100EpilogueOpNumAccumulatorMtxs<EpilogueOp>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/detail.hpp#L573)

<a id="rule-18726f63a61ee"></a> `Sm100TmaWarpSpecializedAdapter`。数量 `NumAccumulatorMtxs` 取 `Sm100EpilogueOpNumAccumulatorMtxs<EpilogueOp>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/detail.hpp#L501)

<a id="rule-c5677e0d86bb7"></a> `Sm100TmaWarpSpecializedAdapter`。数量 `NumAccumulatorMtxs` 取 `Sm100EpilogueOpNumAccumulatorMtxs<EpilogueOp>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/detail.hpp#L569)

<a id="rule-ff0922610810d"></a> `Sm100TmaWarpSpecializedAdapter`。数量 `NumAccumulatorMtxs` 取 `Sm100EpilogueOpNumAccumulatorMtxs<EpilogueOp>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/detail.hpp#L569)

<a id="rule-aaadaf11c4246"></a> `Sm100TmaWarpSpecializedAdapter`。数量 `NumAccumulatorMtxs` 取 `Sm100EpilogueOpNumAccumulatorMtxs<EpilogueOp>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/detail.hpp#L538)

<a id="rule-2c92e5a7b13fc"></a> `SoftmaxPostprocess`。块配置 `kSupportsBlockPerToken` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L316)

<a id="rule-6d132be41565c"></a> `SoftmaxPreprocess`。块配置 `kSupportsBlockPerToken` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L89)

<a id="rule-1c64e232aa04a"></a> `StateReductionKernelTraits`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。warp 数 `NUM_WARPS` 取 `NUM_THREADS / 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L509)

<a id="rule-3be1f24b564e6"></a> `StateReductionKernelTraits`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。流水级数 `NUM_SMEM_STAGES` 取 `NUM_SMEM_STAGES_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L507)

<a id="rule-4ac2b37042f2c"></a> `StateReductionKernelTraits`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。线程数 `NUM_THREADS` 取 `NUM_THREADS_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L508)

<a id="rule-41e830eedc10a"></a> `StorageContainerCalculator`。类型 `kContainerTypeNumLogicalElements` 取 `kContainerTypeNumBits / sizeof_bits<Element>::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L67)

<a id="rule-fb309cc863bc7"></a> `StorageContainerCalculator`。类型 `kContainerTypeNumLogicalElements` 取 `kContainerTypeNumBits / sizeof_bits<Element>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L67)

<a id="rule-3af5439c64819"></a> `StorageContainerCalculator`。类型 `kContainerTypeNumLogicalElements` 取 `kContainerTypeNumBits / sizeof_bits<Element>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L67)

<a id="rule-d9c60f4fa0e65"></a> `StoreInternal`。线程数 `WARP_THREADS` 取 `detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_store.cuh#L929)

<a id="rule-f3d7da66f0cff"></a> `StoreInternal`。线程数 `WARP_THREADS` 取 `detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_store.cuh#L1009)

<a id="rule-552b12032b374"></a> `StrideSupport`。步幅 `Strided` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L1192)

<a id="rule-4c679883fba4f"></a> `StrideSupport`。步幅 `Strided` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L1046)

<a id="rule-897eb6103e8c3"></a> `StrideSupport`。步幅 `Strided` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1302)

<a id="rule-ea1b7872f0baa"></a> `StrideSupport`。步幅 `Strided` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1387)

<a id="rule-56e93aa23ff48"></a> `StrideSupport`。步幅 `Strided` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1387)

<a id="rule-a318ba0705d3d"></a> `StrideSupport`。步幅 `Strided` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1411)

<a id="rule-b8b9ed1c59495"></a> `StructuredSparseCompressorUtility`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L82)

<a id="rule-13db7a94e24ae"></a> `StructuredSparseCompressorUtility`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L82)

<a id="rule-11b52f9320e3f"></a> `StructuredSparseCompressorUtility`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L81)

<a id="rule-51a041607ab0b"></a> `StructuredSparseCompressorUtility`。MMA 组织 `LogicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(LogicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L85)

<a id="rule-382d330edf905"></a> `StructuredSparseCompressorUtility`。MMA 组织 `LogicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(LogicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L85)

<a id="rule-c54079a36435f"></a> `StructuredSparseCompressorUtility`。MMA 组织 `LogicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(LogicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L84)

<a id="rule-83b8264d49424"></a> `StructuredSparseCompressorUtility`。MMA 组织 `PhysicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(PhysicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L86)

<a id="rule-58984ac737be3"></a> `StructuredSparseCompressorUtility`。MMA 组织 `PhysicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(PhysicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L86)

<a id="rule-562a3c644e278"></a> `StructuredSparseCompressorUtility`。MMA 组织 `PhysicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(PhysicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L85)

<a id="rule-3c0f0ec2912fb"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorAAlignmentK` 取 `typename SparseConfig::TensorAAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L91)

<a id="rule-509ee42221449"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorAAlignmentK` 取 `typename SparseConfig::TensorAAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L91)

<a id="rule-a051c090d380a"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorAAlignmentK` 取 `typename SparseConfig::TensorAAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L90)

<a id="rule-0cabe82e7639d"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorAAlignmentM` 取 `typename SparseConfig::TensorAAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L92)

<a id="rule-793350eeab21e"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorAAlignmentM` 取 `typename SparseConfig::TensorAAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L92)

<a id="rule-ff3274455b2a2"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorAAlignmentM` 取 `typename SparseConfig::TensorAAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L91)

<a id="rule-6c39e0167e0ee"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L90)

<a id="rule-0950e1ba3b44d"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L90)

<a id="rule-707f4a7d49002"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L89)

<a id="rule-277f3ea34818e"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L89)

<a id="rule-7e0dfc98fcfe7"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L89)

<a id="rule-b7f566f0de079"></a> `StructuredSparseCompressorUtility`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L88)

<a id="rule-051ce0f9d009e"></a> `SumNormalizePostprocess`。块配置 `kSupportsBlockPerToken` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L352)

<a id="rule-b56a7a46340e2"></a> `SumOp`。尺寸 `TILE_SIZE` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/seq_chunk_cumsum.cuh#L88)

<a id="rule-0ccc418559db3"></a> `SwigluStepAdaptor`。缩放项 `use_per_expert_act_scale` 取 `false`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2973)

<a id="rule-6352170b54389"></a> `SymmDeviceMemory.__init__`。对齐要求 `self.SIGNAL_PAD_ALIGNMENT` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L958)

<a id="rule-01ee04b6f95c7"></a> `SymmDeviceMemory.lamport_initialize`。数量 `num_elements` 取 `(self.allocation_size - self.SIGNAL_PAD_SIZE) // dsize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L1321)

<a id="rule-6ab3d14fcabcf"></a> `SymmOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp or self.tile_description.math_instruction.opcode_class == OpcodeClass.WmmaTensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/symm_operation.py#L131)

<a id="rule-094a03c8dbec7"></a> `SymmOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp or self.tile_description.math_instruction.opcode_class == OpcodeClass.WmmaTensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/symm_operation.py#L131)

<a id="rule-467327fe12b9f"></a> `SyncManager`。线程布局 `ThreadCount` 取 `ThreadCount_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/barrier.h#L337)

<a id="rule-9c73fa1bb955e"></a> `SyncManager`。线程布局 `ThreadCount` 取 `ThreadCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/barrier.h#L335)

<a id="rule-a553ae3c5c8f0"></a> `SyncManager`。线程布局 `ThreadCount` 取 `ThreadCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L335)

<a id="rule-18d6d2cd2d80b"></a> `TempStorage`。tile 配置 `ITEMS_PER_TILE` 取 `Policy::ITEMS_PER_TILE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L114)

<a id="rule-a2302c601f244"></a> `TempStorage`。tile 配置 `items_in_tile` 取 `(::cuda::std::min) (static_cast<int>(keys_count - tile_base), int{ITEMS_PER_TILE})`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L159)

<a id="rule-c97f464940107"></a> `TempStorage`。线程布局 `ITEMS_PER_THREAD` 取 `Policy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L113)

<a id="rule-a20f258c7ba69"></a> `TempStorage`。线程数 `BLOCK_THREADS` 取 `Policy::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L112)

<a id="rule-12bc802d67904"></a> `TemperatureOp.__call__`。缩放项 `scaled_logits` 取 `tensor.data / temperature`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/logits_processor/operators.py#L67)

<a id="rule-8beef2e731ca0"></a> `TestChunkScanCombinedVarlen.test_precomputed_seq_chunk_cumsum_with_tile_state`。tile 配置 `tile_state` 取 `torch.empty(tile_state_bytes, dtype=torch.uint8, device='cuda') if tile_state_bytes > 0 else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_chunk_scan_combined.py#L1203)

<a id="rule-62449faa10c01"></a> `TestFunctionalPlaceholders`。数量 `NUM_SAMPLES` 取 `10000`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_bitwise.cu#L39)

<a id="rule-a5fc17fd848b1"></a> `TestLogitsPipeCompilation.test_probs_min_p_sample_freq`。缩放项 `scaled_p` 取 `p * top_probs`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L358)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
