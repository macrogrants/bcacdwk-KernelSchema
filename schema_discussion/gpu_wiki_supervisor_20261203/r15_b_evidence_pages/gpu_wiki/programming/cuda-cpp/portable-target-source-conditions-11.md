# PORTABLE · 目标分支（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-07daac2c0a838"></a> `RunWorkColl<ncclFuncReduceScatter, T, RedOp, NCCL_ALGO_PAT, NCCL_PROTO_SIMPLE>::run`。分支 `编译分支 __CUDA_ARCH__ >= 600`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_scatter.h#L84)

<a id="rule-39d2a24e9dce5"></a> `Scheduler::get_swizzled_block_idx`。分支 `编译分支 __CUDA_ARCH__ < 1000`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/scheduler/gemm.cuh#L132)

<a id="rule-6fee88f6abe79"></a> `Semaphore`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/semaphore.h#L75)

<a id="rule-f701604a396e8"></a> `Semaphore`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/semaphore.h#L75)

<a id="rule-d4687aad06f0a"></a> `Semaphore`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/semaphore.h#L75)

<a id="rule-236ab689b7c79"></a> `Stats`。此处的编译或版本选择条件为 `900, 12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1024)

<a id="rule-03fce3f681383"></a> `TestArray`。分支 `编译分支 __CUDA_ARCH__ >= 520`。此处的编译或版本选择条件为 `520`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L231)

<a id="rule-a1f977804c484"></a> `TestArray`。分支 `编译分支 __CUDA_ARCH__ >= 520`。此处的编译或版本选择条件为 `520`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L231)

<a id="rule-255478aa0d844"></a> `TllmToCutlassTypeAdapter`。分支 `编译分支 defined(ENABLE_FP4)，编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/cutlass_type_conversion.h#L97)

<a id="rule-5d131aac36049"></a> `TopkResults`。分支 `编译分支 FLASHINFER_TOPK_CLUSTERS_CUH_，编译分支 !defined(__CUDA_ARCH__) &#124;&#124; __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L78)

<a id="rule-d117275f29597"></a> `TypeConverter`。分支 `编译分支 ENABLE_BF16，编译分支 __CUDA_ARCH__ >= 800 &#124;&#124; !defined(__CUDA_ARCH__)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaTypeUtils.cuh#L471)

<a id="rule-8eefed746b930"></a> `TypeConverter`。分支 `编译分支 ENABLE_BF16，编译分支 __CUDA_ARCH__ >= 800 &#124;&#124; !defined(__CUDA_ARCH__)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaTypeUtils.cuh#L471)

<a id="rule-43816e92474e5"></a> `Vec2Type`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && defined(ENABLE_BF16))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/preQuantScaleKernel.cu#L30)

<a id="rule-9e3a90c777402"></a> `WgradScaleBiasReluTransform::transform`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/scale_bias_relu_transform.h#L145)

<a id="rule-9f15441011493"></a> `WgradScaleBiasReluTransform::transform`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/scale_bias_relu_transform.h#L145)

<a id="rule-d0b8341899fb3"></a> `WgradScaleBiasReluTransform::transform`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/scale_bias_relu_transform.h#L145)

<a id="rule-1a8602e9688f3"></a> `WmmaToCutlassDataType`。分支 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/wmma.h#L174)

<a id="rule-be12db2429af8"></a> `WmmaToCutlassDataType`。分支 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/wmma.h#L174)

<a id="rule-3a2f128bcd3d2"></a> `WmmaToCutlassDataType`。分支 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/wmma.h#L169)

<a id="rule-92b0dcce1a796"></a> `WmmaToCutlassDataType`。分支 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/wmma.h#L169)

<a id="rule-a84a55d66a69c"></a> `alignas`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L54)

<a id="rule-f2667b9f80a5a"></a> `alignas`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L234)

<a id="rule-32529b86b0e84"></a> `alignas`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L409)

<a id="rule-a5024202bbd5d"></a> `alignas`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L629)

<a id="rule-cebdb796078d7"></a> `alignas`。分支 `编译分支 __CUDA_ARCH__ >= 1000`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L557)

<a id="rule-b7a43572848ef"></a> `alignas`。分支 `编译分支 __CUDA_ARCH__ >= 1000`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L582)

<a id="rule-8c319d085d3b5"></a> `alignas`。分支 `编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L621)

