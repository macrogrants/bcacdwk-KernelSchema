# HOPPER · 读具名调用的输入

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-ec10dfe33426f7"></a> `__ballot_sync`。将参与 lane 的谓词变为掩码，后续 popc 按掩码计数。实际传入 `0xffffffff, group_start_tile + num_m_blocks_cumulative * params.num_head <= next_tile_idx`。 [tile_scheduler.hpp 第 678 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_scheduler.hpp#L678)

<a id="read-29bbe9e903fc47"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xFFFFFFFF, thread_idx / cutlass::NumThreadsPerWarpGroup, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, thread_idx / cutlass::NumThreadsPerWarp, 0`。 [epilogue_fwd.hpp 第 279 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L279)

<a id="read-b5bce2d2651a4a"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xFFFFFFFF, values_tmp_a, t_to_recv_from, 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xFFFFFFFF, values_tmp_b, t_to_recv_from, 4`。 [fmha_common.hpp 第 219 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_common.hpp#L219)

<a id="read-fc3b4f91a2c64d"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xFFFFFFFF, values_tmp_a, t_to_recv_from, 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xFFFFFFFF, values_tmp_b, t_to_recv_from, 4`。 [fmha_common.hpp 第 219 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_common.hpp#L219)

<a id="read-355d9d852d6412"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xFFFFFFFF, values_tmp_a, t_to_recv_from, 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xFFFFFFFF, values_tmp_b, t_to_recv_from, 4`。 [common.hpp 第 148 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/common.hpp#L148)

<a id="read-aecc726ca0bdce"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, (threadIdx.x / 32) % 4, 0`。 [mainloop_load.cuh 第 213 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L213)

<a id="read-1549e35f57bf8a"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, (threadIdx.x / 32) % 4, 0`。 [mainloop.cuh 第 259 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L259)

<a id="read-57fa079c5d7afa"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, (thread_idx / 32) % 4, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `FULL_MASK, my_kv_offset[parity], src_thread`。 [sparse_mainloop.cuh 第 187 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L187)

<a id="read-5e3f0e5ed9dfbd"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, (thread_idx / 32) % 4, 0`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `FULL_MASK, my_kv_offset[parity], src_thread`。 [mainloop_sparse_load.cuh 第 182 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L182)

<a id="read-b470e12ce9e846"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, current_work.tile_idx, 0 /*lane*/`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, num_m_blocks_cumulative, cutlass::NumThreadsPerWarp - 1`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, num_m_blocks, batch_idx_in_group`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, num_splits, batch_idx_in_group`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, num_m_blocks_cumulative, batch_idx_in_group - 1`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, current_work.tile_idx, 1 /*lane*/`。 [tile_scheduler.hpp 第 348 行等 8 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_scheduler.hpp#L348)

<a id="read-f8560e44de3e8d"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, get<1>(wg_coord) % NumMmaWarpGroups, 0`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 634 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L634)

<a id="read-09fc7184c1c91a"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, get<1>(wg_coord) % NumMmaWarpGroups, 0`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 634 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L634)

<a id="read-1cfa03638cef9e"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, mma_m_idx, m % kMmaThreadsPerRow, kMmaThreadsPerRow`。 [mask.h 第 94 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mask.h#L94)

<a id="read-82093f2aa1900f"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, reinterpret_cast<uint64_t>(tPrCosPtr(m / kGmemThreadsPerRow)), m % kGmemThreadsPerRow, kGmemThreadsPerRow`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, reinterpret_cast<uint64_t>(tPrSinPtr(m / kGmemThreadsPerRow)), m % kGmemThreadsPerRow, kGmemThreadsPerRow`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, reinterpret_cast<uint64_t>(tPrKPtr(m / kGmemThreadsPerRow)), (m % kGmemThreadsPerRow), kGmemThreadsPerRow`。 [rotary.h 第 246 行等 4 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L246)

<a id="read-fa561c356db4eb"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, reinterpret_cast<uint64_t>(tPrKPtr(m / kGmemThreadsPerRow)), (m % kGmemThreadsPerRow), kGmemThreadsPerRow`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, reinterpret_cast<uint64_t>(tPrVPtr(m / kGmemThreadsPerRow)), m % kGmemThreadsPerRow, kGmemThreadsPerRow`。 [paged_kv.h 第 233 行等 4 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L233)

<a id="read-066e065435e518"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, reinterpret_cast<uint64_t>(tPrQPtr(m / kGmemThreadsPerRow)), m % kGmemThreadsPerRow, kGmemThreadsPerRow`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, reinterpret_cast<uint64_t>(tPrLSEPtr[0]), mi % kMmaThreadsPerRow, kMmaThreadsPerRow`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, reinterpret_cast<uint64_t>(tPrOPtr(m / kGmemThreadsPerRow)), m % kGmemThreadsPerRow, kGmemThreadsPerRow`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, reinterpret_cast<uint64_t>(tPrOPtr[0]), m % kMmaThreadsPerRow, kMmaThreadsPerRow`。 [pack_gqa.h 第 108 行等 4 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L108)

<a id="read-134b84ee42795b"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, thread_idx / cutlass::NumThreadsPerWarp, 0`。 [epilogue_bwd.hpp 第 212 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L212)

<a id="read-78254623a68958"></a> `__shfl_sync`。在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `uint32_t(-1), upper0, upper_map[quad_idx], 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `uint32_t(-1), lower0, upper_map[quad_idx] ^ 1, 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `uint32_t(-1), lower0, upper_map[quad_idx] ^ 2, 4`。 在参与 mask 和 width 指定的 warp 分区内读取指定源 lane 的寄存器值。实际传入 `0xffffffff, a, 0`。 [utils.h 第 541 行等 5 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L541)

<a id="read-ca64b6fac19cfa"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&tdVgdV_atomic(i), tdVrdV_atomic(i)`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&tdKgdK_atomic(i), tdKrdK_atomic(i)`。 [epilogue_bwd.hpp 第 480 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L480)

<a id="read-87aa5d2f8dff3a"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `params.tile_count_semaphore, 1`。 [tile_scheduler.hpp 第 338 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_scheduler.hpp#L338)

<a id="read-86c6747097a376"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `sum_diff, block_sum_diff`。 [reference_abs_error.hpp 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/reference_abs_error.hpp#L72)

<a id="read-4541ffa85d9781"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `sum_diff, block_sum_diff`。 [reference_abs_error.hpp 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/reference_abs_error.hpp#L72)

<a id="read-734deb0f4c2a3f"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `total_blocks_smem, total_blocks`。 [flash_prepare_scheduler.cu 第 152 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_prepare_scheduler.cu#L152)

<a id="read-de483d3c786e2a"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned long long*>(max_diff), prev, reinterpret_cast<unsigned long long const&>(new_max_diff)`。 [reference_abs_error.hpp 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/reference_abs_error.hpp#L78)

<a id="read-c327c413367cf9"></a> `atomicCAS`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<unsigned long long*>(max_diff), prev, reinterpret_cast<unsigned long long const&>(new_max_diff)`。 [reference_abs_error.hpp 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/reference_abs_error.hpp#L78)

<a id="read-bee93a28b13915"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 657 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L657)

<a id="read-6be9fccc5ae1bd"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 1168 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1168)

<a id="read-642896ce378872"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 1555 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1555)

<a id="read-e453efe45dbd16"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 1660 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1660)

<a id="read-9f37e7e6fcd097"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_size, cudaDevAttrMaxSharedMemoryPerBlockOptin, device_idx`。 [111_hopper_ssd.cu 第 523 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L523)

<a id="read-7d3945b26a6a1f"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&memoryClockRate, cudaDevAttrMemoryClockRate, 0`。 按属性和目标 device 查询实例能力。实际传入 `&memoryBusWidth, cudaDevAttrGlobalMemoryBusWidth, 0`。 [hopper_fp8_commandline.hpp 第 223 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/hopper_fp8_commandline.hpp#L223)

<a id="read-69e23af944bc9f"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&memoryClockRate, cudaDevAttrMemoryClockRate, 0`。 按属性和目标 device 查询实例能力。实际传入 `&memoryBusWidth, cudaDevAttrGlobalMemoryBusWidth, 0`。 [hopper_fp8_commandline.hpp 第 223 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/hopper_fp8_commandline.hpp#L223)

<a id="read-1036a3db6d366b"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&smem_limit_per_sm, cudaDevAttrMaxSharedMemoryPerMultiprocessor, device`。 [mla_hopper.cuh 第 1250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L1250)

<a id="read-55973114974ef6"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_err`。 [51_hopper_gett.cu 第 324 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L324)

<a id="read-663af8be4596e5"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_err`。 [51_hopper_gett.cu 第 324 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L324)

<a id="read-fe480f4f671a73"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [reference_abs_error.hpp 第 99 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/reference_abs_error.hpp#L99)

<a id="read-4389f7121bcb8e"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [reference_abs_error.hpp 第 99 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/reference_abs_error.hpp#L99)

<a id="read-0fb14d5f31da36"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [flash_api_stable.cpp 第 48 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L48)

<a id="read-478704214aded3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [ssd.hpp 第 124 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/device/ssd.hpp#L124)

<a id="read-5405d5ee7290c2"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [fmha_bwd_reference.hpp 第 248 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L248)

<a id="read-9446eac11871e4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [fmha_bwd_reference.hpp 第 248 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L248)

<a id="read-c4d749e3f91447"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [device_universal.hpp 第 129 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/device/device_universal.hpp#L129)

<a id="read-b44b5c439527d4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [fmha_reference.hpp 第 148 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/fmha_reference.hpp#L148)

<a id="read-a431bda98831f9"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [device_universal.hpp 第 129 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/device/device_universal.hpp#L129)

<a id="read-80d22201f94694"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [fmha_reference.hpp 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_reference.hpp#L148)

<a id="read-01d4107121319b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [50_hopper_gemm_with_epilogue_swizzle.cu 第 250 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L250)

<a id="read-db503a6d97947a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [49_collective_builder.cu 第 401 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L401)

<a id="read-f6be0becdfa65a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [88_hopper_fmha.cu 第 316 行等 25 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L316)

<a id="read-8c3b9fd80e54a7"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [50_hopper_gemm_with_epilogue_swizzle.cu 第 250 行等 6 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L250)

<a id="read-0801936a94b0d5"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [111_hopper_ssd.cu 第 424 行等 18 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L424)

<a id="read-62219920b3f994"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [88_hopper_fmha.cu 第 316 行等 25 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L316)

<a id="read-ed717ed6f487f6"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [49_collective_builder.cu 第 401 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L401)

<a id="read-9f3fbdde0c9067"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [50_hopper_gemm_with_epilogue_swizzle.cu 第 250 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L250)

<a id="read-da760d40ad2ba8"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [49_collective_builder.cu 第 401 行等 6 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L401)

<a id="read-3d4a1462daab1a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status_`。 [cuda_check.h 第 16 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/cuda_check.h#L16)

<a id="read-20163018bc2dc5"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [50_hopper_gemm_with_epilogue_swizzle.cu 第 302 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L302)

<a id="read-2b3ddd20da7f31"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [49_collective_builder.cu 第 479 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L479)

<a id="read-a8f868b866491f"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [88_hopper_fmha.cu 第 413 行等 8 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L413)

<a id="read-c1c46431b8ee85"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [ssd.hpp 第 121 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/device/ssd.hpp#L121)

<a id="read-9295edf13b0e3b"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [fmha_bwd_reference.hpp 第 245 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L245)

<a id="read-0cee16e922d586"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [fmha_bwd_reference.hpp 第 245 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/fmha_bwd_reference.hpp#L245)

<a id="read-0a4161ae589647"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [50_hopper_gemm_with_epilogue_swizzle.cu 第 302 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L302)

<a id="read-1888de7ff6cd6a"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [device_universal.hpp 第 126 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/device/device_universal.hpp#L126)

<a id="read-6710469559c61c"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [111_hopper_ssd.cu 第 445 行等 8 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L445)

<a id="read-0f42b5f6c8d2ab"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [88_hopper_fmha.cu 第 413 行等 8 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L413)

<a id="read-883cbc90ff7594"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [fmha_reference.hpp 第 145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/reference/fmha_reference.hpp#L145)

<a id="read-20b2b6af7b1378"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [device_universal.hpp 第 126 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/device/device_universal.hpp#L126)

<a id="read-04cabddbc7328a"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [cuda_check.h 第 21 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/cuda_check.h#L21)

<a id="read-29fdcfed0ebaea"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [49_collective_builder.cu 第 479 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L479)

<a id="read-70f64d70ef98f7"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [50_hopper_gemm_with_epilogue_swizzle.cu 第 302 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L302)

<a id="read-d01c55b12b8856"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [fmha_reference.hpp 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/fmha_reference.hpp#L145)

<a id="read-5b54b35e242d72"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [49_collective_builder.cu 第 479 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L479)

<a id="read-23530a09107dde"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_attn_kvcache.py 第 170 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L170)

<a id="read-df1184445715de"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_attn_kvcache.py 第 192 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L192)

<a id="read-46be6ac4a35e5f"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_attn_kvcache.py 第 235 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L235)

<a id="read-625c2649702dc9"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_attn_kvcache.py 第 261 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L261)

<a id="read-703b9aeae58678"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_attn_kvcache.py 第 318 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L318)

<a id="read-6592374f1a4dcd"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_attn_kvcache.py 第 347 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L347)

<a id="read-1e0e9bcf5e0a33"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_attn_kvcache.py 第 425 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L425)

<a id="read-068f2e7f7f8f71"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_attn_kvcache.py 第 461 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_attn_kvcache.py#L461)

<a id="read-720778396fb3b2"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_kvcache.py 第 39 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_kvcache.py#L39)

<a id="read-8586c998440a01"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_kvcache.py 第 43 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_kvcache.py#L43)

<a id="read-e0c207824fed79"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [benchmark_split_kv.py 第 16 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_split_kv.py#L16)

<a id="read-549b56736c28ae"></a> `torch.testing.assert_close`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `lse_sm80, lse_sm90, rtol=0.001, atol=0.001`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `o_sm80, o_sm90, rtol=0.001, atol=0.001`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `lse_sm80, lse_sm90, rtol=rtol, atol=atol`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `o_sm80, o_sm90, rtol=rtol, atol=atol`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `lse_fa2, lse_fa3, rtol=0.001, atol=0.001`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `o_fa2, o_fa3, rtol=0.001, atol=0.001`。 [test_hopper.py 第 55 行等 12 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L55)

<a id="read-3c580ac63e9164"></a> `torch.testing.assert_close`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `res, res_baseline, atol=0.5, rtol=0.5`。 [benchmark_flash_attention_fp8.py 第 277 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_flash_attention_fp8.py#L277)

[返回HOPPER 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
