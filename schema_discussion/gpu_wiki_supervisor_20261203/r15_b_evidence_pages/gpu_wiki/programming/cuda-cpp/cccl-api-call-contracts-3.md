# cccl · 按真实参数检查库调用（3）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-499f6e5ab4ecb"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or_explicit.pass.cpp#L47)

<a id="api-f52753fb68a3e"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_and_explicit.pass.cpp#L47)

<a id="api-292ca06cc994b"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `key{1, 2}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/bad_atomic_alignment.pass.cpp#L38)

<a id="api-8e79b9d6cea15"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `key{1, 2}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/bad_atomic_alignment.pass.cpp#L55)

<a id="api-a12e7ebfdb2da"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&vt`, `T(2)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_init.pass.cpp#L43)

<a id="api-a6d5b80ff16bf"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&vt`, `T(2)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_load_explicit.pass.cpp#L43)

<a id="api-1462952392f2f"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&vt`, `T(2)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_load.pass.cpp#L43)

<a id="api-c3a547a7a76d9"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&vt`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_exchange_explicit.pass.cpp#L44)

<a id="api-a6bd2b620fb19"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&vt`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_exchange.pass.cpp#L44)

<a id="api-919f40b960986"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.wait/atomic_wait.pass.cpp#L33)

<a id="api-87fd0ae1345e0"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `vt`, `T(2)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.wait/atomic_wait.pass.cpp#L54)

<a id="api-2dadc189c9076"></a> **`barrier`**（`::main`）。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。模板选择 `>, global_memory_selector`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L53)

<a id="api-b2f9a5432cec5"></a> **`barrier`**（`::main`）。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。模板选择 `>, global_memory_selector`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L66)

<a id="api-e62cc4ea7ca72"></a> **`barrier`**（`::main`）。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。模板选择 `>, global_memory_selector`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L56)

<a id="api-237edaf016fed"></a> **`barrier`**（`::main`）。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。模板选择 `>, local_memory_selector`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L44)

<a id="api-3c83b2c61429b"></a> **`barrier`**（`::main`）。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。模板选择 `>, local_memory_selector`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L57)

<a id="api-a1816edffb471"></a> **`barrier`**（`::main`）。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。模板选择 `>, local_memory_selector`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L47)

<a id="api-47cb4c32d3188"></a> **`barrier`**（`::main`）。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。模板选择 `>, shared_memory_selector`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_wait.pass.cpp#L48)

<a id="api-3538ffefef657"></a> **`barrier`**（`::main`）。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。模板选择 `>, shared_memory_selector`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive.pass.cpp#L61)

<a id="api-eea2e74ee9f4e"></a> **`barrier`**（`::main`）。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。模板选择 `>, shared_memory_selector`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/arrive_and_drop.pass.cpp#L51)

<a id="api-08d042153fb16"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `1`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L226)

<a id="api-d11b681db3eae"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `_n`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan_api.cu#L372)

<a id="api-9da95eff287fb"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `check_result_it`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L203)

<a id="api-38b9cdfc09a35"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `default_constant`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_iterators.cu#L63)

<a id="api-fe2dc67cfe0f4"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `default_constant`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_iterators.cu#L72)

<a id="api-472b9621fe7e0"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `default_constant`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_iterators.cu#L111)

<a id="api-808dc873ee5db"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `default_constant`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key_iterators.cu#L109)

<a id="api-51b648554c025"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `default_constant`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_iterators.cu#L57)

<a id="api-cccea24f3ddd2"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `default_constant`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_iterators.cu#L60)

<a id="api-fc6b24bf4f92e"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `input_data_it`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L202)

<a id="api-ff6a8419358ca"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `item_t{3}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_run_length_encode.cu#L392)

<a id="api-bf6c17c4c9e9c"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `item_t{42}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_run_length_encode.cu#L394)

<a id="api-e1e97c5b7ccf0"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `iterator_value`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_iterators_64bit.cu#L50)

<a id="api-fe3fb589be7bf"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `key_t{0}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_pairs.cu#L210)

<a id="api-93781bef4a648"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `key_t{0}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_keys.cu#L404)

<a id="api-cfdb1eeaf5af1"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `num_bytes`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L136)

<a id="api-2150857558f0f"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `num_items`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L204)

<a id="api-db4c039902cb0"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `offset_t{0}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L306)

<a id="api-1577806c2929b"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `static_cast<void*>(thrust::raw_pointer_cast(d_in.data()))`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L134)

