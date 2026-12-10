# PORTABLE · 读具名调用的输入（20）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-de7554577c8228"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [predicated_tile_iterator.cu 第 138 行等 9 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L138)

<a id="read-b1eb4c2f774840"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [tiled_copy.cu 第 228 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy.cu#L228)

<a id="read-de41dc2770b473"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [transform_universal_adapter.hpp 第 151 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/device/transform_universal_adapter.hpp#L151)

<a id="read-870284c5f7140c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [epilogue_with_reduction_testbed.h 第 315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L315)

<a id="read-0adb2c531404fb"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_multistage_testbed.h 第 334 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_testbed.h#L334)

<a id="read-726f68d8c9e5f2"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [fp8_blockscale_gemm_kernel.cuh 第 1407 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1407)

<a id="read-104fe4e00cb7d9"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_pipelined_testbed.h 第 315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L315)

<a id="read-35a4465e2cb35b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [regular_tile_iterator_tensor_op.cu 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L177)

<a id="read-4271a110f5e4aa"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [utils.h 第 42 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/utils/utils.h#L42)

<a id="read-f95a8991c0a7e6"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [91_fp4_gemv.cu 第 466 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L466)

<a id="read-876b507b463f4c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_planar_complex.h 第 320 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/testbed_planar_complex.h#L320)

<a id="read-6ff571e85cda04"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [epilogue_workspace.cu 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/epilogue_workspace.cu#L123)

<a id="read-c1fd26b35f9344"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [predicated_tile_iterator.cu 第 138 行等 9 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L138)

<a id="read-7112b905054c9c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [91_fp4_gemv.cu 第 466 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L466)

<a id="read-d6c36fdf8ac3a8"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [dist_gemm_universal_wrapper.hpp 第 431 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L431)

<a id="read-f7f17899131712"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [ucx_backend_test.cpp 第 37 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_backend_test.cpp#L37)

<a id="read-46f30e8a71cbca"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gpunetio_kernels.cu 第 403 行等 6 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_kernels.cu#L403)

<a id="read-d5eda55a2b80a5"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_pipelined_testbed.h 第 315 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L315)

<a id="read-b7aaac1012defe"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv_universal_adapter.hpp 第 204 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L204)

<a id="read-6b8f4644fe62e3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [dist_gemm_universal_wrapper.hpp 第 474 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L474)

<a id="read-0801915c3ed1ad"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mooncake_backend_test.cpp 第 34 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/mooncake/mooncake_backend_test.cpp#L34)

<a id="read-8b86c30b791076"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [tiled_copy_if.cu 第 207 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy_if.cu#L207)

<a id="read-68597a8e0ff759"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [ucx_worker_test.cpp 第 38 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_worker_test.cpp#L38)

<a id="read-5dbeb75ecd094f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_grouped_scheduler.h 第 290 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_scheduler.h#L290)

<a id="read-69840af93ca42c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed.h 第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/testbed.h#L184)

<a id="read-acf3e15b91f248"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_gemv.h 第 248 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L248)

<a id="read-0f7f59a5530a17"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv2d_testbed_interleaved.h 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L397)

<a id="read-a183f1f29aa51c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed.h 第 347 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/testbed.h#L347)

<a id="read-cafb51a482f084"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv_universal_adapter.hpp 第 204 行等 3 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L204)

<a id="read-79af3ce16e4893"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed.h 第 321 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L321)

<a id="read-0819b58cbc1c88"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [tensor_nhwc.cu 第 137 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor_nhwc.cu#L137)

<a id="read-246f949f43b4aa"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [test_backend.cu 第 63 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/test_backend.cu#L63)

<a id="read-f71db33d67feea"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed.h 第 217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/testbed.h#L217)

<a id="read-1f09201c48c344"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed.h 第 347 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/testbed.h#L347)

<a id="read-f71d25fc17d945"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_universal_adapter.h 第 280 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L280)

<a id="read-1906404117760d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed.h 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/testbed.h#L280)

<a id="read-b037ad5d3c281b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_planar_complex_testbed.h 第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L302)

<a id="read-82a0b43f24904b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_planar_complex.h 第 320 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/testbed_planar_complex.h#L320)

<a id="read-05fb0ec65afe0f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [dist_gemm_universal_wrapper.hpp 第 431 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L431)

<a id="read-a827fce5cf1f34"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [dist_gemm_universal_wrapper.hpp 第 474 行等 2 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L474)

<a id="read-cc9c54e8869e66"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_multistage_sparse_testbed.h 第 390 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L390)

<a id="read-649442ed1b1bb0"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_grouped_scheduler.h 第 290 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_scheduler.h#L290)

<a id="read-b79a19963d2f0c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_universal_adapter.h 第 287 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L287)

<a id="read-91091ba8b18753"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_universal_adapter.h 第 251 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L251)

<a id="read-305fcea9ead86f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_grouped.h 第 484 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped.h#L484)

<a id="read-ea983e21b4f12a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [epilogue_workspace.cu 第 123 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/epilogue_workspace.cu#L123)

<a id="read-bf11dfdedb3bec"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv2d_testbed_interleaved.h 第 397 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed_interleaved.h#L397)

