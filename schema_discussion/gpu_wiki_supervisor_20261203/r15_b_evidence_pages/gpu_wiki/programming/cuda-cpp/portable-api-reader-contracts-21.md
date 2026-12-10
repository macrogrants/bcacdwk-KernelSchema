# PORTABLE · 读具名调用的输入（21）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-84fb1ba4b5a2ae"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [tinygemm2.cu 第 486 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/tinygemm2.cu#L486)

<a id="read-eb1d4b2a1423d5"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [trtllm_moe_allreduce_fusion.cuh 第 931 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L931)

<a id="read-8d8a6bac750da9"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [nvbench_helper.cuh 第 633 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/nvbench_helper/nvbench_helper.cuh#L633)

<a id="read-f1a2d280e2dd2c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [entry.cc 第 191 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L191)

<a id="read-afd36dc904422e"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [batch_pod.cu 第 346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_pod.cu#L346)

<a id="read-4a7724a3f4b90d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [pod.cu 第 274 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/pod.cu#L274)

<a id="read-00e1a796e292a4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [nixl_ep.cpp 第 259 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L259)

<a id="read-5bc4bac7345ee9"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [mhc_post.cu 第 551 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L551)

<a id="read-4d401fc26f350c"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [testbed.h 第 377 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L377)

<a id="read-5d185ec0e27702"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_testbed_3x_ptr_array_planar_complex.hpp 第 499 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L499)

<a id="read-e9b1acaf197ac0"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sparse_gemm_operation_3x.hpp 第 399 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/sparse_gemm_operation_3x.hpp#L399)

<a id="read-a898307817ec2f"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [tile_iterator.cu 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/04_tile_iterator/tile_iterator.cu#L176)

<a id="read-f65e039acb9524"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [conv3d_testbed.h 第 263 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_testbed.h#L263)

<a id="read-1a67aa61877f69"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [bfloat16.cu 第 91 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L91)

<a id="read-5b8896324491c3"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [sparse_gemm_operation_3x.hpp 第 399 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/sparse_gemm_operation_3x.hpp#L399)

<a id="read-90e67be3d806c4"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [array.cu 第 137 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L137)

<a id="read-ab7598f3b8b175"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [conv2d_testbed.h 第 265 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_testbed.h#L265)

<a id="read-d8b3f4dc5c2b8e"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [trtllm_allreduce.cuh 第 1153 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L1153)

<a id="read-cccb54440d42af"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [65_distributed_gemm.cu 第 702 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L702)

<a id="read-3ca5708522e27c"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [testbed_sparse_gemm_compressor.hpp 第 250 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L250)

<a id="read-5820eac05676ea"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [ell_gemm.h 第 523 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/ell_gemm.h#L523)

<a id="read-81464b1937a22f"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_universal_base.h 第 465 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_base.h#L465)

<a id="read-1e7fc8afe09332"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [array.cu 第 137 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L137)

<a id="read-3ec208650cd68b"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [device_rmsnorm.h 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_rmsnorm.h#L179)

<a id="read-b0e52205f25a4e"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [helper.h 第 72 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/helper.h#L72)

<a id="read-e32c7564aac89f"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [util_device.cuh 第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_device.cuh#L240)

<a id="read-a708d521449c53"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_sparse_with_visitor.h 第 312 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_visitor.h#L312)

<a id="read-6a9cc75ef95500"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [workspace.h 第 80 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/workspace.h#L80)

<a id="read-1aea9c5b1fdabf"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [detail.hpp 第 48 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/detail.hpp#L48)

<a id="read-1463c927c6ce95"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [atomic.uninitialized.pass.cpp 第 104 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.uninitialized.pass.cpp#L104)

<a id="read-f73bb805cfd8d9"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_blockwise.h 第 506 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L506)

<a id="read-bb18a53d83e374"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [test_trans_0189.cu 第 76 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_trans_0189.cu#L76)

<a id="read-d04d3eededc620"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [dual_gemm.h 第 469 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L469)

<a id="read-9be3ded2c3917f"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [notes-v2.cu 第 2733 行等 26 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2733)

<a id="read-61081faed2c4ce"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_universal_base.h 第 463 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/device/gemm_universal_base.h#L463)

<a id="read-834fd40e796e7b"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_sparse.h 第 484 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_sparse.h#L484)

<a id="read-2f12f0619a92d8"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_splitk_parallel.h 第 363 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_splitk_parallel.h#L363)

<a id="read-5905ef9c6ad0bb"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [device_memory_resource.cu 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L62)

<a id="read-8b48621b215b76"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [implicit_gemm_convolution_fusion.h 第 237 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/implicit_gemm_convolution_fusion.h#L237)

<a id="read-635eb5ca32e678"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [test_vec_t.cu 第 82 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_vec_t.cu#L82)

<a id="read-29bb9abf85a71d"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [hierarchy_smoke.cu 第 490 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L490)

<a id="read-dadee39d780bbb"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [implicit_gemm_convolution_fusion.h 第 236 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/device/implicit_gemm_convolution_fusion.h#L236)

<a id="read-8058980d43fe3d"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [tu_b.cu 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/tu_b.cu#L66)

<a id="read-92c0d0b4bd1488"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [rank_k.h 第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/rank_k.h#L302)

<a id="read-10619a018ae849"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [launch.cuh 第 56 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/launch.cuh#L56)

<a id="read-967e55bc21bb17"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [symm.h 第 342 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/symm.h#L342)

<a id="read-81fd209e9935cc"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [65_distributed_gemm.cu 第 703 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L703)

<a id="read-956781182b2419"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [trmm.h 第 501 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L501)

<a id="read-d5ffaf21b46a08"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [pipeline_arrive_on.pass.cpp 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_arrive_on.pass.cpp#L143)

<a id="read-ccc171c97d2cf0"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [cluster_launch.hpp 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cluster_launch.hpp#L129)

<a id="read-fe2a036532c87b"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [util_debug.cuh 第 102 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_debug.cuh#L102)

<a id="read-fe61ed5057fe15"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [util.h 第 168 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/util.h#L168)

<a id="read-2c5133ab2fe661"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [base_grouped.h 第 134 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L134)

<a id="read-478bc9bba3c172"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [filter_format_transformer.cu 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/kernel/filter_format_transformer.cu#L163)

<a id="read-47ff0423c2f13d"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [transform_universal_adapter.hpp 第 150 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/device/transform_universal_adapter.hpp#L150)

<a id="read-75a871efb29e8b"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_with_layernorm.h 第 1012 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L1012)

<a id="read-cddeea97d3be97"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [fused_moe_kernel.cuh 第 174 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L174)

<a id="read-169aeecce73698"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [rank_2k.h 第 325 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/rank_2k.h#L325)

<a id="read-1851b896590281"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [trmm.h 第 501 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L501)

<a id="read-aa58bf7ad0ee02"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [testframework.cu 第 24 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/cuda/testframework.cu#L24)

<a id="read-c7d6a4df462e22"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_splitk_parallel.h 第 362 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_splitk_parallel.h#L362)

<a id="read-04e2c3fefb58c7"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [mat_transpose_cute.cu 第 70 行等 11 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L70)

<a id="read-ab7760cae32909"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [flashinfer_fast_topk_clusters_binding.cu 第 73 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L73)

<a id="read-7d9af30ebcc53a"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_with_softmax.h 第 595 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L595)

<a id="read-bf59c76092e149"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [ell_gemm.h 第 522 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/ell_gemm.h#L522)

<a id="read-e0a64d3ec1369a"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [fmhaReduction.cu 第 417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fmhaReduction.cu#L417)

<a id="read-b845373ce1fce6"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [conv2d_testbed.h 第 265 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed.h#L265)

<a id="read-2494a48e1c468f"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemv.h 第 149 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemv.h#L149)

<a id="read-8c86843d7b52b4"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [conv2d_testbed.h 第 265 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed.h#L265)

<a id="read-8dd0e14d1a6dde"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm.h 第 497 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm.h#L497)

<a id="read-6820b9c1cbc0d0"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemv.h 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemv.h#L150)

<a id="read-49b581072ffa36"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_complex.h 第 451 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_complex.h#L451)

<a id="read-375c55f9280189"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_testbed_3x.hpp 第 479 行等 5 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L479)

<a id="read-5607f13dd13743"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_complex.h 第 450 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_complex.h#L450)

<a id="read-29fb5dffa25800"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [executable_graph_cache.cuh 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/executable_graph_cache.cuh#L48)

<a id="read-1e824508570d54"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [b2b_implicit_gemm_convolution.h 第 268 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/device/b2b_implicit_gemm_convolution.h#L268)

<a id="read-8ab76ec6ccb7bc"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [direct_convolution.h 第 236 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/direct_convolution.h#L236)

<a id="read-2bc94cc517f952"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_universal_adapter.h 第 277 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L277)

<a id="read-391107f27abe14"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [cluster_launch.hpp 第 128 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cluster_launch.hpp#L128)

<a id="read-15a8bd7fe17a3a"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [nccl_ep.cc 第 1060 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1060)

<a id="read-b248cd5064dba2"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [host.h 第 69 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/host/host.h#L69)

<a id="read-9ca4b5e2a56959"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_batched.h 第 429 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_batched.h#L429)

<a id="read-227daf705e267f"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [net.cc 第 463 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net.cc#L463)

<a id="read-0d4d6ed1b07581"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [operation_profiler.cu 第 455 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/profiler/src/operation_profiler.cu#L455)

<a id="read-dff7c0aae51885"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_testbed_3x_evt.hpp 第 1402 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1402)

<a id="read-593106d853f2e8"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [cooperative_gemm_common.hpp 第 466 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L466)

<a id="read-13c3e6e22c9e15"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_complex.h 第 451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_complex.h#L451)

<a id="read-f1b8f5826a19c8"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [reduce_split_k.h 第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/reduce_split_k.h#L201)

<a id="read-57f97e01178f75"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [ell_gemm.h 第 523 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/ell_gemm.h#L523)

<a id="read-342d51b5bfbd69"></a> `cudaGetLastError`。读取并清除当前线程之前的 CUDA 错误状态。本调用没有显式数据实参。 [gemm_universal_base.h 第 442 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_base.h#L442)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
