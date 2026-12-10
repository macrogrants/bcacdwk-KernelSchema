# PORTABLE · 目标分支（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5d3996ab3e7b6"></a> `ArrayMaximum<bfloat16_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L222)

<a id="rule-7689fd60a93e0"></a> `ArrayMaximum<bfloat16_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L257)

<a id="rule-b9b2961323322"></a> `ArrayMaximum<bfloat16_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L222)

<a id="rule-8d1536bd480f0"></a> `ArrayMaximum<bfloat16_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L257)

<a id="rule-4a67125dc74ab"></a> `ArrayMaximum<half_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L137)

<a id="rule-eaa0f57d1381c"></a> `ArrayMaximum<half_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L174)

<a id="rule-1fd46ba9aba29"></a> `ArrayMaximum<half_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L137)

<a id="rule-0d585e1814e4f"></a> `ArrayMaximum<half_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L174)

<a id="rule-34c799aad6694"></a> `ArrayMaximum<half_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L137)

<a id="rule-3d028ce5b8a2b"></a> `ArrayMaximum<half_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L174)

<a id="rule-e3b0ca737c264"></a> `Arrive_wait::bar_arrive_dsmem`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L872)

<a id="rule-c5dd8c6d7d887"></a> `Arrive_wait::bar_arrive_dsmem`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L884)

<a id="rule-fced9926a2ced"></a> `Arrive_wait::bar_arrive_normal`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L907)

<a id="rule-8f7e48974d313"></a> `Arrive_wait::bar_arrive_set_transactioncnt`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L923)

<a id="rule-be1d469555362"></a> `Arrive_wait::bar_arrive_set_transactioncnt`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L937)

<a id="rule-ef7bfec983833"></a> `Arrive_wait::bar_peek`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L819)

<a id="rule-c0e50df74f94b"></a> `Arrive_wait::bar_peek`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L836)

<a id="rule-bf7726612643a"></a> `Arrive_wait::bar_wait`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L854)

<a id="rule-38e63625af3bf"></a> `AtomicLock::acquire`。分支 `条件分支 (thread_id == 0)，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L198)

<a id="rule-d44d097ac83d6"></a> `AtomicLock::acquire`。分支 `条件分支 (thread_id == 0)，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L198)

<a id="rule-b2ea20c9672bd"></a> `AtomicLock::release`。分支 `条件分支 (thread_id == 0)，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L208)

<a id="rule-2f8fd58842c10"></a> `AtomicLock::release`。分支 `条件分支 (thread_id == 0)，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L208)

<a id="rule-030cc327fe7bd"></a> `BlockScaleColHelper`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1708)

<a id="rule-7f6486c29371d"></a> `BlockScaleRowHelper`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1603)

<a id="rule-b03580b3386e2"></a> `BytePackOf`。分支 `编译分支 __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L232)

<a id="rule-5898657456808"></a> `BytePackOf`。分支 `编译分支 __CUDA_ARCH__ >= 900 && CUDART_VERSION >= 12010`。此处的编译或版本选择条件为 `900, 12010`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L377)

<a id="rule-bfa49d28f9846"></a> `CUtensorMap_st`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900 && (__CUDACC_VER_MAJOR__ >= 12)`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L151)

<a id="rule-7cf8de6b6b51b"></a> `ConstSubbyteReference`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L341)

<a id="rule-89426285c9724"></a> `ConstSubbyteReference`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L304)

<a id="rule-ec885c06ffbd6"></a> `ConstSubbyteReference`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L341)

<a id="rule-c5a76d8f9dfa7"></a> `ConstSubbyteReference`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L341)

<a id="rule-f9010c6dd64db"></a> `Converter<float2, nv_bfloat162>::convert`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L281)

<a id="rule-fe5c51f1e8bc3"></a> `Converter<float2, nv_bfloat162>::convert`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L260)

<a id="rule-a7d8674532d64"></a> `Copy2DDescriptorParams`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/tma.cuh#L98)

<a id="rule-08d91b1d77b10"></a> `CutlassToTllmTypeAdapter`。分支 `编译分支 defined(ENABLE_FP4)，编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/cutlass_type_conversion.h#L138)

<a id="rule-356d98b27a778"></a> `CutlassToWmmaDataType`。分支 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/wmma.h#L91)

<a id="rule-0d295ad53dfd0"></a> `CutlassToWmmaDataType`。分支 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/wmma.h#L91)

<a id="rule-818071bfbe75c"></a> `CutlassToWmmaDataType`。分支 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/wmma.h#L86)

<a id="rule-033ec571d5513"></a> `CutlassToWmmaDataType`。分支 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/wmma.h#L86)

