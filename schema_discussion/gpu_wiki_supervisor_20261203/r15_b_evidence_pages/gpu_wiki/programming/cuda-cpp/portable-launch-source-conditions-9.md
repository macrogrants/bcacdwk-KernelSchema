# PORTABLE · 实际启动几何（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-04ce5908948a0"></a> `::TestTransformReduceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_reduce_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_reduce.cu#L25)

<a id="rule-165ba4730f90a"></a> `::TestTransformScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_exclusive_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_scan.cu#L122)

<a id="rule-bb9fbb1f67315"></a> `::TestTransformScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_exclusive_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_scan.cu#L142)

<a id="rule-75899e5c5c4c8"></a> `::TestTransformScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_exclusive_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_scan.cu#L199)

<a id="rule-4cca59afdd954"></a> `::TestTransformScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_inclusive_scan_init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_scan.cu#L101)

<a id="rule-8f4d89a2f46f0"></a> `::TestTransformScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_inclusive_scan_init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_scan.cu#L178)

<a id="rule-d202e6dd95e04"></a> `::TestTransformScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_inclusive_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_scan.cu#L82)

<a id="rule-32e944b71b0de"></a> `::TestTransformScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_inclusive_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_scan.cu#L164)

<a id="rule-7d12b923146b5"></a> `::TestTransformUnaryDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform.cu#L30)

<a id="rule-864d670dabc85"></a> `::TestUninitializedCopyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `uninitialized_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/uninitialized_copy.cu#L22)

<a id="rule-d7e334bf13d39"></a> `::TestUninitializedCopyNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `uninitialized_copy_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/uninitialized_copy.cu#L79)

<a id="rule-70470b118ae7e"></a> `::TestUninitializedFillDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `uninitialized_fill_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/uninitialized_fill.cu#L22)

<a id="rule-aad5b5e5c149e"></a> `::TestUninitializedFillDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `uninitialized_fill_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/uninitialized_fill.cu#L33)

<a id="rule-9fa0501830e74"></a> `::TestUninitializedFillDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `uninitialized_fill_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/uninitialized_fill.cu#L44)

<a id="rule-bb11590ad869b"></a> `::TestUninitializedFillDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `uninitialized_fill_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/uninitialized_fill.cu#L55)

<a id="rule-4d0e6adb15aca"></a> `::TestUninitializedFillNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `uninitialized_fill_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/uninitialized_fill.cu#L117)

<a id="rule-48b2741871a5d"></a> `::TestUninitializedFillNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `uninitialized_fill_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/uninitialized_fill.cu#L131)

<a id="rule-dc7cfe79861b9"></a> `::TestUninitializedFillNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `uninitialized_fill_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/uninitialized_fill.cu#L145)

<a id="rule-12f5a257533ef"></a> `::TestUninitializedFillNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `uninitialized_fill_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/uninitialized_fill.cu#L159)

<a id="rule-273da1282c0a5"></a> `::TestUniqueByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `unique_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique_by_key.cu#L67)

<a id="rule-8d5afdac76c29"></a> `::TestUniqueByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `unique_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique_by_key.cu#L89)

<a id="rule-12c746aec2ba6"></a> `::TestUniqueCopyByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `unique_by_key_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique_by_key.cu#L252)

<a id="rule-24f5edc6ccaf8"></a> `::TestUniqueCopyByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `unique_by_key_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique_by_key.cu#L275)

<a id="rule-ed31f82240353"></a> `::TestUniqueCopyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `unique_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique.cu#L193)

<a id="rule-c5c4aea48ce11"></a> `::TestUniqueCopyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `unique_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique.cu#L206)

<a id="rule-026300f1b44b8"></a> `::TestUniqueCountDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `unique_count_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique.cu#L313)

<a id="rule-6bee01ea91a02"></a> `::TestUniqueCountDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `unique_count_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique.cu#L321)

<a id="rule-74a8e386d391d"></a> `::TestUniqueDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `unique_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique.cu#L72)

<a id="rule-be94c3ea82b55"></a> `::TestUniqueDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `unique_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique.cu#L85)

<a id="rule-88d2fd90effc3"></a> `::allToAllMetadata`。启动 `memsetExpertIdsDevice`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `smCount, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_alltoall_prepare.cu#L608)

<a id="rule-7a0816d83141f"></a> `::allToAllMetadata`。分支 `条件分支 (topK % 4 == 0)`。启动 `allToAllMetadataDevice`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_alltoall_prepare.cu#L591)

<a id="rule-c31a3fb1f85b9"></a> `::allToAllMetadata`。分支 `条件分支 (topK % 4 == 0)，前项的 else 分支`。启动 `allToAllMetadataDevice`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_alltoall_prepare.cu#L601)

<a id="rule-2be664f91b4cf"></a> `::apply_per_channel_scale_kernel_launcher_`。启动 `apply_per_channel_scale`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/preQuantScaleKernel.cu#L95)

<a id="rule-339c3102d7a57"></a> `::arrive_on_launch`。分支 `编译分支 TEST_COMPILER(NVRTC)，前项的 else 分支`。启动 `arrive_on_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, block_size, buffer_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_arrive_on.pass.cpp#L140)

