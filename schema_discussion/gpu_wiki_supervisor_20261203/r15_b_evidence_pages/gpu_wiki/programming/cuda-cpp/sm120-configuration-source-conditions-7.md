# SM120 · 内核配置如何取值（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9f5637114e5d9"></a> `::sparse_mla_decode_dsv4_kernel`。缩放项 `SCALE_BYTES_PER_TOKEN` 取 `KV::SCALE_BYTES_PER_TOKEN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L147)

<a id="rule-90f568d0578b0"></a> `::sparse_mla_decode_dsv4_kernel`。分支 `条件分支 (idx_raw >= 0)`。块配置 `block_idx_g` 取 `idx / section_pbs`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L274)

<a id="rule-51bfe4669f9c6"></a> `::sparse_mla_decode_dsv4_merge_kernel`。线程布局 `VECS_PER_THREAD` 取 `DIMS_PER_THREAD / 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/decode_dsv4_kernel.cuh#L806)

<a id="rule-5a57477f7e8ed"></a> `::sparse_mla_prefill_kernel`。tile 配置 `h_tile` 取 `blockIdx.x % REPLICATE_H`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L105)

<a id="rule-53ead5c1a6c6a"></a> `::sparse_mla_prefill_kernel`。warp 配置 `warp_rank` 取 `threadIdx.x / 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L113)

<a id="rule-1320fa3249fa6"></a> `::sparse_mla_prefill_kernel`。块配置 `page_block_size` 取 `PAGE_BLOCK_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L87)

<a id="rule-31954bf1b56ee"></a> `::sparse_mla_prefill_kernel`。分支 `条件分支 (wy == 2)，前项的 else 分支`。warp 配置 `mwarp` 取 `warp_rank`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L165)

<a id="rule-726c41e5c7d30"></a> `::sparse_mla_prefill_kernel`。分支 `条件分支 (wy == 2)，前项的 else 分支`。步幅 `BF16_STAGING_STRIDE` 取 `D_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L569)

<a id="rule-9fb17b4f043b4"></a> `::sparse_mla_prefill_kernel`。分支 `条件分支 (wy == 2)，前项的 else 分支`。步幅 `h_stride` 取 `D_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L594)

<a id="rule-4f6af81e8a306"></a> `::sparse_mla_prefill_kernel`。分支 `条件分支 (wy == 2)，前项的 else 分支`。步幅 `token_stride` 取 `(size_t)NUM_HEADS * D_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/prefill_kernel.cuh#L595)

<a id="rule-62ba59e35e986"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L252)

<a id="rule-7edaa46904935"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L252)

<a id="rule-3578d30c407c7"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L253)

<a id="rule-736eabe3abc13"></a> `::to_underlying_arguments`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L310)

<a id="rule-59a72816d9c67"></a> `::to_underlying_arguments`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L260)

<a id="rule-722e520c7468a"></a> `::to_underlying_arguments`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L310)

<a id="rule-9e2d47b855fe3"></a> `::to_underlying_arguments`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L310)

<a id="rule-d35fbbfd74657"></a> `::to_underlying_arguments`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L310)

<a id="rule-e1301f7bf42d0"></a> `BlockScaledConfig`。MMA 组织 `MMA_NSF` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L40)

<a id="rule-d1d67c0935901"></a> `Chunk`。分支 `编译分支 IS_MLA`。warp 数 `multiBlockMathWarps` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L267)

<a id="rule-57380da5ff46c"></a> `Chunk`。分支 `编译分支 IS_MLA`。warp 数 `nbComputeWarpsB` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L262)

<a id="rule-f604c84a4e565"></a> `Chunk`。分支 `编译分支 IS_MLA`。warp 数 `nbMathWarpsA` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L261)

<a id="rule-fee6cf917ae0f"></a> `Chunk`。分支 `编译分支 IS_MLA`。warp 数 `nbMathWarpsB` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L264)

<a id="rule-5b516c0e504ec"></a> `Chunk`。分支 `编译分支 IS_MLA`。块配置 `nbMultiBlockBufs` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L266)

<a id="rule-830c29378e4ab"></a> `CollectiveBuilder`。MMA 组织 `MMA_NSF` 取 `size<2>(typename TiledMma::AtomShape_MNK{}) / SFVectorSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L142)

<a id="rule-56af6bdeb0fce"></a> `CollectiveBuilder`。MMA 组织 `MMA_NSF` 取 `size<2>(typename TiledMma::AtomShape_MNK{}) / SFVectorSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L148)

<a id="rule-f95b5d7a71615"></a> `CollectiveBuilder`。MMA 组织 `MMA_NSF` 取 `size<2>(typename TiledMma::AtomShape_MNK{}) / SFVectorSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L142)

<a id="rule-cd2335fae626f"></a> `CollectiveBuilder`。MMA 组织 `MMA_NSF` 取 `size<2>(typename TiledMma::AtomShape_MNK{}) / SFVectorSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L142)

