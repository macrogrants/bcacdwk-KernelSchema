# SM90 · 内核配置如何取值（14）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-15c7d3fba32aa"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L142)

<a id="rule-bb891115faa79"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L142)

<a id="rule-5c6813c6a86be"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L142)

<a id="rule-a385f9b3211d2"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L142)

<a id="rule-2102bf058f1dd"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L136)

<a id="rule-3dd552cfd7e66"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L134)

<a id="rule-cc66dc9c9edf3"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L136)

<a id="rule-9d76880b912c8"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L128)

<a id="rule-8be00248c823d"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L143)

<a id="rule-e39e9d5c9e761"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L143)

<a id="rule-9a14d69ae5d60"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L143)

<a id="rule-4ce37a53d3552"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L143)

<a id="rule-2145b4152936a"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L137)

<a id="rule-3c8f216eef7cc"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L135)

<a id="rule-10f6fd8ed1c50"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L137)

<a id="rule-9fffd9d566761"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L129)

<a id="rule-3b4451da6fc10"></a> `CollectiveMma`。缩放项 `ScalePromotionInterval` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L135)

<a id="rule-0069a4f339fe9"></a> `CollectiveMma`。缩放项 `ScalePromotionInterval` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L135)

<a id="rule-681fb1d2b1fcd"></a> `CollectiveMma`。缩放项 `ScalePromotionInterval` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L135)

<a id="rule-9885ccac7dbde"></a> `CollectiveMma`。缩放项 `ScalePromotionInterval` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L135)

<a id="rule-a429e797df878"></a> `CollectiveMma`。缩放项 `ScalePromotionInterval` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L130)

<a id="rule-51744280a9543"></a> `CollectiveMma`。缩放项 `ScalePromotionInterval` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L128)

<a id="rule-b6ae79bb9a171"></a> `CollectiveMma`。缩放项 `ScalePromotionInterval` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L130)

<a id="rule-34e886b53ca97"></a> `CollectiveMma`。缩放项 `ScalePromotionInterval` 取 `ScalePromotionInterval_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L126)

<a id="rule-26019ed250ef0"></a> `CollectiveMma`。缩放项 `ScaleTmaThreshold` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L142)

<a id="rule-5d1b52c8dfd19"></a> `CollectiveMma`。缩放项 `ScaleTmaThreshold` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L140)

<a id="rule-3dcc7f5510bec"></a> `CollectiveMma`。缩放项 `ScaleTmaThreshold` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L142)

<a id="rule-51e2c8a79ec65"></a> `CollectiveMmaArrayMixedInput`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L267)

<a id="rule-8ed3d118df0b5"></a> `CollectiveMmaArrayMixedInput`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L268)

<a id="rule-6240c5357730c"></a> `CollectiveMmaArrayMixedInput`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L269)

<a id="rule-c1e77c9828ebb"></a> `CollectiveMmaArrayMixedInput`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L181)

<a id="rule-7e8fdc23f86ad"></a> `CollectiveMmaInterleaved`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L358)

<a id="rule-26bbf551d8881"></a> `CollectiveMmaInterleaved`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L360)

<a id="rule-6844d5d2f9ffd"></a> `CollectiveMmaInterleaved`。对齐要求 `SmemAlignmentScale` 取 `cute::max(SmemAlignmentA, SmemAlignmentB)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L363)

<a id="rule-ff2dbb48520b8"></a> `CollectiveMmaInterleaved`。线程布局 `NumProducerThreadEvents` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L193)

<a id="rule-92a9f337723ff"></a> `Config`。块配置 `BLOCK_SIZE_M` 取 `64`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/config.h#L5)

<a id="rule-aedefac0a329c"></a> `Config`。块配置 `PAGE_BLOCK_SIZE` 取 `64`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/config.h#L6)

<a id="rule-8afab2e49d34e"></a> `FlashAttnBwdSm90`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L57)

<a id="rule-e4d5a55726690"></a> `FlashAttnBwdSm90`。参与组或分组 `NumMmaWarpGroups` 取 `CUTE_STATIC_V(size(TiledMmaSdP{})) / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L58)

<a id="rule-c6acadf22b3fb"></a> `FlashAttnBwdSm90`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L60)

<a id="rule-363a58644a5ad"></a> `FlashAttnBwdSm90`。寄存器项 `LoadRegisterRequirement` 取 `NumMmaWarpGroups == 2 ? 24 : 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L64)

<a id="rule-d8b322401e1f3"></a> `FlashAttnBwdSm90`。寄存器项 `MmaRegisterRequirement` 取 `NumMmaWarpGroups == 2 ? 240 : 160`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L65)

<a id="rule-a9efda917ae3f"></a> `FlashAttnBwdSm90`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMmaSdP{})) + (NumLoadWarpGroups * cutlass::NumThreadsPerWarpGroup)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L59)

<a id="rule-a04dc8db3ce16"></a> `FlashAttnBwdSm90::operator()`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L153)

