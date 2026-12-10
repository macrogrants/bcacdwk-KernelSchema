# PORTABLE · 目标分支（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c9fc123b8a756"></a> `::__nv_bfloat16 cuda_max`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L342)

<a id="rule-269b88b8f5372"></a> `::__nv_bfloat16 cuda_max`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L340)

<a id="rule-bcbf78138d2ad"></a> `::__nv_bfloat16 cuda_max`。分支 `编译分支 ENABLE_BF16，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaTypeUtils.cuh#L514)

<a id="rule-37d7f6d4a6833"></a> `::__nv_bfloat16 cuda_max`。分支 `编译分支 ENABLE_BF16，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaTypeUtils.cuh#L514)

<a id="rule-a4377d39da9bf"></a> `::__nv_bfloat16 ldg`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaTypeUtils.cuh#L50)

<a id="rule-4355bf4ba1332"></a> `::__nv_bfloat16 ldg`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaTypeUtils.cuh#L50)

<a id="rule-2649e2236655c"></a> `::__nv_bfloat162 bf162bf162`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L77)

<a id="rule-67aae59d76b1d"></a> `::__nv_bfloat162 bf162bf162`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L77)

<a id="rule-eddbe1e42d4fb"></a> `::__nv_bfloat162 bf162bf162`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L233)

<a id="rule-26e5720660288"></a> `::__nv_bfloat162 bf162bf162`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L231)

<a id="rule-c9d2ee783910d"></a> `::__nv_bfloat162 bf16exp2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L176)

<a id="rule-66e9215d4dfdd"></a> `::__nv_bfloat162 bf16exp2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L176)

<a id="rule-5214003560a57"></a> `::__nv_bfloat162 bf16hadd2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L88)

<a id="rule-ae888d524d66f"></a> `::__nv_bfloat162 bf16hadd2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L218)

<a id="rule-0cd1a751498a1"></a> `::__nv_bfloat162 bf16hadd2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L88)

<a id="rule-98e4a76fcb64f"></a> `::__nv_bfloat162 bf16hadd2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L218)

<a id="rule-23e8fffcee389"></a> `::__nv_bfloat162 bf16hfma2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L152)

<a id="rule-1f9ca880769f2"></a> `::__nv_bfloat162 bf16hfma2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L257)

<a id="rule-102e7e6073cc0"></a> `::__nv_bfloat162 bf16hfma2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L152)

<a id="rule-5745285539822"></a> `::__nv_bfloat162 bf16hfma2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L257)

<a id="rule-6313c420f94b7"></a> `::__nv_bfloat162 bf16hmul2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L130)

<a id="rule-e6bdfc8cba783"></a> `::__nv_bfloat162 bf16hmul2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L241)

<a id="rule-844db31ec15ff"></a> `::__nv_bfloat162 bf16hmul2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L130)

<a id="rule-980fb8cd520a7"></a> `::__nv_bfloat162 bf16hmul2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L241)

<a id="rule-0b22d16475e21"></a> `::__nv_bfloat162 bf16hsub2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L109)

<a id="rule-6c3dc3c0e8766"></a> `::__nv_bfloat162 bf16hsub2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L109)

<a id="rule-deaf37b4cd24d"></a> `::__nv_bfloat162 float22bf162`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L69)

<a id="rule-2c9a58ba51bef"></a> `::__nv_bfloat162 float22bf162`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L69)

<a id="rule-ef2cbb0f7a74b"></a> `::__nv_bfloat162 float22bf162`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L254)

<a id="rule-6491748a80e4f"></a> `::__nv_bfloat162 float22bf162`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L252)

<a id="rule-a6a2f13ebd181"></a> `::__nv_bfloat162 ldg`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaTypeUtils.cuh#L41)

<a id="rule-583c4bff2c521"></a> `::__nv_bfloat162 ldg`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaTypeUtils.cuh#L41)

<a id="rule-d86cd95016426"></a> `::accumulate`。分支 `编译分支 and (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/utils.cuh#L53)

<a id="rule-004923d25a8a2"></a> `::acqBulk`。分支 `编译分支 (defined __CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L933)

