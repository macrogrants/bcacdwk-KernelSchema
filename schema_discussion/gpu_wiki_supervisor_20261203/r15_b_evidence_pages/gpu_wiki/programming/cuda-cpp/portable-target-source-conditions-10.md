# PORTABLE · 目标分支（10）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1031df2d1e3bd"></a> `MmaTensorOp`。分支 `编译分支 defined(__CUDA_ARCH__) && ((__CUDA_ARCH__ < 800) &#124;&#124; (__CUDA_ARCH__ == 890))，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 1200)`。此处的编译或版本选择条件为 `1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op.h#L222)

<a id="rule-17557a31747fb"></a> `MmaTensorOpComputeBWithF16::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L228)

<a id="rule-ac3c095ea53a9"></a> `MmaTensorOpComputeBWithF16::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L246)

<a id="rule-ec00133eb6cd2"></a> `MmaWithReductionTensorOp::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L243)

<a id="rule-ecee0d17fc037"></a> `MmaWithReductionTensorOp::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L243)

<a id="rule-9f323a894229b"></a> `MmaWithReductionTensorOp::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L243)

<a id="rule-e0dfb60ef8335"></a> `MmaWithReductionTensorOp::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L245)

<a id="rule-483c77a6420d8"></a> `MmaWithReductionTensorOp::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L245)

<a id="rule-2f1c4e3a41009"></a> `MmaWithReductionTensorOp::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L245)

<a id="rule-95fba229f5014"></a> `MmaWithReductionTensorOp::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L402)

<a id="rule-3b3095fac442c"></a> `MmaWithReductionTensorOp::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L402)

<a id="rule-ce2ae06a632de"></a> `MmaWithReductionTensorOp::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L402)

<a id="rule-88c9d5edbe457"></a> `MmaWithReductionTensorOp::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L420)

<a id="rule-a682d7c97b2a3"></a> `MmaWithReductionTensorOp::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L420)

<a id="rule-9c8f45492de91"></a> `MmaWithReductionTensorOp::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L420)

<a id="rule-f1920628968df"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `720`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1058)

<a id="rule-35a1e5a3490cd"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `720`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1171)

<a id="rule-393c50d0255eb"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `720`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1171)

<a id="rule-95432e7c17ca6"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `720`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1171)

<a id="rule-a328d642bd379"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `720`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1171)

<a id="rule-8c075ebcf7910"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `720`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1171)

<a id="rule-344f91ff84b13"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2348)

<a id="rule-e922aa95654bc"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4771)

<a id="rule-2b930e79a01b6"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4143)

<a id="rule-0fccee5241d1d"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4142)

<a id="rule-e7a2b3357a208"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4142)

<a id="rule-e9f58ef9d0505"></a> `NumericArrayConverter`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4790)

<a id="rule-94cb6e334fc3e"></a> `NumericArrayConverter`。分支 `编译分支 defined(CUDA_PTX_FP4FP6_CVT_ENABLED) && __CUDA_ARCH__ >= 1100`。此处的编译或版本选择条件为 `1100`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3689)

<a id="rule-11162748a1f1d"></a> `NumericArrayConverter`。分支 `编译分支 defined(CUDA_PTX_FP4FP6_CVT_ENABLED) && __CUDA_ARCH__ >= 1100`。此处的编译或版本选择条件为 `1100`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3708)

<a id="rule-d439325e72c78"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L986)

<a id="rule-06aac6eed16d0"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3305)

<a id="rule-26dcc4bc4f335"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1071)

<a id="rule-70af754e2b298"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7238)

<a id="rule-706bb29ffcece"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1071)

<a id="rule-e141134ca7ba9"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6191)

<a id="rule-e159ed6ce1e12"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1071)

<a id="rule-6ddb7dc0ae98e"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6307)

<a id="rule-87b3d111c06c0"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1071)

<a id="rule-46a9cb9cbbc5f"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6307)

<a id="rule-e528febda5434"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1071)

<a id="rule-d9d867d489290"></a> `NumericArrayConverter`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7257)

<a id="rule-a1c0aaa2d805f"></a> `NumericArrayConverter<cutlass::half_t, float, 2, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L931)

<a id="rule-45c80c36f6b07"></a> `NumericArrayConverter<cutlass::half_t, float, 2, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L931)

<a id="rule-ba53ba36401fd"></a> `NumericArrayConverter<cutlass::half_t, float, 2, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L931)

<a id="rule-1e5887f3c888d"></a> `NumericArrayConverter<cutlass::half_t, float, 2, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L931)

<a id="rule-18f522044e958"></a> `NumericArrayConverter<cutlass::half_t, float, 2, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L931)

<a id="rule-df6a61c7579c1"></a> `NumericArrayConverter<float, cutlass::half_t, 2, Round>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L965)

