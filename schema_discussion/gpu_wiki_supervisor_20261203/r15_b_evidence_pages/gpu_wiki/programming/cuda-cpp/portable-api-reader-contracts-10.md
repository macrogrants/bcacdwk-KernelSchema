# PORTABLE · 读具名调用的输入（10）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-bed9442954f4d3"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `y, prod`。 [dot_product.cu 第 56 行等 5 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L56)

<a id="read-cbe13cd8173d4d"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `y, sum`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `y, __bfloat162float(sum)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `y, __half2float(sum)`。 [block_all_reduce.cu 第 55 行等 20 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L55)

<a id="read-ea5fd52be44ff1"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `y, sum`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `y, prod`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(y[a[idx]]), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(y[reg_a.x]), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(y[reg_a.y]), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(y[reg_a.z]), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(y[reg_a.w]), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `total, sum`。 [notes-v1.cu 第 307 行等 12 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v1.cu#L307)

<a id="read-5cb8029f59ed2e"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `y, val`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `y, prod`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(y[a[idx]]), 1`。 [notes-v2.cu 第 274 行等 4 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L274)

<a id="read-48447cd10c2506"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&addr[slot].key, reserved::kEmpty, key`。 [hashtable_linearprobing.cuh 第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/hashtable_linearprobing.cuh#L148)

<a id="read-99dd081ff99488"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned long long int *)&ready_index, (unsigned long long int)from_wqe_idx, (unsigned long long int)(to_wqe_idx + 1)`。 [doca_gpunetio_dev_verbs_qp.cuh 第 140 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_qp.cuh#L140)

<a id="read-69b2ceec737902"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `address_as_ull, assumed, __double_as_longlong(fmax(val, __longlong_as_double(assumed)))`。 [jacobi.cu 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/jacobi.cu#L33)

<a id="read-28819451be4c54"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `address_as_ull, assumed, __double_as_longlong(val + __longlong_as_double(assumed))`。 [jacobi.cu 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L73)

<a id="read-ffa155fcdc24cd"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `claims + owner_, 0ULL, token`。 [atrex_timeline.cuh 第 167 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/atrex_timeline.cuh#L167)

<a id="read-27add682c0c2ca"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `completion_flag, 1, 1`。 [callback_queues.cuh 第 326 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/exec/host/callback_queues.cuh#L326)

<a id="read-c5ee60aa805232"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `flag_ptr, val, 0`。 [barrier.h 第 175 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/barrier.h#L175)

<a id="read-bfa8caf5905f12"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `flag_ptr, val, 0`。 [barrier.h 第 175 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/barrier.h#L175)

<a id="read-508ca8c3634931"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `flag_ptr, val, 0`。 [barrier.h 第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L175)

<a id="read-9abe777206ac5a"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, 0 /*cmp*/, set_val /*setval*/`。 [kernel_backward.h 第 197 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L197)

<a id="read-a1fde84cd244c3"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, 0 /*cmp*/, set_val /*setval*/`。 [kernel_backward.h 第 197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L197)

<a id="read-ef2edb549e8187"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, 0, 1`。 [doca_gpunetio_dev_verbs_common.cuh 第 342 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L342)

<a id="read-81e7808c6941ec"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, 0, 1`。 [hybrid_ep.cuh 第 133 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L133)

<a id="read-e73f2bf96791c7"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr_, assumed, updated`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[low_storage_unit_idx_]), original_low_bits, update_low_bits`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[high_storage_unit_idx_]), original_high_bits, update_high_bits`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[low_storage_unit_idx_]), original, updated`。 [subbyte_reference.h 第 469 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L469)

<a id="read-e49ddb9ff6aa06"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr_, original, updated`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[low_storage_unit_idx_]), original_low_bits, update_low_bits`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[high_storage_unit_idx_]), original_high_bits, update_high_bits`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[low_storage_unit_idx_]), original, updated`。 [subbyte_reference.h 第 466 行等 4 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L466)

<a id="read-c108a8573412a2"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr_, original, updated`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[low_storage_unit_idx_]), original_low_bits, update_low_bits`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[high_storage_unit_idx_]), original_high_bits, update_high_bits`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[low_storage_unit_idx_]), original, updated`。 [subbyte_reference.h 第 429 行等 4 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L429)

<a id="read-f37e82674e8b10"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr_, original, updated`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[low_storage_unit_idx_]), original_low_bits, update_low_bits`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[high_storage_unit_idx_]), original_high_bits, update_high_bits`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&((*ptr_)[low_storage_unit_idx_]), original, updated`。 [subbyte_reference.h 第 466 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L466)

<a id="read-548daf8e70c1ff"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr_int, assumed_int, __double_as_longlong(update)`。 [functional.h 第 575 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/functional.h#L575)

<a id="read-f1118a119469ed"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr_int, assumed_int, __double_as_longlong(update)`。 [functional.h 第 965 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L965)

<a id="read-f86c6363b03318"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr_int, assumed_int, __double_as_longlong(update)`。 [functional.h 第 920 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/functional.h#L920)

<a id="read-35a9d89282b639"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr_int, assumed_int, __double_as_longlong(update)`。 [functional.h 第 920 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/functional.h#L920)

<a id="read-64625d993a4e42"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr_int, assumed_int, __double_as_longlong(update)`。 [functional.h 第 917 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/functional.h#L917)

<a id="read-171471b48bb4ab"></a> `atomicExch`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `lock, 0`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned int*)param.dispatch_grid_barrier_counter, 0u`。 [hybrid_ep.cuh 第 139 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L139)

<a id="read-11c6c241bc77ac"></a> `atomicExch`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `mask_buffer_ptr + src_rank, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `mask_buffer_ptr + rank_to_mask, mask ? 1 : 0`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `mask_buffer_ptr + dst_rank, 1`。 [nixl_ep_ll.cu 第 327 行等 4 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L327)

<a id="read-fe01ce9fda6af1"></a> `atomicExch`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, val`。 [topk.cuh 第 100 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L100)

<a id="read-3aba4fc8f16adc"></a> `atomicExch`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `rankMask + srcRank, 1`。 [low_latency.cu 第 308 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L308)

<a id="read-e55dccca0c37ec"></a> `atomicExch`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `result, 1`。 [data_place_alloc.cu 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_alloc.cu#L43)

<a id="read-8a0866152a0fe9"></a> `atomicExch`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `result, 1`。 [data_place_vmm.cu 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_vmm.cu#L44)

<a id="read-0069f405f2a187"></a> `atomicInc`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&counter->finishedBlockCnt, gridDim.x - 1`。 [air_top_p.cuh 第 324 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L324)

<a id="read-e1fda82eb26c0b"></a> `atomicInc`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&counter->finished_block_cnt, gridDim.x - 1`。 [agent_topk.cuh 第 714 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_topk.cuh#L714)

<a id="read-362bd83ef7359f"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&dst, src`。 [mha.cu 第 298 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L298)

<a id="read-a6bc3c8ae673ec"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&shmem->localAccSize, localAccSize`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&peer->accSize, ps->sendOffset + nelem + (step+ps->stepOffset)*peer->connStepSize`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&peer->accSize, ps->recvOffset + nelem + (step+ps->stepOffset)*peer->connStepSize`。 [prims_simple.h 第 1023 行等 4 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_simple.h#L1023)

<a id="read-09f383d504e63f"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&smem_group_absmax[local_group], __float_as_uint(absval)`。 [trtllm_allreduce_fusion.cuh 第 1058 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1058)

<a id="read-e1fe0928e063a3"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(int *)addr, __float_as_int(value)`。 [utils.h 第 217 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/utils/utils.h#L217)

<a id="read-f62a1b7addbf1a"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(int*)addr, __float_as_int(value)`。 [fmha_grouped.h 第 59 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L59)

<a id="read-e2f90733eca44e"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(int*)addr, __float_as_int(value)`。 [kernel_forward.h 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L89)

<a id="read-d9223d930e789d"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(int*)addr, __float_as_int(value)`。 [fmha_grouped.h 第 59 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L59)

<a id="read-d237d5718d088b"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(int*)addr, __float_as_int(value)`。 [kernel_forward.h 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L89)

<a id="read-7b4cf751337b1f"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `double* address, double val`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&error(0), block_max[0]`。 [jacobi.cu 第 25 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/jacobi.cu#L25)

<a id="read-dff5a1551ac752"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `float* addr, float value`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<int32_t*>(addr), __float_as_int(value)`。 [utils.cuh 第 305 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L305)

<a id="read-61a755de9c69e6"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, value`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(int*)ptr, __float_as_int(value)`。 [functional.h 第 606 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/functional.h#L606)

<a id="read-321a7771ed9658"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, value`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(int*)ptr, __float_as_int(value)`。 [functional.h 第 997 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L997)

<a id="read-bd5d1220d7d01e"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, value`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(int*)ptr, __float_as_int(value)`。 [functional.h 第 952 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/functional.h#L952)

<a id="read-30760bee6c006b"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, value`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(int*)ptr, __float_as_int(value)`。 [functional.h 第 952 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/functional.h#L952)

<a id="read-8c6c9a1e5ca767"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, value`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(int*)ptr, __float_as_int(value)`。 [functional.h 第 949 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/functional.h#L949)

<a id="read-97986e852e86f7"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<int*>(addr), __float_as_int(value)`。 [ln_silu_headers.cuh 第 464 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L464)

<a id="read-e760660a0c85a8"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(temp_storage->sampled_id), (i * BLOCK_THREADS + tx) * VEC_SIZE + j`。 [sampling.cuh 第 618 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L618)

<a id="read-d9a83586a64c04"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&temp_storage.block_result, index`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `found_pos_ptr, temp_storage.block_result`。 [agent_find.cuh 第 127 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_find.cuh#L127)

<a id="read-5bc0af5dfb4b08"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned int *)addr, __float_as_uint(value)`。 [utils.h 第 219 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/utils/utils.h#L219)

<a id="read-7f47737f9dae6a"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned int*)addr, __float_as_uint(value)`。 [fmha_grouped.h 第 60 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L60)

<a id="read-8b67e1dd09ee9b"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned int*)addr, __float_as_uint(value)`。 [kernel_forward.h 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L90)

<a id="read-ba8732357def3c"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned int*)addr, __float_as_uint(value)`。 [fmha_grouped.h 第 60 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L60)

<a id="read-da02b0b0a37388"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned int*)addr, __float_as_uint(value)`。 [kernel_forward.h 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L90)

<a id="read-7a4da97ca1a608"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned int*)ptr, __float_as_uint(value)`。 [functional.h 第 623 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/functional.h#L623)

<a id="read-1507edde5f7f0d"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned int*)ptr, __float_as_uint(value)`。 [functional.h 第 1020 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L1020)

<a id="read-c9756a2202ade5"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned int*)ptr, __float_as_uint(value)`。 [functional.h 第 975 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/functional.h#L975)

<a id="read-01f84c634d2b42"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned int*)ptr, __float_as_uint(value)`。 [functional.h 第 975 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/functional.h#L975)

<a id="read-72d0d2dc636d4f"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned int*)ptr, __float_as_uint(value)`。 [functional.h 第 972 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/functional.h#L972)

<a id="read-ca02231bcc0f7a"></a> `atomicMin`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<uint32_t*>(addr), __float_as_uint(value)`。 [utils.cuh 第 309 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L309)

<a id="read-524bf22ae8f73b"></a> `atomicOr`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&d_correctness_flags[uint_index], bit_flag`。 [catch2_large_problem_helper.cuh 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_large_problem_helper.cuh#L63)

<a id="read-85fa39b691ab71"></a> `atomicOr`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&d_flags[uint_index], bit_flag`。 [catch2_test_device_topk_common.cuh 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_common.cuh#L66)

<a id="read-738eb67b7d6510"></a> `atomicOr`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&header_->status, static_cast<u32>(bad_header)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&header_->status, static_cast<u32>(bad_owner)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&header_->status, static_cast<u32>(duplicate_owner)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&header_->status, static_cast<u32>(overflow)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&header_->status, static_cast<u32>(bad_sm)`。 [atrex_timeline.cuh 第 150 行等 7 处](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/atrex_timeline.cuh#L150)

<a id="read-e4b6e7e7452834"></a> `atomicOr`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&s_refine_overflow, 1`。 [topk.cuh 第 2586 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L2586)

<a id="read-19cfe225992835"></a> `atomicOr`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `p_match_mask, lane_mask`。 [block_radix_rank.cuh 第 1065 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L1065)

<a id="read-62062e65b4c337"></a> `atomicOr`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned int*>(word_addr), bit_mask`。 [fused_sampler.cu 第 575 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L575)

<a id="read-5f37ca74ec25d7"></a> `atomicSub`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `device_arrival_ptrs[device_idx], max_val`。 [full_barrier.hpp 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/kernel/full_barrier.hpp#L78)

<a id="read-05784cbbba1bae"></a> `atomicSub`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `device_arrival_ptrs[device_idx], max_val`。 [full_barrier.hpp 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/kernel/full_barrier.hpp#L78)

<a id="read-048fcf541cb0c4"></a> `atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实际传入 `_Tp& __ref`。 [atomic.h 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__atomic/atomic.h#L88)

<a id="read-9d899985cf2a07"></a> `atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实际传入 `const atomic_ref&`。 [atomic.h 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__atomic/atomic.h#L98)

<a id="read-1473a9356b7e02"></a> `barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [bench.py 第 113 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/testing/bench.py#L113)

<a id="read-9aea86a85fb87e"></a> `buffer.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [elastic.py 第 411 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/elastic/elastic.py#L411)

<a id="read-c472821bbe08f6"></a> `buffer.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [elastic.py 第 437 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/elastic/elastic.py#L437)

<a id="read-3c317c7d1844b1"></a> `comm.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_trtllm_mnnvl_allreduce_custom_comm.py 第 193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce_custom_comm.py#L193)

<a id="read-3c3a776b4e7621"></a> `comm.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_trtllm_mnnvl_allreduce_custom_comm.py 第 214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce_custom_comm.py#L214)

<a id="read-91426e34555f12"></a> `comm.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_trtllm_mnnvl_allreduce_custom_comm.py 第 222 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce_custom_comm.py#L222)

<a id="read-d454dc6c84d557"></a> `comm_backend.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [trtllm_mnnvl_ar.py 第 184 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L184)

<a id="read-bdff03b83c767f"></a> `comm_backend.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [trtllm_ar.py 第 727 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_ar.py#L727)

<a id="read-6200bb998664b0"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&comm->nvlsSupport, CU_DEVICE_ATTRIBUTE_MULTICAST_SUPPORTED, dev`。 [nvls.cc 第 258 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/nvls.cc#L258)

<a id="read-d738fdbb0b9fe5"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&cpuNumaNodeId, CU_DEVICE_ATTRIBUTE_HOST_NUMA_ID, currentDev`。 [shm.cc 第 611 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/shm.cc#L611)

<a id="read-bf3f0d0c851f68"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&cpuNumaNodeId, CU_DEVICE_ATTRIBUTE_HOST_NUMA_ID, currentDev`。 按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&flag, CU_DEVICE_ATTRIBUTE_GPU_DIRECT_RDMA_WITH_CUDA_VMM_SUPPORTED, currentDev`。 [alloc.h 第 67 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/alloc.h#L67)

<a id="read-4cab39006b69d8"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&dmaBufSupportOnDevice, CU_DEVICE_ATTRIBUTE_DMA_BUF_SUPPORTED, cudaDev`。 [gin.cc 第 41 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L41)

<a id="read-a67dc8458b272b"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&fab, CU_DEVICE_ATTRIBUTE_HANDLE_TYPE_FABRIC_SUPPORTED, device`。 按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&rdma_vmm_supported, CU_DEVICE_ATTRIBUTE_GPU_DIRECT_RDMA_WITH_CUDA_VMM_SUPPORTED, device`。 [vmm.cpp 第 100 行等 2 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/vmm.cpp#L100)

<a id="read-cd6cf485195a70"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&flag, CU_DEVICE_ATTRIBUTE_DMA_BUF_SUPPORTED, dev`。 按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&cuMemGdrSupport, CU_DEVICE_ATTRIBUTE_GPU_DIRECT_RDMA_WITH_CUDA_VMM_SUPPORTED, comm->cudaDev`。 [init.cc 第 411 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/init.cc#L411)

<a id="read-fb9fe43248fd04"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&flag, CU_DEVICE_ATTRIBUTE_HANDLE_TYPE_FABRIC_SUPPORTED, currentDev`。 [mnnvl.cc 第 25 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/mnnvl.cc#L25)

<a id="read-2b105d9d09ef07"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&flag, CU_DEVICE_ATTRIBUTE_HANDLE_TYPE_FABRIC_SUPPORTED, currentDev`。 按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&flag, CU_DEVICE_ATTRIBUTE_GPU_DIRECT_RDMA_WITH_CUDA_VMM_SUPPORTED, currentDev`。 [allocator.cc 第 42 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/allocator.cc#L42)

<a id="read-0de3211fca9404"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&flag, CU_DEVICE_ATTRIBUTE_VIRTUAL_MEMORY_MANAGEMENT_SUPPORTED, currentDev`。 按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&cpuNumaNodeId, CU_DEVICE_ATTRIBUTE_HOST_NUMA_ID, currentDev`。 [cudawrap.cc 第 39 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/cudawrap.cc#L39)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