<a id="api-8eb93cd90ef34"></a> **`constant_iterator`**。为所有逻辑位置提供同一个值而不存储重复数组。实参 `static_cast<void*>(thrust::raw_pointer_cast(d_out.data()))`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L135)

<a id="api-b0d04f19518cf"></a> **`constant_iterator`**（`::TestExclusiveScanWithBigIndexesHelper`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `long long`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L634)

<a id="api-bbd6a355d0eca"></a> **`constant_iterator`**（`::TestExclusiveScanWithBigIndexesHelper`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `long long`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L635)

<a id="api-6f0c7f898b18f"></a> **`constant_iterator`**（`::TestInclusiveScanWithBigIndexesHelper`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `long long`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L603)

<a id="api-03d90d1db7185"></a> **`constant_iterator`**（`::TestInclusiveScanWithBigIndexesHelper`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `long long`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L604)

<a id="api-e47bb300901bc"></a> **`constant_iterator`**（`::TestReduceWithBigIndexesHelper`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `long long`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L182)

<a id="api-86bbe19b3f9eb"></a> **`constant_iterator`**（`::TestReduceWithBigIndexesHelper`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `long long`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L183)

<a id="api-0cb533380dd53"></a> **`constant_iterator`**（`::compute_single_problem_reference`）。为所有逻辑位置提供同一个值而不存储重复数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L276)

<a id="api-bd049a983ab9f"></a> **`constant_iterator`**（`::compute_single_problem_reference`）。为所有逻辑位置提供同一个值而不存储重复数组。实参 `cuda::std::distance(h_in_begin, h_in_end)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L277)

<a id="api-7fda2a1b20607"></a> **`constant_iterator`**（`::main`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L57)

<a id="api-7bfc2184cc909"></a> **`constant_iterator`**（`::main`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_encoding.cu#L37)

<a id="api-b0e623bd0ad2a"></a> **`constant_iterator`**（`::main`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/constant_iterator.cu#L15)

<a id="api-8f2bba694f401"></a> **`constant_iterator`**（`::main`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `int`；实参 `10`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/constant_iterator.cu#L15)

<a id="api-ba1dfdc22cc9b"></a> **`constant_iterator`**（`::main`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `int`；实参 `1`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L57)

<a id="api-e6528ea32bfb3"></a> **`constant_iterator`**（`::main`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `int`；实参 `1`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_encoding.cu#L37)

<a id="api-476e74a0e0249"></a> **`constant_iterator`**（`::sparse_histogram`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `IndexType`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L133)

<a id="api-c3d7f6b0ff518"></a> **`constant_iterator`**（`::sparse_histogram`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `IndexType`；实参 `1`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L133)

<a id="api-af9fca12c9918"></a> **`constant_iterator`**（`::test_big_indices_helper`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_iterators.cu#L33)

<a id="api-55a4741e7baf7"></a> **`constant_iterator`**（`::unwrap_it`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `__half`, `OffsetT`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L155)

<a id="api-d99493d86d15e"></a> **`constant_iterator`**（`::unwrap_it`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `__half`, `OffsetT`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L159)

<a id="api-f93dd51a697be"></a> **`constant_iterator`**（`::unwrap_it`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `__half`, `OffsetT`；实参 `val`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L159)

<a id="api-8a8851d769cd1"></a> **`constant_iterator`**（`::unwrap_it`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `__nv_bfloat16`, `OffsetT`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L170)

<a id="api-183e05b6b2919"></a> **`constant_iterator`**（`::unwrap_it`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `__nv_bfloat16`, `OffsetT`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L174)

<a id="api-18ee80bf1a940"></a> **`constant_iterator`**（`::unwrap_it`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `__nv_bfloat16`, `OffsetT`；实参 `val`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L174)

<a id="api-8da66b7756595"></a> **`constant_iterator`**（`iterator_system<::cuda::constant_iterator<T, Index>>`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `T`, `Index`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_traits.h#L206)

<a id="api-33849ebc77894"></a> **`constant_iterator`**（`iterator_traversal<::cuda::constant_iterator<T, Index>>`）。为所有逻辑位置提供同一个值而不存储重复数组。模板选择 `T`, `Index`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_traits.h#L211)

<a id="api-f967ca894fcaa"></a> **`constant_iterator`**（`offset_to_constant_it::operator()`）。为所有逻辑位置提供同一个值而不存储重复数组。实参 `static_cast<T>(offset)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L49)