<a id="rule-87d835916d9a1"></a> `ElementwiseInnerProduct< gemm::GemmShape<2, 2, 1>, 1, half_t, half_t, half_t, arch::OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/thread/depthwise_mma.h#L120)

<a id="rule-7230d92f86cfc"></a> `ElementwiseInnerProduct< gemm::GemmShape<2, 2, 1>, 1, half_t, half_t, half_t, arch::OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/thread/depthwise_mma.h#L120)

<a id="rule-56aa674174b0a"></a> `ElementwiseInnerProduct< gemm::GemmShape<2, 2, 1>, 1, half_t, half_t, half_t, arch::OpMultiplyAdd>::operator()`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/thread/depthwise_mma.h#L120)

<a id="rule-ea92e38b514ce"></a> `FLASH_NAMESPACE`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L19)

<a id="rule-ceba08e476483"></a> `FLASH_NAMESPACE`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L17)

<a id="rule-f76b57f8853f9"></a> `FLASH_NAMESPACE`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L17)

<a id="rule-d1cfe3e02ac54"></a> `FLASH_NAMESPACE`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L52)

<a id="rule-740028494d657"></a> `FLASH_NAMESPACE`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L64)

<a id="rule-270a66b655c56"></a> `FP4Converter`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L323)

<a id="rule-5da824a84f5e8"></a> `FP8Converter`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L413)

<a id="rule-db903beb9dc9a"></a> `FastInterleavedAndBiasedNumericArrayConverter<bfloat16_t, uint4b_t, 8>::convert`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L311)

<a id="rule-14c24ffa22baa"></a> `FastInterleavedAndBiasedNumericArrayConverter<bfloat16_t, uint8_t, 4>::convert`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L118)

<a id="rule-d170b34556d12"></a> `Flash_kernel_traits`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 750`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L39)

<a id="rule-50d830453ba20"></a> `Flash_kernel_traits`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L18)

<a id="rule-3e613d99f0220"></a> `Flash_kernel_traits`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L29)

<a id="rule-9d50d0389bd76"></a> `FpropScaleBiasReluTransform::transform`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/scale_bias_relu_transform.h#L85)

<a id="rule-5f62b1fb01c50"></a> `FpropScaleBiasReluTransform::transform`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/scale_bias_relu_transform.h#L85)

<a id="rule-3fd410e256fd9"></a> `FpropScaleBiasReluTransform::transform`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/scale_bias_relu_transform.h#L85)

<a id="rule-15f3c9822d477"></a> `FuncPreMulSum`。分支 `编译分支 defined(__CUDA_FP8_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L614)

<a id="rule-001d8480d04f6"></a> `FuncPreMulSum<__nv_bfloat16>`。分支 `编译分支 defined(__CUDA_BF16_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L594)

<a id="rule-577001121c70d"></a> `FuncPreMulSum<half>`。分支 `编译分支 __CUDA_ARCH__ >= 530 && __CUDA_ARCH__ != 610`。此处的编译或版本选择条件为 `530, 610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L569)

<a id="rule-6efd151bb6909"></a> `FuncSumPostDiv`。分支 `编译分支 defined(__CUDA_FP8_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L835)

<a id="rule-fd73f9b485605"></a> `FuncSumPostDiv<__nv_bfloat16>`。分支 `编译分支 defined(__CUDA_BF16_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L772)

<a id="rule-a06695e86a317"></a> `FuncSumPostDiv<half>`。分支 `编译分支 __CUDA_ARCH__ >= 530 && __CUDA_ARCH__ != 610`。此处的编译或版本选择条件为 `530, 610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L794)

<a id="rule-788f491d91d80"></a> `FusedOp::operator()`。分支 `编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L993)

<a id="rule-003f54c010e6b"></a> `FusedOp::rms_norm`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1162)

<a id="rule-f7c5a9ec1c288"></a> `GenericBarrier::ld_acquire`。分支 `编译分支 (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/barrier.h#L100)

<a id="rule-9a45e34ee69d4"></a> `GenericBarrier::ld_acquire`。分支 `编译分支 (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/barrier.h#L100)

<a id="rule-9974ab9094f31"></a> `GenericBarrier::ld_acquire`。分支 `编译分支 (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L100)

<a id="rule-682efe8d19838"></a> `GenericBarrier::red_release`。分支 `编译分支 (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/barrier.h#L118)

<a id="rule-6b11a1ede0215"></a> `GenericBarrier::red_release`。分支 `编译分支 (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/barrier.h#L118)

<a id="rule-3a15016e90c0d"></a> `GenericBarrier::red_release`。分支 `编译分支 (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L118)

<a id="rule-6cb8635e6db05"></a> `IndexHelper::IndexHelper`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1314)

<a id="rule-e576a678659b9"></a> `KernelTraits`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1703)

