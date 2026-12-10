# PORTABLE · 目标分支（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-022abbcbb8734"></a> `::operator>=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/half.h#L768)

<a id="rule-f75df022af8e1"></a> `::operator>=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/half.h#L768)

<a id="rule-4b89b518df3de"></a> `::operator>=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L768)

<a id="rule-53bf51b330a0a"></a> `::operator>=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 530)`。此处的编译或版本选择条件为 `530`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/half.h#L768)

<a id="rule-870124dea8c03"></a> `::operator>=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/bfloat16.h#L517)

<a id="rule-28ad3b41d5964"></a> `::operator>=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L517)

<a id="rule-799ef3caac88f"></a> `::operator>=`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L517)

<a id="rule-a3143dec4b4e3"></a> `::ordered_sequence_device`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/sequence_barrier.cu#L103)

<a id="rule-331917d00fe16"></a> `::ordered_sequence_device`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/sequence_barrier.cu#L116)

<a id="rule-3c36562280143"></a> `::ordered_sequence_device`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L103)

<a id="rule-10507ce56cb0a"></a> `::ordered_sequence_device`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L116)

<a id="rule-1baa891c232bf"></a> `::permuteKernel`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L570)

<a id="rule-0ed6be63fb71e"></a> `::preExit`。分支 `编译分支 (defined __CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L927)

<a id="rule-7de4086b37c3b"></a> `::quant_nvfp4`。分支 `编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L789)

<a id="rule-365a96693b964"></a> `::recvProxyConnect`。分支 `条件分支 (resources->buffers[p])，编译分支 CUDA_VERSION >= 11070`。此处的编译或版本选择条件为 `11070`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net.cc#L1121)

<a id="rule-d052077e4c8d0"></a> `::recvProxyConnect`。分支 `编译分支 CUDA_VERSION >= 11070`。此处的编译或版本选择条件为 `11070`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/coll_net.cc#L598)

<a id="rule-b82d2f988a0e2"></a> `::red_release`。分支 `编译分支 FLASHINFER_TOPK_CUH_，编译分支 (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L79)

<a id="rule-47cb12883b10a"></a> `::reduceBatch`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/data_ops.cuh#L254)

<a id="rule-f34cf2500f1a8"></a> `::release`。分支 `条件分支 (wait_thread)，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/semaphore.h#L105)

<a id="rule-f4c49a631f984"></a> `::release`。分支 `条件分支 (wait_thread)，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/semaphore.h#L105)

<a id="rule-98156d7f9db7a"></a> `::release`。分支 `条件分支 (wait_thread)，编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/semaphore.h#L105)

<a id="rule-28c6c4adc3221"></a> `::rmsNormLamport`。分支 `条件分支 (tokenOffset < params.tokenDim)，编译分支 CUDA_VERSION >= 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L1340)

<a id="rule-7af747534289a"></a> `::rms_norm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDA_ARCH__ < 1200))`。此处的编译或版本选择条件为 `900, 1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L417)

<a id="rule-2d55ec6b2c617"></a> `::rms_norm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDA_ARCH__ < 1200))`。此处的编译或版本选择条件为 `900, 1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L455)

<a id="rule-c2c0293448361"></a> `::rms_pre_post_norm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDA_ARCH__ < 1200))`。此处的编译或版本选择条件为 `900, 1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L485)

<a id="rule-dbc4c5c02dc57"></a> `::rms_pre_post_norm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDA_ARCH__ < 1200))`。此处的编译或版本选择条件为 `900, 1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L533)

<a id="rule-72568bb5bd66a"></a> `::router_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/dsv3_router_gemm.cuh#L72)

<a id="rule-3442a40a9178e"></a> `::router_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/dsv3_router_gemm.cuh#L156)

<a id="rule-e8944f2f42469"></a> `::routingIndicesBlockKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L85)

<a id="rule-72b8ed0b6a42e"></a> `::routingIndicesBlockKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L290)

<a id="rule-a10aa6654225e"></a> `::routingIndicesBlockScoresKernel`。分支 `条件分支 (!kSupported)，前项的 else 分支，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L906)

<a id="rule-99ba1065330a5"></a> `::routingIndicesBlockScoresKernel`。分支 `条件分支 (!kSupported)，前项的 else 分支，编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L982)

<a id="rule-576098d760c21"></a> `::routingIndicesDynBlockKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L409)

<a id="rule-d08961202615b"></a> `::routingIndicesDynBlockKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L620)

<a id="rule-12adf9c410429"></a> `::routingIndicesHistogramKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L563)

<a id="rule-c85904c2f7832"></a> `::routingIndicesHistogramScoresKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L747)

<a id="rule-96fb204c896b9"></a> `::routingIndicesHistogramScoresKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L785)

<a id="rule-ad0085c5361a8"></a> `::routingIndicesHistogramScoresKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L427)

<a id="rule-7d2a9e1e348d9"></a> `::routingIndicesHistogramScoresKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L465)