<a id="api-94cd6e6215049"></a> **`copy`**（`::TestCopyToDiscardIteratorZipped`）。按原输入范围次序搬到目标起点。实参 `thrust::make_zip_iterator(d_input.begin(), d_input.begin())`, `thrust::make_zip_iterator(d_input.end(), d_input.end())`, `thrust::make_zip_iterator(thrust::make_discard_iterator(), d_output.begin())`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L96)

<a id="api-6a33589a089d8"></a> **`copy`**（`::TestCopyToDiscardIteratorZipped`）。按原输入范围次序搬到目标起点。实参 `thrust::make_zip_iterator(h_input.begin(), h_input.begin())`, `thrust::make_zip_iterator(h_input.end(), h_input.end())`, `thrust::make_zip_iterator(thrust::make_discard_iterator(), h_output.begin())`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L90)

<a id="api-b5220ba019738"></a> **`copy_if`**（`::generate_lhs_rhs`）。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实参 `counting_it`, `counting_it + elements`, `rnd_selector_val.begin()`, `cuda::make_tabulate_output_iterator(write_pivot_point_t<offset_t>{ static_cast<offset_t>(num_items_lhs), thrust::raw_pointer_cast(pivot_point.data())})`, `select_lhs_op`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L112)

<a id="api-fd4c20f68797f"></a> **`copy_n`**（`::binary_search`）。复制从源起点开始的指定数量元素。实参 `select_system(thrust::detail::derived_cast(thrust::detail::strip_const(exec)), thrust::detail::derived_cast(thrust::detail::strip_const(result_out_system)))`, `d_output.begin()`, `1`, `&output`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L165)

<a id="api-0306bbfb99574"></a> **`cuMemMap`**（`localized_array::localized_array`）。把物理分配映射进预留虚拟地址范围，访问权限另由相应接口设置。实参 `base_ptr + item.offset`, `item.size`, `0ULL`, `item.alloc_handle`, `0ULL`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/localization/composite_slice.cuh#L271)

<a id="api-6ee300faa5604"></a> **`discard_iterator`**。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> d_result = thrust::transform( d_input1.begin(), d_input1.end(), d_input2.begin(), thrust::make_discard_iterator(), ::cuda::std::minus<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L545)

<a id="api-46b08165b9b61"></a> **`discard_iterator`**。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> d_result = thrust::transform(d_input.begin(), d_input.end(), thrust::make_discard_iterator(), ::cuda::std::negate<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L367)

<a id="api-6c8a187e92c26"></a> **`discard_iterator`**。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> d_result = thrust::transform_if( d_input.begin(), d_input.end(), d_stencil.begin(), thrust::make_discard_iterator(), ::cuda::std::negate<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L491)

<a id="api-bcd5d5173675b"></a> **`discard_iterator`**。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> d_result = thrust::transform_if( d_input1.begin(), d_input1.end(), d_input2.begin(), d_stencil.begin(), thrust::make_discard_iterator(), ::cuda::std::minus<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L637)

<a id="api-869a6b4f01f33"></a> **`discard_iterator`**。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> h_result = thrust::transform( h_input1.begin(), h_input1.end(), h_input2.begin(), thrust::make_discard_iterator(), ::cuda::std::minus<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L543)

<a id="api-8061fc8d2f98d"></a> **`discard_iterator`**。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> h_result = thrust::transform(h_input.begin(), h_input.end(), thrust::make_discard_iterator(), ::cuda::std::negate<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L364)

<a id="api-8ab2c8c2faa7b"></a> **`discard_iterator`**。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> h_result = thrust::transform_if( h_input.begin(), h_input.end(), h_stencil.begin(), thrust::make_discard_iterator(), ::cuda::std::negate<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L483)

<a id="api-c40463edc88f8"></a> **`discard_iterator`**。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> h_result = thrust::transform_if( h_input1.begin(), h_input1.end(), h_input2.begin(), h_stencil.begin(), thrust::make_discard_iterator(), ::cuda::std::minus<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L628)

<a id="api-c6a623095803c"></a> **`discard_iterator`**（`::TestRemoveCopyIfStencilToDiscardIterator`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> d_result = thrust::remove_copy_if( d_data.begin(), d_data.end(), d_stencil.begin(), thrust::make_discard_iterator(), is_true<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L580)

