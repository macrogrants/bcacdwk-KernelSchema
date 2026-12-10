# PORTABLE · 目标分支（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-72d9b5d1cc597"></a> `::cvt_warp_fp8_to_fp4`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L769)

<a id="rule-6a13549a04c6c"></a> `::deepseek_v3_topk_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/noAuxTcKernels.cu#L37)

<a id="rule-cd0898e41fe6f"></a> `::deepseek_v3_topk_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/noAuxTcKernels.cu#L225)

<a id="rule-9c3cd8960e209"></a> `::delay`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/profiler/src/operation_profiler.cu#L687)

<a id="rule-5f72aaed90dfc"></a> `::delay`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/operation_profiler.cu#L715)

<a id="rule-741abf71ef859"></a> `::delay`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/operation_profiler.cu#L715)

<a id="rule-11c18fb35509a"></a> `::dequantize`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && defined(ENABLE_BF16))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L146)

<a id="rule-32718a6566403"></a> `::dequantize`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && defined(ENABLE_BF16))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L196)

<a id="rule-1e729f3481a13"></a> `::dispatch_redux`。分支 `编译分支 GPU_PIPE_ENABLE_REDUX_F32，前项的 else 分支`。此处的编译或版本选择条件为 `compute_103a, sm_103a`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L580)

<a id="rule-e385d315c4e9c"></a> `::dispatch_redux`。分支 `编译分支 GPU_PIPE_ENABLE_REDUX_F32，前项的 else 分支`。此处的编译或版本选择条件为 `compute_103a, sm_103a`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L591)

<a id="rule-36bec1460b3e8"></a> `::dispatch_redux`。分支 `编译分支 GPU_PIPE_ENABLE_REDUX_F32，前项的 else 分支`。此处的编译或版本选择条件为 `compute_103a, sm_103a`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L602)

<a id="rule-274d13cb7b37e"></a> `::dispatch_redux`。分支 `编译分支 GPU_PIPE_ENABLE_REDUX_F32，前项的 else 分支`。此处的编译或版本选择条件为 `compute_103a, sm_103a`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L613)

<a id="rule-07d5ab9dd5d08"></a> `::dmaBufSupported`。分支 `编译分支 CUDA_VERSION >= 11070`。此处的编译或版本选择条件为 `11070`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/init.cc#L403)

<a id="rule-6f3d01af17828"></a> `::doActivationKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2186)

<a id="rule-81c96f3fd3d0d"></a> `::doActivationKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2306)

<a id="rule-65ec4fccbfa9b"></a> `::doca_gpu_dev_verbs_get_warp`。分支 `编译分支 DOCA_GPUNETIO_DEV_VERBS_ONESIDED_CUH，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_onesided.cuh#L651)

<a id="rule-63ee477e86bb9"></a> `::doca_gpu_dev_verbs_put_warp`。分支 `编译分支 DOCA_GPUNETIO_DEV_VERBS_ONESIDED_CUH，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_onesided.cuh#L109)

<a id="rule-c0cd9ece52b99"></a> `::doca_priv_gpu_dev_verbs_poll_cq_at`。分支 `编译分支 DOCA_GPUNETIO_DEV_VERBS_CQ_H，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_cq.cuh#L196)

<a id="rule-a147831ecf210"></a> `::doca_priv_gpu_dev_verbs_poll_one_cq_at`。分支 `编译分支 DOCA_GPUNETIO_DEV_VERBS_CQ_H，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_cq.cuh#L121)

<a id="rule-82f788e348bbb"></a> `::e2m1x2_byte_scaled_e4m3_to_float2`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L346)

<a id="rule-40d4e3cf526bb"></a> `::e2m1x2_byte_to_float2`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L307)

<a id="rule-74587a074f857"></a> `::elect_one_sync`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDACC_VER_MAJOR__ >= 12))`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L771)

<a id="rule-5356c643e4ba5"></a> `::elect_one_sync`。分支 `编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L118)

<a id="rule-2922b21b68239"></a> `::expandInputRowsKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1471)

<a id="rule-dec55d994b207"></a> `::expandInputRowsKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1594)

<a id="rule-138b522a27dd9"></a> `::fadd`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L52)

<a id="rule-0fb0d8e2b7505"></a> `::fadd2`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L31)

<a id="rule-39fc751613053"></a> `::fast_exp`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `10, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/fast_math.h#L883)

<a id="rule-e3b1fa7f11ae9"></a> `::fast_exp`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `10, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/fast_math.h#L883)

<a id="rule-666b9b5457d7d"></a> `::fast_exp`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `10, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/fast_math.h#L896)

<a id="rule-6b7cbc3718720"></a> `::fast_exp`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `10, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/fast_math.h#L896)

<a id="rule-dba66aafc94b7"></a> `::fast_tanh`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/fast_math.h#L934)