<a id="rule-d3d564b8f3ff2"></a> `alignas`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L227)

<a id="rule-6cb2cf2b94ee8"></a> `alignas`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L401)

<a id="rule-0b52501b99db5"></a> `alignas`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L622)

<a id="rule-b69294806b51a"></a> `alignment_of`。分支 `编译分支 CUDA_VERSION >= 11080`。此处的编译或版本选择条件为 `11080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/platform/platform.h#L586)

<a id="rule-4096e8b265e4f"></a> `alignment_of`。分支 `编译分支 CUDA_VERSION >= 11080，编译分支 CUDA_VERSION >= 13000`。此处的编译或版本选择条件为 `13000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/platform/platform.h#L613)

<a id="rule-8c54fbaffd044"></a> `arch`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L2323)

<a id="rule-05cdb02f14292"></a> `arch`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDACC_VER_MAJOR__ >= 12))`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L2329)

<a id="rule-3a6d9daff9945"></a> `arch_info`。分支 `编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/arch_condition.h#L52)

<a id="rule-84c8af287e882"></a> `arch_info`。分支 `编译分支 __CUDA_ARCH__ >= 900，编译分支 CUDA_VERSION >= 12090`。此处的编译或版本选择条件为 `12090`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/arch_condition.h#L53)

<a id="rule-1a6eae5a80943"></a> `atomic_add<double>::operator()`。分支 `编译分支 !defined(__CUDA_ARCH__)，编译分支 (__CUDA_ARCH__ >= 600)`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/functional.h#L564)

<a id="rule-ac69797e688d0"></a> `atomic_add<half2>::operator()`。分支 `编译分支 !defined(__CUDA_ARCH__) &#124;&#124; (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 600))`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/functional.h#L587)

<a id="rule-463c591f90dd5"></a> `bf16x16`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200))`。此处的编译或版本选择条件为 `1000, 1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/common.h#L84)

<a id="rule-fe1cd92b639cb"></a> `bf16x16`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000))`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/common.h#L80)

<a id="rule-d3da4f312989f"></a> `bf16x16`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/common.h#L66)

<a id="rule-7c01fd5a2a759"></a> `bf16x16`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/common.h#L68)

<a id="rule-ed208c263dc44"></a> `bf16x16`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900 && __CUDA_ARCH__ < 1000))`。此处的编译或版本选择条件为 `900, 1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/common.h#L76)

<a id="rule-3d3a26b3e373d"></a> `bf16x16`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/common.h#L72)

<a id="rule-bb448f68b53e9"></a> `bfloat16_t::bfloat16_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/bfloat16.h#L117)

<a id="rule-361595f7e0229"></a> `bfloat16_t::bfloat16_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L118)

<a id="rule-7a6b83050a8a6"></a> `bfloat16_t::bfloat16_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L118)

<a id="rule-817aa94bd3f2a"></a> `bfloat16_t::bfloat16_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && (__CUDACC_VER_MAJOR__ >= 11)`。此处的编译或版本选择条件为 `800, 11`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L118)

<a id="rule-9ddbb03d5978d"></a> `cg`。分支 `编译分支 !defined(__CUDA_ARCH__) &#124;&#124; __CUDA_ARCH__ >= 600`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L63)

<a id="rule-961310fb7600c"></a> `common`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L187)

<a id="rule-1141e35d0e32c"></a> `common`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L187)

<a id="rule-6f448f01b34a8"></a> `common`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L280)

<a id="rule-c7faa1891fa69"></a> `common`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L280)