<a id="api-e97b569a0e0b3"></a> **`discard_iterator`**（`::TestRemoveCopyIfStencilToDiscardIterator`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> h_result = thrust::remove_copy_if( h_data.begin(), h_data.end(), h_stencil.begin(), thrust::make_discard_iterator(), is_true<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L577)

<a id="api-3c5c06620488a"></a> **`discard_iterator`**（`::TestRemoveCopyIfToDiscardIterator`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> d_result = thrust::remove_copy_if(d_data.begin(), d_data.end(), thrust::make_discard_iterator(), is_true<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L528)

<a id="api-165dfa70f4267"></a> **`discard_iterator`**（`::TestRemoveCopyIfToDiscardIterator`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> h_result = thrust::remove_copy_if(h_data.begin(), h_data.end(), thrust::make_discard_iterator(), is_true<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L525)

<a id="api-d7f8703126370"></a> **`discard_iterator`**（`::TestReplaceCopyIfStencilToDiscardIterator`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> d_result = thrust::replace_copy_if( d_data.begin(), d_data.end(), d_stencil.begin(), thrust::make_discard_iterator(), less_than_five<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L500)

<a id="api-2b946b9c4bcc5"></a> **`discard_iterator`**（`::TestReplaceCopyIfStencilToDiscardIterator`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> h_result = thrust::replace_copy_if( h_data.begin(), h_data.end(), h_stencil.begin(), thrust::make_discard_iterator(), less_than_five<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L497)

<a id="api-ea97126df519d"></a> **`discard_iterator`**（`::TestReplaceCopyIfToDiscardIterator`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> d_result = thrust::replace_copy_if(d_data.begin(), d_data.end(), thrust::make_discard_iterator(), less_than_five<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L458)

<a id="api-7777806618a8d"></a> **`discard_iterator`**（`::TestReplaceCopyIfToDiscardIterator`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> h_result = thrust::replace_copy_if(h_data.begin(), h_data.end(), thrust::make_discard_iterator(), less_than_five<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L455)

<a id="api-f4a39e05e3de4"></a> **`discard_iterator`**（`TestPartitionCopyStencilToDiscardIterator::operator()`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `>> d_result2 = thrust::partition_copy( d_data.begin(), d_data.end(), d_stencil.begin(), d_trues.begin(), thrust::make_discard_iterator(), is_even<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L515)

<a id="api-d3cbb74a11c7f"></a> **`discard_iterator`**（`TestPartitionCopyStencilToDiscardIterator::operator()`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `>> h_result2 = thrust::partition_copy( h_data.begin(), h_data.end(), h_stencil.begin(), h_trues.begin(), thrust::make_discard_iterator(), is_even<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L511)

<a id="api-da49c7539aa7b"></a> **`discard_iterator`**（`TestPartitionCopyToDiscardIterator::operator()`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `>> d_result2 = thrust::partition_copy( d_data.begin(), d_data.end(), d_trues.begin(), thrust::make_discard_iterator(), is_even<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L431)

<a id="api-fa64a979e5cfc"></a> **`discard_iterator`**（`TestPartitionCopyToDiscardIterator::operator()`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `>> h_result2 = thrust::partition_copy( h_data.begin(), h_data.end(), h_trues.begin(), thrust::make_discard_iterator(), is_even<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L427)

<a id="api-3e5d4ff55da5d"></a> **`discard_iterator`**（`TestStablePartitionCopyStencilToDiscardIterator::operator()`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `>> d_result2 = thrust::stable_partition_copy( d_data.begin(), d_data.end(), d_stencil.begin(), d_trues.begin(), thrust::make_discard_iterator(), is_even<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L774)

<a id="api-1f88e5ef31432"></a> **`discard_iterator`**（`TestStablePartitionCopyStencilToDiscardIterator::operator()`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `>> h_result2 = thrust::stable_partition_copy( h_data.begin(), h_data.end(), h_stencil.begin(), h_trues.begin(), thrust::make_discard_iterator(), is_even<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L770)

<a id="api-e49f35bedded1"></a> **`discard_iterator`**（`TestStablePartitionCopyToDiscardIterator::operator()`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `>> d_result2 = thrust::stable_partition_copy( d_data.begin(), d_data.end(), d_trues.begin(), thrust::make_discard_iterator(), is_even<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L689)

<a id="api-9690c5c95a59d"></a> **`discard_iterator`**（`TestStablePartitionCopyToDiscardIterator::operator()`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `>> h_result2 = thrust::stable_partition_copy( h_data.begin(), h_data.end(), h_trues.begin(), thrust::make_discard_iterator(), is_even<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L685)

