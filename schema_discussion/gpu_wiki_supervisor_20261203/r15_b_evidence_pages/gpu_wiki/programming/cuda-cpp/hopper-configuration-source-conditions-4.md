# HOPPER · 内核配置如何取值（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a39bdb120d64c"></a> `::compute_stage_count_or_override_prefetch`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L55)

<a id="rule-a6a8be356f192"></a> `::compute_stage_count_or_override_prefetch`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L55)

<a id="rule-42d56dcad401a"></a> `::convert_layout_acc_Aregs`。分支 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)，前项的 else 分支`。几何形状 `mma_shape_K` 取 `get<2>(typename MMA_Traits::Shape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L183)

<a id="rule-9f6e581865a8b"></a> `::do_activation`。线程数 `threads` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/activation_kernel.cuh#L209)

<a id="rule-5c649197bbcdd"></a> `::gemm`。分支 `条件分支 (M_slice >= 0)`。MMA 组织 `MMA_M` 取 `decltype(size<1>(tCrC))::value`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L258)

<a id="rule-37a0957503f83"></a> `::gett_mainloop`。块配置 `kBlockK` 取 `cute::get<2>(typename MainloopParams::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L207)

<a id="rule-d622b6b972ad3"></a> `::gett_mainloop`。块配置 `kBlockK` 取 `cute::get<2>(typename MainloopParams::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L207)

<a id="rule-e86d8c635dc94"></a> `::gett_mainloop`。缩放项 `ScaleGranularityM` 取 `M / cute::size<0>(mainloop_params.ScaleA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L222)

<a id="rule-e06c80f416505"></a> `::gett_mainloop`。缩放项 `ScaleGranularityN` 取 `N / cute::size<0>(mainloop_params.ScaleB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L223)

<a id="rule-343b7901566dd"></a> `::initialize`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。缩放项 `scale_k` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L522)

<a id="rule-d7adb1e26d50d"></a> `::initialize`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleGranularityM` 取 `GroupScaleConfig::ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L399)

<a id="rule-6ba7fcfb9a913"></a> `::initialize`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleGranularityN` 取 `GroupScaleConfig::ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L400)

<a id="rule-f3fc40d70e25b"></a> `::load_cos_sin_packgqa`。线程布局 `NumPtrPerThread` 取 `cute::ceil_div(CUTE_STATIC_V(cute::size<1>(tRrCos)), kGmemThreadsPerRow)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L231)

<a id="rule-de03222478143"></a> `::load_kv`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。MMA 组织 `NUM_MMA_D_CKV` 取 `KTraits::NUM_MMA_D_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L283)

<a id="rule-7283443013cb6"></a> `::load_kv`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。MMA 组织 `NUM_MMA_D_KPE` 取 `KTraits::NUM_MMA_D_KPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L284)

<a id="rule-d6160f88a9d96"></a> `::load_kv`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。步幅 `UPCAST_STRIDE_CKV` 取 `KTraits::UPCAST_STRIDE_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L281)

<a id="rule-30ccd1087239f"></a> `::load_kv`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。步幅 `UPCAST_STRIDE_KPE` 取 `KTraits::UPCAST_STRIDE_KPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L282)

<a id="rule-d5138605e6f12"></a> `::load_q`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。MMA 组织 `NUM_MMA_D_CKV` 取 `KTraits::NUM_MMA_D_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L197)

<a id="rule-760451766b5cc"></a> `::load_q`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。MMA 组织 `NUM_MMA_D_KPE` 取 `KTraits::NUM_MMA_D_KPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L198)

<a id="rule-6bfe60bb0e2c8"></a> `::load_q`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。步幅 `UPCAST_STRIDE_Q_NOPE` 取 `KTraits::UPCAST_STRIDE_Q_NOPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L195)

<a id="rule-df99ca0e604a7"></a> `::load_q`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。步幅 `UPCAST_STRIDE_Q_PE` 取 `KTraits::UPCAST_STRIDE_Q_PE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L196)

<a id="rule-af1f7d00dce1e"></a> `::logits_mask_`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L529)

<a id="rule-0f526d7b60dcf"></a> `::main`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。流水模式 `PipelineStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L426)

<a id="rule-1e7915e341f24"></a> `::main`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。流水模式 `PipelineStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L426)

<a id="rule-158459fee3993"></a> `::main`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。流水模式 `PipelineStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L426)

<a id="rule-a90794da871ec"></a> `::mma_f16`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_MAINLOOP_MMA_CUH_`。线程数 `NUM_MMA_THREADS` 取 `Ktraits::NUM_MMA_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop_mma.cuh#L36)

