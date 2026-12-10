# PORTABLE · 实际启动几何（10）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-95f065b2127a4"></a> `::group_gemm_fp8_scatter_async`。分支 `条件分支 (kUsePDL)，前项的 else 分支`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L383)

<a id="rule-56213dae3a4a2"></a> `::identity_and_activation`。分支 `条件分支 (bias == nullptr)`。启动 `identity_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L289)

<a id="rule-d1aabf1740bd3"></a> `::identity_and_activation`。分支 `条件分支 (bias == nullptr)`。启动 `identity_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L289)

<a id="rule-1276d66a8e879"></a> `::identity_and_activation`。分支 `条件分支 (bias == nullptr)，前项的 else 分支`。启动 `identity_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L291)

<a id="rule-1e521be1431fa"></a> `::identity_and_activation`。分支 `条件分支 (bias == nullptr)，前项的 else 分支`。启动 `identity_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L291)

<a id="rule-98546ce570113"></a> `::if`。分支 `编译分支 ENABLE_BF16`。启动 `quantizedKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L57)

<a id="rule-eb68af25481fa"></a> `::inplaceSendRecvRankCumSum`。启动 `kernelPtr`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `2, blockSize, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L672)

<a id="rule-d628ee9292844"></a> `::invokeCheckRange`。启动 `check_range`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L914)

<a id="rule-31738335d1a9e"></a> `::invokeCudaCast`。启动 `cudaCast`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L228)

<a id="rule-0e5ecf9a8165a"></a> `::invokeCudaD2DScaleCpyConvert`。启动 `cudaD2DScaleCpyConvert`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L571)

<a id="rule-32035aaf818c7"></a> `::invokeCudaD2DcpyBfloat2fp8`。分支 `编译分支 ENABLE_FP8`。启动 `cudaD2DcpyBfloat2fp8`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L699)

<a id="rule-6b7d366680521"></a> `::invokeCudaD2DcpyConvert`。启动 `cudaD2DcpyConvert`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L521)

<a id="rule-c8c9aeefece40"></a> `::invokeCudaD2DcpyFloat2fp8`。分支 `编译分支 ENABLE_FP8`。启动 `cudaD2DcpyFloat2fp8`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L675)

<a id="rule-9568ee91ee304"></a> `::invokeCudaD2DcpyHalf2fp8`。分支 `编译分支 ENABLE_FP8`。启动 `cudaD2DcpyHalf2fp8`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L687)

<a id="rule-1694abbf87650"></a> `::invokeCudaD2Dcpyfp82Float`。分支 `编译分支 ENABLE_FP8`。启动 `cudaD2Dcpyfp82Float`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L651)

<a id="rule-7d04063edae94"></a> `::invokeCudaD2Dcpyfp82Half`。分支 `编译分支 ENABLE_FP8`。启动 `cudaD2Dcpyfp82Half`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L663)

<a id="rule-b081fd0d04b8d"></a> `::invokeDivideScale`。启动 `divideScale`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L851)

<a id="rule-aeff5ac4f4a87"></a> `::invokeFP4Quantization`。分支 `编译分支 ENABLE_FP8，条件分支 (std::is_same_v<T, __nv_fp8_e4m3>)`。启动 `kernel_instance`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L554)

<a id="rule-8f93c152b0a43"></a> `::invokeFakeCast`。启动 `fakeCast`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L638)

<a id="rule-fa99b1bc0a1e1"></a> `::invokeInPlaceTranspose`。启动 `transpose`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L718)

<a id="rule-e3c24f69ecbb6"></a> `::invokeInPlaceTranspose0213`。启动 `transpose0213`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L758)

<a id="rule-0ff1d757e4a32"></a> `::invokeInPlaceTranspose102`。启动 `transpose102`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L797)

<a id="rule-8e59961a01d18"></a> `::invokeMultiplyScale`。启动 `multiplyScale`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L823)

<a id="rule-2175a3ceb8c8c"></a> `::invokeSelectiveStateUpdate`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。启动 `scan_func`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1298)

<a id="rule-d85e8c6a6e328"></a> `::invokeSelectiveStateUpdate`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。启动 `scan_func`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1335)

