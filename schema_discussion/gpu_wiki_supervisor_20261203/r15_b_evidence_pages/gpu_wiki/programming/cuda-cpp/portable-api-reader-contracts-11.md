# PORTABLE · 读具名调用的输入（11）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-ba1c9dbac770fb"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&multiNodeLsaSupported, CU_DEVICE_ATTRIBUTE_HOST_NUMA_MULTINODE_IPC_SUPPORTED, comm->cudaDev`。 [dev_runtime.cc 第 1016 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L1016)

<a id="read-b561baf4c1532d"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&sm_count, ::CU_DEVICE_ATTRIBUTE_MULTIPROCESSOR_COUNT, device`。 按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&max_grid_dim_x, ::CU_DEVICE_ATTRIBUTE_MAX_GRID_DIM_X, device`。 按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&max_shared_memory, CU_DEVICE_ATTRIBUTE_MAX_SHARED_MEMORY_PER_BLOCK, device`。 [cuda_driver.cuh 第 100 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/launcher/cuda_driver.cuh#L100)

<a id="read-2178756421fb74"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `&supportsVMM, CU_DEVICE_ATTRIBUTE_VIRTUAL_ADDRESS_MANAGEMENT_SUPPORTED, dev`。 [data_place_vmm.cu 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_vmm.cu#L55)

<a id="read-b8144ad0470bb6"></a> `cuDeviceGetAttribute`。按实际 device 与属性键查询；属性门禁可与编译 target 分别检查。。实际传入 `int* pi, CUdevice_attribute attrib, CUdevice dev`。 [cudaDriverWrapper.h 第 93 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaDriverWrapper.h#L93)

<a id="read-495050be940cfc"></a> `cuLaunchKernelEx`。扩展或协作启动通过配置提交指定内核；cluster/协作门禁须核对应配置。。实际传入 `&config, prefill_func[choice], (void**)args, nullptr`。 扩展或协作启动通过配置提交指定内核；cluster/协作门禁须核对应配置。。实际传入 `&config, hfunc_decode[kernel_id], (void**)args, nullptr`。 扩展或协作启动通过配置提交指定内核；cluster/协作门禁须核对应配置。。实际传入 `&reduction_config, lean_attn_reduction, (void**)args_lean_attn_reduction, nullptr`。 [cudnn_sdpa_kernel_launcher.cu 第 781 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L781)

<a id="read-fd8050ef49a268"></a> `cuLaunchKernelEx`。扩展或协作启动通过配置提交指定内核；cluster/协作门禁须核对应配置。。实际传入 `&launchConfig, fn, nullptr, extra`。 [enqueue.cc 第 1772 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L1772)

<a id="read-ba8eab514f2b2a"></a> `cuLaunchKernelEx`。扩展或协作启动通过配置提交指定内核；cluster/协作门禁须核对应配置。。实际传入 `&launch_config, func, kernelParamsList, nullptr`。 [fmhaKernels.cuh 第 328 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L328)

<a id="read-279dd3f511109b"></a> `cuLaunchKernelEx`。扩展或协作启动通过配置提交指定内核；cluster/协作门禁须核对应配置。。实际传入 `CUlaunchConfig const* config, CUfunction f, void** kernelParams, void** extra`。 [cudaDriverWrapper.h 第 80 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cudaDriverWrapper.h#L80)

<a id="read-9da46e6c64b01d"></a> `cub::DeviceRadixSort::SortKeys`。按给定 key 类型及指定 bit 区域排序。实际传入 `nullptr, temp_storage_bytes, ::wrap_thrust::thrust::raw_pointer_cast(d_input.data()), ::wrap_thrust::thrust::raw_pointer_cast(d_output.data()), static_cast<std::size_t>(n)`。 [test_namespace_wrapped.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_namespace_wrapped.cu#L46)

<a id="read-b00acf9e6b74ea"></a> `cub::DeviceReduce::Reduce`。按初值和二元运算归约实际输入范围。实际传入 `d_in, d_out, elements, op_t{}, init_t{}, env`。 [base.cuh 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/base.cuh#L67)

<a id="read-e5af45e69ec57e"></a> `cub::DeviceScan::ExclusiveScan`。用二元操作及显式初值计算排他的前缀结果。实际传入 `d_in, d_out.begin(), block_size_check, 0, num_items, env`。 [catch2_test_device_scan_env.cu 第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L179)

<a id="read-1447456f078823"></a> `cub::DeviceScan::ExclusiveScan`。用二元操作及显式初值计算排他的前缀结果。实际传入 `d_in, d_out.begin(), block_size_check, init, num_items`。 [catch2_test_device_scan_env.cu 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L86)

<a id="read-11d5c25bce4dfd"></a> `cub::DeviceScan::ExclusiveScan`。用二元操作及显式初值计算排他的前缀结果。实际传入 `nullptr, expected_bytes_allocated, d_in, d_out.begin(), scan_op_t{}, init, num_items`。 [catch2_test_device_scan_env.cu 第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L224)

<a id="read-8fa19a40ea58f3"></a> `cub::DeviceScan::ExclusiveSum`。计算不含当前元素的前缀和，首项来自初值。实际传入 `d_in, d_out.begin(), num_items, env`。 [catch2_test_device_scan_env.cu 第 199 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L199)

<a id="read-15f14777017df9"></a> `cub::DeviceScan::ExclusiveSum`。计算不含当前元素的前缀和，首项来自初值。实际传入 `d_in, d_out.begin(), num_items`。 [catch2_test_device_scan_env.cu 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L110)

<a id="read-3c4bda81a4aa8d"></a> `cub::DeviceScan::ExclusiveSum`。计算不含当前元素的前缀和，首项来自初值。实际传入 `nullptr, expected_bytes_allocated, d_in, d_out.begin(), num_items`。 [catch2_test_device_scan_env.cu 第 249 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L249)

<a id="read-1a901f4df4ff6f"></a> `cub::DeviceScan::InclusiveScan`。按所选二元运算累积包含当前位置的前缀。实际传入 `d_tmp, tmp_size, d_input, d_output, op_t{}, input.size()`。 [catch2_test_device_scan_noncommutative.cu 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_noncommutative.cu#L75)

<a id="read-717eb806413a26"></a> `cub::DeviceScan::InclusiveScan`。按所选二元运算累积包含当前位置的前缀。实际传入 `nullptr, tmp_size, d_input, d_output, op_t{}, input.size()`。 [catch2_test_device_scan_noncommutative.cu 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_noncommutative.cu#L64)

<a id="read-52d295e01da684"></a> `cub::detail::size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `extents`。 [catch2_test_device_for_each_in_extents_api.cu 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L49)