<a id="rule-c4dc81abc84d0"></a> `NumericArrayConverter<float, cutlass::half_t, 2, Round>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L965)

<a id="rule-5e61613042053"></a> `NumericArrayConverter<float, cutlass::half_t, 2, Round>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L965)

<a id="rule-afe35a8a7d3f1"></a> `NumericArrayConverter<float, cutlass::half_t, 2, Round>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L965)

<a id="rule-f2e305438083a"></a> `NumericArrayConverter<float, cutlass::half_t, 2, Round>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L965)

<a id="rule-9d87b0d43f8bc"></a> `NumericArrayConverter<float, half_t, 2, Round>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L884)

<a id="rule-4a782f09ab925"></a> `NumericArrayConverter<float, int8_t, N, Round>::PackedResultType packed_convert`。分支 `编译分支 defined __CUDA_ARCH__ && __CUDA_ARCH__ <= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6371)

<a id="rule-587b1303fce55"></a> `NumericArrayConverter<float, int8_t, N, Round>::PackedResultType packed_convert`。分支 `编译分支 defined __CUDA_ARCH__ && __CUDA_ARCH__ <= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5324)

<a id="rule-0a35ba0a5252b"></a> `NumericArrayConverter<float, int8_t, N, Round>::PackedResultType packed_convert`。分支 `编译分支 defined __CUDA_ARCH__ && __CUDA_ARCH__ <= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5440)

<a id="rule-f172f019ad906"></a> `NumericArrayConverter<float, int8_t, N, Round>::PackedResultType packed_convert`。分支 `编译分支 defined __CUDA_ARCH__ && __CUDA_ARCH__ <= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5440)

<a id="rule-ca9c29abf4234"></a> `NumericArrayConverter<float, int8_t, N, Round>::PackedResultType packed_convert`。分支 `编译分支 defined __CUDA_ARCH__ && __CUDA_ARCH__ <= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6390)

<a id="rule-072593f26fce7"></a> `NumericArrayConverter<half_t, float, 2, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L854)

<a id="rule-edbd31e60c1e1"></a> `NumericConverter<cutlass::half_t, float, FloatRoundStyle::round_toward_zero>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L452)

<a id="rule-5993efd289d98"></a> `NumericConverter<cutlass::half_t, float, FloatRoundStyle::round_toward_zero>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L452)

<a id="rule-af4a8d84bfb91"></a> `NumericConverter<cutlass::half_t, float, FloatRoundStyle::round_toward_zero>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L452)

<a id="rule-51efc2997225e"></a> `NumericConverter<cutlass::half_t, float, FloatRoundStyle::round_toward_zero>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L452)

<a id="rule-470326d015c60"></a> `NumericConverter<cutlass::half_t, float, FloatRoundStyle::round_toward_zero>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L452)

<a id="rule-c540a9fa7cad4"></a> `NumericConverter<cutlass::tfloat32_t, float, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L639)

<a id="rule-0281da81b86e2"></a> `NumericConverter<cutlass::tfloat32_t, float, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L639)

<a id="rule-e7eae762fef77"></a> `NumericConverter<cutlass::tfloat32_t, float, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L639)

<a id="rule-01cd8dca7fdea"></a> `NumericConverter<cutlass::tfloat32_t, float, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L639)

<a id="rule-71b17f823facb"></a> `NumericConverter<cutlass::tfloat32_t, float, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L639)

<a id="rule-e83bd233f78ea"></a> `NumericConverter<half_t, float, FloatRoundStyle::round_toward_zero>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L372)

