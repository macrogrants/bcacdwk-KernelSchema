# SM90 · 内核配置如何取值（21）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9609b4c70391c"></a> `Sm90SsdBuilder`。流水级数 `StagesY` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L66)

<a id="rule-f0f50d1f9cf58"></a> `Sm90SsdBuilder`。流水级数 `StagesZ` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L68)

<a id="rule-b9cb9dc48e12d"></a> `SpecDec`。分支 `编译分支 !(IS_MLA)`。MMA 组织 `gemm1NbGmmaInstK` 取 `exactDiv(gemm1CtaTileNbTokens, gmma::instK<MathElem>)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L427)

<a id="rule-8f06c6f7b6b72"></a> `SpecDec`。分支 `编译分支 !(IS_MLA)，编译分支 SWAP_AB`。MMA 组织 `gemm1NbGmmaInstM` 取 `exactDiv(headElems, gmma::instM)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L430)

<a id="rule-8d8c3a8158e6f"></a> `SpecDec::unmaskedSeqLen`。分支 `编译分支 !(IS_MLA)，编译分支 SPEC_DEC`。尺寸 `tileSize` 取 `gemm0CtaTileNbTokens`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L339)

<a id="rule-cc822112edbe5"></a> `SsdEpilogue`。流水级数 `StagesD` 取 `StagesD_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L74)

<a id="rule-936baf3ef0651"></a> `SsdEpilogue`。流水级数 `StagesY` 取 `StagesY_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L75)

<a id="rule-dbd20096c435e"></a> `SsdEpilogue`。流水级数 `StagesZ` 取 `StagesZ_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L76)

<a id="rule-326fa442a4fdd"></a> `SsdKernelTmaWarpSpecialized`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_tma_warpspecialized.hpp#L50)

<a id="rule-cb3ada5db6460"></a> `SsdKernelTmaWarpSpecialized`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_tma_warpspecialized.hpp#L52)

<a id="rule-e5a273783c989"></a> `SsdKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_tma_warpspecialized.hpp#L138)

<a id="rule-3690ff9c1de54"></a> `SsdKernelTmaWarpSpecialized`。寄存器项 `LoadRegisterRequirement` 取 `40 - 2 * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_tma_warpspecialized.hpp#L143)

<a id="rule-57471b90d3093"></a> `SsdKernelTmaWarpSpecialized`。寄存器项 `MmaRegisterRequirement` 取 `((TotalRegisterSupply - LoadRegisterRequirement) / NumMmaWarpGroups / 8) * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_tma_warpspecialized.hpp#L145)

<a id="rule-5c3beaa3ec614"></a> `SsdKernelTmaWarpSpecialized`。寄存器项 `TotalRegisterSupply` 取 `(64*1024 / MaxThreadsPerBlock / MinBlocksPerMultiprocessor / 8) * 8 * MaxThreadsPerBlock / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_tma_warpspecialized.hpp#L144)

<a id="rule-9f727eb83e90a"></a> `SsdKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `(NumMmaWarpGroups + NumLoadWarpGroups) * cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_tma_warpspecialized.hpp#L139)

<a id="rule-5af9b5e5fc63b"></a> `SsdMainloopTmaWarpSpecialized`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L70)

<a id="rule-c1a9b93d4ea19"></a> `TensorLayout`。数量 `NumIterations` 取 `N / ConversionVectorWidth`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1317)

<a id="rule-67110c6808fe9"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L188)

<a id="rule-4698afd5b64ea"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L301)

<a id="rule-651b4cc473f8b"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L291)

<a id="rule-8cd20b33f6c7e"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L291)

<a id="rule-f93c0caf907b4"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L188)

<a id="rule-e1da69333643d"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L188)

<a id="rule-244f32ddcd4a9"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L183)

<a id="rule-d5bfd9d8ee27f"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L183)

<a id="rule-ec8f4fa4b3af0"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L183)

<a id="rule-c19dc8a1d11cf"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L239)

<a id="rule-0e2b30dc8d25a"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L238)

<a id="rule-2145ebe3eda54"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L236)

<a id="rule-9f45d88b45375"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L238)

<a id="rule-29e72cb6c36d8"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideC, StrideC>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L255)

<a id="rule-1e78fb0fa8dae"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideC, StrideC>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L255)

<a id="rule-92618b03eb67a"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideC, StrideC>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L255)

<a id="rule-a73108db74b0a"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideC, StrideC>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L253)

<a id="rule-4a2cba688e610"></a> `TensorStorage`。MMA 组织 `K_PIPE_MMAS` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L215)

<a id="rule-9c5683a961a3e"></a> `TensorStorage`。MMA 组织 `K_PIPE_MMAS` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L215)

<a id="rule-8c7c735aa3cd7"></a> `TensorStorage`。MMA 组织 `K_PIPE_MMAS` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L216)

<a id="rule-357e2f65ba618"></a> `TensorStorage`。MMA 组织 `K_PIPE_MMAS` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L217)

<a id="rule-232cad8796844"></a> `TensorStorage`。MMA 组织 `K_PIPE_MMAS` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L216)

<a id="rule-c300a2f8e53e3"></a> `TensorStorage`。MMA 组织 `K_PIPE_MMAS` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L216)

<a id="rule-0e37e2bbf7f60"></a> `TensorStorage`。MMA 组织 `K_PIPE_MMAS` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L216)

<a id="rule-0f93b334b65e7"></a> `TensorStorage`。MMA 组织 `K_PIPE_MMAS` 取 `DispatchPolicy::PipelineAsyncMmaStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L158)