<a id="rule-667e075d76df6"></a> `::invokeSelectiveStateUpdateMTP`。分支 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_`。启动 `func`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L292)

<a id="rule-1cee020a5158b"></a> `::invokeSelectiveStateUpdateMTP`。分支 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_，编译分支 FLASHINFER_MAMBA_ENABLE_SM100，条件分支 (algorithm == SSUAlgorithm::kHorizontal)`。启动 `func`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L238)

<a id="rule-35b6b5818bb6c"></a> `::invokeSelectiveStateUpdateMTP`。分支 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_，编译分支 FLASHINFER_MAMBA_ENABLE_SM100，条件分支 (algorithm == SSUAlgorithm::kVertical)`。启动 `func`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L161)

<a id="rule-48b1cb4c15438"></a> `::invoke_passes`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `DeviceReduceKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%lu, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce.cuh#L672)

<a id="rule-b210f4870d4f9"></a> `::invoke_passes`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `DeviceReduceSingleTileKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce.cuh#L699)

<a id="rule-9af21407d2a54"></a> `::launch`。分支 `编译分支 TEST_LAUNCH == 2，编译分支 TEST_LAUNCH == 1`。启动 `device_side_api_launch_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_env_launch_helper.h#L506)

<a id="rule-693278a234705"></a> `::launch`。分支 `编译分支 TEST_LAUNCH == 2，编译分支 TEST_LAUNCH == 1`。启动 `device_side_api_launch_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_launch_helper.h#L139)

<a id="rule-c64523761e570"></a> `::launch`。分支 `编译分支 TEST_LAUNCH == 2，编译分支 TEST_LAUNCH == 1`。启动 `device_side_api_launch_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_launch_helper.h#L151)

<a id="rule-9276aaafa6c74"></a> `::launchPutKernel`。启动 `putKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, num_threads`；省略后两项时采用默认设置。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L140)

<a id="rule-6e4aa6fc3be67"></a> `::launch_bf16_hc4`。分支 `条件分支 ((H % kVecWidth) == 0)，前项的 else 分支`。启动 `mhc_post_bf16_hc4_scalar_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, kThreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L545)

<a id="rule-d9d03d5c3137a"></a> `::launch_kernel`。启动 `flash_attn_cute_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L488)

<a id="rule-e7611625679ac"></a> `::launch_kernel`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L461)

<a id="rule-25ff52aa65bbb"></a> `::launch_kernel_single_thread`。启动 `kernel_launcher`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream.get()`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/common/utility.cuh#L185)

<a id="rule-6ccaa0caa2bfd"></a> `::launch_pipeline`。启动 `stage2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `batch_size, kThreadsPerBlock2, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L670)

<a id="rule-a58dd463a8e5f"></a> `::launch_split_vec_kernel`。启动 `mhc_post_bf16_hc4_split_vec_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, Threads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L441)

<a id="rule-abfe8c6bb2e78"></a> `::leaky_and_activation`。分支 `条件分支 (bias == nullptr)`。启动 `leaky_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L151)

<a id="rule-3334973325ca2"></a> `::leaky_and_activation`。分支 `条件分支 (bias == nullptr)`。启动 `leaky_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L151)

<a id="rule-8d64849ddf1c2"></a> `::leaky_and_activation`。分支 `条件分支 (bias == nullptr)，前项的 else 分支`。启动 `leaky_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L153)

<a id="rule-d64f237e38621"></a> `::leaky_and_activation`。分支 `条件分支 (bias == nullptr)，前项的 else 分支`。启动 `leaky_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L153)

<a id="rule-d897165bb03aa"></a> `::loraAddBias`。启动 `selected_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, threads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2494)

<a id="rule-5a71be0073235"></a> `::main`。启动 `add_val`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum_multiple_places_no_refvalue.cu#L98)

<a id="rule-c19522769dcee"></a> `::main`。启动 `add_val`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum.cu#L96)

<a id="rule-6e299609f0e08"></a> `::main`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum_array.cu#L103)

<a id="rule-f89a7af217031"></a> `::main`。启动 `cub::detail::EmptyKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_allocator.cu#L423)

<a id="rule-eac4816257f4a"></a> `::main`。启动 `cub::detail::EmptyKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_allocator.cu#L462)

<a id="rule-fd801e89800bc"></a> `::main`。启动 `cub::detail::EmptyKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_allocator.cu#L472)