<a id="rule-a5fc0ed263825"></a> `cp_async`。分支 `编译分支 FLASHINFER_CP_ASYNC_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 11)，编译分支 (!defined(__CUDA_ARCH__) &#124;&#124; (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/cp_async.cuh#L38)

<a id="rule-aade8a547f7dc"></a> `cutlass_dtype`。分支 `编译分支 FLASHINFER_CUTLASS_UTILS_CUH_，编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/cutlass_utils.cuh#L77)

<a id="rule-34620913fb9c5"></a> `deep_gemm`。分支 `编译分支 CUDART_VERSION >= 12080 and defined(DG_JIT_USE_RUNTIME_API)，前项的 else 分支，编译分支 CUDA_VERSION >= 12040`。此处的编译或版本选择条件为 `12040`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/handle.hpp#L124)

<a id="rule-94ea1b3ec238a"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L1478)

<a id="rule-16a0c805cfc1c"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L1514)

<a id="rule-bc32f49a69f43"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L1549)

<a id="rule-345ca57ac242b"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L1472)

<a id="rule-82eaa67193479"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L1508)

<a id="rule-f44363cc65608"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L1543)

<a id="rule-e2b7c512b222d"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L1490)

<a id="rule-7a12afc358c66"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L1526)

<a id="rule-d06c1c222b6e4"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L1561)

<a id="rule-3ecbd2748efd4"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L1472)

<a id="rule-ea99dfd54c5b7"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L1508)

<a id="rule-40abe19b8e505"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L1543)

<a id="rule-e201efd9a6516"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L1457)

<a id="rule-c1d2495fe0b4e"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L1493)

<a id="rule-a6f48a77c89a0"></a> `divides<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L1528)

<a id="rule-0523400515470"></a> `fast_exp_op`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `10, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/fast_math.h#L954)

<a id="rule-a2ad5bf221bcf"></a> `fast_exp_op`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `10, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/fast_math.h#L954)

<a id="rule-b7a26a13b879a"></a> `fast_exp_op`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `10, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/fast_math.h#L967)

<a id="rule-8fd71b6584c53"></a> `fast_exp_op`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 10) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `10, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/fast_math.h#L967)

<a id="rule-32daaadc7270c"></a> `fast_tanh_op`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/fast_math.h#L1009)

<a id="rule-d20a1320a9a1f"></a> `fast_tanh_op`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/fast_math.h#L1009)

<a id="rule-fd809e1ca3bba"></a> `fast_tanh_op`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/fast_math.h#L1022)

<a id="rule-48596b7a81791"></a> `fast_tanh_op`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDACC_VER_MAJOR__ >= 11) && (__CUDA_ARCH__ >= 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/fast_math.h#L1022)

<a id="rule-f1096d2134af8"></a> `flashinfer`。分支 `编译分支 VEC_DTYPES_CUH_，编译分支 (!defined(__CUDA_ARCH__) &#124;&#124; (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L32)

<a id="rule-23777ce9fc310"></a> `half_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L199)

<a id="rule-904edb2bbad03"></a> `half_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L305)

<a id="rule-7ad73f437bb43"></a> `half_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L189)

<a id="rule-726f2fd3fdd09"></a> `half_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L295)

<a id="rule-5dc146625c625"></a> `half_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L189)

<a id="rule-1aebf4e3e4a4a"></a> `half_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L295)

<a id="rule-82195e5f8d638"></a> `half_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L189)

<a id="rule-ac52ece8eb434"></a> `half_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L295)

<a id="rule-d4a3689830931"></a> `half_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L189)

<a id="rule-10a8d30fc91ca"></a> `half_t`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L295)

<a id="rule-be6b782462b29"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L206)

<a id="rule-d50280f2bc5e2"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L287)

<a id="rule-e955805fdabc9"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L297)

<a id="rule-2f7d3a642bdcd"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/half.h#L312)

<a id="rule-9e398d06f971f"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L196)

<a id="rule-0d5ef7fbec2ee"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L277)

<a id="rule-517f5b708ef11"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L287)

<a id="rule-d79fc25ec757d"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L302)

<a id="rule-a45b9bd45e21a"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L196)

<a id="rule-5a6bdf2ad11e9"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L277)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ad8ee0625)