<a id="rule-24b2238f6ff13"></a> `::act_and_mul_kernel`。分支 `编译分支 FLASHINFER_ACTIVATION_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/activation.cuh#L36)

<a id="rule-c46e140573766"></a> `::act_and_mul_kernel`。分支 `编译分支 FLASHINFER_ACTIVATION_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/activation.cuh#L61)

<a id="rule-46c95ccce5ebd"></a> `::activationDeepSeekKernel`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L210)

<a id="rule-6ab210b50fdfb"></a> `::activationKernel`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L63)

<a id="rule-94760576cc513"></a> `::add_pointer_offset`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1483)

<a id="rule-f0421b42fc211"></a> `::add_pointer_offset`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2303)

<a id="rule-c61333e0916a9"></a> `::add_pointer_offset`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2303)

<a id="rule-1eac63ebad726"></a> `::allreduce_fusion_kernel_oneshot_lamport`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1354)

<a id="rule-423fcf5716873"></a> `::allreduce_fusion_kernel_oneshot_lamport`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1401)

<a id="rule-ed73d9a5c9979"></a> `::allreduce_fusion_kernel_twoshot_sync`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1421)

<a id="rule-aca3d93068272"></a> `::allreduce_fusion_kernel_twoshot_sync`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1467)

<a id="rule-1042860a059d2"></a> `::allreduce_fusion_op`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1720)

<a id="rule-28c1b788aefae"></a> `::allreduce_fusion_op`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1731)

<a id="rule-4bd9f1345ba79"></a> `::apply_per_channel_scale`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/preQuantScaleKernel.cu#L57)

<a id="rule-dd9422a936007"></a> `::arriveCounter`。分支 `条件分支 (tid == 0)，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000))`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L333)

<a id="rule-320a9cc30c2f8"></a> `::arriveCounter`。分支 `条件分支 (tid == 0)，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000))，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 700))`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L336)

<a id="rule-188d43a0d31bc"></a> `::arrive_DSMEM_barrier`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L1010)

<a id="rule-3bd6ced1ce4fa"></a> `::arrive_DSMEM_barrier_and_set_tx_cnt`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L1019)

<a id="rule-12471299f555a"></a> `::arrive_barrier`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L1002)

<a id="rule-bf7dedf7563dd"></a> `::aten_dtype_to_tensor_map_dtype`。分支 `编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/runtime_utils.hpp#L86)

<a id="rule-3fea55c613fae"></a> `::atom_add_release`。分支 `编译分支 FLASHINFER_TOPK_CUH_，编译分支 (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L107)

<a id="rule-bcb3bd70e5069"></a> `::bar_create`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L796)

<a id="rule-bed5c13c21a13"></a> `::bf1622float2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L29)

<a id="rule-7f481d91c9170"></a> `::bf1622float2`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L29)

<a id="rule-aeb865a77623a"></a> `::bf1622float2`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L168)

<a id="rule-ed229d0a670e9"></a> `::bf1622float2`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L166)

<a id="rule-c20d0701429dd"></a> `::bf1622int16`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L40)

<a id="rule-bec8458dc8f97"></a> `::bf1622int16`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L40)

<a id="rule-1b497d901432d"></a> `::bf1622int16`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L189)

<a id="rule-5f1afc6653e75"></a> `::bf1622int16`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L187)

<a id="rule-84bd6c9c5732d"></a> `::blockExpertPrefixSumKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L613)

<a id="rule-75ecd18114d82"></a> `::blockExpertPrefixSumKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L642)

<a id="rule-12eb4eb29a428"></a> `::buildMinLatencyActiveExpertMapsKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L217)

<a id="rule-0caecd9a38bcd"></a> `::buildMinLatencyActiveExpertMapsKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L310)

<a id="rule-fde4b095d99c5"></a> `::cga_arrive`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L969)

<a id="rule-00fe6277cc66a"></a> `::cga_sync`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L963)

<a id="rule-7548c734fff68"></a> `::cga_wait`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L975)

<a id="rule-4611692ad2d48"></a> `::computeCommonAlignment`。分支 `编译分支 NCCL_CHECK_CUDACC，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L48)

<a id="rule-32046ae47dea8"></a> `::computeStridesTmaWarpSpecializedKernel`。分支 `条件分支 (gemm_m == 0)，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1349)

<a id="rule-6c1134ff3cbbc"></a> `::computeStridesTmaWarpSpecializedKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1309)

