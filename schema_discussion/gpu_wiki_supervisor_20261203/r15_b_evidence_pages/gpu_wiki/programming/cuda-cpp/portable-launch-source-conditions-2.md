# PORTABLE · 实际启动几何（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3b53d4003e0e3"></a> `data_from_device_2`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/data_from_device_2.cu#L66)

<a id="rule-960ec9b3f569f"></a> `data_from_device_2`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/data_from_device_2.cu#L70)

<a id="rule-3db1a836d8256"></a> `data_from_device_2`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/data_from_device_2.cu#L74)

<a id="rule-189267fe2fab3"></a> `non_current_device`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/non_current_device.cu#L58)

<a id="rule-0cd4b52c5a0eb"></a> `graph_use_device_data`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/graph_use_device_data.cu#L66)

<a id="rule-11961c7cc35c9"></a> `graph_use_device_data`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/graph_use_device_data.cu#L71)

<a id="rule-72c7d3893b592"></a> `graph_use_device_data`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/graph_use_device_data.cu#L76)

<a id="rule-361468c904d3e"></a> `1f1b`。启动 `backward`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `occ_b.min_grid_size, occ_b.block_size, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/1f1b.cu#L106)

<a id="rule-205ab14de3138"></a> `quantization`。启动 `block_scale_interleave_reverse_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L713)

<a id="rule-2679a78c55900"></a> `data_place_alloc`。启动 `check_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `(n + 255) / 256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_alloc.cu#L108)

<a id="rule-67dad59c22e76"></a> `data_place_alloc`。启动 `check_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `(n + 255) / 256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_alloc.cu#L167)

<a id="rule-0751ca986284f"></a> `data_place_vmm`。启动 `check_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `(n + 255) / 256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_vmm.cu#L124)

<a id="rule-3f1f8c2306f00"></a> `data_place_vmm`。启动 `check_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `(n + 255) / 256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_vmm.cu#L271)

<a id="rule-967d565a96ec3"></a> `redux_test2`。启动 `check_val`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/redux_test2.cu#L57)

<a id="rule-61c4b89b7c365"></a> `redux_test2`。启动 `check_val`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/redux_test2.cu#L67)

<a id="rule-2b81f2d411e1e"></a> `successive_reductions`。启动 `check_value_and_reset`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/successive_reductions.cu#L62)

<a id="rule-bd982b724d703"></a> `data_from_device_wb`。启动 `check`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/data_from_device_wb.cu#L71)

<a id="rule-9ace39d071ed7"></a> `cutlass_fused_moe_kernels`。启动 `computeFP8DequantScaleKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, threads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1147)

<a id="rule-1d09ef8d257ad"></a> `hybridep_adapter`。启动 `convert_topk_to_routing_map_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_size, block_size, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybridep_adapter.cu#L59)

<a id="rule-121d31317c200"></a> `numeric_conversion`。启动 `convert_with_scale_factor`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L137)

<a id="rule-6e1cb2f8df650"></a> `numeric_conversion`。启动 `convert_with_scale_factor`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L137)

<a id="rule-9f3f8de89cf57"></a> `fast_numeric_conversion`。启动 `convert`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/fast_numeric_conversion.cu#L77)

<a id="rule-4e3519d3818fa"></a> `fast_numeric_conversion`。启动 `convert`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/fast_numeric_conversion.cu#L111)

<a id="rule-d5c21c75bd8b6"></a> `fast_numeric_conversion`。启动 `convert`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/fast_numeric_conversion.cu#L77)

<a id="rule-58b6e8722f1f9"></a> `fast_numeric_conversion`。启动 `convert`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/fast_numeric_conversion.cu#L111)

<a id="rule-2c41b3fce28b5"></a> `numeric_conversion`。启动 `convert`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L81)

<a id="rule-4a56fe09597ed"></a> `numeric_conversion`。启动 `convert`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L81)

<a id="rule-b7b8edf365fd6"></a> `tiled_copy_if`。启动 `copy_if_kernel_vectorized`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gridDim, blockDim`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/tiled_copy_if.cu#L275)

<a id="rule-dcec3c6b8d39f"></a> `tiled_copy_if`。启动 `copy_if_kernel_vectorized`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gridDim, blockDim`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy_if.cu#L275)

<a id="rule-d4415d3a68e19"></a> `tiled_copy_if`。启动 `copy_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gridDim, blockDim`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/tiled_copy_if.cu#L198)

<a id="rule-0661892dab6b1"></a> `tiled_copy_if`。启动 `copy_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gridDim, blockDim`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy_if.cu#L198)

<a id="rule-f5ea095819429"></a> `tiled_copy`。启动 `copy_kernel_vectorized`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gridDim, blockDim`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/tiled_copy.cu#L221)

<a id="rule-695b201984f14"></a> `tiled_copy`。启动 `copy_kernel_vectorized`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gridDim, blockDim`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy.cu#L221)