<a id="rule-8e949ea97d97c"></a> `::main`。启动 `cub::detail::EmptyKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_allocator.cu#L483)

<a id="rule-3826fd9398041"></a> `::main`。启动 `fill_table`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `32, 32, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/hashtable/fusion_reduction.cu#L103)

<a id="rule-f562aaba365ae"></a> `::main`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reclaiming/stream.cu#L132)

<a id="rule-a5cfeb2151897"></a> `::main`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(8, 8), dim3(8, 8), 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/custom_data_interface.cu#L308)

<a id="rule-e9791cb4bf3d4"></a> `::main`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/19_tensorop_canonical/tensorop_canonical.cu#L383)

<a id="rule-3dabc6e3c356e"></a> `::main`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/19_tensorop_canonical/tensorop_canonical.cu#L383)

<a id="rule-9b549071e3d11"></a> `::main`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/19_tensorop_canonical/tensorop_canonical.cu#L383)

<a id="rule-6980420cda3d3"></a> `::main`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/20_simt_canonical/simt_canonical.cu#L366)

<a id="rule-d1c58799112a9"></a> `::main`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/20_simt_canonical/simt_canonical.cu#L366)

<a id="rule-990fab80b5019"></a> `::main`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/20_simt_canonical/simt_canonical.cu#L366)

<a id="rule-2f7246d472d11"></a> `::main`。分支 `编译分支 !_CCCL_COMPILER(MSVC)`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/dot/graph_print_to_dot.cu#L37)

<a id="rule-24cd22ef1615a"></a> `::main`。分支 `编译分支 !_CCCL_COMPILER(MSVC)`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/dot/graph_print_to_dot.cu#L40)

<a id="rule-6591db1eec187"></a> `::main`。分支 `编译分支 !_CCCL_COMPILER(MSVC)`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reclaiming/graph.cu#L58)

<a id="rule-ed6367e6db4ec"></a> `::main`。分支 `编译分支 !defined(__CUDACC_RTC__)`。启动 `proof_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvrtcc/test/nvrtcc_options/use_nvrtc.cu#L33)

<a id="rule-b9f4187456480"></a> `::main`。分支 `编译分支 THRUST_EXAMPLE_DEVICE_SIDE`。启动 `reduce_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/async_reduce.cu#L45)

<a id="rule-cd594275605d3"></a> `::main`。分支 `编译分支 _CCCL_CTK_BELOW(12, 4)，前项的 else 分支`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/green_context/axpy_gc.cu#L98)

<a id="rule-83e22354c7ec2"></a> `::main`。分支 `编译分支 _CCCL_CTK_BELOW(12, 4)，前项的 else 分支`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/green_context/cuda_graph.cu#L66)

<a id="rule-eef33dc387576"></a> `::main`。分支 `编译分支 _CCCL_CTK_BELOW(12, 4)，前项的 else 分支`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/explicit_graph_while.cu#L65)

<a id="rule-8cccb66031a6a"></a> `::main`。分支 `编译分支 _CCCL_CTK_BELOW(12, 4)，前项的 else 分支`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/explicit_graph_while.cu#L69)

<a id="rule-e0348120c024c"></a> `::main`。分支 `编译分支 _CCCL_CTK_BELOW(12, 4)，前项的 else 分支`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/explicit_graph_while.cu#L73)

<a id="rule-54bfa2e50d10d"></a> `::main`。分支 `编译分支 _CCCL_CTK_BELOW(12, 4)，前项的 else 分支`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/explicit_graph_while.cu#L77)

<a id="rule-24519848279b0"></a> `::main`。分支 `编译分支 _CCCL_CTK_BELOW(12, 4)，前项的 else 分支`。启动 `setHandle`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/explicit_graph_while.cu#L81)

<a id="rule-5ce078c399c52"></a> `::main`。分支 `编译分支 _LIBCUDACXX_FORCE_INCLUDE_H，条件分支 (cuda_cluster_size > 1)，前项的 else 分支`。启动 `fake_main_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, cuda_thread_count`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/force_include.h#L110)

<a id="rule-d527425fcb3ed"></a> `::main`。分支 `编译分支 __CUDACC_RTC__`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `2, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvrtcc/examples/demo.cu#L50)

<a id="rule-7ff5cd0ca48b2"></a> `::main`。分支 `编译分支 __CUDACC_RTC__`。启动 `template_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `3, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvrtcc/examples/demo.cu#L58)

<a id="rule-b1f350f5e4df3"></a> `::moeAllToAll`。启动 `moeAllToAllKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L532)