<a id="rule-0ae7c966ba513"></a> `KernelTraits`。分支 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支，编译分支 (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2005)

<a id="rule-455745534c415"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2202)

<a id="rule-1c4e7583a2c9e"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2321)

<a id="rule-3a076238cc622"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2602)

<a id="rule-5402e0e998382"></a> `KernelTraits`。分支 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支，编译分支 (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2605)

<a id="rule-fdb26dfa8ab67"></a> `LayernormScaleBiasTransform::transform`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L90)

<a id="rule-1225be70fc7d1"></a> `LayernormScaleBiasTransform::transform`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L90)

<a id="rule-527fe13871f4c"></a> `LayernormScaleBiasTransform::transform`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L90)

<a id="rule-0f0ae31064afe"></a> `LoadImpl`。分支 `编译分支 NCCL_CHECK_CUDACC，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L58)

<a id="rule-5274e8a12e7d4"></a> `LoadImpl`。分支 `编译分支 NCCL_CHECK_CUDACC，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L649)

<a id="rule-b507aa13fed60"></a> `LoadImpl::run`。分支 `编译分支 NCCL_CHECK_CUDACC，编译分支 __CUDA_ARCH__ < 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L32)

<a id="rule-9e5aacfdfdafc"></a> `LoadMultimem_BigPackSize`。此处的编译或版本选择条件为 `1000, 1010, 1000, 1010, 1200, 1210`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L1207)

<a id="rule-dba3c8cafe273"></a> `MBBuf`。分支 `编译分支 SPEC_DEC，前项的 else 分支，编译分支 __CUDA_ARCH__ == 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2746)

<a id="rule-584b953d4d165"></a> `MBBuf`。分支 `编译分支 SPEC_DEC，编译分支 __CUDA_ARCH__ == 900 && M_TILESIZE == 16`。此处的编译或版本选择条件为 `900, 16`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2740)

<a id="rule-92a1fde9f053f"></a> `MBarrier`。分支 `编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L281)

<a id="rule-59b6b5ea358c2"></a> `MBarrier::mha::conditional_t<scope == Scope::CTA, ArrivalToken, void> arrive`。分支 `编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L71)

<a id="rule-09bd3782850e6"></a> `MBarrier::mha::conditional_t<scope == Scope::CTA, ArrivalToken, void> arrive_tx`。分支 `编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L173)

<a id="rule-faf7f3be411b3"></a> `MBarrier::mha::conditional_t<scope == Scope::CTA, ArrivalToken, void> arrive_tx_relaxed`。分支 `编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L151)

<a id="rule-62f40e635ae9d"></a> `MBarrier::remoteArrive`。分支 `编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L137)

<a id="rule-0bff5defe0c51"></a> `MBarrier::wait`。分支 `编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L338)

<a id="rule-437d92690a003"></a> `MBarrier::wait_parity`。分支 `编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L348)

<a id="rule-93f6fbdd93933"></a> `MBarrierPair`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L690)

<a id="rule-7e16ab1e88c56"></a> `MmaTensorOp`。分支 `编译分支 defined(__CUDA_ARCH__) && ((__CUDA_ARCH__ < 800) &#124;&#124; (__CUDA_ARCH__ == 890))`。此处的编译或版本选择条件为 `800, 890`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op.h#L220)

<a id="rule-9232bfc26046c"></a> `MmaTensorOp`。分支 `编译分支 defined(__CUDA_ARCH__) && ((__CUDA_ARCH__ < 800) &#124;&#124; (__CUDA_ARCH__ == 890))`。此处的编译或版本选择条件为 `800, 890`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op.h#L220)

<a id="rule-297f5973305c8"></a> `MmaTensorOp`。分支 `编译分支 defined(__CUDA_ARCH__) && ((__CUDA_ARCH__ < 800) &#124;&#124; (__CUDA_ARCH__ == 890))`。此处的编译或版本选择条件为 `800, 890`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op.h#L220)

<a id="rule-333ee22b3ef64"></a> `MmaTensorOp`。分支 `编译分支 defined(__CUDA_ARCH__) && ((__CUDA_ARCH__ < 800) &#124;&#124; (__CUDA_ARCH__ == 890))`。此处的编译或版本选择条件为 `800, 890`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op.h#L220)

<a id="rule-b528970cfa2cb"></a> `MmaTensorOp`。分支 `编译分支 defined(__CUDA_ARCH__) && ((__CUDA_ARCH__ < 800) &#124;&#124; (__CUDA_ARCH__ == 890))，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 1200)`。此处的编译或版本选择条件为 `1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op.h#L222)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ad8ee0625)