<a id="rule-c62b96945c579"></a> `TensorStorage`。MMA 组织 `K_PIPE_MMAS` 取 `DispatchPolicy::PipelineAsyncMmaStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L159)

<a id="rule-3ede6a2eed61e"></a> `TensorStorage`。MMA 组织 `K_PIPE_MMAS` 取 `DispatchPolicy::PipelineAsyncMmaStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L158)

<a id="rule-1e9bd23018477"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L161)

<a id="rule-cb859021e548e"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L161)

<a id="rule-f16d0830a5248"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L161)

<a id="rule-fb15e7a99568a"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L161)

<a id="rule-3d2bd4a14650a"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L161)

<a id="rule-be53060ea3b1f"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L161)

<a id="rule-e65d46690f8ce"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L160)

<a id="rule-42f666a70e39b"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L161)

<a id="rule-4922b7b4701c1"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L161)

<a id="rule-5c6450476650c"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L161)

<a id="rule-147556b4a1e0b"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L161)

<a id="rule-4b5136b53f814"></a> `TileSchedulerResponseGetter`。tile 调度方式 `TileSchedulerStages` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L160)

<a id="rule-a17e8a4c03d51"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-274dcf5323105"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L127)

<a id="rule-0ad585001a3b7"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-25d92d57ead13"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-2d75df3718728"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-a68b4646ac57b"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-76e91aceb7b16"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L126)

<a id="rule-91b6a92d08791"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L127)

<a id="rule-6c2e9e39f447f"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L127)

<a id="rule-8ed1af04514b3"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L127)

<a id="rule-78ad318165eec"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L127)

<a id="rule-6012befbab13a"></a> `TileSchedulerResponseGetter`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L126)

<a id="rule-28d1a343bf893"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L163)

<a id="rule-666598cc3cc85"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L163)

<a id="rule-70c370571da1b"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L163)

<a id="rule-cde2d91c9e2db"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L163)

<a id="rule-16b301c14963d"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L163)

<a id="rule-0a37daf974966"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L163)

<a id="rule-1259bbcc9c796"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L162)

<a id="rule-2155320812dfa"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L163)

<a id="rule-4954e3e068e54"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L163)

<a id="rule-e98c42a2cce56"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L163)

<a id="rule-c9f4205e66053"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L163)

<a id="rule-9afbafbb3d6e7"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L162)

<a id="rule-0d0e4e1380ba9"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L164)

<a id="rule-e0fb9e302d97c"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L164)

<a id="rule-32f7e3d6e3abd"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L164)

<a id="rule-89a6523bfed77"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L164)

<a id="rule-2c539e7458ec6"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L164)

<a id="rule-96eca78b3f56c"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L163)

<a id="rule-7e2000395d4a7"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `NumMmaThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L165)

<a id="rule-d5fa1bbc89b75"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `NumMmaThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L165)

<a id="rule-1d23f9dd95158"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `NumMmaThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L165)

<a id="rule-9a118cbacef03"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `NumMmaThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L165)

<a id="rule-d131617b31bcc"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `NumMmaThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L165)

<a id="rule-e4bb1bb15a644"></a> `TileSchedulerResponseGetter`。参与组或分组 `NumMmaWarpGroups` 取 `NumMmaThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L164)

<a id="rule-2e865291e9c0d"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L167)

<a id="rule-cf7a0671b1ca8"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L166)

<a id="rule-f6c593fab05ca"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L167)

<a id="rule-a8d17723494a4"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L167)

<a id="rule-335ccaab7ea9e"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L167)

<a id="rule-90ab875f17db5"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L167)

<a id="rule-7699c669bae4c"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L166)

<a id="rule-094d53c5ab983"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L166)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