<a id="read-8db6a7777848be"></a> `cub::detail::size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `extents`。 [catch2_test_device_for_each_in_extents_api.cu 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L50)

<a id="read-d44153c9ade4c4"></a> `cub::detail::size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `extents`。 [catch2_test_device_for_each_in_extents_api.cu 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L69)

<a id="read-edea4c199c4adb"></a> `cub::detail::size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `extents`。 [catch2_test_device_for_each_in_extents_api.cu 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L70)

<a id="read-33e2439ced23ac"></a> `cub::detail::size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `extents`。 [catch2_test_device_for_each_in_layout_api.cu 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_layout_api.cu#L49)

<a id="read-5d4b432f42be0a"></a> `cub::detail::size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `extents`。 [catch2_test_device_for_each_in_layout_api.cu 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_layout_api.cu#L50)

<a id="read-560794246a757c"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_block>, foo_bar_enum, global_memory_selector`。 [enum_class.pass.cpp 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L99)

<a id="read-036419474fa027"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_block>, foo_bar_enum, local_memory_selector`。 [enum_class.pass.cpp 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L84)

<a id="read-d05352f31187b9"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_block>, foo_bar_enum, local_memory_selector`。 [enum_class.pass.cpp 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L88)

<a id="read-7da3d863ef73ac"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_block>, foo_bar_enum, shared_memory_selector`。 [enum_class.pass.cpp 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L94)

<a id="read-0f2607a174c491"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_device>, foo_bar_enum, global_memory_selector`。 [enum_class.pass.cpp 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L98)

<a id="read-a6f1045efe287d"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_device>, foo_bar_enum, local_memory_selector`。 [enum_class.pass.cpp 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L83)

<a id="read-587bc7174d61aa"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_device>, foo_bar_enum, local_memory_selector`。 [enum_class.pass.cpp 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L87)

<a id="read-4df2ec7b81c638"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_device>, foo_bar_enum, shared_memory_selector`。 [enum_class.pass.cpp 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L93)

<a id="read-ea8be6b9994578"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_system>, foo_bar_enum, global_memory_selector`。 [enum_class.pass.cpp 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L97)

<a id="read-629e91b266ed8b"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_system>, foo_bar_enum, local_memory_selector`。 [enum_class.pass.cpp 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L82)

<a id="read-fb71ea4c17feda"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_system>, foo_bar_enum, local_memory_selector`。 [enum_class.pass.cpp 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L86)

<a id="read-2d7819e9b25cfc"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `foo_bar_enum, cuda::thread_scope_system>, foo_bar_enum, shared_memory_selector`。 [enum_class.pass.cpp 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/enum_class.pass.cpp#L92)

<a id="read-115d6985224a90"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, global_memory_selector`。 [address.pass.cpp 第 191 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L191)

<a id="read-c9dd8e67d80cf9"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, local_memory_selector`。 [address.pass.cpp 第 169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L169)

<a id="read-957357003368c0"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, local_memory_selector`。 [address.pass.cpp 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L174)

<a id="read-54aae89795af30"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, shared_memory_selector`。 [address.pass.cpp 第 181 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L181)

<a id="read-a475dbb49db48a"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, global_memory_selector`。 [address.pass.cpp 第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L190)

<a id="read-473be137fb7eae"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, local_memory_selector`。 [address.pass.cpp 第 168 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L168)

<a id="read-880b0b10d8f819"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, local_memory_selector`。 [address.pass.cpp 第 173 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L173)

<a id="read-48b594ff55a9f2"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, shared_memory_selector`。 [address.pass.cpp 第 180 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L180)

<a id="read-ce15cb3898202d"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, global_memory_selector`。 [address.pass.cpp 第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L189)

<a id="read-aa33c07fa70966"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, local_memory_selector`。 [address.pass.cpp 第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L167)

<a id="read-5182a9becf3de2"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, local_memory_selector`。 [address.pass.cpp 第 172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L172)

<a id="read-c67af59457d0a7"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, shared_memory_selector`。 [address.pass.cpp 第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L179)

<a id="read-9829dbdb9b62fb"></a> `cuda::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int>`。 [atomic_copyable.pass.cpp 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L75)

<a id="read-a39f132010af5c"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, global_memory_selector`。 [address_ref_constness.pass.cpp 第 156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L156)

<a id="read-452f374ec9a0a9"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, global_memory_selector`。 [address_ref.pass.cpp 第 156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L156)

<a id="read-1d6a971ef782d7"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, local_memory_selector`。 [address_ref_constness.pass.cpp 第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L139)

<a id="read-68d7b0ba21981d"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, local_memory_selector`。 [address_ref_constness.pass.cpp 第 144 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L144)

<a id="read-211ddd08df4d06"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, local_memory_selector`。 [address_ref.pass.cpp 第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L139)

<a id="read-6d1e9c7e9d59ee"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, local_memory_selector`。 [address_ref.pass.cpp 第 144 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L144)

<a id="read-5697df7b5bac7d"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, shared_memory_selector`。 [address_ref_constness.pass.cpp 第 151 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L151)

<a id="read-c552ffeab58ed5"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_block>, int*, shared_memory_selector`。 [address_ref.pass.cpp 第 151 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L151)

<a id="read-c030b2a43f8caf"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, global_memory_selector`。 [address_ref_constness.pass.cpp 第 155 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L155)

<a id="read-bb1eb11d822d05"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, global_memory_selector`。 [address_ref.pass.cpp 第 155 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L155)

<a id="read-6879efddf51e27"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, local_memory_selector`。 [address_ref_constness.pass.cpp 第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L138)

<a id="read-17aef8aa406bfb"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, local_memory_selector`。 [address_ref_constness.pass.cpp 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L143)

<a id="read-bd07ed1e9af488"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, local_memory_selector`。 [address_ref.pass.cpp 第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L138)

<a id="read-df1330b2979968"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, local_memory_selector`。 [address_ref.pass.cpp 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L143)

<a id="read-c210d137880dc1"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, shared_memory_selector`。 [address_ref_constness.pass.cpp 第 150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L150)

<a id="read-e96a18924acad0"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_device>, int*, shared_memory_selector`。 [address_ref.pass.cpp 第 150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L150)

<a id="read-e17cfd20667cea"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, global_memory_selector`。 [address_ref_constness.pass.cpp 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L154)

<a id="read-7c3fe7803a4309"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, global_memory_selector`。 [address_ref.pass.cpp 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L154)

<a id="read-54b97d6966bffe"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, local_memory_selector`。 [address_ref_constness.pass.cpp 第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L137)

<a id="read-e64ac32ec9747d"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, local_memory_selector`。 [address_ref_constness.pass.cpp 第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L142)

<a id="read-041a1070fc27ee"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, local_memory_selector`。 [address_ref.pass.cpp 第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L137)

<a id="read-89a7109452d3bd"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, local_memory_selector`。 [address_ref.pass.cpp 第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L142)

<a id="read-bc6a12dbe7b312"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, shared_memory_selector`。 [address_ref_constness.pass.cpp 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref_constness.pass.cpp#L149)

<a id="read-6ded05e11f59cf"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int*, cuda::thread_scope_system>, int*, shared_memory_selector`。 [address_ref.pass.cpp 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L149)

<a id="read-169ca467206455"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int>, int`。 [atomic_copyable.pass.cpp 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L81)

<a id="read-0d869ee4948c9c"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int>, int`。 [atomic_copyable.pass.cpp 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L83)

<a id="read-259ecfed07f90f"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int>, int`。 [atomic_copyable.pass.cpp 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L86)

<a id="read-fab7b74923374d"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int>, int`。 [atomic_copyable.pass.cpp 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L88)

<a id="read-cfdeebe8b206e4"></a> `cuda::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int>`。 [atomic_copyable.pass.cpp 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L78)

<a id="read-a2a3b870069573"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `2`。模板选择 `cuda::thread_scope_system>>, a2_w_w`。 [barrier.pass.cpp 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier.pass.cpp#L127)

<a id="read-7a35cbad7492ed"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `2`。模板选择 `cuda::thread_scope_system>>, aw_aw_pw1`。 [barrier_parity.cuda.pass.cpp 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier_parity.cuda.pass.cpp#L92)

<a id="read-9d706694a471ec"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `2`。模板选择 `cuda::thread_scope_system>>, aw_aw_pw2`。 [barrier_parity.cuda.pass.cpp 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier_parity.cuda.pass.cpp#L93)

<a id="read-c9559fd7fe22a5"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [try_wait_until.pass.cpp 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L73)

<a id="read-b38821b41a6d70"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [try_wait_parity_until.pass.cpp 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L76)

<a id="read-706e884e5c7248"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [try_wait_for.pass.cpp 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L98)

<a id="read-1d2990e855b2a7"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, global_memory_selector`。 [try_wait_parity_for.pass.cpp 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L74)

<a id="read-409e4867817bed"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [try_wait_until.pass.cpp 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L69)

<a id="read-167b359806f25c"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [try_wait_parity_until.pass.cpp 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_until.pass.cpp#L72)

<a id="read-c1a4d365b23d2c"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [try_wait_for.pass.cpp 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_for.pass.cpp#L94)

<a id="read-a13bd57eb29c20"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [try_wait_parity_for.pass.cpp 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_parity_for.pass.cpp#L70)

<a id="read-db1cb858fac9d5"></a> `cuda::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `true`。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [try_wait_until.pass.cpp 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.barrier/try_wait_until.pass.cpp#L72)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