<a id="rule-6e198e6fbc791"></a> `tiled_copy`。启动 `copy_kernel_vectorized`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gridDim, blockDim`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/tiled_copy.cu#L221)

<a id="rule-efdc438d60981"></a> `ctx_hash`。启动 `copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 10, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/hash/ctx_hash.cu#L47)

<a id="rule-fdb010e53d2b8"></a> `strassen`。启动 `copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/strassen.cu#L133)

<a id="rule-c5ac04e315366"></a> `strassen`。启动 `copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/strassen.cu#L159)

<a id="rule-6a15b9ea49c0e"></a> `strassen`。启动 `copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/strassen.cu#L182)

<a id="rule-76e91131f865a"></a> `tile_iterator`。启动 `copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/04_tile_iterator/tile_iterator.cu#L168)

<a id="rule-0c41a667dceae"></a> `tile_iterator`。启动 `copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/04_tile_iterator/tile_iterator.cu#L168)

<a id="rule-1e575150210e1"></a> `tile_iterator`。启动 `copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/04_tile_iterator/tile_iterator.cu#L168)

<a id="rule-76037e6f4d2d3"></a> `catch2_test_debug`。启动 `cub::detail::EmptyKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `0, 0`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_debug.cu#L14)

<a id="rule-d7081bbc5ecc0"></a> `catch2_test_debug`。启动 `cub::detail::EmptyKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `0, 0`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_debug.cu#L23)

<a id="rule-be9fba2229421"></a> `catch2_test_debug`。启动 `cub::detail::EmptyKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `0, 0`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_debug.cu#L32)

<a id="rule-04aefca070f7b"></a> `user_streams`。启动 `cuda_sleep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/user_streams.cu#L39)

<a id="rule-f7c2b057ab670"></a> `parse_arctyrex`。启动 `cuda_sleep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/fhe/parse_arctyrex.cu#L46)

<a id="rule-715d14daeb33a"></a> `concurrency_test`。启动 `cuda_sleep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/concurrency_test.cu#L65)

<a id="rule-c2101dd29bbf4"></a> `stream`。启动 `cuda_sleep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reclaiming/stream.cu#L40)

<a id="rule-0a285743c75f1"></a> `axpy-threads-2`。启动 `cuda_sleep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/threads/axpy-threads-2.cu#L45)

<a id="rule-a1a8faa55e8cd"></a> `axpy-threads-pfor`。启动 `cuda_sleep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/threads/axpy-threads-pfor.cu#L45)

<a id="rule-edcfefe2a78a7"></a> `axpy-threads`。启动 `cuda_sleep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/threads/axpy-threads.cu#L45)

<a id="rule-7a78dc4149158"></a> `timing_with_fences`。启动 `cuda_sleep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/utility/timing_with_fences.cu#L35)

<a id="rule-ea729bded43c7"></a> `testbed_gemv`。启动 `cutlass::gemm::kernel::GemvBatchedStrided`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L204)

<a id="rule-bad299f47d631"></a> `testbed_gemv`。启动 `cutlass::gemm::kernel::GemvBatchedStrided`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L216)

<a id="rule-44c572989822c"></a> `testbed_gemv`。启动 `cutlass::gemm::kernel::GemvBatchedStrided`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L230)

<a id="rule-022abb9e0aa94"></a> `testbed_gemv`。启动 `cutlass::gemm::kernel::GemvBatchedStrided`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L204)

<a id="rule-edc541ec38706"></a> `testbed_gemv`。启动 `cutlass::gemm::kernel::GemvBatchedStrided`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L216)

<a id="rule-51e91eddb258f"></a> `testbed_gemv`。启动 `cutlass::gemm::kernel::GemvBatchedStrided`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L230)

<a id="rule-c623b6c4ca9cb"></a> `launch_templates`。启动 `decode_stage1_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `decode_stage1_grid, decode_block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L481)

<a id="rule-7fb8f024f4cbc"></a> `launch_templates`。启动 `decode_stage2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `decode_stage2_grid, decode_block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L490)

<a id="rule-e917f42bba5e6"></a> `example_device_decoupled_look_back`。启动 `decoupled_look_back_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks_in_grid, threads_in_block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_decoupled_look_back.cu#L95)

<a id="rule-20200c6c95b9a"></a> `catch2_test_device_decoupled_look_back`。启动 `decoupled_look_back_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `num_tiles, threads_in_block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_decoupled_look_back.cu#L135)

<a id="rule-911554bd05447"></a> `delayStream`。启动 `delayStreamKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/delayStream.cu#L33)

<a id="rule-4f9ab220cd675"></a> `operation_profiler`。启动 `delay`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, streams[i]`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/profiler/src/operation_profiler.cu#L781)

