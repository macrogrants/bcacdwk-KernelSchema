# SM90 · 内核配置如何取值（18）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-02712c3cb6365"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_X` 取 `blockIdx.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L332)

<a id="rule-5ba083024c839"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_X` 取 `blockIdx.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L332)

<a id="rule-c87c1d6b6e984"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_Y` 取 `blockIdx.y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L333)

<a id="rule-f057beb20fd3c"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_Y` 取 `blockIdx.y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L333)

<a id="rule-aefc46301da96"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_Y` 取 `blockIdx.y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L332)

<a id="rule-06154a1204e07"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_Y` 取 `blockIdx.y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L333)

<a id="rule-15ea89faa0932"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_Y` 取 `blockIdx.y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L333)

<a id="rule-221fd62e75f63"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_Z` 取 `blockIdx.z`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L334)

<a id="rule-01b2ec360a61c"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_Z` 取 `blockIdx.z`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L334)

<a id="rule-4f4c170d826b7"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_Z` 取 `blockIdx.z`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L333)

<a id="rule-6c1814161666a"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_Z` 取 `blockIdx.z`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L334)

<a id="rule-86a66050c3a64"></a> `MetadataOneChunk2to4`。块配置 `blockIdx_Z` 取 `blockIdx.z`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L334)

<a id="rule-d55bc9f381780"></a> `MetadataOneChunk2to4`。数量 `ElementANumBits` 取 `cute::sizeof_bits_v<ElementA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L393)

<a id="rule-5c8b67d5952f4"></a> `MetadataOneChunk2to4`。数量 `ElementANumBits` 取 `cute::sizeof_bits_v<ElementA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L393)

<a id="rule-74354d6e6ff1b"></a> `MetadataOneChunk2to4`。数量 `ElementANumBits` 取 `cute::sizeof_bits_v<ElementA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L393)

<a id="rule-21dd4be81f3cc"></a> `MetadataOneChunk2to4`。线程布局 `threadIdx_X` 取 `threadIdx.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L335)

<a id="rule-23f54d5b93ffa"></a> `MetadataOneChunk2to4`。线程布局 `threadIdx_X` 取 `threadIdx.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L335)

<a id="rule-7aede65eb71b6"></a> `MetadataOneChunk2to4`。线程布局 `threadIdx_X` 取 `threadIdx.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L334)

<a id="rule-e4f54cd508ea5"></a> `MetadataOneChunk2to4`。线程布局 `threadIdx_X` 取 `threadIdx.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L335)

<a id="rule-5d7baebdf2eca"></a> `MetadataOneChunk2to4`。线程布局 `threadIdx_X` 取 `threadIdx.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L335)

<a id="rule-5bb7164fe6f7c"></a> `MetadataOneChunk2to4`。分支 `条件分支 (has_negative_zero_v<ElementA>)`。掩码或有效范围 `ElementASignMask` 取 `(1u << (ElementANumBits - 1)) - 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L399)

<a id="rule-031b92d8a4753"></a> `MetadataOneChunk2to4`。分支 `条件分支 (has_negative_zero_v<ElementA>)`。掩码或有效范围 `ElementASignMask` 取 `(1u << (ElementANumBits - 1)) - 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L399)

<a id="rule-1c0432b71e2c8"></a> `MetadataOneChunk2to4`。分支 `条件分支 (has_negative_zero_v<ElementA>)`。掩码或有效范围 `ElementASignMask` 取 `(1u << (ElementANumBits - 1)) - 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L399)

<a id="rule-78a06dab12392"></a> `MultiBlockSMem`。分支 `编译分支 !(IS_MLA)`。warp 数 `nbIOWarps` 取 `nbBuf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L532)

<a id="rule-8e9b1e584ccce"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L320)

<a id="rule-0c02ab55bcf19"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L264)

<a id="rule-24ed66b0a5044"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L249)

<a id="rule-067a66b29f751"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L247)

<a id="rule-5f1b46f690c20"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L641)

<a id="rule-a27a3938ca329"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L254)

<a id="rule-55a94b17d402a"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized_fp8.hpp#L248)

<a id="rule-216cb34861056"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L315)

<a id="rule-1dd50fdd4f050"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L315)

<a id="rule-38fabf5ebb40b"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L316)

<a id="rule-001f1522217fa"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L627)

<a id="rule-9e5adc48f7a19"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L627)

