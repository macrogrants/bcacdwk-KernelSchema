# PORTABLE · 目标分支（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2fb581aa5b9a1"></a> `utils`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L13)

<a id="rule-e0e977449a7fc"></a> `vllm_custom_all_reduce`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/vllm_custom_all_reduce.cu#L97)

<a id="rule-54a4d2b7b4bb2"></a> `mha`。此处的编译或版本选择条件为 `860, 890, 1200, 1210`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L106)

<a id="rule-b4e5ed3e048de"></a> `utils`。此处的编译或版本选择条件为 `860, 890, 1200, 1210`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L50)

<a id="rule-b36ddcf55a7a1"></a> `utils`。此处的编译或版本选择条件为 `900, 1000, 1030`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L54)

<a id="rule-383d58bff9092"></a> `barrier`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/barrier.h#L39)

<a id="rule-403f96c907e02"></a> `reg_reconfig`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/reg_reconfig.h#L40)

<a id="rule-9c1c0106bc7fd"></a> `copy_red_global`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L44)

<a id="rule-943f2b680744d"></a> `nvrtc_cutlass`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L84)

<a id="rule-2b4e5c7f5c0a7"></a> `barrier`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L43)

<a id="rule-96a8c075cccc6"></a> `barrier`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/arch/barrier.h#L42)

<a id="rule-1dbb5a89b8d0b"></a> `barrier`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/barrier.h#L42)

<a id="rule-e6ea7ea5edc8f"></a> `barrier`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/barrier.h#L42)

<a id="rule-868bd00798a15"></a> `barrier`。此处的编译或版本选择条件为 `900, 12`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/barrier.h#L42)

<a id="rule-5a6e2b50dd479"></a> `nvrtc_cutlass`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L23)

<a id="rule-c08686ee395c1"></a> `nvrtc_cutlass`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L78)

<a id="rule-3316eeb9f226e"></a> `cuda_hint`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/cuda_hint.cuh#L38)

<a id="rule-813ae3626f292"></a> `defines`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/defines.h#L133)

<a id="rule-a9dadeb5c141f"></a> `defines`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/defines.h#L134)

<a id="rule-f6323264125ec"></a> `config`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/config.h#L45)

<a id="rule-5a685486d0b3c"></a> `config`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/config.h#L77)

<a id="rule-b2c109b53e3af"></a> `config`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/config.h#L45)

<a id="rule-bd3923c4fd3cf"></a> `config`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/config.h#L63)

<a id="rule-c22ba7cc6e2be"></a> `config`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/config.h#L70)

<a id="rule-9c7048f8ca568"></a> `config`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/config.h#L88)

<a id="rule-8124c7cb13b7f"></a> `config`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L45)

<a id="rule-495fdcc942f68"></a> `config`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L77)

<a id="rule-2c1297746a8f3"></a> `onerank`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/onerank.cu#L66)

<a id="rule-569f136ab889b"></a> `ll_a2a__funcs`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ll_a2a__funcs.h#L181)

<a id="rule-569b2dd508114"></a> `lsa_barrier__funcs`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/lsa_barrier__funcs.h#L66)

<a id="rule-b9ba1485cbcd6"></a> `lsa_barrier__funcs`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/lsa_barrier__funcs.h#L105)

<a id="rule-6afca5e974e8c"></a> `doca_gpunetio_dev_verbs_common`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L52)

<a id="rule-22b3931e61f58"></a> `filter_format_transformer`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/kernel/filter_format_transformer.cu#L196)

<a id="rule-9cb1c5678acb2"></a> `filter_format_transformer`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/kernel/filter_format_transformer.cu#L196)

<a id="rule-42927ff3d1ef5"></a> `hgemm_mma_stage`。此处的编译或版本选择条件为 `90`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L536)

<a id="rule-33d9d4945231e"></a> `::384, 1) __global__ static void`。分支 `条件分支 (warp_group_idx == 1 &#124;&#124; warp_group_idx == 2)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L282)

<a id="rule-13ecec244bb6b"></a> `::384, 1) __global__ static void`。分支 `条件分支 (warp_group_idx == 1 &#124;&#124; warp_group_idx == 2)，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L282)

<a id="rule-e7468ad70bf33"></a> `::BatchDecodeWithPagedKVCacheDevice`。分支 `编译分支 FLASHINFER_DECODE_CUH_，条件分支 (POS_ENCODING_MODE == PosEncodingMode::kRoPELlama)，前项的 else 分支，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L468)

<a id="rule-cfdb5d4bdfda2"></a> `::BatchDecodeWithPagedKVCacheDevice`。分支 `编译分支 FLASHINFER_DECODE_CUH_，条件分支 (POS_ENCODING_MODE == PosEncodingMode::kRoPELlama)，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L460)