<a id="rule-2a8161d27d169"></a> `::fast_tanh`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/fast_math.h#L934)

<a id="rule-34ba450f6edfd"></a> `::fast_tanh`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/fast_math.h#L947)

<a id="rule-89716e89e9f17"></a> `::fast_tanh`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/fast_math.h#L947)

<a id="rule-3702ccb7f9679"></a> `::fast_tanh`。分支 `编译分支 defined(__CUDA_ARCH__)，编译分支 (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/fast_math.h#L911)

<a id="rule-91fcf7f51f810"></a> `::fast_tanh`。分支 `编译分支 defined(__CUDA_ARCH__)，编译分支 (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/fast_math.h#L911)

<a id="rule-1b9c52dbb3ca7"></a> `::fast_tanh`。分支 `编译分支 defined(__CUDA_ARCH__)，编译分支 (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/fast_math.h#L924)

<a id="rule-40d39911b668a"></a> `::fast_tanh`。分支 `编译分支 defined(__CUDA_ARCH__)，编译分支 (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/fast_math.h#L924)

<a id="rule-835046d91266b"></a> `::fence_acq_rel_gpu`。分支 `编译分支 __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L364)

<a id="rule-d435d6e37150f"></a> `::fence_acq_rel_sys`。分支 `编译分支 __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L357)

<a id="rule-4757453a742aa"></a> `::fence_view_async_shared`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L983)

<a id="rule-55e528744a94c"></a> `::ffma2`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L45)

<a id="rule-955329149969f"></a> `::finalizeDeepSeekKernel`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L908)

<a id="rule-c123dc271cc79"></a> `::finalizeKernel`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L639)

<a id="rule-eadf75c70b6e1"></a> `::finalizeKernelVecLoad`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L851)

<a id="rule-ffed0ee10ed30"></a> `::finalizeMoeRoutingKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1761)

<a id="rule-555bbc6b87e06"></a> `::finalizeMoeRoutingKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1802)

<a id="rule-133b6c232b2f6"></a> `::finalizeMoeRoutingNoFillingKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1822)

<a id="rule-707b0cfbedf64"></a> `::finalizeMoeRoutingNoFillingKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1905)

<a id="rule-6f80859b844ac"></a> `::float4_to_fp8_e4m3_packed`。分支 `编译分支 FLASHINFER_FUSED_QK_RMSNORM_ROPE_CUH_，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 890`。此处的编译或版本选择条件为 `890`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L202)

<a id="rule-1033f59e132f2"></a> `::float_to_e8m0`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L291)

<a id="rule-a0f7db06cd1ac"></a> `::fma`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/kernelUtils.h#L65)

<a id="rule-275e765df3097"></a> `::fma2`。分支 `编译分支 DG_IN_CUDA_COMPILATION，编译分支 and (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/math.cuh#L55)

<a id="rule-9511f2df27e39"></a> `::fma_f32x2`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/ssu_mtp_common.cuh#L110)

<a id="rule-ad130dd769242"></a> `::fmaf_rn`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L59)

<a id="rule-c1189e11fc748"></a> `::fmhaReductionKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fmhaReduction.cu#L195)

<a id="rule-5e89a3577e692"></a> `::fmhaReductionKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fmhaReduction.cu#L282)

<a id="rule-04b16e8fac765"></a> `::fmul2`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L38)

<a id="rule-d07377a91cd94"></a> `::fp32_pair_to_e2m1`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L540)

<a id="rule-3b90e2abd0ce8"></a> `::fp32_vec_to_e2m1`。分支 `编译分支 CUDA_VERSION >= 12080，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L560)

<a id="rule-7f4b83acc26ed"></a> `::fp32_vec_to_e2m1`。分支 `编译分支 CUDA_VERSION >= 12080，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L592)

<a id="rule-cc303ac003322"></a> `::fp32_vec_to_e2m1`。分支 `编译分支 CUDA_VERSION >= 12080，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L518)

<a id="rule-ab23dee1791f7"></a> `::fp32_vec_to_e2m1`。分支 `编译分支 CUDA_VERSION >= 12080，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L550)

<a id="rule-940e199f09989"></a> `::fp32_vec_to_e2m1`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L198)

<a id="rule-ad66cc168d47e"></a> `::fp32_vec_to_e2m1`。分支 `编译分支 FLASHINFER_MATH_CUH_，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/math.cuh#L124)

<a id="rule-b6b59a178575c"></a> `::fp32_vec_to_e2m1`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L115)

<a id="rule-f72e7ad740bce"></a> `::fp32_vec_to_e2m1`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L141)

<a id="rule-7af43338deea8"></a> `::fp32_vec_to_e2m1`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L167)