<a id="rule-aca2816579304"></a> `::computeStridesTmaWarpSpecializedKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1399)

<a id="rule-2b1b60089b15d"></a> `::convertSfCommon`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L492)

<a id="rule-30be91237685e"></a> `::convert_type_relu`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L263)

<a id="rule-f6507ffdf34e3"></a> `::cooperative_1x128_by_128x128_fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L255)

<a id="rule-04e3e5cc56bcd"></a> `::copy`。分支 `条件分支 (not kIs3DTMA)，前项的 else 分支，条件分支 (num_tma_multicast == 1)，前项的 else 分支，编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ >= 1000))`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/tma_copy.cuh#L68)

<a id="rule-2916e46a5f337"></a> `::copy`。分支 `条件分支 (not kIs3DTMA)，前项的 else 分支，条件分支 (num_tma_multicast == 1)，前项的 else 分支，编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ >= 1000))，编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/tma_copy.cuh#L77)

<a id="rule-58c216600c3d0"></a> `::copy`。分支 `条件分支 (not kIs3DTMA)，条件分支 (num_tma_multicast == 1)，前项的 else 分支，编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ >= 1000))`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/tma_copy.cuh#L37)

<a id="rule-eefa4ae69540c"></a> `::copy`。分支 `条件分支 (not kIs3DTMA)，条件分支 (num_tma_multicast == 1)，前项的 else 分支，编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ >= 1000))，编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/tma_copy.cuh#L46)

<a id="rule-87c95cc74b13a"></a> `::cp_async_bulk_commit_group`。分支 `编译分支 defined(__CUDACC__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L163)

<a id="rule-5ad12eab75363"></a> `::cp_async_bulk_g2s`。分支 `编译分支 defined(__CUDACC__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L144)

<a id="rule-06c73d0378a61"></a> `::cp_async_bulk_s2g`。分支 `编译分支 defined(__CUDACC__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L154)

<a id="rule-71b169ea781b8"></a> `::cp_async_bulk_wait_group`。分支 `编译分支 defined(__CUDACC__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L170)

<a id="rule-f6aa0447aec91"></a> `::cp_async_bulk_wait_group_read`。分支 `编译分支 defined(__CUDACC__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L177)

<a id="rule-3fb797c8d375a"></a> `::cp_async_commit_group`。分支 `编译分支 defined(__CUDACC__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L126)

<a id="rule-51d337b4f9350"></a> `::cp_async_wait_group`。分支 `编译分支 defined(__CUDACC__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cudaAsyncOps.cuh#L133)

<a id="rule-0bad1cd3d658a"></a> `::cvt_quant_get_sf_out_offset`。分支 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L266)

<a id="rule-5c34290557477"></a> `::cvt_quant_get_sf_out_offset`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1050)

<a id="rule-8db83f1437e61"></a> `::cvt_quant_to_fp4_get_sf_out_offset`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1099)

<a id="rule-0d51fcf07a270"></a> `::cvt_quant_to_fp4_get_sf_out_offset`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L493)

<a id="rule-bcba6c8e13b99"></a> `::cvt_quant_to_fp4_get_sf_out_offset`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L471)

<a id="rule-0fc4909abc600"></a> `::cvt_rni_sat_s8`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/conversion.cuh#L412)

<a id="rule-a56f392174cec"></a> `::cvt_rs_e4m3x4_f32`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000 && defined(__CUDA_ARCH_FEAT_SM100_ALL)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/conversion.cuh#L384)

<a id="rule-43e74972b12e2"></a> `::cvt_rs_f16_f32`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000 && defined(__CUDA_ARCH_FEAT_SM100_ALL)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/conversion.cuh#L193)

<a id="rule-5b3b92f6d6a35"></a> `::cvt_rs_f16x2_f32`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000 && defined(__CUDA_ARCH_FEAT_SM100_ALL)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/conversion.cuh#L217)

<a id="rule-c75627c27c598"></a> `::cvt_warp_fp16_to_fp4`。分支 `编译分支 CUDA_VERSION >= 12080，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L626)

<a id="rule-c1bdd5d14c43f"></a> `::cvt_warp_fp16_to_fp4`。分支 `编译分支 CUDA_VERSION >= 12080，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L584)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ad8ee0625)