<a id="rule-8450f4fb97adb"></a> `::routingIndicesOffsetsKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L666)

<a id="rule-1e9d1f74acf85"></a> `::routingIndicesOffsetsKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L904)

<a id="rule-f7053c73865ad"></a> `::routingIndicesWarpKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L103)

<a id="rule-a16031ea93240"></a> `::routingIndicesWarpKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L315)

<a id="rule-9684e584131ca"></a> `::routingInitExpertCounts`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L927)

<a id="rule-852283ffddf48"></a> `::routingInitExpertCounts`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L936)

<a id="rule-b6034be7c4c70"></a> `::routingMainKernel`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_deepseek.cu#L172)

<a id="rule-068a27e4f1228"></a> `::routingMainKernel`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_deepseek.cu#L357)

<a id="rule-bcfd2c2f1098b"></a> `::routingPermutation`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L519)

<a id="rule-9b45b9fda024d"></a> `::scale_128x128_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1079)

<a id="rule-d479edb61cb77"></a> `::scale_1x128_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 890))`。此处的编译或版本选择条件为 `890`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L833)

<a id="rule-bb0e5c0c9df1a"></a> `::scale_1x128_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L899)

<a id="rule-95bed6cdbc406"></a> `::scale_1x128_reshape_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 890))`。此处的编译或版本选择条件为 `890`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1011)

<a id="rule-1cddabb9b4119"></a> `::sendProxyConnect`。分支 `条件分支 (resources->buffers[p])，编译分支 CUDA_VERSION >= 11070`。此处的编译或版本选择条件为 `11070`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net.cc#L963)

<a id="rule-52023575b7a42"></a> `::sendProxyConnect`。分支 `编译分支 CUDA_VERSION >= 11070`。此处的编译或版本选择条件为 `11070`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/coll_net.cc#L517)

<a id="rule-ba249c4681f8f"></a> `::st_flag_release`。分支 `编译分支 __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L254)

<a id="rule-498e4471b2bca"></a> `::st_flag_release`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L159)

<a id="rule-bf165c89364d4"></a> `::st_relaxed_sys_global`。分支 `编译分支 __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L342)

<a id="rule-254ffa2ebc114"></a> `::st_release`。分支 `编译分支 FLASHINFER_TOPK_CUH_，编译分支 (__CUDA_ARCH__ >= 700)`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L93)

<a id="rule-42cc9cf60f733"></a> `::st_release_sys_global`。分支 `编译分支 __CUDA_ARCH__ >= 700`。此处的编译或版本选择条件为 `700`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L349)

<a id="rule-3aaa6a93ffd03"></a> `::stas`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L1030)

<a id="rule-1c5e2fcbc70eb"></a> `::stas`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L1050)

<a id="rule-55a189dc4de04"></a> `::stas`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L1071)

<a id="rule-113e8dfca4dc0"></a> `::stas`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L1091)

<a id="rule-4e6b954c32b45"></a> `::std::conditional_t<CVT_ELTS_PER_THREAD == 16, uint4, uint64_t> cvt_warp_fp16_to_mxfp8`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L856)

<a id="rule-5e7bd1bd2009d"></a> `::std::conditional_t<CVT_ELTS_PER_THREAD == 16, uint64_t, uint32_t> cvt_warp_fp16_to_fp4`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L434)

<a id="rule-81656b4824f83"></a> `::std::conditional_t<CVT_ELTS_PER_THREAD == 16, uint64_t, uint32_t> cvt_warp_fp16_to_fp4_with_vec_max`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L694)

<a id="rule-2e37d2a604003"></a> `::storeOrderedGemmOutTile`。分支 `编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L666)

<a id="rule-0faf035c94d85"></a> `::tanh_opt`。分支 `编译分支 (__CUDACC_VER_MAJOR__ < 11) &#124;&#124; (__CUDA_ARCH__ < 750)`。此处的编译或版本选择条件为 `11, 750`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/thread/fused_activations.h#L49)

<a id="rule-a77dbfe7d74e3"></a> `::tinygemm_kernel`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/tinygemm2.cu#L149)

<a id="rule-1d19bf60b866a"></a> `::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L433)

<a id="rule-de530e6cfb2cc"></a> `::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L433)

<a id="rule-661a1c8279284"></a> `::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L433)

<a id="rule-fbc0299489c87"></a> `::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L820)

<a id="rule-e89c5972d4428"></a> `::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L820)

<a id="rule-1a90a15e9be37"></a> `::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L820)

<a id="rule-6f1ed7cbf77b1"></a> `::transform`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L820)

<a id="rule-f31db8a2be0c0"></a> `::tryLambdaAlignmentForPackSize`。分支 `编译分支 NCCL_CHECK_CUDACC，条件分支 (nSrc > 0 && nDst > 0)，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L122)

<a id="rule-b51860982adfb"></a> `::twoShotAllReduceKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDA_ARCH__ < 1200))`。此处的编译或版本选择条件为 `900, 1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L1335)