<a id="rule-4e8760e9f56de"></a> `::moeLocalGather`。启动 `kernelPtr`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blockCount, threadsPerBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L912)

<a id="rule-3d75a91b4600b"></a> `::moveIndice`。启动 `moveIndiceDevice`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_alltoall_prepare.cu#L569)

<a id="rule-29ce992824c8c"></a> `::namespace detail::reduce`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `NondeterministicDeviceReduceAtomicKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%llu, %d, 0, %p`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_nondeterministic.cuh#L232)

<a id="rule-cc00a72ae7028"></a> `::populateRandomBuffer`。启动 `populateRandomBufferKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `ceilDiv(threads, 128), 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L4331)

<a id="rule-26d205efb1734"></a> `::print_device_tensor`。启动 `print_device_tensor_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1,1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/helper.h#L146)

<a id="rule-7f1d712fc23af"></a> `::print_info`。分支 `编译分支 _CCCL_CUDA_COMPILATION()，编译分支 THRUST_DEBUG_SYNC_FLAG，条件分支 (count > 0)`。启动 `s`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%u, %d, %d, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/core/agent_launcher.h#L181)

<a id="rule-e413dca1bf853"></a> `::print_info`。分支 `编译分支 _CCCL_CUDA_COMPILATION()，编译分支 THRUST_DEBUG_SYNC_FLAG，条件分支 (count > 0)，前项的 else 分支`。启动 `s`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%u, %d, %d, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/core/agent_launcher.h#L197)

<a id="rule-4c21ccad2f8d1"></a> `::relu_and_activation`。分支 `条件分支 (bias == nullptr)`。启动 `relu_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L223)

<a id="rule-dc2c3ab4e861c"></a> `::relu_and_activation`。分支 `条件分支 (bias == nullptr)`。启动 `relu_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L223)

<a id="rule-9339deec12f13"></a> `::relu_and_activation`。分支 `条件分支 (bias == nullptr)，前项的 else 分支`。启动 `relu_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L225)

<a id="rule-43d1bc67748f8"></a> `::relu_and_activation`。分支 `条件分支 (bias == nullptr)，前项的 else 分支`。启动 `relu_and_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid , BLOCKDIM`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/leaky_bias.h#L225)

<a id="rule-68ed7e86938bd"></a> `::run`。分支 `编译分支 (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 6))，条件分支 (options.iterations > 0)`。启动 `cutlass::delay_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream_arr[device_idx]`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L751)

<a id="rule-da01573da2e71"></a> `::run`。分支 `编译分支 (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 6))，条件分支 (options.iterations > 0)`。启动 `cutlass::delay_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream_arr[device_idx]`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L751)

<a id="rule-c3da14a434d48"></a> `::run`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90A_ENABLED) && \ (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 6))，条件分支 (options.iterations > 0)`。启动 `cutlass::delay_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream_arr[device_idx]`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L752)

<a id="rule-f724a3fd6abfe"></a> `::run`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && \ (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 4))，条件分支 (options.iterations > 0)`。启动 `cutlass::delay_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream_arr[device_idx]`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L752)

<a id="rule-2d30961bd5085"></a> `::runKernel`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L245)

<a id="rule-88da803e61637"></a> `::runKernel`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L269)

<a id="rule-b8aaef2e25b3e"></a> `::runKernel`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L245)

<a id="rule-ab4b519a69f07"></a> `::runKernel`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L269)

<a id="rule-efe06e5637bef"></a> `::simple_copy`。分支 `编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA`。启动 `simple_copy_on_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/dereference.cu#L29)

<a id="rule-e91073529e3a1"></a> `::stencil`。启动 `stencil_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 64, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/stencil/stencil-1D.cu#L90)

<a id="rule-ee2d6919d5b32"></a> `::stencil`。启动 `stencil_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `32, 64, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/05-stencil.cu#L93)

<a id="rule-05b1519c45f47"></a> `::strided_batch_gemm_dispatch_sm89`。启动 `ada_blockwise_gemm::sm89_fp8_bmm_1d1d_impl`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, kSmemSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1629)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
