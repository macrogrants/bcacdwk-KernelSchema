# PORTABLE · 读具名调用的输入（17）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-eb8926b61410ab"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&dev`。 [06-pdgemm.cpp 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/gnu/06-pdgemm.cpp#L32)

<a id="read-a3d86326067036"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&dev`。 [strassen.cu 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/strassen.cu#L43)

<a id="read-868fc712b06c45"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&dev`。 [dot.cuh 第 563 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/dot.cuh#L563)

<a id="read-7aedde228dad93"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&dev`。 [MonteCarlo_gold.cu 第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarlo_gold.cu#L101)

<a id="read-be99608a3954e3"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&dev`。 [07-cholesky-unified.cu 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L29)

<a id="read-a777135430f739"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&dev`。 [07-cholesky-unified.cu 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L45)

<a id="read-59700c4c3059c4"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&device_id`。 [flashinfer_cutlass_fused_moe_binding.cu 第 694 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/flashinfer_cutlass_fused_moe_binding.cu#L694)

<a id="read-708a72e5b9ad8a"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&device_id`。 [flashinfer_cutlass_fused_moe_binding.cu 第 877 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/flashinfer_cutlass_fused_moe_binding.cu#L877)

<a id="read-b46b2a0f8d0754"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&initial_device`。 [test_pick_stream.cu 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L116)

<a id="read-026d0c12da709a"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&initial_device`。 [test_pick_stream.cu 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L135)

<a id="read-357c8e345ac827"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&new_device`。 [test_pick_stream.cu 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L143)

<a id="read-e41cc7e1050707"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&new_device`。 [test_pick_stream.cu 第 158 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L158)

<a id="read-df817becc67ffd"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&restored_device`。 [test_pick_stream.cu 第 151 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L151)

<a id="read-513bff1b7a9f47"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&restored_device`。 [test_pick_stream.cu 第 164 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L164)

<a id="read-ee30f7ec5f7da7"></a> `cudaGetDevice`。查询当前 host 线程所选 device。本调用没有显式数据实参。 [nvToolsExtMemCudaRt.h 第 126 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvToolsExtMemCudaRt.h#L126)

<a id="read-e0d5a237ee091e"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&device_count`。 [test_pick_stream.cu 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L22)

<a id="read-5bdd7ebdf1ebe8"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&ndevices`。 [machine.cuh 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L48)

<a id="read-2ac559342d7391"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&ndevs`。 [sum_multiple_places.cu 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum_multiple_places.cu#L27)

<a id="read-a876b85ae7fdc0"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&ndevs`。 [gc_grid.cu 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/green_context/gc_grid.cu#L63)

<a id="read-c1efd6b3f26bcd"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&ndevs`。 [06-pdgemm.cpp 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/gnu/06-pdgemm.cpp#L99)

<a id="read-cf8b189de2a307"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&ndevs`。 [axpy_gc.cu 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/green_context/axpy_gc.cu#L63)

<a id="read-472eebb5a2e3a9"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&ndevs`。 [cuda_graph.cu 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/green_context/cuda_graph.cu#L39)

<a id="read-5ffaef88b40c7d"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&ndevs`。 [strassen.cu 第 472 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/strassen.cu#L472)

<a id="read-7797a64ca90346"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&ndevs`。 [write_back_after_redux.cu 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/write_back_after_redux.cu#L35)

<a id="read-a8367f37f62566"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&ndevs`。 [07-cholesky-unified.cu 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L108)

<a id="read-8074cc92f5d1e3"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&ndevs`。 [07-cholesky-unified.cu 第 619 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L619)

<a id="read-abf7d05b537c76"></a> `cudaGetDeviceCount`。查询运行时可见设备数。实际传入 `&num_devices`。 [scheduler.cuh 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/scheduler.cuh#L56)

<a id="read-9581126c757728"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `::cudaError_t(__status)`。 [cuda_error.h 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__exception/cuda_error.h#L62)

<a id="read-36eaabdc3e270c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `__err`。 [gemm_permute.cu 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L139)

<a id="read-d720a7045e6674"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `__err`。 [gemm_permute.cu 第 139 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/gemm_permute.cu#L139)

<a id="read-c9f512e1617aee"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `__status`。 [helper.h 第 63 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/helper.h#L63)

<a id="read-8e7a4890f6b72e"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `code`。 [debug.hpp 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/debug.hpp#L85)

<a id="read-a45b6a95d77d0c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `code`。 [debug.hpp 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/debug.hpp#L85)

<a id="read-ba44105c818c78"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `code`。 [debug.hpp 第 85 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/util/debug.hpp#L85)

<a id="read-ff91d9ae2706f2"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `code`。 [tgv_gemm.cuh 第 49 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L49)

<a id="read-b72705f8525a51"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `code`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [ampere_gather_scatter_conv.cu 第 65 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_gather_scatter_conv.cu#L65)

<a id="read-2ada6d41421a81"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `code`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [ampere_gather_scatter_conv.cu 第 65 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/59_ampere_gather_scatter_conv/ampere_gather_scatter_conv.cu#L65)

<a id="read-abce00baa45bc9"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `code`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [ampere_gather_scatter_conv.cu 第 65 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_gather_scatter_conv.cu#L65)

<a id="read-fc9252a2a92a97"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaErrorInvalidConfiguration`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [cuda_safe_call.cuh 第 165 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cuda_safe_call.cuh#L165)

<a id="read-50c5ae22bc7183"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaError_t_status`。 [cluster_launch.hpp 第 62 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/cluster_launch.hpp#L62)

<a id="read-0557aea154c247"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaError_t_status`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `prevStatus`。 [cluster_launch.hpp 第 67 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cluster_launch.hpp#L67)

<a id="read-00222d1c1ad04a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaError_t_status`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `prevStatus`。 [cluster_launch.hpp 第 66 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cluster_launch.hpp#L66)

<a id="read-321666df444a34"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaError_t_status`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `prevStatus`。 [cluster_launch.hpp 第 67 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cluster_launch.hpp#L67)

<a id="read-97195790ef12a0"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaError`。 [fused_multi_head_attention_backward.cu 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L171)

<a id="read-782b7890072b6b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaError`。 [fused_multi_head_attention_backward.cu 第 171 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L171)

<a id="read-eeb342537af645"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 [testbed.h 第 377 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L377)

<a id="read-875975fa602706"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 [testbed.h 第 377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed.h#L377)

<a id="read-3547dc2f25c5f6"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 [utils.h 第 48 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/utils.h#L48)

<a id="read-f0cf347db5992f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 [testbed.h 第 377 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed.h#L377)

<a id="read-9508d72c553a84"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 [utils.h 第 48 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/utils.h#L48)

<a id="read-cfde42b655430c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_err`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `clr_err`。 [nixl_object_test.cpp 第 462 行等 3 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/object/nixl_object_test.cpp#L462)

<a id="read-f9840f42336c65"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 [testbed_sparse_gemm_compressor.hpp 第 72 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L72)

<a id="read-4d5a01be048cde"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 [device_memory.h 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_memory.h#L127)

<a id="read-0e95e7c8bff24a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 [device_memory.h 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_memory.h#L127)

<a id="read-e1ceaa7f9ae28a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 [testbed_sparse_gemm_compressor.hpp 第 72 行等 2 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L72)

<a id="read-f15f700535d70f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 [testbed_sparse_gemm_compressor.hpp 第 72 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L72)

<a id="read-1386d9680f01a0"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 [testbed_sparse_gemm_compressor.hpp 第 72 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L72)

<a id="read-1a212611099d01"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [base_grouped.h 第 137 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L137)

<a id="read-4d1fa64fcf3aa3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [base_grouped.h 第 137 行等 6 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/base_grouped.h#L137)

<a id="read-ea10f4d179cf94"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [base_grouped.h 第 137 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/base_grouped.h#L137)

<a id="read-220a7935f3f387"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [base_grouped.h 第 137 行等 6 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/base_grouped.h#L137)

<a id="read-c49253896d9ee9"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudart_result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_universal_base.h 第 139 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_base.h#L139)

<a id="read-484f4d624b8d27"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudart_result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_universal_base.h 第 139 行等 5 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/device/gemm_universal_base.h#L139)

<a id="read-b6306bd574257a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudart_result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_universal_base.h 第 141 行等 5 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_base.h#L141)

<a id="read-ab3d41132e90fc"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudart_result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_universal_base.h 第 139 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_base.h#L139)

<a id="read-783d8edc25b711"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudart_result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_universal_base.h 第 140 行等 5 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_base.h#L140)

<a id="read-3c68d67440fda4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [utils.cuh 第 45 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L45)

<a id="read-9b189553f8acac"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [launch.cuh 第 58 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/launch.cuh#L58)

<a id="read-cb4dde37520b06"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [ep_test.cu 第 40 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L40)

<a id="read-1a23ec20185c69"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [exception.cuh 第 51 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/exception.cuh#L51)

<a id="read-06b2bdbcae42d1"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [vllm_custom_all_reduce.cuh 第 38 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L38)

<a id="read-9e627f241a3c32"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [exception.hpp 第 72 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/exception.hpp#L72)

<a id="read-ca26d1a59ace9c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [macros.cuh 第 47 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/macros.cuh#L47)

<a id="read-eb0d3d538bfc14"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [common.h 第 60 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common.h#L60)

<a id="read-d79ba9347dd905"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [DevKernel.h 第 43 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/DevKernel.h#L43)

<a id="read-9545be6141fa10"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [catch2_test_helper.h 第 554 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/catch2_test_helper.h#L554)

<a id="read-e249748ffd922d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e`。 [ep_bench.cu 第 46 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L46)

<a id="read-3a417551ff456b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err__`。 [gpu_pipe_microbench.cu 第 65 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L65)

<a id="read-d6c5aafe664d3b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [cudnn_sdpa_kernel_launcher.cu 第 699 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L699)

<a id="read-da1e4a837631a7"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [test_trans_0189.cu 第 77 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_trans_0189.cu#L77)

<a id="read-2020ed6c17489b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [notes-v2.cu 第 2706 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2706)

<a id="read-fa7b012ed0704b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [test_vec_t.cu 第 83 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_vec_t.cu#L83)

<a id="read-f9e1489fff11f4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [main.cc 第 77 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/01_communicators/01_multiple_devices_single_process/main.cc#L77)

<a id="read-835bfd11cb8c6a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [main.cc 第 49 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/02_point_to_point/01_ring_pattern/main.cc#L49)

<a id="read-69747733548ee6"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [main.cc 第 73 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/01_communicators/03_one_device_per_process_mpi/main.cc#L73)

<a id="read-9f836e835421dc"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [mat_transpose_cute.cu 第 16 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L16)

<a id="read-4125a3503ed461"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [flashinfer_fast_topk_clusters_binding.cu 第 75 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L75)

<a id="read-77ea7ed975a5f5"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [mem_manager.cc 第 504 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/mem_manager.cc#L504)

<a id="read-648620673ff674"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [fmhaReduction.cu 第 418 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fmhaReduction.cu#L418)

<a id="read-78351f59705433"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [main.cc 第 48 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/03_collectives/01_allreduce/main.cc#L48)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