<a id="rule-08720fc6601fa"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L320)

<a id="rule-925f7c90b8e46"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L320)

<a id="rule-88cf0c85a9c7c"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L318)

<a id="rule-b58b7bffa2c0c"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L318)

<a id="rule-4d09ac9aaddd2"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L318)

<a id="rule-63866f1c577f6"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L265)

<a id="rule-7f38619fce1ef"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L265)

<a id="rule-01d198ecbdcde"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L266)

<a id="rule-0bfa9181f8a4e"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L264)

<a id="rule-531080cd91d18"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L265)

<a id="rule-c47c8b6cf50a2"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L264)

<a id="rule-794929ac1e0ea"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L262)

<a id="rule-faf3e4240ea7b"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L262)

<a id="rule-6d7b641b75639"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L262)

<a id="rule-8da07cbd33a97"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L263)

<a id="rule-52d00a85ffe28"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L299)

<a id="rule-cc3bbacb9406e"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `DispatchPolicy::PipelineAsyncMmaStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L398)

<a id="rule-3e0c030e525c2"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `DispatchPolicy::PipelineAsyncMmaStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L397)

<a id="rule-989dd35706331"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `DispatchPolicy::PipelineAsyncMmaStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L395)

<a id="rule-e7fa664a9ddd3"></a> `Params`。MMA 组织 `K_PIPE_MMAS` 取 `DispatchPolicy::PipelineAsyncMmaStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L397)

<a id="rule-d4945ae88e8d0"></a> `Params`。数量 `NumIterations` 取 `N / ConversionVectorWidth`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1435)

<a id="rule-d95cc1bf3d9e1"></a> `Params`。流水级数 `Stages` 取 `Depth * Length`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L1265)

<a id="rule-c6e240984ea0c"></a> `Params`。流水级数 `Stages` 取 `Depth * Length`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L1308)

<a id="rule-eb7162b25a21d"></a> `Params`。流水级数 `Stages` 取 `Depth * Length`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L1308)

<a id="rule-91f02f32935c0"></a> `PersistentTileSchedulerSm90StreamK::fixup`。屏障 `MaxNumNamedBarriers` 取 `2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L374)

<a id="rule-d8600080e511c"></a> `PipelineAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L977)

<a id="rule-f56ccb31375fb"></a> `PipelineAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L1017)

<a id="rule-6fea3f3c7fe9b"></a> `PipelineAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L1017)

<a id="rule-249ba1cb0cba1"></a> `PipelineAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L830)

<a id="rule-586cfc407cb1e"></a> `PipelineState`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L110)

<a id="rule-75e4b617b733d"></a> `PipelineState`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L173)

<a id="rule-40563b20edf40"></a> `PipelineState`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L173)

<a id="rule-1b6e6d2ef0a8f"></a> `PipelineState`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L173)

<a id="rule-037643f12f5e5"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-8ed9a8bd4e7b4"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L127)

<a id="rule-25cc98d90946e"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L117)

<a id="rule-cb30fcebb0443"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L142)

<a id="rule-849d3bdd88e3c"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L142)

<a id="rule-f8434dbd2a75e"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L142)

<a id="rule-4486436e5d5c2"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L142)

<a id="rule-4328d0ebb630e"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L142)

<a id="rule-dd88d78e0c6fd"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-c388492bfc05b"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-4d28b9aca35a5"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-772f0bcc6a044"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-85c6324bf98ec"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L128)

<a id="rule-26ee019c5d6c7"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L132)

<a id="rule-1473fc1a03462"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L132)

<a id="rule-6e8cbca8d1df2"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L130)

<a id="rule-5e48c83714c8b"></a> `PipelineStorage`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L132)

<a id="rule-223eed3abe101"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-0408ef18d6b88"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L128)

<a id="rule-f8fc27949e614"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L118)

<a id="rule-e11a9aa720499"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L143)

<a id="rule-6acde5f1d5890"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L143)

<a id="rule-553481525e215"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L143)

<a id="rule-2fc681250ea6a"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L143)

<a id="rule-fa815bf0f4a89"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L143)

<a id="rule-bfd84e22680f7"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-5090c1ff55f7e"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-a2fb0091753e2"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-f38055224158e"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-3856505ba9a50"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L129)

<a id="rule-4e5741ed7eb79"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L133)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