<a id="rule-0a68350a1408c"></a> `::mma_fp8`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_MAINLOOP_MMA_CUH_`。线程数 `NUM_MMA_THREADS` 取 `Ktraits::NUM_MMA_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_mma.cuh#L34)

<a id="rule-b9f9cc1b6e514"></a> `::named_barrier_arrive`。屏障 `ReservedNamedBarrierCount` 取 `static_cast<uint32_t>(cutlass::arch::ReservedNamedBarriers::FirstUserBarrier)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/named_barrier.hpp#L33)

<a id="rule-bcf4ece57a642"></a> `::named_barrier_sync`。屏障 `ReservedNamedBarrierCount` 取 `static_cast<uint32_t>(cutlass::arch::ReservedNamedBarriers::FirstUserBarrier)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/named_barrier.hpp#L18)

<a id="rule-444d1b96bc95d"></a> `::prepare_varlen_num_blocks_kernel`。batch 维 `kNumBatchPerWarp` 取 `cutlass::NumThreadsPerWarp - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_prepare_scheduler.cu#L60)

<a id="rule-82c62ef64eec6"></a> `::prepare_varlen_num_blocks_kernel`。块配置 `BLOCK_DIM_X` 取 `NumWarps * 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_prepare_scheduler.cu#L62)

<a id="rule-5523af4182a73"></a> `::prepare_varlen_num_blocks_kernel`。线程布局 `ITEMS_PER_THREAD` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_prepare_scheduler.cu#L63)

<a id="rule-485225323d640"></a> `::repack_fp8_kv_to_bf16`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L364)

<a id="rule-7c1a0aa8efc27"></a> `::run`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleGranularityM` 取 `GroupScaleConfig::ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L713)

<a id="rule-42b71e806a42a"></a> `::run`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleGranularityN` 取 `GroupScaleConfig::ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L714)

<a id="rule-f07c012e6e937"></a> `::run`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleMsPerTile` 取 `GroupScaleConfig::ScaleMsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L715)

<a id="rule-0333eaa7a45d8"></a> `::run`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleNsPerTile` 取 `GroupScaleConfig::ScaleNsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L716)

<a id="rule-c8935f93cbc86"></a> `::verify`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)，条件分支 (M == 0)，前项的 else 分支`。缩放项 `scale_k` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L633)

<a id="rule-47a81f76acd5e"></a> `::verify`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleGranularityM` 取 `get<0>(TileShape_{}) / ScaleMsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L581)

<a id="rule-b2438d3607202"></a> `::verify`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleGranularityN` 取 `get<1>(TileShape_{}) / ScaleNsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L582)

<a id="rule-13f2474eff3c5"></a> `::write_o`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。MMA 组织 `NUM_MMA_D_CKV` 取 `KTraits::NUM_MMA_D_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L635)

<a id="rule-5e5e35458ed8f"></a> `::write_o`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。步幅 `UPCAST_STRIDE_FINAL_O` 取 `KTraits::UPCAST_STRIDE_FINAL_O`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L637)

<a id="rule-464094ae5e2d7"></a> `::write_p_rmem_smem`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L599)

<a id="rule-36df1d0e59d62"></a> `::write_tiled`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_`。尺寸 `qo_tile_size` 取 `get<0>(tile_shape_O)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L41)

<a id="rule-5c63a374cf977"></a> `AttentionKernelTraits`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_KERNEL_TRAITS_CUH_`。warp 数 `NUM_WARPS` 取 `((CTA_Q / 64) + 1) * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L62)

<a id="rule-7ff2ea88e2a46"></a> `AttentionKernelTraits`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_KERNEL_TRAITS_CUH_`。流水级数 `NUM_STAGES` 取 `NUM_STAGES_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L72)

<a id="rule-a6b703109f0ea"></a> `AttentionKernelTraits`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_KERNEL_TRAITS_CUH_`。线程数 `NUM_MMA_THREADS` 取 `size(TiledMmaQK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L82)

<a id="rule-72692b255b229"></a> `AttentionKernelTraits`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_KERNEL_TRAITS_CUH_`。线程数 `NUM_THREADS` 取 `NUM_WARPS * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L63)

<a id="rule-3df0f2ce21bcc"></a> `CollectiveEpilogue`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_`。warp 数 `NUM_WARPS` 取 `Ktraits::NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L74)

<a id="rule-da31f83331b33"></a> `CollectiveEpilogue`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_`。线程数 `NUM_COPY_THREADS` 取 `cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L77)

