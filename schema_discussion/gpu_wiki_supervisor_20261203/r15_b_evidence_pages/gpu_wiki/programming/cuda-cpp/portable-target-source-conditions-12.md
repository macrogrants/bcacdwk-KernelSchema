# PORTABLE · 目标分支（12）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3b3b170d8b8f7"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L287)

<a id="rule-4b0d76b01d6ea"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L302)

<a id="rule-9a34bcadb90c9"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L196)

<a id="rule-b10b209e7f2b5"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L277)

<a id="rule-7baff00f0160f"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L287)

<a id="rule-ce07bf1adefb0"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L302)

<a id="rule-27d0db50dd630"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L196)

<a id="rule-7e28d2f67ecf2"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L277)

<a id="rule-6c5b4d13f44ac"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L287)

<a id="rule-dcd91f8f4b470"></a> `half_t::convert`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L302)

<a id="rule-0a5f96a644bf8"></a> `inverse_square_root<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L1058)

<a id="rule-82f1f85af6ef5"></a> `inverse_square_root<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L1076)

<a id="rule-a50bc079caf3e"></a> `inverse_square_root<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L1058)

<a id="rule-c1ad756c42629"></a> `inverse_square_root<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L1043)

<a id="rule-e6c7458fd0f2f"></a> `inverse_square_root<half_t>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ > 520)`。此处的编译或版本选择条件为 `520`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L284)

<a id="rule-9709b600834a4"></a> `inverse_square_root<half_t>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ > 520)`。此处的编译或版本选择条件为 `520`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/functional.h#L282)

<a id="rule-062474ec23d4d"></a> `inverse_square_root<half_t>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ > 520)`。此处的编译或版本选择条件为 `520`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/functional.h#L282)

<a id="rule-062120836b391"></a> `inverse_square_root<half_t>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ > 520)`。此处的编译或版本选择条件为 `520`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/functional.h#L281)

<a id="rule-e0e2dad630905"></a> `is_fp4_type`。分支 `编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L57)

<a id="rule-f0c517024766f"></a> `kerutils`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200))`。此处的编译或版本选择条件为 `1000, 1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/common.h#L60)

<a id="rule-0574c2a14f50f"></a> `kerutils`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000))`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/common.h#L56)

<a id="rule-59f99ee35af6b"></a> `kerutils`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/common.h#L42)

<a id="rule-9a9c0d4989623"></a> `kerutils`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ < 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/common.h#L44)

<a id="rule-1609dc89c7655"></a> `kerutils`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900 && __CUDA_ARCH__ < 1000))`。此处的编译或版本选择条件为 `900, 1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/common.h#L52)

<a id="rule-b07a96e344b38"></a> `kerutils`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/common.h#L48)

<a id="rule-a5adf61937d3b"></a> `maths`。分支 `编译分支 __CUDA_ARCH__ >= 800 &#124;&#124; !defined(__CUDA_ARCH__)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L312)

<a id="rule-a45c2840c8fe5"></a> `maths`。分支 `编译分支 __CUDA_ARCH__ >= 800 &#124;&#124; !defined(__CUDA_ARCH__)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L310)

<a id="rule-ef9d87758fb9e"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L2147)

<a id="rule-bf2c10ff3891d"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L2185)

<a id="rule-0fed291a3bf4c"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L2222)

<a id="rule-ed53e3b819617"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L2165)

<a id="rule-678bde4cac379"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L2203)

<a id="rule-4c3ba582b059d"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L2240)

<a id="rule-d8e015060fda3"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L2147)

<a id="rule-d0bf4305bd5eb"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L2185)

<a id="rule-611b0d61b0887"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L2222)

<a id="rule-481161d260b77"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L2132)

<a id="rule-79d092fc6f9e3"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L2170)

<a id="rule-87dcd965219ec"></a> `maximum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L2207)

<a id="rule-ed90dab203c9c"></a> `maximum<Array<half_t, N>, false>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L2103)

<a id="rule-5e1b662e897ee"></a> `maximum<Array<half_t, N>, false>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L2139)

<a id="rule-5f5864e362541"></a> `maximum<Array<half_t, N>, false>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L2174)

<a id="rule-653119f07befd"></a> `maximum<float, true>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/functional.h#L339)

<a id="rule-2bb12c13814fe"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L2032)

<a id="rule-1a05ec62eb8fd"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L2070)

<a id="rule-247b7594222c8"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L2107)

<a id="rule-13e40d201dcad"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L2050)

<a id="rule-f9c49a4c845ec"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L2088)

<a id="rule-33a430c981ab1"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L2125)

<a id="rule-28022454c8c67"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L2032)

<a id="rule-78c929b4a2336"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L2070)

<a id="rule-9ee2a51aff813"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L2107)

<a id="rule-af87bea79f375"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L2017)

<a id="rule-f8e7494492042"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L2055)

<a id="rule-8a642bc654aef"></a> `minimum<Array<half_t, N>, PropagateNaN>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L2092)