<a id="read-b241bbb82ea3f0"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_multistage_testbed.h 第 334 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed.h#L334)

<a id="read-aa72a15743a838"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv_universal_adapter.hpp 第 204 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L204)

<a id="read-97a9fbdb948120"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [basic_gemm.cu 第 203 行等 8 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/00_basic_gemm/basic_gemm.cu#L203)

<a id="read-40b2b9f5857854"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [predicated_tile_iterator.cu 第 220 行等 9 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L220)

<a id="read-08801c012a9bf8"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed.h 第 321 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L321)

<a id="read-94328b4e4f35bb"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [tensor_nhwc.cu 第 137 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor_nhwc.cu#L137)

<a id="read-65bb76ee098e64"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [basic_gemm.cu 第 203 行等 8 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/00_basic_gemm/basic_gemm.cu#L203)

<a id="read-17955cb4fa927c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [nixl_gpunetio_stream_test.cu 第 40 行等 5 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/gpunetio/nixl_gpunetio_stream_test.cu#L40)

<a id="read-c01a4e2486b003"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed.h 第 280 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/testbed.h#L280)

<a id="read-f15a98fedc3851"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_planar_complex_testbed.h 第 302 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L302)

<a id="read-7556b9319a49f4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [tiled_copy.cu 第 228 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/tiled_copy.cu#L228)

<a id="read-89360880ce0d22"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_grouped_rank_2k_scheduler.h 第 332 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L332)

<a id="read-7980834f0324c1"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_universal_adapter.h 第 287 行等 3 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L287)

<a id="read-c6ae29258d4668"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [tensor_nhwc.cu 第 137 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor_nhwc.cu#L137)

<a id="read-5b675d69c27f88"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [predicated_tile_iterator.cu 第 220 行等 9 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L220)

<a id="read-a64226476deb43"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [detail.hpp 第 49 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/detail.hpp#L49)

<a id="read-a165e34844198d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_multistage_testbed_slicedk.h 第 308 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L308)

<a id="read-3554ad24cc4439"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_gemv.h 第 248 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L248)

<a id="read-adadbc9eafa30e"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [ada_fp8_blockwise.cu 第 339 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L339)

<a id="read-f9d93d82030ad8"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_grouped_rank_2k.h 第 485 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k.h#L485)

<a id="read-ccb352a282f803"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [regular_tile_iterator_tensor_op.cu 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L177)

<a id="read-67e32c4f831c41"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_grouped_rank_2k.h 第 485 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k.h#L485)

<a id="read-0bbf410e29a68f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_pipelined_testbed_slicedk.h 第 314 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_testbed_slicedk.h#L314)

<a id="read-28f7b96b3888c7"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cudaGetLastError()`。 [pipeline_divergent_threads.pass.cpp 第 137 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_divergent_threads.pass.cpp#L137)

<a id="read-4895ee803a764b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [ada_fp8_gemm.cu 第 561 行等 9 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L561)

<a id="read-6dc7b636b1b501"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [ada_fp8_gemm.cu 第 561 行等 9 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L561)

<a id="read-2ce275c94c3143"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [ada_fp8_gemm.cu 第 561 行等 9 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L561)

<a id="read-bbd42d3fdcd0fb"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `cuda_ret`。 [libfabric_backend.cpp 第 87 行等 2 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/libfabric/libfabric_backend.cpp#L87)

<a id="read-fcc0667124bf26"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [basic_syrk.cu 第 224 行等 9 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/31_basic_syrk/basic_syrk.cu#L224)

<a id="read-66f4e4ece17d4b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [basic_syrk.cu 第 224 行等 9 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/31_basic_syrk/basic_syrk.cu#L224)

<a id="read-edc973c1a34acc"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [basic_trmm.cu 第 234 行等 9 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/32_basic_trmm/basic_trmm.cu#L234)

<a id="read-651c04234addf9"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [basic_trmm.cu 第 234 行等 9 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/32_basic_trmm/basic_trmm.cu#L234)

<a id="read-48f5fa84ddaec7"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status_`。 [host.h 第 42 行等 2 处](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/host/host.h#L42)

<a id="read-df3cb3330a4d97"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status_`。 [utils.h 第 9 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/utils.h#L9)

<a id="read-320b79ca42b919"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status_`。 [hardware_info.h 第 18 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/hardware_info.h#L18)

<a id="read-79e2a984a027ca"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status_`。 [common.h 第 28 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/common/common.h#L28)

<a id="read-3611ecf35d39eb"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status_`。 [host.h 第 77 行等 2 处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/host/host.h#L77)

<a id="read-f1b439df01c89f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status_smem`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status_launch`。 [mixed_comm.cu 第 230 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mixed_comm.cu#L230)

<a id="read-f49cb4d3ad1120"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [trtllm_allreduce.cuh 第 1724 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L1724)

<a id="read-02a26c489c16ad"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [ln_utils.cuh 第 18 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_utils.cuh#L18)

<a id="read-f460c7c45e4e03"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [util.h 第 180 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/util.h#L180)

<a id="read-b7718eb11430ff"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [dsv3_router_gemm.cu 第 27 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/dsv3_router_gemm.cu#L27)

<a id="read-22dc528604280d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [mhc_pre_big_fuse.cu 第 464 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L464)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