<a id="rule-4ebec928aa5f8"></a> `CollectiveEpilogue`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_`。线程数 `NUM_MMA_THREADS` 取 `NUM_THREADS - NUM_COPY_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L78)

<a id="rule-b7c271fc5f4b1"></a> `CollectiveEpilogue`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_`。线程数 `NUM_THREADS_PER_ROW` 取 `HEAD_DIM_VO / VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L104)

<a id="rule-4164978c28c96"></a> `CollectiveEpilogue`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_`。线程数 `NUM_THREADS` 取 `NUM_WARPS * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L75)

<a id="rule-f03fd25c2f4d0"></a> `CollectiveEpilogue::store_zero`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_`。尺寸 `qo_tile_size` 取 `get<0>(TileShape_PDV{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L235)

<a id="rule-408c1621b6906"></a> `CollectiveEpilogueBwd`。D 的元素对齐 `SmemAlignmentdKV` 取 `ArchTag::kMinComputeCapability >= 90 ? cutlass::detail::alignment_for_swizzle(SmemLayoutdKV{}) : 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L82)

<a id="rule-ed616ab1bdd9c"></a> `CollectiveEpilogueBwd`。块配置 `kBlockKSmem` 取 `kHeadDim % 64 == 0 ? 64 : (kHeadDim % 32 == 0 ? 32 : 16)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L60)

<a id="rule-8cc338c909590"></a> `CollectiveEpilogueBwd`。线程数 `NumEpilogueThreads` 取 `NumEpilogueThreads_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L28)

<a id="rule-57a888d2ef1f6"></a> `CollectiveEpilogueBwd`。线程数 `kGmemThreadsPerRow` 取 `cutlass::gcd(kHeadDim / kGmemElemsPerLoad, NumEpilogueThreads)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L41)

<a id="rule-0028909a45555"></a> `CollectiveEpilogueBwd::store`。分支 `条件分支 (Use_TMA)，前项的 else 分支`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L228)

<a id="rule-e8c6fb7fc278e"></a> `CollectiveEpilogueBwd::store_zero`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L285)

<a id="rule-a299bc343dbb5"></a> `CollectiveEpilogueBwdGQA`。参与组或分组 `NumWarpGroups` 取 `NumEpilogueThreads / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L337)

<a id="rule-8792ca8f6e8e3"></a> `CollectiveEpilogueBwdGQA`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L334)

<a id="rule-32cbc250b753f"></a> `CollectiveEpilogueBwdGQA`。对齐要求 `SmemAlignment` 取 `kHeadDim % 64 == 0 ? 1024 : (kHeadDim % 32 == 0 ? 512 : 256)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L353)

<a id="rule-afc71f210f998"></a> `CollectiveEpilogueBwdGQA`。线程数 `NumEpilogueThreads` 取 `NumEpilogueThreads_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L328)

<a id="rule-37635fcb61faf"></a> `CollectiveEpilogueFwd`。块配置 `kBlockKGmem` 取 `(kBytePerRow % 128 == 0 ? 128 : (kBytePerRow % 64 == 0 ? 64 : 32)) / sizeof(Element)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L57)

<a id="rule-18b1fd586b4aa"></a> `CollectiveEpilogueFwd`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK_PV{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L43)

<a id="rule-2d25ec5bd7bce"></a> `CollectiveEpilogueFwd`。线程数 `NumEpilogueThreads` 取 `NumEpilogueThreads_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L32)

<a id="rule-f24f03de6335f"></a> `CollectiveEpilogueFwd`。线程数 `kGmemThreadsPerRow` 取 `kBlockKGmem / kGmemElemsPerStore`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L58)

<a id="rule-f3cefea610288"></a> `CollectiveEpilogueFwd::store_zero`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK_PV{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L416)

<a id="rule-2c121d3e25720"></a> `CollectiveMainloop`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_MAINLOOP_CUH_`。流水级数 `NUM_STAGES` 取 `Ktraits::NUM_STAGES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L36)

<a id="rule-84787c1ddb1da"></a> `CollectiveMainloop`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_MAINLOOP_CUH_`。线程数 `NUM_MMA_THREADS` 取 `Ktraits::NUM_MMA_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L37)

<a id="rule-aff9c377ddb78"></a> `CumsumKernel`。B 的元素对齐 `AlignmentBytes` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/reference/reference_ssd_cumsum.hpp#L70)

<a id="rule-ea698b5ac7030"></a> `CumsumKernel`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/reference/reference_ssd_cumsum.hpp#L67)

<a id="rule-3d327cf6de47e"></a> `CumsumKernel`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/reference/reference_ssd_cumsum.hpp#L66)

<a id="rule-1e1d83f321cd6"></a> `EpilogueGatherScatter`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L86)

<a id="rule-24224484bea3d"></a> `EpilogueGatherScatter`。对齐要求 `kOutputAlignment` 取 `ThreadEpilogueOp::kCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L86)