<a id="rule-cce507a48ebad"></a> `::BatchDecodeWithPagedKVCacheDevice`。分支 `编译分支 FLASHINFER_DECODE_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L605)

<a id="rule-b798c50a91abf"></a> `::BatchDecodeWithPagedKVCacheKernelMLA`。分支 `编译分支 FLASHINFER_DECODE_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L966)

<a id="rule-dddb9cca8ccca"></a> `::BatchDecodeWithPagedKVCacheKernelMLA`。分支 `编译分支 FLASHINFER_DECODE_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L1093)

<a id="rule-3509f506e77b1"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2851)

<a id="rule-b3322c57ea8a4"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2978)

<a id="rule-0a2e08fec3810"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3399)

<a id="rule-f4a77784fd430"></a> `::BatchPrefillWithPagedKVCacheDevice`。分支 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支，编译分支 (__CUDA_ARCH__ < 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L3403)

<a id="rule-e86816b895793"></a> `::CUTLASS_HOST_DEVICE PredicatedTileAccessIteratorResidualLast`。分支 `编译分支 !defined(__CUDA_ARCH__) &#124;&#124; (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L239)

<a id="rule-fac4c00151943"></a> `::CUTLASS_HOST_DEVICE PredicatedTileAccessIteratorResidualLast`。分支 `编译分支 !defined(__CUDA_ARCH__) &#124;&#124; (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L239)

<a id="rule-a6b96e1eda069"></a> `::ComputeLSEFromMDKernel`。分支 `编译分支 FLASHINFER_TRTLLM_FMHA_LSE_CUH，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/lse.cuh#L36)

<a id="rule-61dad417e7199"></a> `::ComputeLSEFromMDKernel`。分支 `编译分支 FLASHINFER_TRTLLM_FMHA_LSE_CUH，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/lse.cuh#L47)

<a id="rule-20bfda007d626"></a> `::EltPack<__nv_bfloat16, 2> reducePack`。分支 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDA_BF16_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 530 && __CUDA_ARCH__ != 610`。此处的编译或版本选择条件为 `530, 610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L839)

<a id="rule-58454370c30be"></a> `::EltPack<__nv_fp8_e4m3, 2> castPack`。分支 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDA_FP8_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L658)

<a id="rule-f6d61229368f3"></a> `::EltPack<__nv_fp8_e5m2, 2> castPack`。分支 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDA_FP8_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L709)

<a id="rule-9b88e5534b968"></a> `::EltPack<half, 2> castPack`。分支 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDA_FP8_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L554)

<a id="rule-a53e93fe22a73"></a> `::EltPack<half, 2> castPack`。分支 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDA_FP8_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L607)

<a id="rule-2506e80b91ad1"></a> `::EltPack<half, 2> reducePack`。分支 `编译分支 NCCL_CHECK_CUDACC，编译分支 __CUDA_ARCH__ >= 530 && __CUDA_ARCH__ != 610`。此处的编译或版本选择条件为 `530, 610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L813)

<a id="rule-e81d32550f5b5"></a> `::FusedAddRMSNormKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L402)

<a id="rule-822cfb5f879ce"></a> `::FusedAddRMSNormKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L474)

<a id="rule-d1921e19bc9bf"></a> `::FusedAddRMSNormQuantKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L535)

<a id="rule-d1f9528d70854"></a> `::FusedAddRMSNormQuantKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L608)

<a id="rule-1429f3f651cde"></a> `::GemmOutRegTile loadGemmOutTile`。分支 `编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L784)

<a id="rule-ba94400799da7"></a> `::OnlineSoftmaxFusedKernel`。分支 `编译分支 FLASHINFER_SAMPLING_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L316)

<a id="rule-d8f504563c91c"></a> `::OnlineSoftmaxFusedKernel`。分支 `编译分支 FLASHINFER_SAMPLING_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L404)

<a id="rule-eada02152c37f"></a> `::OnlineSoftmaxMapKernel`。分支 `编译分支 FLASHINFER_SAMPLING_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L435)

<a id="rule-60c7886d5cb05"></a> `::OnlineSoftmaxMapKernel`。分支 `编译分支 FLASHINFER_SAMPLING_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L489)

<a id="rule-6c2fe8f1997c3"></a> `::OnlineSoftmaxReduceKernel`。分支 `编译分支 FLASHINFER_SAMPLING_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L513)

<a id="rule-38589a6d63fbb"></a> `::OnlineSoftmaxReduceKernel`。分支 `编译分支 FLASHINFER_SAMPLING_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L560)

<a id="rule-c6b622d65d871"></a> `::PersistentVariableLengthAttentionSumKernel`。分支 `编译分支 FLASHINFER_CASCADE_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L487)