<a id="rule-71c9c45aa8135"></a> `NumericConverter<tfloat32_t, float, FloatRoundStyle::round_to_nearest>::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L559)

<a id="rule-bd70ef6458719"></a> `OpSum<__nv_fp8_e4m3>::operator()`。分支 `编译分支 defined(__CUDA_FP8_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__types.h#L77)

<a id="rule-472b712fce9a6"></a> `OpSum<__nv_fp8_e5m2>::operator()`。分支 `编译分支 defined(__CUDA_FP8_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__types.h#L91)

<a id="rule-2294f4fadf9ed"></a> `Params`。此处的编译或版本选择条件为 `720, 10, 10`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_clamp.h#L281)

<a id="rule-e431a38fe05f9"></a> `Params`。此处的编译或版本选择条件为 `720, 10, 10`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu.h#L295)

<a id="rule-64c8da50542e4"></a> `Params`。此处的编译或版本选择条件为 `720, 10, 10`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu0.h#L282)

<a id="rule-b2d3d442170db"></a> `Params`。此处的编译或版本选择条件为 `720, 10, 10`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_clamp.h#L281)

<a id="rule-ecd2ec8a7d7ea"></a> `Params`。此处的编译或版本选择条件为 `720, 10, 10`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_clamp.h#L281)

<a id="rule-7c0517cd4e695"></a> `Params`。此处的编译或版本选择条件为 `720, 10, 10`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu.h#L295)

<a id="rule-8a23db4dcf44d"></a> `Params`。此处的编译或版本选择条件为 `720, 10, 10`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu.h#L295)

<a id="rule-a609699b67771"></a> `Params`。此处的编译或版本选择条件为 `720, 10, 10`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu0.h#L282)

<a id="rule-dc6282d4cb97b"></a> `Params`。此处的编译或版本选择条件为 `720, 10, 10`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu0.h#L282)

<a id="rule-fe58c43ba372b"></a> `PatAGAlgorithm::getNextOp`。分支 `编译分支 __CUDA_ARCH__ >= 600`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/collectives.h#L896)

<a id="rule-908a7136a13ce"></a> `PatRSAlgorithm::getNextOp`。分支 `编译分支 __CUDA_ARCH__ >= 600`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/collectives.h#L674)

<a id="rule-037c0db602f05"></a> `PreferredRoundingMode`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3677)

<a id="rule-db674a15aeb06"></a> `PreferredRoundingMode`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7988)

<a id="rule-3158ab2544cfb"></a> `PreferredRoundingMode`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6941)

<a id="rule-54169a1adba26"></a> `PreferredRoundingMode`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L7057)

<a id="rule-387c66ed73427"></a> `PreferredRoundingMode`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L7057)

<a id="rule-20de9aa773855"></a> `PreferredRoundingMode`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L8007)

<a id="rule-ec79258b20a84"></a> `Primitives<T, RedOp, Fan, Direct, ProtoLL128, P2p, isNetOffload>::postSend`。分支 `条件分支 (sendConnTailPtr)，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_ll128.h#L78)

<a id="rule-f0eb0b04da53d"></a> `Reduce < plus<half_t>, AlignedArray<half_t, N> >::operator()`。分支 `条件分支 ( N ==1 )，前项的 else 分支，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600)`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/thread/reduce.h#L178)

<a id="rule-e3ac9ee1130a8"></a> `Reduce < plus<half_t>, AlignedArray<half_t, N> >::operator()`。分支 `条件分支 ( N ==1 )，前项的 else 分支，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600)`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/thread/reduce.h#L178)

<a id="rule-69048ee5f88d7"></a> `Reduce < plus<half_t>, AlignedArray<half_t, N> >::operator()`。分支 `条件分支 ( N ==1 )，前项的 else 分支，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600)`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/thread/reduce.h#L178)

<a id="rule-77aba73828cfe"></a> `Reduce < plus<half_t>, Array<half_t, N> >::operator()`。分支 `条件分支 ( N ==1 )，前项的 else 分支，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600)`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/thread/reduce.h#L104)

<a id="rule-66640d5c119a4"></a> `Reduce < plus<half_t>, Array<half_t, N> >::operator()`。分支 `条件分支 ( N ==1 )，前项的 else 分支，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600)`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/thread/reduce.h#L104)

<a id="rule-761bed04a4cb9"></a> `Reduce < plus<half_t>, Array<half_t, N> >::operator()`。分支 `条件分支 ( N ==1 )，前项的 else 分支，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 600)`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/thread/reduce.h#L104)

<a id="rule-f63198afeb293"></a> `Reducer`。分支 `条件分支 (USE_CLUSTER)，编译分支 (__CUDA_ARCH__ >= 900) && (CUDART_VERSION >= 12080)`。此处的编译或版本选择条件为 `900, 12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L697)

<a id="rule-c9ef02b526794"></a> `RingBCAlgorithm`。分支 `编译分支 !defined (__CUDA_ARCH__) &#124;&#124; __CUDA_ARCH__ >= 600`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/collectives.h#L394)

<a id="rule-ab7c28fb8a081"></a> `RunWorkColl<ncclFuncAllGather, T, RedOp, NCCL_ALGO_PAT, NCCL_PROTO_SIMPLE>::run`。分支 `编译分支 __CUDA_ARCH__ >= 600`。此处的编译或版本选择条件为 `600`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_gather.h#L115)

<a id="rule-8b82a90abfa56"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_TREE, NCCL_PROTO_SIMPLE>::run`。分支 `编译分支 CUDART_VERSION >= 11020 && CUDART_VERSION < 11040 && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `11020, 11040, 800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L244)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ad8ee0625)