<a id="rule-130c4eac963c1"></a> `FlashAttnBwdSm90::operator()`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L154)

<a id="rule-6b73effecde3d"></a> `FlashAttnBwdSm90::operator()`。流水级数 `Q_dO_same_stages` 取 `std::is_same_v<MainloopPipeline, MainloopPipeline_dO>`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L162)

<a id="rule-cf4c973694329"></a> `FlashAttnBwdSm90::operator()`。线程数 `NumCopyThreads` 取 `NumLoadWarpGroups * cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L152)

<a id="rule-5a9d1f4ac761a"></a> `FlashAttnBwdSm90::operator()`。线程数 `NumMmaThreads` 取 `NumMmaWarpGroups * cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L151)

<a id="rule-f78690c9ea738"></a> `FlashAttnFwdSm90`。共享内存配置 `mainloop_smem_padding_` 取 `int(sizeof(typename CollectiveEpilogue::TensorStorage)) - int(sizeof(decltype((typename CollectiveMainloop::TensorStorage{}).smem_v)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L92)

<a id="rule-a20e392e13a15"></a> `FlashAttnFwdSm90`。共享内存配置 `mainloop_smem_padding` 取 `mainloop_smem_padding_ < 0 ? 0 : mainloop_smem_padding_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L93)

<a id="rule-7ddfa9c3606a8"></a> `FlashAttnFwdSm90`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L74)

<a id="rule-857cf3c258d14"></a> `FlashAttnFwdSm90`。参与组或分组 `NumMmaWarpGroups` 取 `CUTE_STATIC_V(size(TiledMmaPV{})) / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L75)

<a id="rule-c4f610e38e6d0"></a> `FlashAttnFwdSm90`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L77)

<a id="rule-1409ca4c2611e"></a> `FlashAttnFwdSm90`。寄存器项 `LoadRegisterRequirement` 取 `NumMmaWarpGroups == 1 ? 56 : (NumMmaWarpGroups == 2 ? (Use_TMA_KV ? 24 : 40) : 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L82)

<a id="rule-9a936169a0f30"></a> `FlashAttnFwdSm90`。寄存器项 `MmaRegisterRequirement` 取 `NumMmaWarpGroups == 1 ? 256 : (NumMmaWarpGroups == 2 ? (Use_TMA_KV ? 240 : 232) : 160)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L83)

<a id="rule-69de499ebac9e"></a> `FlashAttnFwdSm90`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMmaPV{})) + (NumLoadWarpGroups * cutlass::NumThreadsPerWarpGroup)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L76)

<a id="rule-6ca601d0c1f4e"></a> `FlashAttnFwdSm90`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L49)

<a id="rule-0aa5a1f9a8343"></a> `FlashAttnFwdSm90::operator()`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK_PV{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L183)

<a id="rule-46a16a78ab28b"></a> `FlashAttnFwdSm90::operator()`。线程布局 `MmaThreadOffset` 取 `NumLoadWarpGroups * cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L182)

<a id="rule-a78d4c9a84117"></a> `FlashAttnFwdSm90::operator()`。线程数 `NumMmaThreads` 取 `NumMmaWarpGroups * cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L181)

<a id="rule-9b4b7eff21303"></a> `FlashAttnFwdSm90::operator()`。分支 `条件分支 (warp_group_idx == 0)`。warp 配置 `SingleProducerWarp` 取 `NumProducerThreads == cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L319)

<a id="rule-90a41ee18d196"></a> `FlatKernelTmaWarpSpecializedKdaFwd`。参与组或分组 `NumAuxMmaWarpGroups` 取 `CollectiveMainloop::NumAuxMmaWarpGroups`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L69)

<a id="rule-4161dcbbad9b8"></a> `FlatKernelTmaWarpSpecializedKdaFwd`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L67)

<a id="rule-2bce771ba9cea"></a> `FlatKernelTmaWarpSpecializedKdaFwd`。参与组或分组 `NumStateMmaWarpGroups` 取 `CollectiveMainloop::NumStateMmaWarpGroups`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L68)

<a id="rule-5be72a8423b6a"></a> `FlatKernelTmaWarpSpecializedKdaFwd`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L188)

<a id="rule-a42887a5c0538"></a> `FlatKernelTmaWarpSpecializedKdaFwd`。寄存器项 `AuxMmaRegisterRequirement` 取 `get<2>(RegisterRequirements)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L196)

<a id="rule-eadd8393a24c7"></a> `FlatKernelTmaWarpSpecializedKdaFwd`。寄存器项 `LdStRegisterRequirement` 取 `get<0>(RegisterRequirements)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L194)

<a id="rule-8a24bab58d235"></a> `FlatKernelTmaWarpSpecializedKdaFwd`。寄存器项 `StateMmaRegisterRequirement` 取 `get<1>(RegisterRequirements)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L195)

<a id="rule-9ab531c25cf3d"></a> `FlatKernelTmaWarpSpecializedKdaFwd`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L93)

<a id="rule-6a2e792abf759"></a> `FlatKernelTmaWarpSpecializedKdaFwd::operator()`。线程数 `NumAuxMathThreads` 取 `NumAuxMmaWarpGroups * cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L271)