<a id="rule-e3125cee3f33b"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。A 的对齐常量 `AlignmentA` 取 `16 / sizeof(ElementA)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L278)

<a id="rule-6aa5798eff38f"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。A 的对齐常量 `AlignmentA` 取 `16 / sizeof(ElementA)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L278)

<a id="rule-87532f3072520"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。A 的对齐常量 `AlignmentA` 取 `16 / sizeof(ElementA)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L278)

<a id="rule-6dd54f57ad68b"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。B 的对齐常量 `AlignmentB` 取 `16 / sizeof(ElementB)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L279)

<a id="rule-b217af55446af"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。B 的对齐常量 `AlignmentB` 取 `16 / sizeof(ElementB)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L279)

<a id="rule-26f7d176a6ad3"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。B 的对齐常量 `AlignmentB` 取 `16 / sizeof(ElementB)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L279)

<a id="rule-6ac4b640a099c"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。C 的对齐常量 `AlignmentC` 取 `16 / sizeof(ElementC)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L280)

<a id="rule-02b0098effb3f"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。C 的对齐常量 `AlignmentC` 取 `16 / sizeof(ElementC)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L280)

<a id="rule-24df8bdc2c9a9"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。C 的对齐常量 `AlignmentC` 取 `16 / sizeof(ElementC)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L280)

<a id="rule-99430e9abc41d"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。D 的对齐常量 `AlignmentD` 取 `16 / sizeof(ElementD)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L281)

<a id="rule-730ef352bbc6c"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。D 的对齐常量 `AlignmentD` 取 `16 / sizeof(ElementD)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L281)

<a id="rule-0cb96abfe743f"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。D 的对齐常量 `AlignmentD` 取 `16 / sizeof(ElementD)`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L281)

<a id="rule-76b3261b6823d"></a> `FP8AttentionKernelTraits`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_`。warp 数 `NUM_WARPS` 取 `((CTA_Q / 64) + 1) * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L184)

<a id="rule-c83742a5904ed"></a> `FP8AttentionKernelTraits`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_`。流水级数 `NUM_STAGES` 取 `NUM_STAGES_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L195)

<a id="rule-5b3026db9eb04"></a> `FP8AttentionKernelTraits`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_`。线程数 `NUM_MMA_THREADS` 取 `size(TiledMmaQK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L208)

<a id="rule-0307621fad515"></a> `FP8AttentionKernelTraits`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_`。线程数 `NUM_PRODUCER_THREADS` 取 `cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L191)

<a id="rule-6a5985fbdfbb0"></a> `FP8AttentionKernelTraits`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_`。线程数 `NUM_THREADS` 取 `NUM_WARPS * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L185)

<a id="rule-6a8d0f10a7b3c"></a> `FP8CollectiveEpilogue`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_`。warp 数 `NUM_WARPS` 取 `Ktraits::NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L31)

<a id="rule-9c3537d3d88f7"></a> `FP8CollectiveEpilogue`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_`。线程数 `NUM_COPY_THREADS` 取 `cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L34)

<a id="rule-351d77ac3e3ad"></a> `FP8CollectiveEpilogue`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_`。线程数 `NUM_MMA_THREADS` 取 `NUM_THREADS - NUM_COPY_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L35)

<a id="rule-5395a25125530"></a> `FP8CollectiveEpilogue`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_`。线程数 `NUM_THREADS_PER_ROW` 取 `HEAD_DIM / VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L61)

<a id="rule-5ced93ac8254f"></a> `FP8CollectiveEpilogue`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_`。线程数 `NUM_THREADS` 取 `NUM_WARPS * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L32)

<a id="rule-90566298bf62c"></a> `FP8CollectiveEpilogue::store_zero`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_`。尺寸 `qo_tile_size` 取 `get<0>(TileShape_QKD{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L193)

<a id="rule-7b730a4dc8a42"></a> `FP8CollectiveMainloop`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_MAINLOOP_CUH_`。流水级数 `NUM_STAGES` 取 `Ktraits::NUM_STAGES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L35)

[返回HOPPER 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-c81fd6164)
