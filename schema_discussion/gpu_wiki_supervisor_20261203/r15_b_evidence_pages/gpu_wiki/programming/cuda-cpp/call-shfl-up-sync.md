# __shfl_up_sync · 调用时的参数与作用域

在参与 mask 和 width 指定的分区内从较低 lane取寄存器值。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b5112c3483cf3e"></a> mask为 `0xffffffff`，本 lane 的值为 `inc1`，delta 或异或掩码为 `j`。 [trtllm_fused_moe_routing_custom.cu 第 324 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L324)

<a id="args-e4643e09da08e6"></a> mask为 `0xffffffff`，本 lane 的值为 `inc2`，delta 或异或掩码为 `j`。 [trtllm_fused_moe_routing_custom.cu 第 325 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L325)

<a id="args-6b3e01030898c5"></a> mask为 `0xffffffff`，本 lane 的值为 `prefix`，delta 或异或掩码为 `offset`。 [fused_sampler.cu 第 461 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L461)

<a id="args-0cd715a31cde8d"></a> mask为 `0xffffffff`，本 lane 的值为 `wt1`，delta 或异或掩码为 `j`。 [trtllm_fused_moe_routing_custom.cu 第 343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L343)

<a id="args-2c4afb48c0c86c"></a> mask为 `0xffffffff`，本 lane 的值为 `wt2`，delta 或异或掩码为 `j`。 [trtllm_fused_moe_routing_custom.cu 第 344 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L344)

<a id="args-fcb44fb2fc5c94"></a> mask为 `0xffffffff`，本 lane 的值为 `x`，delta 或异或掩码为 `offset`。 [sm90_paged_mqa_logits.cuh 第 63 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/scheduler/sm90_paged_mqa_logits.cuh#L63)

<a id="args-27939fc225aaac"></a> mask为 `mask`，本 lane 的值为 `data`，delta 或异或掩码为 `i`。 [warp_shuffle.pass.cpp 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_shuffle.pass.cpp#L109)

<a id="args-13629b7dd7e9a9"></a> mask为 `mask`，本 lane 的值为 `data`，delta 或异或掩码为 `i`，可选 width为 `Value`。 [warp_shuffle.pass.cpp 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_shuffle.pass.cpp#L36)

<a id="args-34cb49bd7a91aa"></a> mask为 `mask2`，本 lane 的值为 `data`，delta 或异或掩码为 `i`，可选 width为 `Value`。 [warp_shuffle.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_shuffle.pass.cpp#L48)

<a id="args-fbe5b28834f392"></a> `Arguments`：mask为 `0xffffffff`，本 lane 的值为 `curr_total_tiles`，delta 或异或掩码为 `i`。 [sm90_tile_scheduler_group.hpp 第 367 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L367)

<a id="args-5d707b3dc66386"></a> `CopyAtom`：mask为 `0xffffffff`，本 lane 的值为 `val`，delta 或异或掩码为 `i`。 [utils.h 第 660 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L660)

<a id="args-1464c6ebcd0820"></a> `FragmentShuffler`：mask为 `0xFFFFFFFF`，本 lane 的值为 `src_ptr[0]`，delta 或异或掩码为 `delta_up_`。 [mma_mixed_input_tensor_op.h 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L174)

<a id="args-2b1bbe82b71178"></a> `FragmentShuffler`：mask为 `0xFFFFFFFF`，本 lane 的值为 `src_ptr[1]`，delta 或异或掩码为 `delta_up_`。 [mma_mixed_input_tensor_op.h 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L176)

<a id="args-23db15276ed9d5"></a> `PartialSoftmaxResult`：mask为 `0xffffffff`，本 lane 的值为 `thread_exclusive_prefix_sum`，delta 或异或掩码为 `offset`。 [sampling.cuh 第 198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L198)

<a id="args-fd171d8825d92f"></a> `PartialSoftmaxResult`：mask为 `0xffffffff`，本 lane 的值为 `warp_exclusive_prefix_sum`，delta 或异或掩码为 `offset`。 [sampling.cuh 第 229 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L229)

<a id="args-f568c06f97f420"></a> `ReductionResult`：mask为 `0xFFFFFFFF`，本 lane 的值为 `r`，delta 或异或掩码为 `delta`。 [sm90_visitor_topk_softmax.hpp 第 381 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L381)

<a id="args-511e16aa82bb85"></a> `SharedStorage`：mask为 `0xffffffff`，本 lane 的值为 `problem_ending_tile`，delta 或异或掩码为 `i`。 [grouped_problem_visitor.h 第 289 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/grouped_problem_visitor.h#L289)

<a id="args-12c7760ae69ea4"></a> `combine_memory_region_info_t`：mask为 `~0`，本 lane 的值为 `temp_scan`，delta 或异或掩码为 `1`。 [hybrid_ep.cuh 第 4236 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4236)

<a id="args-cff685f93b10e6"></a> `combine_memory_region_info_t`：mask为 `~0`，本 lane 的值为 `temp_scan`，delta 或异或掩码为 `k`。 [hybrid_ep.cuh 第 4226 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4226)

<a id="args-ba7bbc17f0ae03"></a> `has_decay`：mask为 `constants::MASK_ALL_LANES`，本 lane 的值为 `val`，delta 或异或掩码为 `offset`。 [kernel_checkpointing_ssu_common.cuh 第 474 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L474)

<a id="args-ca7c5cc7f7effe"></a> `ifdef DG_IN_CUDA_COMPILATION`：mask为 `0xffffffff`，本 lane 的值为 `value`，delta 或异或掩码为 `offset`。 [math.cuh 第 105 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/math.cuh#L105)

[返回__shfl_up_sync 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