<a id="rule-a0b54a9f9113b"></a> `CollectiveBuilder`。MMA 组织 `MMA_NSF` 取 `size<2>(typename TiledMma::AtomShape_MNK{}) / SFVectorSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L142)

<a id="rule-ab897a1ed7434"></a> `CollectiveBuilder`。MMA 组织 `MMA_NSF` 取 `size<2>(typename TiledMma::AtomShape_MNK{}) / SFVectorSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L219)

<a id="rule-30c34c1674887"></a> `CollectiveBuilder`。MMA 组织 `MMA_NSF` 取 `size<2>(typename TiledMma::AtomShape_MNK{}) / SFVectorSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L219)

<a id="rule-15b6382e15125"></a> `CollectiveBuilder`。MMA 组织 `MMA_NSF` 取 `size<2>(typename TiledMma::AtomShape_MNK{}) / SFVectorSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L219)

<a id="rule-ff17c4a095664"></a> `CollectiveBuilder`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L223)

<a id="rule-0e2fd08a6ba58"></a> `CollectiveBuilder`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L232)

<a id="rule-d7b9aefba867b"></a> `CollectiveBuilder`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L228)

<a id="rule-4d7e86518be91"></a> `CollectiveBuilder`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L225)

<a id="rule-e34c292ede856"></a> `CollectiveBuilder`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L228)

<a id="rule-702fb95ce9985"></a> `CollectiveBuilder`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<cute::remove_pointer_t<StrideA>, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L218)

<a id="rule-b7b170ede8ce8"></a> `CollectiveBuilder`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<cute::remove_pointer_t<StrideA>, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L218)

<a id="rule-d079fb409b282"></a> `CollectiveBuilder`。坐标布局 `Use2x4AtomLayout` 取 `cute::is_base_of_v<KernelScheduleAcc2x4Sm120, BuilderScheduleTag>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L208)

<a id="rule-12482d09ee6b7"></a> `CollectiveBuilder`。坐标布局 `Use2x4AtomLayout` 取 `cute::is_base_of_v<KernelScheduleAcc2x4Sm120, BuilderScheduleTag>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L208)

<a id="rule-372cc875488d6"></a> `CollectiveBuilder`。坐标布局 `Use2x4AtomLayout` 取 `cute::is_base_of_v<KernelScheduleAcc2x4Sm120, BuilderScheduleTag>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L208)

<a id="rule-af84d6c413c89"></a> `CollectiveBuilder`。流水模式 `PipelineStagesA` 取 `get<0>(PipelineStages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L309)

<a id="rule-6354f43537959"></a> `CollectiveBuilder`。流水模式 `PipelineStagesA` 取 `get<0>(PipelineStages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L309)

<a id="rule-2975ae590a713"></a> `CollectiveBuilder`。流水模式 `PipelineStagesA` 取 `get<0>(PipelineStages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L309)

<a id="rule-81cb2ab1da4e9"></a> `CollectiveBuilder`。流水模式 `PipelineStagesA` 取 `get<0>(PipelineStages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L224)

<a id="rule-74856157e2990"></a> `CollectiveBuilder`。流水模式 `PipelineStagesA` 取 `get<0>(PipelineStages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L224)

<a id="rule-2fbb6e2401c24"></a> `CollectiveBuilder`。流水模式 `PipelineStagesB` 取 `get<1>(PipelineStages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L310)

<a id="rule-9f769592ed50b"></a> `CollectiveBuilder`。流水模式 `PipelineStagesB` 取 `get<1>(PipelineStages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L310)

<a id="rule-5d796c5a548aa"></a> `CollectiveBuilder`。流水模式 `PipelineStagesB` 取 `get<1>(PipelineStages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L310)

<a id="rule-c9c6ba0f3baa7"></a> `CollectiveBuilder`。流水模式 `PipelineStagesB` 取 `get<1>(PipelineStages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L225)

<a id="rule-30e182d88dff3"></a> `CollectiveBuilder`。流水模式 `PipelineStagesB` 取 `get<1>(PipelineStages)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L225)

<a id="rule-61674cc0873bc"></a> `CollectiveBuilder`。流水模式 `PipelineStagesE` 取 `PipelineStagesA == PipelineStagesB ? PipelineStagesA : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L314)

<a id="rule-964a74541ffbd"></a> `CollectiveBuilder`。流水模式 `PipelineStagesE` 取 `PipelineStagesA == PipelineStagesB ? PipelineStagesA : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L314)

<a id="rule-6bd081e52c865"></a> `CollectiveBuilder`。流水模式 `PipelineStagesE` 取 `PipelineStagesA == PipelineStagesB ? PipelineStagesA : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L314)