<a id="api-bd600e9562bb3"></a> **`discard_iterator`**（`TestTransformScanToDiscardIterator::operator()`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> d_result = thrust::transform_inclusive_scan( d_input.begin(), d_input.end(), thrust::make_discard_iterator(), ::cuda::std::negate<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L333)

<a id="api-49c4a7356a8f6"></a> **`discard_iterator`**（`TestTransformScanToDiscardIterator::operator()`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> h_result = thrust::transform_inclusive_scan( h_input.begin(), h_input.end(), thrust::make_discard_iterator(), ::cuda::std::negate<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L328)

<a id="api-ad73ca0536f4e"></a> **`discard_iterator`**（`TestTransformScanToDiscardIterator::operator()`）。写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组。模板选择 `> h_result = thrust::transform_inclusive_scan( h_input.begin(), h_input.end(), thrust::make_discard_iterator(), ::cuda::std::negate<T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L330)

<a id="api-6bfd2c94a7872"></a> **`exclusive_scan`**（`TestZipIteratorScan::operator()`）。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `thrust::make_zip_iterator(d_data0.begin(), d_data1.begin())`, `thrust::make_zip_iterator(d_data0.end(), d_data1.end())`, `d_result.begin()`, `cuda::std::make_tuple<T, T>(0, 0)`, `TuplePlus<Tuple>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_scan.cu#L58)

<a id="api-89fbcb69b8aca"></a> **`exclusive_scan`**（`TestZipIteratorScan::operator()`）。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `thrust::make_zip_iterator(d_data0.begin(), d_data1.begin())`, `thrust::make_zip_iterator(d_data0.end(), d_data1.end())`, `thrust::make_zip_iterator(d_result0.begin(), d_result1.begin())`, `cuda::std::make_tuple<T, T>(0, 0)`, `TuplePlus<Tuple>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_scan.cu#L92)

<a id="api-434a60c087e1d"></a> **`exclusive_scan`**（`TestZipIteratorScan::operator()`）。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `thrust::make_zip_iterator(h_data0.begin(), h_data1.begin())`, `thrust::make_zip_iterator(h_data0.end(), h_data1.end())`, `h_result.begin()`, `cuda::std::make_tuple<T, T>(0, 0)`, `TuplePlus<Tuple>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_scan.cu#L52)

<a id="api-aa767d13bd68b"></a> **`exclusive_scan`**（`TestZipIteratorScan::operator()`）。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `thrust::make_zip_iterator(h_data0.begin(), h_data1.begin())`, `thrust::make_zip_iterator(h_data0.end(), h_data1.end())`, `thrust::make_zip_iterator(h_result0.begin(), h_result1.begin())`, `cuda::std::make_tuple<T, T>(0, 0)`, `TuplePlus<Tuple>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_scan.cu#L86)

<a id="api-a355a972e066b"></a> **`for_each`**（`::OutputIterator binary_search`）。把给定操作应用到范围内每个输入。实参 `exec`, `thrust::make_zip_iterator(values_begin, output)`, `thrust::make_zip_iterator(values_end, output + ::cuda::std::distance(values_begin, values_end))`, `detail::binary_search_functor<ForwardIterator, StrictWeakOrdering, BinarySearchFunction>(begin, end, comp, func)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L115)

<a id="api-c584a08a0b173"></a> **`inclusive_scan`**（`::OutputIterator exclusive_scan_by_key`）。做包含当前位置元素的前缀扫描。实参 `exec`, `thrust::make_zip_iterator(temp.begin(), flags.begin())`, `thrust::make_zip_iterator(temp.begin(), flags.begin()) + n`, `thrust::make_zip_iterator(result, flags.begin())`, `detail::segmented_scan_functor<OutputType, HeadFlagType, AssociativeOperator>(binary_op)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L206)

<a id="api-1aad3c7a9df54"></a> **`inclusive_scan`**（`::OutputIterator inclusive_scan_by_key`）。做包含当前位置元素的前缀扫描。实参 `exec`, `thrust::make_zip_iterator(first2, flags.begin())`, `thrust::make_zip_iterator(first2, flags.begin()) + n`, `thrust::make_zip_iterator(result, flags.begin())`, `detail::segmented_scan_functor<OutputType, HeadFlagType, AssociativeOperator>(binary_op)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L111)

[返回cccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