<a id="rule-f776553b8a2f8"></a> `::bench`。分支 `编译分支 __CUDA_ARCH__，前项的 else 分支`。启动 `ptr_timing`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, threads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L73)

<a id="rule-bb92a7849e849"></a> `::bench`。分支 `编译分支 __CUDA_ARCH__，前项的 else 分支`。启动 `ptr_timing`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, threads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L90)

<a id="rule-881c71e1399ac"></a> `::block_merge_sort`。启动 `block_merge_sort_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, ThreadsInBlock`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L144)

<a id="rule-65618f498edbc"></a> `::block_merge_sort`。启动 `block_merge_sort_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, ThreadsInBlock`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L157)

<a id="rule-2c9a2453d7e1e"></a> `::block_reduce`。启动 `block_reduce_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, block_dims`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L59)

<a id="rule-5e72bf1a8947f"></a> `::blocks`。启动 `reorder_tensor_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, NumThreads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L497)

<a id="rule-d0b17a2f2f167"></a> `::blocks`。启动 `reorder_tensor_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, NumThreads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L440)

<a id="rule-13aa32b84e2dc"></a> `::blocks`。启动 `reorder_tensor_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, NumThreads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L448)

<a id="rule-5edc86348589b"></a> `::blocks`。启动 `reorder_tensor_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, NumThreads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L438)

<a id="rule-501b4ee15b71f"></a> `::blocks`。启动 `reorder_tensor_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, NumThreads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L438)

<a id="rule-94355c9fd6b08"></a> `::computeCountAndIndice`。启动 `kernelFn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_alltoall_prepare.cu#L548)

<a id="rule-58138125f319b"></a> `::computeCumsum`。启动 `computeCumsumDevice`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_alltoall_prepare.cu#L559)

<a id="rule-637146063f1f0"></a> `::computeSendRecvIndices`。启动 `kernelPtr`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `block, threadsPerBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L794)

<a id="rule-f6638a1317a72"></a> `::computeSendRecvRankCount`。启动 `kernelPtr`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `block, threadsPerBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L626)

<a id="rule-db9ff321ef13d"></a> `::copy_array`。启动 `copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 64, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/stencil/stencil-1D.cu#L127)

<a id="rule-6c8c5562fa536"></a> `::copy_task`。启动 `copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, 64, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/05-stencil.cu#L112)

<a id="rule-c28a65adb0123"></a> `::cudaError_t cudaLaunchHostFuncWithQueue`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED，编译分支 !_CCCL_COMPILER(MSVC)`。启动 `callback_completion_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/exec/host/callback_queues.cuh#L480)

<a id="rule-172384d3d8441"></a> `::cudaError_t cudaStreamAddCallbackWithQueue`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED，编译分支 !_CCCL_COMPILER(MSVC)，条件分支 (q)`。启动 `callback_completion_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/exec/host/callback_queues.cuh#L451)

<a id="rule-214b1661d7a10"></a> `::cudaRandomUniform`。启动 `cuda_random_uniform_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `256, 256`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L347)

<a id="rule-678439ff98f60"></a> `::dequantFP8`。启动 `dequantFP8Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, threads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2596)

<a id="rule-85af6a2660095"></a> `::dequantize`。启动 `dequantize_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, tpb, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L175)

<a id="rule-9f807e503fe6b"></a> `::dequantize`。启动 `dequantize_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, tpb, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L173)

<a id="rule-acf19b33ee7a4"></a> `::dequantize`。启动 `dequantize_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, tpb, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L181)

<a id="rule-2421c86fc7bb4"></a> `::dequantize`。启动 `dequantize_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, tpb, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L174)

<a id="rule-24a04973a6c44"></a> `::dequantize`。启动 `dequantize_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, tpb, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L174)

<a id="rule-245d2d63aa385"></a> `::device_construct`。分支 `编译分支 HETEROGENEOUS_HELPERS_H`。启动 `construct_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L180)

<a id="rule-ba2da04ca3abd"></a> `::device_copy`。启动 `device_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/common/dist_gemm_helpers.h#L161)

<a id="rule-ef426034a5e04"></a> `::device_copy`。启动 `device_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/dist_gemm_helpers.h#L161)

<a id="rule-371ecfb46307e"></a> `::device_destroy`。分支 `编译分支 HETEROGENEOUS_HELPERS_H`。启动 `destroy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L189)

<a id="rule-3c99960530c1f"></a> `::device_initialize`。分支 `编译分支 HETEROGENEOUS_HELPERS_H`。启动 `initialization_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, tc, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L223)

<a id="rule-2c994a367be5c"></a> `::device_validate`。分支 `编译分支 HETEROGENEOUS_HELPERS_H`。启动 `validation_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, tc, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L249)

<a id="rule-4bee2b95e69fe"></a> `::dispatch_layernorm_type_square_method`。分支 `编译分支 FLASHINFER_NORM_CUH_，条件分支 (use_shmem)`。启动 `generalLayerNorm`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shmem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L908)

<a id="rule-296a1f7bf712f"></a> `::dispatch_layernorm_type_square_method`。分支 `编译分支 FLASHINFER_NORM_CUH_，条件分支 (use_shmem)，前项的 else 分支`。启动 `generalLayerNorm`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L913)

<a id="rule-736897423fd1e"></a> `::doGatedActivation`。启动 `fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, threads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2134)