<a id="rule-a246ae6822672"></a> `::fp32_vec_to_e4m3`。分支 `编译分支 FLASHINFER_MATH_CUH_，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/math.cuh#L95)

<a id="rule-6190b1338b0d1"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L75)

<a id="rule-39e962d477cda"></a> `::fp8_gemm_kernel_swapAB`。分支 `编译分支 defined(__CLION_IDE__)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L452)

<a id="rule-2d5acf51f9d69"></a> `::frsqrt`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L66)

<a id="rule-8486f007be578"></a> `::fusedBuildExpertMapsSortFirstTokenKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L372)

<a id="rule-43deb79333f53"></a> `::fusedBuildExpertMapsSortFirstTokenKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L413)

<a id="rule-e6f1818c6c377"></a> `::fused_op`。分支 `编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L832)

<a id="rule-8dc3f74211ec6"></a> `::gdc_launch_dependents`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L66)

<a id="rule-fa6ddf2b5c517"></a> `::gdc_wait`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L60)

<a id="rule-c4f3a72a9578c"></a> `::genericOp`。分支 `条件分支 (tid < nworkers && offset < nelem && !isNetOffload)，编译分支 __CUDA_ARCH__ < 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_simple.h#L223)

<a id="rule-9ab8a02d33fc1"></a> `::getDmaBufFd`。分支 `编译分支 CUDA_VERSION >= 11070`。此处的编译或版本选择条件为 `11070`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host_proxy.cc#L83)

<a id="rule-e92d93d7d62ff"></a> `::getDmaBufFd`。分支 `编译分支 CUDA_VERSION >= 11070，编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host_proxy.cc#L88)

<a id="rule-b7c2c68fb7422"></a> `::getHandleForAddressRangeFlags`。分支 `编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/coll_net.cc#L152)

<a id="rule-15e446ddb0e24"></a> `::getHandleForAddressRangeFlags`。分支 `编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net.cc#L289)

<a id="rule-63a18acee7794"></a> `::get_cuTensorMapEncodeTiled`。分支 `编译分支 NVRTC_JIT_COMPILATION，编译分支 CUDA_VERSION >= 12050`。此处的编译或版本选择条件为 `12050`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/tma_utils.cuh#L80)

<a id="rule-9f4ebfcde89d0"></a> `::get_cu_tensor_map_encode_tiled`。分支 `编译分支 CUDA_VERSION >= 12050`。此处的编译或版本选择条件为 `12050`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/tma.cuh#L49)

<a id="rule-e387f0fdf9ac6"></a> `::globalExpertPrefixSumKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L739)

<a id="rule-18b04e2c67074"></a> `::globalExpertPrefixSumKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L759)

<a id="rule-60daa7a412089"></a> `::globalExpertPrefixSumLargeKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L696)

<a id="rule-9a96ee8bbca74"></a> `::globalExpertPrefixSumLargeKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L725)

<a id="rule-0894691d942df"></a> `::helixAllToAllKernel`。分支 `条件分支 (isSender)，前项的 else 分支，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/helixAllToAll.cu#L416)

<a id="rule-3f2c3c613c21a"></a> `::helixAllToAllKernel`。分支 `条件分支 (isSender)，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/helixAllToAll.cu#L343)

<a id="rule-dac099b21d9dd"></a> `::helixAllToAllKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/helixAllToAll.cu#L336)

<a id="rule-6c0b23408b78a"></a> `::issue_stas`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDACC_VER_MAJOR__ >= 12))`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L732)

<a id="rule-c45583e31b5a8"></a> `::issue_stas`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDACC_VER_MAJOR__ >= 12))`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L741)

<a id="rule-1a0fec85580b6"></a> `::issue_stas`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDACC_VER_MAJOR__ >= 12))`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L750)

<a id="rule-183c7025dc861"></a> `::issue_stas`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDACC_VER_MAJOR__ >= 12))`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L760)

<a id="rule-1de5df5131197"></a> `::lamport_style_one_shot_all_reduce_norm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDA_ARCH__ < 1200))`。此处的编译或版本选择条件为 `900, 1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L711)

<a id="rule-1fd4c51b2371b"></a> `::launch_fast_topk_clusters_exact`。分支 `编译分支 FLASHINFER_TOPK_CLUSTERS_CUH_，编译分支 !defined(__CUDA_ARCH__) &#124;&#124; __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L590)

<a id="rule-b3e6aa9d7bc64"></a> `::launch_fast_topk_clusters_exact_page_table_transform`。分支 `编译分支 FLASHINFER_TOPK_CLUSTERS_CUH_，编译分支 !defined(__CUDA_ARCH__) &#124;&#124; __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L628)

<a id="rule-f4ca024dd8223"></a> `::launch_fast_topk_clusters_exact_ragged_transform`。分支 `编译分支 FLASHINFER_TOPK_CLUSTERS_CUH_，编译分支 !defined(__CUDA_ARCH__) &#124;&#124; __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L664)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ad8ee0625)
