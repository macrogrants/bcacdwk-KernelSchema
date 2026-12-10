# SM90 · 读具名调用的输入（2）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-48d0a7a399f8ec"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&params.tile_counters[n], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&params.tile_counters[m], 1`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 1515 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1515)

<a id="read-67c0345996afc5"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&params.tile_counters[n], 1`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&params.tile_counters[m], 1`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 1102 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1102)

<a id="read-ba643a7ccdf666"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&tdQgdQaccum_atomic(i), tdQrdQ_atomic(i)`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 964 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L964)

<a id="read-98edb7554ea8a8"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<float2*>(d + (row + 0) * SHAPE_N + col + i * 8), make_float2(accum[i * 4 + 0], accum[i * 4 + 1])`。 对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `reinterpret_cast<float2*>(d + (row + 8) * SHAPE_N + col + i * 8), make_float2(accum[i * 4 + 2], accum[i * 4 + 3])`。 [sm90_bmk_bnk_mn.cuh 第 168 行等 2 处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bmk_bnk_mn.cuh#L168)

<a id="read-4744903fd99c7c"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `split_flag, 1`。 [gemm_bf16xfp32.cu 第 344 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L344)

<a id="read-ec2bb3ec60d9a9"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `split_flag, 1`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 368 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L368)

<a id="read-8951b649a9fb8f"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `split_flag, 1`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 459 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L459)

<a id="read-70512a80e073d4"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `split_flag, 1`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 483 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L483)

<a id="read-20945ed21288a5"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `visit_counters + offset + i, 1`。 [sm90_gemm_stream_k_scheduler.cu 第 73 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L73)

<a id="read-479cb01413a038"></a> `atomicAdd`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `visit_counters + offset + i, 1`。 [sm90_gemm_stream_k_scheduler.cu 第 73 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L73)

<a id="read-00ac3c2a5fab71"></a> `atomicMax`。对给定地址执行原子读改写；检查作用域、数据类型和是否消费旧值。实际传入 `&smemColMax[8 * n + 2 * lane + j], colMax[n][j]`。 [mha_sm90.cu 第 1840 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1840)

<a id="read-b893560fca594e"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [kda_sm90.cu 第 139 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm90.cu#L139)

<a id="read-8daa82224894f4"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multiprocessor_count, cudaDevAttrMultiProcessorCount, device`。 [prefill_sm90.cuh 第 305 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L305)

<a id="read-a2c6675d1defc3"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multiprocessor_count, cudaDevAttrMultiProcessorCount, device`。 [prefill_sm90.cuh 第 344 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L344)

<a id="read-be99ddb3d5a7db"></a> `cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu 第 211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L211)

<a id="read-c456268485f12f"></a> `cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L211)

<a id="read-5378d0afe686bb"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [sm90_gemm_stream_k_scheduler.cu 第 145 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L145)

<a id="read-1fa161726ffdcf"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [sm90_gemm_stream_k_scheduler.cu 第 145 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L145)

<a id="read-729b93f4617265"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [batch_prefill_fp8_sm90.cu 第 71 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_prefill_fp8_sm90.cu#L71)

<a id="read-69684c079418fa"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [single_prefill_fp8_sm90.cu 第 98 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/single_prefill_fp8_sm90.cu#L98)

<a id="read-3eeec2737c9dfe"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [device_universal.hpp 第 105 行等 4 处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/device/device_universal.hpp#L105)

<a id="read-67e5f65c0cfb9d"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [prefill_sm90.cuh 第 430 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L430)

<a id="read-f14f4c55aaf264"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sm90_sparse_gemm_compressor_legacy.hpp 第 347 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L347)

<a id="read-2c0fe3815487a7"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sm90_sparse_gemm_compressor_legacy.hpp 第 349 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L349)

<a id="read-a2403306e455d8"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sm90_sparse_gemm_compressor_legacy.hpp 第 349 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L349)

<a id="read-6a23e0a2dd49ea"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [prefill_sm90.cuh 第 543 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L543)