<a id="rule-7fec6883e1c4e"></a> `FlatKernelTmaWarpSpecializedKdaFwd::operator()`。线程数 `NumStateMathThreads` 取 `NumStateMmaWarpGroups * cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L270)

<a id="rule-a658845230639"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。参与组或分组 `NumAuxMmaWarpGroups` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L96)

<a id="rule-58aa42d28d322"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L94)

<a id="rule-2fc76aeb21a85"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。参与组或分组 `NumStateMmaWarpGroups` 取 `2`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L95)

<a id="rule-ecdf20615788f"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L133)

<a id="rule-f977f48911ec5"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。屏障 `OrderedBarrierId0` 取 `uint32_t(cutlass::arch::ReservedNamedBarriers::StreamkBarrier0)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L112)

<a id="rule-cc7f4e1886163"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。屏障 `OrderedBarrierId1` 取 `uint32_t(cutlass::arch::ReservedNamedBarriers::StreamkBarrier1)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L113)

<a id="rule-314d008f04750"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。流水级数 `StageCountK` 取 `find_option_t<Tag::kStagesK, Int<2>, Options>::value`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L99)

<a id="rule-4e8d1a7c23995"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。流水级数 `StageCountQ` 取 `find_option_t<Tag::kStagesQ, Int<2>, Options>::value`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L98)

<a id="rule-dbbfaf0506af1"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。流水级数 `StageCountV` 取 `find_option_t<Tag::kStagesV, Int<1>, Options>::value`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L100)

<a id="rule-9c20a980141a4"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。线程数 `NumAuxMmaThreads` 取 `NumAuxMmaWarpGroups * 128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L110)

<a id="rule-cc5f5e6384ccf"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。线程数 `NumLoadThreads` 取 `NumLoadWarpGroups * 128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L108)

<a id="rule-3842fcc8d710e"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`。线程数 `NumStateMmaThreads` 取 `NumStateMmaWarpGroups * 128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L109)

<a id="rule-7c791651258c5"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::compute`。tile 配置 `tiler_alpha_last` 取 32。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L801)

<a id="rule-f95db7048af16"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::compute`。tile 配置 `tiler_alpha` 取 `Shape<_64, Shape<_32, _1>>{}`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L799)

<a id="rule-5550693319dc0"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::compute`。tile 配置 `tiler_qk` 取 `Shape<_64, Shape<_32, _1>>{}`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L800)

<a id="rule-00e6459264b41"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::compute`。块配置 `is_final_block` 取 `decltype(is_final_block_)::value`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1016)

<a id="rule-07fee3847514d"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::compute`。块配置 `is_first_block` 取 `decltype(is_first_block_)::value`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1015)

<a id="rule-f77897bf6a7ff"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::compute_aux_safe`。tile 配置 `tiler_acc_qk_kk` 取 16×16。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1518)

<a id="rule-189fef4f3d4ea"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::compute_aux_safe`。tile 配置 `tiler_subchunk_alpha` 取 `Shape<_16, Shape<_32, _1>>{}`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1502)

<a id="rule-ca5ab9e95be19"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::compute_aux_safe`。tile 配置 `tiler_subchunk_beta` 取 16。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1504)

<a id="rule-4de0a46e4f579"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::compute_aux_safe`。tile 配置 `tiler_subchunk_qk` 取 `Shape<_16, Shape<_32, _1>>{}`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1503)

<a id="rule-84d17968f45f2"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::compute_aux_safe`。块配置 `is_final_block` 取 `decltype(is_final_block_)::value`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1984)

<a id="rule-38f612bf1ca27"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::compute_aux_safe`。块配置 `is_final_block` 取 `decltype(is_final_block_)::value`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L2010)

<a id="rule-6ac44d3271a04"></a> `FlatMainloopTmaWarpSpecializedKdaFwd::extract_alpha_last`。块配置 `is_final_block` 取 `decltype(is_final_block_)::value`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L679)

<a id="rule-ae793f80e4e65"></a> `FlatSharedNamedBarriers`。MMA 组织 `MmaCooperativeStore` 取 `2`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/named_barriers.hpp#L38)

<a id="rule-e52eb88dbbc76"></a> `FlatSharedNamedBarriers`。屏障 `NumBarriersUsed` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/named_barriers.hpp#L41)

<a id="rule-56f5726971278"></a> `FlatSharedNamedBarriers`。线程数 `AllLdStThreadsSync` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/named_barriers.hpp#L37)

<a id="rule-c1a1294248a44"></a> `FlatSharedNamedBarriers`。线程数 `AllMmaThreadsSync` 取 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/named_barriers.hpp#L36)

<a id="rule-59d97e7d0f6a6"></a> `GemmARUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L94)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