<a id="rule-2e0906a6dfe51"></a> `::doca_kernel_progress`。启动 `kernel_progress`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `3, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_kernels.cu#L461)

<a id="rule-7204cd457aa81"></a> `::doca_kernel_read`。启动 `kernel_read`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, DOCA_XFER_REQ_SIZE, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_kernels.cu#L433)

<a id="rule-1bb1a043654cd"></a> `::doca_kernel_write`。启动 `kernel_write`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, DOCA_XFER_REQ_SIZE, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_kernels.cu#L407)

<a id="rule-d1c5fc80bb9a0"></a> `::doit_host`。分支 `编译分支 !_CCCL_COMPILER(NVRTC)`。启动 `k`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/core/triple_chevron_launch.h#L85)

<a id="rule-0d8d3c8983f2d"></a> `::equal_range`。分支 `编译分支 CUDA_TEST_CONTAINER_VECTOR_HELPER_H，条件分支 (Buffer::properties_list::has_property(cuda::mr::host_accessible{}))，前项的 else 分支`。启动 `check_equal_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, buf.stream().get()`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/helper.h#L71)

<a id="rule-a0578739b9886"></a> `::equal_size_value`。分支 `编译分支 CUDA_TEST_CONTAINER_VECTOR_HELPER_H，条件分支 (Buffer::properties_list::has_property(cuda::mr::host_accessible{}))，前项的 else 分支`。启动 `check_equal_value_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, buf.stream().get()`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/helper.h#L157)

<a id="rule-b6620e4326189"></a> `::fp8_128x128_cs`。启动 `convert_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `kNumDeviceSMs, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1198)

<a id="rule-6997adf9f7df6"></a> `::fp8_128x128_cs`。启动 `fill_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `kNumDeviceSMs, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1199)

<a id="rule-78434d893b6cf"></a> `::fp8_1x128_cs`。启动 `scale_1x128_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `kNumDeviceSMs * 8, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1179)

<a id="rule-a40c131b48a52"></a> `::fp8_1x128_cs_reshape`。启动 `scale_1x128_reshape_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `kNumDeviceSMs * 8, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1189)

<a id="rule-e9986142f71bb"></a> `::fp8_gemm_run`。分支 `条件分支 (internal_quantize_a)`。启动 `scale_1x128_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `kNumDeviceSMs * 8, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1450)

<a id="rule-974ba21f3c094"></a> `::fp8_gemm_run`。分支 `条件分支 (internal_quantize_b)`。启动 `scale_128x128_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `kNumDeviceSMs, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1454)

<a id="rule-3014b8380dfe0"></a> `::fp8_grouped_gemm_run`。分支 `条件分支 (internal_quantize_a)`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `num_blocks, NumThreads, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1531)

<a id="rule-f04dd4cfe392e"></a> `::fp8_grouped_gemm_run`。分支 `条件分支 (internal_quantize_b)`。启动 `scale_128x128_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `kNumDeviceSMs, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1542)

<a id="rule-68c319d314d2d"></a> `::fp8_stride_batch_gemm_run`。分支 `条件分支 (internal_quantize_a)`。启动 `scale_1x128_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `kNumDeviceSMs * 8, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1649)

<a id="rule-61586f4211574"></a> `::fp8_stride_batch_gemm_run`。分支 `条件分支 (internal_quantize_b)`。启动 `scale_128x128_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `kNumDeviceSMs, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1653)

<a id="rule-c66d8dff0a23e"></a> `::gemm_dispatch_sm89`。启动 `ada_blockwise_gemm::sm89_fp8_gemm_1d1d_impl`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, kSmemSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1410)

<a id="rule-30502f51a5ca9"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L291)

<a id="rule-0ea5e44b5c5a2"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L291)

<a id="rule-2b3d5ef687391"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L291)

<a id="rule-221c2eff17130"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L315)

<a id="rule-0aa0f8f0f5827"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L315)

<a id="rule-d3cb04ca85491"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L315)

<a id="rule-68a441a96ca02"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L344)

<a id="rule-eb55a5a8f5f42"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L344)

<a id="rule-a6f5fe4f64e98"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L344)

<a id="rule-94b55e676fcc2"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L396)

<a id="rule-0fd457bb5c47b"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L396)

<a id="rule-528c8864092fe"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L396)

<a id="rule-3d0d61d36e45a"></a> `::gett`。启动 `gett_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gett.hpp#L143)

<a id="rule-b7a701dd2481f"></a> `::gett`。启动 `gett_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gett.hpp#L143)

<a id="rule-9bf9079bcd96c"></a> `::group_gemm_fp8_multistage_async`。分支 `条件分支 (kUsePDL)，前项的 else 分支`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shm_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L302)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