<a id="read-d84de151170f12"></a> `cudaLaunchKernelExC`。扩展或协作启动通过配置提交指定内核；cluster/协作门禁须核对应配置。。实际传入 `&launch_config, kernel, kernel_params`。 [sm90_gemm_stream_k_scheduler.cu 第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L184)

<a id="read-3ca3954828d0b5"></a> `cudaLaunchKernelExC`。扩展或协作启动通过配置提交指定内核；cluster/协作门禁须核对应配置。。实际传入 `&launch_config, kernel, kernel_params`。 [sm90_gemm_stream_k_scheduler.cu 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L184)

<a id="read-42336b2b2c57b5"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.BlockwiseTmaWarpSpecializedCooperative, EpilogueScheduleType.TmaWarpSpecializedCooperative]`。 [sm90_utils.py 第 688 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L688)

<a id="read-8bb685c119a3d2"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.BlockwiseTmaWarpSpecializedCooperative, EpilogueScheduleType.TmaWarpSpecializedCooperative]`。 [sm90_utils.py 第 688 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L688)

<a id="read-760ac80988c082"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.BlockwiseTmaWarpSpecializedCooperative, default_epilogue]`。 [sm90_utils.py 第 656 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L656)

<a id="read-c22a2bc01e9a18"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.BlockwiseTmaWarpSpecializedCooperative, default_epilogue]`。 [sm90_utils.py 第 656 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L656)

<a id="read-14db9393e0329b"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.CpAsyncWarpSpecializedCooperative, default_epilogue]`。 [sm90_utils.py 第 579 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L579)

<a id="read-6c8a3d99bdc38f"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.CpAsyncWarpSpecializedCooperative, default_epilogue]`。 [sm90_utils.py 第 606 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L606)

<a id="read-b6785520b85f8b"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.CpAsyncWarpSpecializedCooperative, default_epilogue]`。 [sm90_utils.py 第 606 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L606)

<a id="read-0d450c76ac9072"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperative, EpilogueScheduleType.TmaWarpSpecializedCooperative]`。 [sm90_utils.py 第 647 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L647)

<a id="read-b17421179a7a40"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperative, EpilogueScheduleType.TmaWarpSpecializedCooperative]`。 [sm90_utils.py 第 697 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L697)

<a id="read-cfe7d2a3ed6551"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperative, EpilogueScheduleType.TmaWarpSpecializedCooperative]`。 [sm90_utils.py 第 697 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L697)

<a id="read-74fdb855955699"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperative, default_epilogue]`。 [sm90_utils.py 第 625 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L625)

<a id="read-4e0cf1782bdca4"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperative, default_epilogue]`。 [sm90_utils.py 第 665 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L665)

<a id="read-6be39cc26022f6"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperative, default_epilogue]`。 [sm90_utils.py 第 665 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L665)

<a id="read-11b514b67c1a5f"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperative, epilogue_schedule]`。 [sm90_utils.py 第 590 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L590)

<a id="read-49e254122758af"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperative, epilogue_schedule]`。 [sm90_utils.py 第 590 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L590)

<a id="read-9974282fb40fd5"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperativeFP8FastAccum, EpilogueScheduleType.TmaWarpSpecializedCooperative]`。 [sm90_utils.py 第 656 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L656)

<a id="read-04bc778f3bb813"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperativeFP8FastAccum, EpilogueScheduleType.TmaWarpSpecializedCooperative]`。 [sm90_utils.py 第 706 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L706)

<a id="read-60647d1e806b92"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperativeFP8FastAccum, EpilogueScheduleType.TmaWarpSpecializedCooperative]`。 [sm90_utils.py 第 706 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L706)

<a id="read-2e79e48f883bf6"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperativeFP8FastAccum, default_epilogue]`。 [sm90_utils.py 第 634 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L634)

<a id="read-db7558154d9337"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperativeFP8FastAccum, default_epilogue]`。 [sm90_utils.py 第 674 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L674)

<a id="read-ecbd4d18482a77"></a> `stream_k_schedules.append`。在嵌套 layout/shape 的指定层级增加 mode。实际传入 `[KernelScheduleType.TmaWarpSpecializedCooperativeFP8FastAccum, default_epilogue]`。 [sm90_utils.py 第 674 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L674)

[返回SM90 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
