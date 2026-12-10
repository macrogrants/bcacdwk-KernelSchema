# PORTABLE · 读具名调用的输入（9）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-2e3f3f4fab3e22"></a> `__shfl_xor_sync`。在参与 mask 和 width 指定的分区内从与 lane id 按位异或后的 lane取寄存器值。实际传入 `0xFFFFFFFF, sum_, i`。 在参与 mask 和 width 指定的分区内从与 lane id 按位异或后的 lane取寄存器值。实际传入 `0xFFFFFFFF, max_, i`。 [epilogue_visitor_with_softmax.h 第 437 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L437)

<a id="read-66b6ca1d88c471"></a> `__shfl_xor_sync`。在参与 mask 和 width 指定的分区内从与 lane id 按位异或后的 lane取寄存器值。实际传入 `0xFFFFFFFF, sum_, i`。 在参与 mask 和 width 指定的分区内从与 lane id 按位异或后的 lane取寄存器值。实际传入 `0xFFFFFFFF, max_, i`。 [epilogue_visitor_with_softmax.h 第 437 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L437)

<a id="read-7eee0adc607933"></a> `__syncthreads`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本调用没有显式数据实参。 [ell_iterator.h 第 122 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_iterator.h#L122)

<a id="read-69c8b242aa1ad7"></a> `__syncthreads`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本调用没有显式数据实参。 [tile_smem_loader.h 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/transform/tile_smem_loader.h#L88)

<a id="read-53a97a4514d3c2"></a> `__syncthreads`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本调用没有显式数据实参。 [tile_smem_loader.h 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/transform/tile_smem_loader.h#L88)

<a id="read-c1005ea9132359"></a> `__syncthreads`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本调用没有显式数据实参。 [ell_iterator.h 第 122 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_iterator.h#L122)

<a id="read-71b7475162c12b"></a> `__syncthreads`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本调用没有显式数据实参。 [epilogue_with_scaling_factor.h 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L172)

<a id="read-01b2d3bf5bacc2"></a> `__syncthreads`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本调用没有显式数据实参。 [ell_iterator.h 第 122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_iterator.h#L122)

<a id="read-e56ba11ae31250"></a> `__syncthreads`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本调用没有显式数据实参。 [epilogue_with_scaling_factor.h 第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L172)

<a id="read-8279fefc9ca248"></a> `__syncwarp`。等待 mask 指定 lane 并为参与线程建立内存序。省略 mask 时用该 API 的默认整 warp 掩码。实际传入 `__mask`。 [barrier_block_scope.h 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_block_scope.h#L176)

<a id="read-9c5a188fb1076b"></a> `_cuda_rt.cudaStreamCreate`。创建 CUDA 流供后续提交。实际传入 `ctypes.byref(s)`。 [ep_test.py 第 92 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L92)

<a id="read-800a31e5d9ccec"></a> `_cuda_rt.cudaStreamSynchronize`。主机只等待指定 stream 的此前操作完成。实际传入 `stream`。 [ep_test.py 第 111 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L111)

<a id="read-84e13068a402c2"></a> `a_dequant.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `mx_fp8_dequant.cuda()`。 [trtllm_gen_fused_moe_utils.py 第 2346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2346)

<a id="read-fbc8e94479f3ad"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(y[a[idx]]), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(y[reg_a.x]), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(y[reg_a.y]), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(y[reg_a.z]), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&(y[reg_a.w]), 1`。 [histogram.cu 第 21 行等 5 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/histogram/histogram.cu#L21)

<a id="read-c7946f284e588c"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&b_shared[i % (ROWS_PER_CTA + 1)], -rowThreadSum`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `sum, temp_sum`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `g_sum, blockSum`。 [jacobi_cudastf.cu 第 113 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi_cudastf.cu#L113)

<a id="read-d81f9d1ed75a20"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&block_cnt, local_cnt`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&cnt(0), block_cnt`。 [word_count.cu 第 69 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/word_count.cu#L69)

<a id="read-29900fac4e2151"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&buf[0], n`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&buf[0], -n`。 [synclog.hpp 第 70 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L70)

<a id="read-93683e9a577f8d"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&buf[0], n`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&buf[0], -n`。 [nvrtc_cutlass.cuh 第 177 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L177)

<a id="read-ec9169e94f9d0e"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&buf[0], n`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&buf[0], -n`。 [synclog.hpp 第 70 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L70)

<a id="read-3c8036749a73cf"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&buf[0], n`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&buf[0], -n`。 [synclog.hpp 第 70 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L70)

<a id="read-044d277875f900"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&buf[0], n`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&buf[0], -n`。 [synclog.hpp 第 70 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L70)

<a id="read-e438d159340201"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&counter[ibatch], 1`。 [fused_sampler_temperature.cu 第 275 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L275)

<a id="read-ada495023104a4"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&d_out[0], blockIdx.x == 0 ? reduction_op(init, block_aggregate) : block_aggregate`。 [kernel_reduce.cuh 第 579 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_reduce.cuh#L579)

<a id="read-b6ef69669ee137"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&d_output_histograms[ch][output_bin], count`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `privatized_histograms[ch] + bins[pixel], accumulator`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `privatized_histograms[ch] + bins[pixels_per_thread - 1], accumulator`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `privatized_histograms[ch] + bin, 1`。 [agent_histogram.cuh 第 275 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L275)

<a id="read-81b2f510e4c2cd"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&dst, src`。 [copy_red_global.hpp 第 60 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L60)

<a id="read-43b3dfca3754bd"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&grid_dot_result, temp_sum`。 [conjugateGradientMultiDeviceCG_custf.cu 第 281 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/4_CUDA_Libraries/conjugateGradientMultiDeviceCG/conjugateGradientMultiDeviceCG_custf.cu#L281)

<a id="read-5ae59e534b045f"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&num_tokens_per_group_ptr[iexpert - start_expert], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&s_num_tokens_per_group[iexpert - start_expert], 1`。 [count_and_gather_for_blockwise.cu 第 32 行等 3 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L32)

<a id="read-44860d2f0bbecb"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&ptrs.send_counters[target_rank], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptrs.local_token_counter, 1`。 [moeAlltoAllKernels.cu 第 374 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L374)

<a id="read-1f9a7e06e2f8b6"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&s.bins[pass][bin][part], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&d_bins_out[pass * RADIX_DIGITS + bin], count`。 [agent_radix_sort_histogram.cuh 第 230 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_histogram.cuh#L230)

<a id="read-f917d1bd2bb0c0"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&seqlens_ptr[iexpert - start_expert], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&seqlens_shm[iexpert - start_expert], 1`。 [count_and_gather.cu 第 30 行等 3 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L30)

<a id="read-caf47b1f27c77c"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&seqlens_shm[iexpert - start_expert], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&seqlens_ptr[i], cnt`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&counter_shm[my_local_expert], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&seqlens_ptr[e], cnt`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&seqlens_shm[local_expert], 1`。 [count.cu 第 33 行等 6 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L33)

<a id="read-792b0b50917c10"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&sm_aware_sched[linear_bid], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&sm_aware_sched[num_SMs + op], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&sm_aware_sched[num_SMs + 1], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&sm_aware_sched[num_SMs + 0], 1`。 [batch_pod.cuh 第 82 行等 5 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L82)

<a id="read-a83161ece80420"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&smem_total_tiles[0], total_tiles_per_head`。 [assign_task.cu 第 70 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/assign_task.cu#L70)

<a id="read-e00a6a0519ed15"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&sum(0), block_sum[0]`。 [launch_sum.cu 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/launch_sum.cu#L74)

<a id="read-267138613f8f6b"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&sum(0), block_sum`。 [launch_sum_cub.cu 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/launch_sum_cub.cu#L66)

<a id="read-d96a886595b3a5"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&tbAssign[linear_bid], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&tbAssign[num_SMs + op], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&tbAssign[num_SMs + 1], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&tbAssign[num_SMs + 0], 1`。 [pod.cuh 第 85 行等 5 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L85)

<a id="read-80113a6d4febc5"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&tdQgdQaccum(i), acc_dq(i)`。 [flash_bwd_kernel.h 第 678 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L678)

<a id="read-e386cab455d325"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&temp_storage.warp_aggregates[0], warp_aggregate`。 [block_reduce_warp_reductions.cuh 第 128 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_warp_reductions.cuh#L128)

<a id="read-a2c0cfaf7c6135"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&warp_histograms[Digit(keys[u])][part], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&warp_offsets[bin], popc`。 [block_radix_rank.cuh 第 981 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L981)

<a id="read-2c9c4ec27e5ebd"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned long long*) &smem_hist[k], local_hist[k]`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `(unsigned long long*) &histo[k], smem_hist[k]`。 [launch_histogram.cu 第 120 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/launch_histogram.cu#L120)

<a id="read-01992121e46208"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `Y + token_idx * total_feat_out + out_col, sum * topk_w`。 [moe_bgmv_impl.cuh 第 297 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/moe_bgmv_impl.cuh#L297)

<a id="read-c60677205dbc30"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `atomic_counter_per_expert + dst_expert_idx, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `packed_recv_count + local_expert_idx, num_recv_tokens`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `cumulative_local_expert_recv_stats + local_expert_idx, num_recv_tokens`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned long long*>(dispatch_wait_recv_cost_stats + src_rank), wait_recv_cost`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned long long*>(combine_wait_recv_cost_stats + src_rank), wait_recv_cost`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `nixl_ctx.sync_count_ptr + dst_rank, -1`。 [nixl_ep_ll.cu 第 178 行等 6 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L178)

<a id="read-00d676212ac97d"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `counter_ptr, 1`。 [trtllm_moe_allreduce_fusion.cuh 第 735 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L735)

<a id="read-5ad8ef71f5133d"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `counter_ptr, 1`。 [trtllm_allreduce_fusion.cuh 第 830 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L830)

<a id="read-252100619455d4"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_count, 1`。 [catch2_test_device_for_api.cu 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L45)

<a id="read-c555acaa2194ce"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_count, 1`。 [copy.cu 第 17 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/for_each/copy.cu#L17)

<a id="read-6d536437037c38"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_count, 1`。 [base.cu 第 17 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/for_each/base.cu#L17)

<a id="read-d0bea61802343e"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_counters + DRAIN, num_items`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_counters + FILL, num_items`。 [grid_queue.cuh 第 156 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/grid/grid_queue.cuh#L156)

<a id="read-7a573613e1b08f"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_counts + i, 1`。 [catch2_test_device_for_copy.cu 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L31)

<a id="read-455c630de17535"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_counts + i, 1`。 [catch2_test_device_for_each_in_extents.cu 第 180 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents.cu#L180)

<a id="read-9b11d85b4fd800"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_counts + i, 1`。 [catch2_test_device_bulk.cu 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_bulk.cu#L31)

<a id="read-6f390e294289e9"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_counts + i, 1`。 [catch2_test_device_for.cu 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L30)

<a id="read-9c2a49b00587d9"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_counts + i, 1`。 [catch2_test_device_for_each_in_layout.cu 第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_layout.cu#L204)

<a id="read-22e5a17b806ae4"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_ctrs, 1`。 [agent_radix_sort_onesweep.cuh 第 706 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L706)

<a id="read-89c38b73cc1393"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_error, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `counts_, 1ull`。 [catch2_test_device_adjacent_difference_substract_right.cu 第 294 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_right.cu#L294)

<a id="read-79772a9fab1aab"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_error, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `counts_, 1ull`。 [catch2_test_device_adjacent_difference_substract_left.cu 第 242 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_left.cu#L242)

<a id="read-de8976dbc913a8"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `d_var.data_handle(), i`。 [successive_reductions_pfor.cu 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/successive_reductions_pfor.cu#L33)

<a id="read-ae0c046ad55fed"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `delta, 1`。 [redundant_data.cu 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/redundant_data.cu#L31)

<a id="read-26f3f940fe3982"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `device_arrival_ptrs[d], val`。 [full_barrier.hpp 第 67 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/kernel/full_barrier.hpp#L67)

<a id="read-a047e2a040f48b"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `device_arrival_ptrs[d], val`。 [full_barrier.hpp 第 67 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/kernel/full_barrier.hpp#L67)

<a id="read-528bbb8829317f"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `double* address, double val`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&b_shared[i % (ROWS_PER_CTA + 1)], -rowThreadSum`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `sum, temp_sum`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `g_sum, blockSum`。 [jacobi.cu 第 65 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L65)

<a id="read-db6f3d512208f5"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `error_count_ptr, error_count_t{1}`。 [catch2_test_device_scan_invalid.cu 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_invalid.cu#L116)

<a id="read-87d8d9e5d84a52"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `error_counter, 1`。 [unique.cu 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique.cu#L39)

<a id="read-f3106a40038e29"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `error_counter, 1`。 [catch2_test_warp_load.cu 第 91 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L91)

<a id="read-f7bcd0fba7b5f3"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `error_counter, 1`。 [reduce_by_key.cu 第 128 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/reduce_by_key.cu#L128)

<a id="read-503e1f65e027fd"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `errors, 1`。 [catch2_test_nvrtc.cu 第 143 行等 9 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L143)

<a id="read-1308b17528a09a"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `global_histogram + (histo_offset + threadIdx.x), temp_storage.histogram[histo_offset + threadIdx.x]`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `temp_storage.histogram + bucket, OffsetT{1}`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `p_out_cnt, OutOffsetT{1}`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `p_filter_cnt, OffsetT{1}`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `p_out_cnt, OffsetT{1}`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `p_out_back_cnt, OffsetT{1}`。 [agent_topk.cuh 第 375 行等 10 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_topk.cuh#L375)

<a id="read-b601022a60441d"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `histogram + items[i], 1`。 [block_histogram_atomic.cuh 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_histogram_atomic.cuh#L56)

<a id="read-93fbf383863b0a"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `mFlagAccessPtr, 1`。 [trtllm_mnnvl_allreduce.cuh 第 340 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L340)

<a id="read-616ed310538b3a"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `m_d_ok_count, ok`。 [catch2_test_device_scan_iterators.cu 第 247 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_iterators.cu#L247)

<a id="read-1dd5ab5641ad27"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `param.dispatch_grid_barrier_counter, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `block_expert_token_counts + k, warp_expert_count`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `per_expert_token_counts + e, block_count`。 [hybrid_ep.cuh 第 3720 行等 3 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3720)

<a id="read-e16d554291c2db"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, data`。 [functional.h 第 550 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/functional.h#L550)

<a id="read-b325aa33d0d954"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, data`。 [functional.h 第 935 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L935)

<a id="read-9e796f1488d9b9"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, data`。 [functional.h 第 890 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/functional.h#L890)

<a id="read-f4ba61cd10dbd1"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, data`。 [functional.h 第 890 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/functional.h#L890)

<a id="read-28f58aae737a39"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, data`。 [functional.h 第 887 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/functional.h#L887)

<a id="read-04ed69e58557fd"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, val`。 [barrier.h 第 128 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/barrier.h#L128)

<a id="read-0a48278a801a51"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, val`。 [barrier.h 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/barrier.h#L128)

<a id="read-be6e76d0f99d6c"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, val`。 [barrier.h 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L128)

<a id="read-db5c0a9b14513e"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, val`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&local_histogram[bucket], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&current_hist[i], local_histogram[i]`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&suffix_sum[0], my_gt_count`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&suffix_sum[1], my_eq_count`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `shared_output_counter, local_gt_count`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&state->output_counter, local_gt_count`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&local_offset_gt, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `shared_output_counter, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&state->output_counter, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&state->sum_topk, block_sum`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&s_histogram[bin], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&s_counter, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&s_last_remain, -1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&s_num_input[0], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&s_histogram[sub_bin], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&s_num_input[next_r_idx], 1`。 [topk.cuh 第 88 行等 28 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L88)

<a id="read-54283f53ef447b"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, val`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&p.workspace_gq[storage_id].counter, 1`。 [kernel_backward.h 第 185 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L185)

<a id="read-7c2ed62aef8ede"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `ptr, val`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&p.workspace_gq[storage_id].counter, 1`。 [kernel_backward.h 第 185 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L185)

<a id="read-7281cbd272140c"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `recvStats + localExpertIdx, numRecvTokens`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned long long*>(waitStats + srcRank), waitRecvCost`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `expertCnt + dstExpertIdx, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `outCnt + localExpertIdx, numRecvTokens`。 [low_latency.cu 第 315 行等 5 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L315)

<a id="read-6c4d4d54027e13"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned long long*>(dst), static_cast<uint64_t>(m)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `dst, static_cast<float>(value)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `countHistogramSmem + bucket, static_cast<IdxT>(1)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `pFilterCnt, static_cast<IdxT>(1)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned long long*>(histogram + i), static_cast<unsigned long long>(histogramSmem[i])`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `histogram + i, histogramSmem[i]`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `countHistogram + i, countHistogramSmem[i]`。 [air_top_p.cuh 第 188 行等 8 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L188)

<a id="read-30acbdc48f7789"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned long long*>(rdma_channel_tail.buffer(dst_rdma_rank)), static_cast<unsigned long long>(num_tokens_to_issue)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned long long*>(rdma_channel_head.buffer(rdma_rank)), static_cast<unsigned long long>(min_head - last_head)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned long long*>(tail_ptr), static_cast<unsigned long long>(num_chunked_tokens)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned long long*>(rdma_channel_head.buffer(rdma_rank)), static_cast<unsigned long long>(min_head - last_rdma_head)`。 [nixl_ep_ht.cu 第 873 行等 4 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L873)

<a id="read-816caf2dbd5774"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `shared_hist + bin, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `shared_final_idx_count, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&shared_num_cached_count[0], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `shared_hist + 256 + ((bits >> (LShiftStart - 8)) & 0xff), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&shared_num_cached_count[phase], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `shared_hist + (phase ^ 1) * 256 + (bits >> (LShiftStart - (t + 1) * 8) & 0xff), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `cluster.map_shared_rank(s_k_remaining_counter, 0), 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `cluster.map_shared_rank(shared_final_idx_count, 0), topk_num`。 [fast_topk_clusters_exact.cuh 第 178 行等 18 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L178)

<a id="read-424715c7c8edbd"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `smemExpertCount + scoreIdx.idx, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&smemExpertCount[idx], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&params.mPtrExpertCounts[expert], localExpertCount`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `smemExpertCount + expertIndexes[ii], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&params.mPtrExpertCounts[params.mNumExperts + expert], localExpertCount`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `smemExpertCount + expertIdx, 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&params.mPtrExpertCounts[threadIdx.x], localExpertCount`。 [RoutingKernel.cuh 第 336 行等 7 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L336)

<a id="read-c32cfcb757b164"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `state->d_counter, *static_cast<int*>(a_ptr)`。 [test_for.cpp 第 159 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_for.cpp#L159)

<a id="read-46c8e525b75906"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `state->d_counter, 1`。 [test_reduce.cpp 第 401 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_reduce.cpp#L401)

<a id="read-c9cd4a2725cc9d"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `state->d_counter, 1`。 [test_transform.cpp 第 798 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_transform.cpp#L798)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
