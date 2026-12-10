# PORTABLE · 实际启动几何（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ae7b7e6a0f5cf"></a> `::TestForEachNDeviceSeq`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `for_each_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/for_each.cu#L177)

<a id="rule-5fd568b7f419e"></a> `::TestGatherDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `gather_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/gather.cu#L41)

<a id="rule-ab0bcb961f501"></a> `::TestGatherIfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `gather_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/gather.cu#L153)

<a id="rule-33f2c5c5cd651"></a> `::TestGenerateDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `generate_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/generate.cu#L40)

<a id="rule-0805dc640a284"></a> `::TestGenerateNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `generate_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/generate.cu#L106)

<a id="rule-40f6e9feb41c8"></a> `::TestGetTemporaryBufferDeviceSeq`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `get_temporary_buffer_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/memory.cu#L56)

<a id="rule-08d7c67b40ae3"></a> `::TestGetTemporaryBufferDeviceSeq`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE，条件分支 (ptr_and_sz.second > 0)`。启动 `return_temporary_buffer_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/memory.cu#L77)

<a id="rule-45840c46ec5ae"></a> `::TestInnerProductDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `inner_product_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/inner_product.cu#L31)

<a id="rule-7bd58a05105c3"></a> `::TestIsPartitionedDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `is_partitioned_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/is_partitioned.cu#L38)

<a id="rule-c61bf8055997e"></a> `::TestIsPartitionedDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `is_partitioned_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/is_partitioned.cu#L48)

<a id="rule-42a36df7bc427"></a> `::TestIsSortedDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `is_sorted_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/is_sorted.cu#L25)

<a id="rule-7c1e142c16fbc"></a> `::TestIsSortedDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `is_sorted_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/is_sorted.cu#L36)

<a id="rule-8d403be017f53"></a> `::TestIsSortedUntilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `is_sorted_until_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/is_sorted_until.cu#L27)

<a id="rule-6cf4f9cc0a1cb"></a> `::TestIsSortedUntilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `is_sorted_until_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/is_sorted_until.cu#L37)

<a id="rule-0e30fd4761129"></a> `::TestMallocDeviceSeq`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `malloc_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/memory.cu#L105)

<a id="rule-b1254e8fd281a"></a> `::TestMallocDeviceSeq`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE，条件分支 (ptr.get() != 0)`。启动 `free_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/memory.cu#L122)

<a id="rule-95992903e80e7"></a> `::TestMaxElementDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `max_element_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/max_element.cu#L33)

<a id="rule-3ddaf5efca7c3"></a> `::TestMaxElementDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `max_element_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/max_element.cu#L44)

<a id="rule-d425e7d1fd0cf"></a> `::TestMergeByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `merge_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/merge_by_key.cu#L60)

<a id="rule-454e38444fbc7"></a> `::TestMergeDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `merge_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/merge.cu#L55)

<a id="rule-5966636f1e88b"></a> `::TestMinElementDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `min_element_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/min_element.cu#L33)

<a id="rule-dc82649f6c78e"></a> `::TestMinElementDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `min_element_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/min_element.cu#L44)

<a id="rule-4a0576e86dd1f"></a> `::TestMinMaxElementDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `minmax_element_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/minmax_element.cu#L43)

<a id="rule-39dac5120f983"></a> `::TestMinMaxElementDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `minmax_element_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/minmax_element.cu#L58)

<a id="rule-03de739206d2e"></a> `::TestMismatchDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `mismatch_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/mismatch.cu#L27)

<a id="rule-c632694637001"></a> `::TestMismatchDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `mismatch_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/mismatch.cu#L38)

<a id="rule-45faabce7764c"></a> `::TestMismatchDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `mismatch_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/mismatch.cu#L49)

<a id="rule-d4f185b9902a2"></a> `::TestNoneOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `none_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L229)

<a id="rule-19c4644cac4bc"></a> `::TestNoneOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `none_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L239)

<a id="rule-01f6fd50560b0"></a> `::TestNoneOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `none_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L247)

<a id="rule-4816b5f289c39"></a> `::TestNoneOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `none_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L255)

<a id="rule-d99db253f7aca"></a> `::TestNoneOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `none_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L263)

<a id="rule-dd3bf01ab7d31"></a> `::TestNoneOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `none_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L271)