<a id="rule-3023c75e6a251"></a> `::twoShotAllReduceKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900) && (__CUDA_ARCH__ < 1200))`。此处的编译或版本选择条件为 `900, 1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L1444)

<a id="rule-1d4027d4c712b"></a> `::twoshotAllreduceFusionDispatch`。分支 `条件分支 (params.quantType == QuantType::kFP4)，编译分支 CUDA_VERSION < 12080`。此处的编译或版本选择条件为 `12080`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L1378)

<a id="rule-114b0a9892ae3"></a> `::warpElectSync`。分支 `编译分支 (defined __CUDA_ARCH__) && (__CUDA_ARCH__ >= 900)`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L909)

<a id="rule-26b781679642a"></a> `::warp_reduce_max`。分支 `编译分支 (defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1000) && defined(__CUDA_ARCH_FEAT_SM100_ALL)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L476)

<a id="rule-826cc841f3a0d"></a> `Apply_Cast`。分支 `编译分支 defined(__CUDA_BF16_TYPES_EXIST__) && (CUDART_RUNTIME >= 12000 &#124;&#124; __CUDA_ARCH__ >= 800)`。此处的编译或版本选择条件为 `12000, 800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L246)

<a id="rule-04c592ac22f65"></a> `Apply_LoadMultimem`。此处的编译或版本选择条件为 `900, 12010`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L1165)

<a id="rule-434e22a861451"></a> `Apply_PostOp`。分支 `编译分支 __CUDA_ARCH__ >= 530 && __CUDA_ARCH__ != 610`。此处的编译或版本选择条件为 `530, 610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L958)

<a id="rule-4aefbe5cb3a57"></a> `Apply_PostOp`。分支 `编译分支 defined(__CUDA_BF16_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L935)

<a id="rule-cf5a90c795fb9"></a> `Apply_PostOp`。分支 `编译分支 defined(__CUDA_FP8_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L969)

<a id="rule-485a402f636e6"></a> `Apply_PostOp<FuncSumPostDiv<__nv_bfloat16>, /*EltPerPack=*/1>::postOp`。分支 `编译分支 defined(__CUDA_BF16_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L927)

<a id="rule-4641066e3c326"></a> `Apply_PostOp<FuncSumPostDiv<half>, /*EltPerPack=*/1>::postOp`。分支 `编译分支 __CUDA_ARCH__ >= 530 && __CUDA_ARCH__ != 610`。此处的编译或版本选择条件为 `530, 610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L950)

<a id="rule-ae350b3086f04"></a> `Apply_PreOp`。分支 `编译分支 __CUDA_ARCH__ >= 530 && __CUDA_ARCH__ != 610`。此处的编译或版本选择条件为 `530, 610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L672)

<a id="rule-620294bea7a6a"></a> `Apply_PreOp`。分支 `编译分支 defined(__CUDA_BF16_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L699)

<a id="rule-4ac187bb495ad"></a> `Apply_PreOp`。分支 `编译分支 defined(__CUDA_FP8_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L716)

<a id="rule-7a2ae4572b53f"></a> `Apply_PreOp<FuncPreMulSum<__nv_bfloat16>, /*EltPerPack=*/1>::preOp`。分支 `编译分支 defined(__CUDA_BF16_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L692)

<a id="rule-a879023ff97fc"></a> `Apply_PreOp<FuncPreMulSum<half>, /*EltPerPack=*/1>::preOp`。分支 `编译分支 __CUDA_ARCH__ >= 530 && __CUDA_ARCH__ != 610`。此处的编译或版本选择条件为 `530, 610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L665)

<a id="rule-c8bd569abbf2e"></a> `Apply_Reduce`。分支 `编译分支 __CUDA_ARCH__ >= 530 && __CUDA_ARCH__ != 610`。此处的编译或版本选择条件为 `530, 610`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L402)

<a id="rule-eaf46728a8859"></a> `Apply_Reduce`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L416)

<a id="rule-e472d86dfc8ab"></a> `Apply_Reduce`。分支 `编译分支 defined(__CUDA_BF16_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L425)

<a id="rule-ab556e12e68db"></a> `Apply_Reduce`。分支 `编译分支 defined(__CUDA_FP8_TYPES_EXIST__)，编译分支 __CUDA_ARCH__ >= 900`。此处的编译或版本选择条件为 `900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_kernel.h#L443)

<a id="rule-b93be88e0be95"></a> `ArrayMaximum<bfloat16_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L222)

<a id="rule-60219e2074621"></a> `ArrayMaximum<bfloat16_t, ElementsPerAccess>::operator()`。分支 `编译分支 __CUDA_ARCH__ >= 800`。此处的编译或版本选择条件为 `800`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L257)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ad8ee0625)