<a id="rule-7bf1181f71721"></a> `operation_profiler`。启动 `delay`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, streams[i]`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/operation_profiler.cu#L809)

<a id="rule-069fa51cd3ba5"></a> `operation_profiler`。启动 `delay`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, streams[i]`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/operation_profiler.cu#L809)

<a id="rule-5d89fe111c277"></a> `hybridep_adapter`。启动 `dense_to_sparse_prob_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_size, block_size, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybridep_adapter.cu#L274)

<a id="rule-f7e20f0d106cd"></a> `hybridep_adapter`。启动 `dense_to_sparse_prob_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_size, block_size, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybridep_adapter.cu#L298)

<a id="rule-563ae4b4ccd0f"></a> `device_copy`。启动 `device_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/util/device_copy.h#L81)

<a id="rule-aac9366a2454f"></a> `atomic.uninitialized.pass`。启动 `device_test`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1024`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.uninitialized.pass.cpp#L107)

<a id="rule-ce1f2619d1262"></a> `redundant_data`。启动 `diff_cnt`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/redundant_data.cu#L44)

<a id="rule-5e45b6e5ca471"></a> `task_get_stream`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/task_get_stream.cu#L31)

<a id="rule-0e19510fec90a"></a> `explicit_graph`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/explicit_graph.cu#L37)

<a id="rule-6b4ec42f07b67"></a> `explicit_graph`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/explicit_graph.cu#L41)

<a id="rule-bf733611e84f3"></a> `explicit_graph`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/explicit_graph.cu#L45)

<a id="rule-8962c602722a1"></a> `explicit_graph`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/explicit_graph.cu#L49)

<a id="rule-974513b0ca3cb"></a> `multiple_graph_ctx`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/multiple_graph_ctx.cu#L37)

<a id="rule-d9ff3ebc02713"></a> `multiple_graph_ctx`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/multiple_graph_ctx.cu#L42)

<a id="rule-0ed0507f31a95"></a> `multiple_graph_ctx`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/multiple_graph_ctx.cu#L46)

<a id="rule-789c02a16f18a"></a> `static_graph_ctx`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/static_graph_ctx.cu#L34)

<a id="rule-7abd42d115c43"></a> `static_graph_ctx`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/static_graph_ctx.cu#L39)

<a id="rule-0fa0acb980f07"></a> `graph_real_oom`。启动 `dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reclaiming/graph_real_oom.cu#L60)

<a id="rule-8cc820ffe2c82"></a> `test_backend`。启动 `duplicate_owner_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/test_backend.cu#L120)

<a id="rule-8947202760983"></a> `elementwise`。启动 `elementwise_add_f16_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L163)

<a id="rule-d7676abedca85"></a> `elementwise`。启动 `elementwise_add_f16_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L174)

<a id="rule-beb98c377b542"></a> `elementwise`。启动 `elementwise_add_f16x2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L195)

<a id="rule-ea0d418940a5d"></a> `elementwise`。启动 `elementwise_add_f16x2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L206)

<a id="rule-dea4a2abf9703"></a> `elementwise`。启动 `elementwise_add_f16x8_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L227)

<a id="rule-4103bdc2b33fa"></a> `elementwise`。启动 `elementwise_add_f16x8_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L238)

<a id="rule-feae4e5024087"></a> `elementwise`。启动 `elementwise_add_f16x8_pack_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L259)

<a id="rule-559f3af0e4858"></a> `elementwise`。启动 `elementwise_add_f16x8_pack_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L270)

<a id="rule-45975a9705554"></a> `legacy_to_stf`。启动 `empty_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 8, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L89)

<a id="rule-76a4c290310d7"></a> `legacy_to_stf`。启动 `empty_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 8, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L115)

<a id="rule-ed24203faa598"></a> `legacy_to_stf`。启动 `empty_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 8, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L142)

<a id="rule-5981b22d7a090"></a> `legacy_to_stf`。启动 `empty_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 8, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L167)

<a id="rule-e4a9ce3aeea87"></a> `legacy_to_stf`。启动 `empty_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 8, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L68)

<a id="rule-35203d85731c7"></a> `sgemm_wmma_tf32_stage`。启动 `f32x4_tf32x4_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `((Na + T * 4 - 1) / (T * 4)), T`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L591)

<a id="rule-b96b474f2f5e4"></a> `sgemm_wmma_tf32_stage`。启动 `f32x4_tf32x4_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `((Na + T * 4 - 1) / (T * 4)), T`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L675)

<a id="rule-dc3108d0f6dbd"></a> `sgemm_wmma_tf32_stage`。启动 `f32x4_tf32x4_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `((Nb + T * 4 - 1) / (T * 4)), T`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L595)

<a id="rule-df13d84639b03"></a> `sgemm_wmma_tf32_stage`。启动 `f32x4_tf32x4_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `((Nb + T * 4 - 1) / (T * 4)), T`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L679)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