<a id="rule-9c3403649a957"></a> `CollectiveBuilder`。流水模式 `PipelineStagesE` 取 `PipelineStagesA == PipelineStagesB ? PipelineStagesA : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L229)

<a id="rule-7c9082b6c84bd"></a> `CollectiveBuilder`。流水模式 `PipelineStagesE` 取 `PipelineStagesA == PipelineStagesB ? PipelineStagesA : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L229)

<a id="rule-99588fab66183"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L135)

<a id="rule-c4758b1f9bfc0"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L316)

<a id="rule-bd0095eb90627"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L316)

<a id="rule-903b541843def"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L316)

<a id="rule-71cfd8f9868a5"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L217)

<a id="rule-a3a6458ad1381"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L217)

<a id="rule-6907e84f0f408"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L133)

<a id="rule-f8f6d138f0325"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L135)

<a id="rule-10612b2ce71cf"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L220)

<a id="rule-e00573828c0d5"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L220)

<a id="rule-de242301d6994"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L231)

<a id="rule-32ddb06bf6c5d"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L240)

<a id="rule-3837300f0bb40"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L215)

<a id="rule-86160b8fabcaf"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L233)

<a id="rule-010efd671f9f8"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L215)

<a id="rule-eca6375c329a0"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `BuilderScheduleTag::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L136)

<a id="rule-30ca44caf7e4a"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `size<1,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L197)

<a id="rule-592a009dd0590"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `size<1,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L197)

<a id="rule-3d6a48fb985a6"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityM` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L195)

<a id="rule-da8ad521218ce"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityM` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L195)

<a id="rule-bc1f82f60ecea"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityN` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L196)

<a id="rule-95d425f7f26ea"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityN` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L196)

<a id="rule-7e2cd610bc7dc"></a> `CollectiveEpilogueFwd`。warp 数 `kNWarps` 取 `Ktraits::kNWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L73)

<a id="rule-f6a54bfe3689c"></a> `CollectiveEpilogueFwd`。块配置 `kBlockM` 取 `Ktraits::kBlockM`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L67)

<a id="rule-71f94cca2b074"></a> `CollectiveEpilogueFwd`。块配置 `kBlockN` 取 `Ktraits::kBlockN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L68)

<a id="rule-66dec4fbc945a"></a> `CollectiveEpilogueFwd`。块配置 `kStoreBlockM` 取 `Ktraits::kStoreBlockM`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L70)

<a id="rule-f6515247240ee"></a> `CollectiveEpilogueFwd`。线程数 `NumMmaThreads` 取 `kNThreads - cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L75)

<a id="rule-a107058793dd9"></a> `CollectiveEpilogueFwd`。线程数 `kGmemThreadsPerRow` 取 `kHeadDim / kGmemElemsPerLoad`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L82)

<a id="rule-c1161323a3206"></a> `CollectiveEpilogueFwd`。线程数 `kNThreads` 取 `kNWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L74)

<a id="rule-7e5081782c9c5"></a> `CollectiveEpilogueFwd::mma_store`。线程数 `NumMmaThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L138)

<a id="rule-d600db2904f80"></a> `CollectiveEpilogueFwd::tma_store`。块配置 `StoreTilesPerMBlock` 取 `kBlockM / kStoreBlockM`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L167)

<a id="rule-8c0257b085628"></a> `CollectiveMainloopFwd`。块配置 `BlockMean` 取 `Ktraits::BlockMean`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L48)

<a id="rule-47d7145525bf2"></a> `CollectiveMainloopFwd`。流水级数 `kStages` 取 `Ktraits::kStages`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L46)

<a id="rule-c64ffe3697d62"></a> `CollectiveMainloopFwd`。线程数 `NumMmaThreads` 取 `size(TiledMmaQK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L117)

<a id="rule-0c34ae9ebaf94"></a> `CollectiveMainloopFwd::get_n_block_max`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L234)

<a id="rule-c539944cc6223"></a> `CollectiveMainloopFwd::get_n_block_max`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L235)

<a id="rule-4d63249cf63f2"></a> `CollectiveMainloopFwd::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L385)

<a id="rule-856669539d851"></a> `CollectiveMainloopFwd::load`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L362)

<a id="rule-6a406b9071ac7"></a> `CollectiveMainloopFwd::load`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L363)

<a id="rule-db025662e2c86"></a> `CollectiveMainloopFwd::mma`。块配置 `kBlockK` 取 `get<2>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L524)

<a id="rule-dd5605d1ffa22"></a> `CollectiveMainloopFwd::mma`。块配置 `kBlockMPerWG` 取 `Ktraits::kBlockMPerWG`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L525)

<a id="rule-c41e64cf20772"></a> `CollectiveMainloopFwd::mma`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L522)

<a id="rule-3e2557c50c336"></a> `CollectiveMainloopFwd::mma`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L523)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