<a id="rule-ab1beb579f848"></a> `::PersistentVariableLengthAttentionSumKernel`。分支 `编译分支 FLASHINFER_CASCADE_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L550)

<a id="rule-4fbf96228edee"></a> `::PersistentVariableLengthMergeStatesKernel`。分支 `编译分支 FLASHINFER_CASCADE_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L383)

<a id="rule-1f54be77fd4db"></a> `::PersistentVariableLengthMergeStatesKernel`。分支 `编译分支 FLASHINFER_CASCADE_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L464)

<a id="rule-28a22813cd544"></a> `::QKRMSNormKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L282)

<a id="rule-e3fcfc61cb4e5"></a> `::QKRMSNormKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L337)

<a id="rule-8efe46f27d5d6"></a> `::RMSNormKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L52)

<a id="rule-836390dd3398a"></a> `::RMSNormKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L108)

<a id="rule-26a5cf22118f9"></a> `::RMSNormQuantKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L166)

<a id="rule-a83badcfa87d7"></a> `::RMSNormQuantKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L224)

<a id="rule-ecba7fe8c392f"></a> `::RopeQuantizeAppendPagedKVCacheKernel`。分支 `编译分支 FLASHINFER_POS_ENC_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L814)

<a id="rule-76b57e345f57c"></a> `::RopeQuantizeAppendPagedKVCacheKernel`。分支 `编译分支 FLASHINFER_POS_ENC_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L1033)

<a id="rule-941c66d016bac"></a> `::RopeQuantizeKernel`。分支 `编译分支 FLASHINFER_POS_ENC_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L440)

<a id="rule-e4b02c897bf8a"></a> `::RopeQuantizeKernel`。分支 `编译分支 FLASHINFER_POS_ENC_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L572)

<a id="rule-08676b0a244dc"></a> `::Vec<uint32_t, 2> convertKCacheWordToF16`。分支 `编译分支 (defined __CUDA_ARCH__) && (__CUDA_ARCH__ >= 890)`。此处的编译或版本选择条件为 `890`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L733)

<a id="rule-92a1be59db613"></a> `::Vec<uint32_t, 2> convertKCacheWordToF16<__nv_bfloat16, __nv_fp4_e2m1>`。分支 `编译分支 ENABLE_4BIT_KV_CACHE，编译分支 (defined __CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L782)

<a id="rule-442857da8365c"></a> `::Vec<uint32_t, 2> convertKCacheWordToF16<half, __nv_fp4_e2m1>`。分支 `编译分支 ENABLE_4BIT_KV_CACHE，编译分支 (defined __CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L759)

<a id="rule-7de1250a56845"></a> `::Vec<uint32_t, 2> convertVCacheWordToF16`。分支 `编译分支 (defined __CUDA_ARCH__) && (__CUDA_ARCH__ >= 890)`。此处的编译或版本选择条件为 `890`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L828)

<a id="rule-fb0f5c33cce25"></a> `::__device__ uint32_t relu2<cutlass::half_t>`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L39)

<a id="rule-c042ef9771f70"></a> `::__nv_bfloat16 bf16hadd`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L101)

<a id="rule-b65c005680592"></a> `::__nv_bfloat16 bf16hadd`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L200)

<a id="rule-844cc93c14903"></a> `::__nv_bfloat16 bf16hadd`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L209)

<a id="rule-d0ef6b315cf2f"></a> `::__nv_bfloat16 bf16hadd`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L101)

<a id="rule-0c5a1a535f40b"></a> `::__nv_bfloat16 bf16hadd`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L200)

<a id="rule-b9d0513001fd1"></a> `::__nv_bfloat16 bf16hadd`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L209)

<a id="rule-12c5080d1f28b"></a> `::__nv_bfloat16 bf16hfma`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L168)

<a id="rule-80f82e669037f"></a> `::__nv_bfloat16 bf16hfma`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L168)

<a id="rule-9cd7bc7969c0c"></a> `::__nv_bfloat16 bf16hmul`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L143)

<a id="rule-04a46042b30ab"></a> `::__nv_bfloat16 bf16hmul`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L233)

<a id="rule-6c07bc3dc2f42"></a> `::__nv_bfloat16 bf16hmul`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L143)

<a id="rule-5c03f024b0c9a"></a> `::__nv_bfloat16 bf16hmul`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L233)

<a id="rule-a06e3d61be1b7"></a> `::__nv_bfloat16 bf16hsub`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaBf16Fallbacks.cuh#L122)

<a id="rule-429c1f90db9a1"></a> `::__nv_bfloat16 bf16hsub`。分支 `编译分支 ENABLE_BF16，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ < 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaBf16Fallbacks.cuh#L122)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ad8ee0625)