<a id="rule-2a674eacfcebd"></a> `minimum<Array<half_t, N>, false>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L1994)

<a id="rule-16250af6c7748"></a> `minimum<Array<half_t, N>, false>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L2030)

<a id="rule-9e1371502a6c5"></a> `minimum<Array<half_t, N>, false>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L2065)

<a id="rule-5036c08d40823"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L1272)

<a id="rule-cd3c6321c5aa3"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L1305)

<a id="rule-9f3627025516a"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L1337)

<a id="rule-957ef4541dc27"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L1266)

<a id="rule-95134ff5a03d1"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L1299)

<a id="rule-f0404d08e7c38"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L1331)

<a id="rule-fa7d0da935ff1"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L1284)

<a id="rule-fe546f82a1fa1"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L1317)

<a id="rule-f9884e2171071"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L1349)

<a id="rule-7da8647997586"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L1266)

<a id="rule-d46de2d4afc2d"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L1299)

<a id="rule-a3884eca1c9e9"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L1331)

<a id="rule-b0e1251443c18"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L1251)

<a id="rule-413b8a56138b5"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L1284)

<a id="rule-0613e98a1dccb"></a> `minus<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L1316)

<a id="rule-53c6a4317b31e"></a> `mma`。分支 `编译分支 FLASHINFER_MMA_CUH_，编译分支 (__CUDACC_VER_MAJOR__ * 10000 + __CUDACC_VER_MINOR__ * 100 >= 120400)，编译分支 (!defined(__CUDA_ARCH__) &#124;&#124; (__CUDA_ARCH__ >= 890))`。此处的编译或版本选择条件为 `890`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mma.cuh#L31)

<a id="rule-b7ebf5a36d58c"></a> `mma`。分支 `编译分支 FLASHINFER_MMA_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 11)，编译分支 (!defined(__CUDA_ARCH__) &#124;&#124; (__CUDA_ARCH__ >= 750))`。此处的编译或版本选择条件为 `750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mma.cuh#L44)

<a id="rule-0a4f068c61083"></a> `mma`。分支 `编译分支 FLASHINFER_MMA_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 11)，编译分支 (!defined(__CUDA_ARCH__) &#124;&#124; (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mma.cuh#L40)

<a id="rule-a0148034f641b"></a> `mma`。分支 `编译分支 FLASHINFER_MMA_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 11)，编译分支 (!defined(__CUDA_ARCH__) &#124;&#124; (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mma.cuh#L37)

<a id="rule-b40a9a1276ed5"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L1372)

<a id="rule-db592fc93ac70"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L1405)

<a id="rule-357aba1ee4864"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L1440)

<a id="rule-e464d7f95e544"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L1366)

<a id="rule-efddace81694c"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L1399)

<a id="rule-69150cf167664"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L1434)

<a id="rule-0f9d41e15b48f"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L1384)

<a id="rule-3167cc906bbb8"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L1417)

<a id="rule-c4787466fea69"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/array.h#L1452)

<a id="rule-60d564ff3e3cd"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L1366)

<a id="rule-50c9de283a537"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L1399)

<a id="rule-87b9ddb5de096"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/array.h#L1434)

<a id="rule-807cf8a34de18"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L1351)

<a id="rule-e194d9fb02e40"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L1384)

<a id="rule-f26f3a98c7ac6"></a> `multiplies<Array<half_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/array.h#L1419)

<a id="rule-c59537f61b031"></a> `multiply_add<Array<bfloat16_t, N>, Array<bfloat16_t, N>, Array<bfloat16_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L2218)

<a id="rule-44f0900bdbe93"></a> `multiply_add<Array<bfloat16_t, N>, Array<bfloat16_t, N>, Array<bfloat16_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L2266)

<a id="rule-c1765058c25d7"></a> `multiply_add<Array<bfloat16_t, N>, Array<bfloat16_t, N>, Array<bfloat16_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L2317)

<a id="rule-e0582d4fd9105"></a> `multiply_add<Array<bfloat16_t, N>, Array<bfloat16_t, N>, Array<bfloat16_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/array.h#L2368)

<a id="rule-eeaa3be1032fe"></a> `multiply_add<Array<bfloat16_t, N>, Array<bfloat16_t, N>, Array<bfloat16_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L2268)

<a id="rule-e7bd6fe1359ad"></a> `multiply_add<Array<bfloat16_t, N>, Array<bfloat16_t, N>, Array<bfloat16_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L2316)

<a id="rule-3f4c22d6a3d1d"></a> `multiply_add<Array<bfloat16_t, N>, Array<bfloat16_t, N>, Array<bfloat16_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L2367)

<a id="rule-ace5cf90bf320"></a> `multiply_add<Array<bfloat16_t, N>, Array<bfloat16_t, N>, Array<bfloat16_t, N>>::operator()`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/array.h#L2418)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ad8ee0625)