<a id="rule-1a5dd5ae49da0"></a> `::TestOffsetIteratorWithDeviceOnlyIterator`。启动 `TestOffsetIteratorDevice`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/offset_iterator.cu#L123)

<a id="rule-652857ac9b1b2"></a> `::TestPairStableSortByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `stable_sort_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/pair_sort_by_key.cu#L49)

<a id="rule-e474cc318531d"></a> `::TestPairStableSortDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `stable_sort_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/pair_sort.cu#L39)

<a id="rule-caacb9c65a4dd"></a> `::TestPartitionCopyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `partition_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/partition.cu#L193)

<a id="rule-b2c468d87f0cb"></a> `::TestPartitionCopyStencilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `partition_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/partition.cu#L279)

<a id="rule-d45e7b2ac5ed8"></a> `::TestPartitionDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `partition_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/partition.cu#L61)

<a id="rule-78ee20fe7bc05"></a> `::TestPartitionPointDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `partition_point_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/partition_point.cu#L34)

<a id="rule-76237c6f23916"></a> `::TestPartitionStencilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `partition_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/partition.cu#L123)

<a id="rule-d41e8852dff09"></a> `::TestReduceByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `reduce_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/reduce_by_key.cu#L179)

<a id="rule-cb25d9290ca40"></a> `::TestReduceByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `reduce_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/reduce_by_key.cu#L206)

<a id="rule-7197fd1d6a13b"></a> `::TestReduceByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `reduce_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/reduce_by_key.cu#L236)

<a id="rule-8cd9b378e921b"></a> `::TestReduceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `reduce_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/reduce.cu#L26)

<a id="rule-b8cc135d1b724"></a> `::TestReduceIntoDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `reduce_into_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/reduce_into.cu#L27)

<a id="rule-d56169af60343"></a> `::TestReduceIntoLargeInput`。分支 `编译分支 defined(THRUST_RDC_ENABLED)`。启动 `reduce_into_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/reduce_into.cu#L116)

<a id="rule-83bbdf6f4fe5c"></a> `::TestReduceLargeInput`。分支 `编译分支 defined(THRUST_RDC_ENABLED)`。启动 `reduce_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/reduce.cu#L110)

<a id="rule-dc1480aa0539e"></a> `::TestRemoveCopyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `remove_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/remove.cu#L210)

<a id="rule-eadc3c1ca0b93"></a> `::TestRemoveCopyIfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `remove_copy_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/remove.cu#L252)

<a id="rule-945951245c819"></a> `::TestRemoveCopyIfStencilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `remove_copy_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/remove.cu#L299)

<a id="rule-66fa689392309"></a> `::TestRemoveDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `remove_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/remove.cu#L90)

<a id="rule-e8d82643e0eb1"></a> `::TestRemoveIfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `remove_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/remove.cu#L128)

<a id="rule-cf60842da65a5"></a> `::TestRemoveIfStencilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `remove_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/remove.cu#L169)

<a id="rule-6103aba75d590"></a> `::TestReplaceCopyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `replace_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/replace.cu#L76)

<a id="rule-f259e0ca31e54"></a> `::TestReplaceCopyIfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `replace_copy_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/replace.cu#L187)

<a id="rule-f1c1c37e18f5b"></a> `::TestReplaceCopyIfStencilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `replace_copy_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/replace.cu#L240)

<a id="rule-c62c031ab8ae2"></a> `::TestReplaceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `replace_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/replace.cu#L33)

<a id="rule-55a2460f0a295"></a> `::TestReplaceIfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `replace_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/replace.cu#L111)

<a id="rule-138f58dd516d4"></a> `::TestReplaceIfStencilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `replace_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/replace.cu#L149)

<a id="rule-3ef64c6404b5f"></a> `::TestReverseCopyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `reverse_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/reverse.cu#L59)

<a id="rule-fe91ec03353d4"></a> `::TestReverseDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `reverse_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/reverse.cu#L22)

<a id="rule-6c68be4bdfdd8"></a> `::TestScanByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `exclusive_scan_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan_by_key.cu#L64)

<a id="rule-e3b6a5c7a4e4d"></a> `::TestScanByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `exclusive_scan_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan_by_key.cu#L72)

<a id="rule-94723b26e8fd1"></a> `::TestScanByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `exclusive_scan_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan_by_key.cu#L93)

<a id="rule-7e2412342f95e"></a> `::TestScanByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `exclusive_scan_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan_by_key.cu#L111)

<a id="rule-3ac2a43c5e26e"></a> `::TestScanByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `inclusive_scan_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan_by_key.cu#L56)

<a id="rule-f2c5555803975"></a> `::TestScanByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `inclusive_scan_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan_by_key.cu#L83)

<a id="rule-b485db63ad8aa"></a> `::TestScanByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `inclusive_scan_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan_by_key.cu#L102)

<a id="rule-9408e4f4f1c7b"></a> `::TestScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `exclusive_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan.cu#L66)

<a id="rule-3d3eeaeccd98f"></a> `::TestScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `exclusive_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan.cu#L76)

<a id="rule-f9420a36efc9d"></a> `::TestScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `exclusive_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan.cu#L103)

<a id="rule-180f942430805"></a> `::TestScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `inclusive_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan.cu#L45)

<a id="rule-10cf0a2b79262"></a> `::TestScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `inclusive_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan.cu#L55)

<a id="rule-b130f7c636996"></a> `::TestScanDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `inclusive_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan.cu#L90)

<a id="rule-0033a413b3046"></a> `::TestScatterDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `scatter_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scatter.cu#L39)

<a id="rule-5e70d4ab9d528"></a> `::TestScatterIfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `scatter_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scatter.cu#L109)

<a id="rule-d8d46b4af3204"></a> `::TestSequenceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `sequence_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sequence.cu#L30)

<a id="rule-c9426dc471d00"></a> `::TestSequenceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `sequence_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sequence.cu#L39)

<a id="rule-78b1648845ead"></a> `::TestSequenceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `sequence_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sequence.cu#L48)

<a id="rule-f0e050492a7f6"></a> `::TestSetDifferenceByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `set_difference_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/set_difference_by_key.cu#L48)

<a id="rule-6015daff92ddb"></a> `::TestSetDifferenceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `set_difference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/set_difference.cu#L33)

<a id="rule-372af1ca5cb33"></a> `::TestSetIntersectionByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `set_intersection_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/set_intersection_by_key.cu#L44)

<a id="rule-194425472e805"></a> `::TestSetIntersectionDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `set_intersection_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/set_intersection.cu#L35)

<a id="rule-0cc5b0448e831"></a> `::TestSetSymmetricDifferenceByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `set_symmetric_difference_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/set_symmetric_difference_by_key.cu#L46)

<a id="rule-5973ac2a1c5be"></a> `::TestSetSymmetricDifferenceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `set_symmetric_difference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/set_symmetric_difference.cu#L32)

<a id="rule-5c87000a479c9"></a> `::TestSetUnionByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `set_union_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/set_union_by_key.cu#L45)

<a id="rule-7305f1333cd40"></a> `::TestSetUnionDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `set_union_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/set_union.cu#L32)

<a id="rule-2851f36d5eccd"></a> `::TestStablePartitionCopyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `stable_partition_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/partition.cu#L480)

<a id="rule-6a46bffff0678"></a> `::TestStablePartitionCopyStencilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `stable_partition_copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/partition.cu#L566)

<a id="rule-96cb4920a5429"></a> `::TestStablePartitionDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `stable_partition_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/partition.cu#L348)

<a id="rule-e4c5923a62fae"></a> `::TestStablePartitionStencilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `stable_partition_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/partition.cu#L410)

<a id="rule-3d0219e5d1a38"></a> `::TestSwapRangesDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `swap_ranges_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/swap_ranges.cu#L23)

<a id="rule-94f555c90001e"></a> `::TestTabulateDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `tabulate_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/tabulate.cu#L23)

<a id="rule-ccde0e05275c1"></a> `::TestTabulateDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `tabulate_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/tabulate.cu#L32)

<a id="rule-65d6138dcf0cb"></a> `::TestTabulateDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `tabulate_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/tabulate.cu#L41)

<a id="rule-b7b21b6a1c999"></a> `::TestTransformBinaryDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform.cu#L212)

<a id="rule-f43516c1e9132"></a> `::TestTransformIfBinaryDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform.cu#L275)

<a id="rule-53ac436fca0aa"></a> `::TestTransformIfUnaryDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform.cu#L149)

<a id="rule-45f2ea537ff11"></a> `::TestTransformIfUnaryNoStencilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `transform_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform.cu#L85)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
