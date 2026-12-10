# cccl · 按真实参数检查库调用（6）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-d7de2c8d57444"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_2d_mipmapped_width`, `::cudaDevAttrMaxTexture2DMipmappedWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L85)

<a id="api-be11849e1f735"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_2d_width`, `::cudaDevAttrMaxTexture2DWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L78)

<a id="api-7fdf2f5a4894c"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_3d_depth_alt`, `::cudaDevAttrMaxTexture3DDepthAlt`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L92)

<a id="api-f684ef855e929"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_3d_depth`, `::cudaDevAttrMaxTexture3DDepth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L89)

<a id="api-d096fc49bd333"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_3d_height_alt`, `::cudaDevAttrMaxTexture3DHeightAlt`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L91)

<a id="api-b3a7a57ea2c42"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_3d_height`, `::cudaDevAttrMaxTexture3DHeight`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L88)

<a id="api-8b89ca6b484a3"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_3d_width_alt`, `::cudaDevAttrMaxTexture3DWidthAlt`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L90)

<a id="api-8a24a48afeb58"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_3d_width`, `::cudaDevAttrMaxTexture3DWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L87)

<a id="api-160eb0d183288"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_cubemap_layered_layers`, `::cudaDevAttrMaxTextureCubemapLayeredLayers`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L102)

<a id="api-2e687b438c613"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_cubemap_layered_width`, `::cudaDevAttrMaxTextureCubemapLayeredWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L99)

<a id="api-b4124fd62a09e"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_cubemap_width`, `::cudaDevAttrMaxTextureCubemapWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L93)

<a id="api-ff566345516be"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_threads_per_block`, `::cudaDevAttrMaxThreadsPerBlock`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L62)

<a id="api-9a422c0859443"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_threads_per_multiprocessor`, `::cudaDevAttrMaxThreadsPerMultiProcessor`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L139)

<a id="api-77a05185cc36c"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::memory_pool_supported_handle_types`, `::cudaDevAttrMemoryPoolSupportedHandleTypes`, `::cudaMemAllocationHandleType`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L198)

<a id="api-350c5518e1c11"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::memory_pools_supported`, `::cudaDevAttrMemoryPoolsSupported`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L190)

<a id="api-6f80f201dc9ab"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::multi_gpu_board_group_id`, `::cudaDevAttrMultiGpuBoardGroupID`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L153)

<a id="api-7713a69aa7a4b"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::multiprocessor_count`, `::cudaDevAttrMultiProcessorCount`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L128)

<a id="api-d34c2872703e3"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::numa_config`, `::cudaDevAttrNumaConfig`, `::cudaDeviceNumaConfig`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L207)

<a id="api-c8444e1212596"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::numa_id`, `::cudaDevAttrNumaId`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L208)

<a id="api-3483f910b1bb4"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::pageable_memory_access_uses_host_page_tables`, `::cudaDevAttrPageableMemoryAccessUsesHostPageTables`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L167)

<a id="api-ef8a79483d3f2"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::pageable_memory_access`, `::cudaDevAttrPageableMemoryAccess`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L158)

<a id="api-5476ced606385"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::pci_bus_id`, `::cudaDevAttrPciBusId`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L135)

<a id="api-2f86ad6d0b3a4"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::pci_device_id`, `::cudaDevAttrPciDeviceId`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L136)

<a id="api-df2177a986d85"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::reserved_shared_memory_per_block`, `::cudaDevAttrReservedSharedMemoryPerBlock`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L183)

<a id="api-c6ae09ee4f438"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::single_to_double_precision_perf_ratio`, `::cudaDevAttrSingleToDoublePrecisionPerfRatio`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L155)

<a id="api-a237af4f5c82b"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::sparse_cuda_array_supported`, `::cudaDevAttrSparseCudaArraySupported`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L186)

<a id="api-4e6266a89e410"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::stream_priorities_supported`, `::cudaDevAttrStreamPrioritiesSupported`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L143)

<a id="api-a8fe03ff52ad8"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::tcc_driver`, `::cudaDevAttrTccDriver`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L137)

<a id="api-da064e61e4235"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::texture_alignment`, `::cudaDevAttrTextureAlignment`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L125)

<a id="api-faef40a596279"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::texture_pitch_alignment`, `::cudaDevAttrTexturePitchAlignment`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L126)

<a id="api-452486d533f9f"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::total_constant_memory`, `::cudaDevAttrTotalConstantMemory`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L72)

<a id="api-9358583f5bedc"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::unified_addressing`, `::cudaDevAttrUnifiedAddressing`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L140)

<a id="api-a2da970216569"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::warp_size`, `::cudaDevAttrWarpSize`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L73)

<a id="api-8cfd5505f1db3"></a> **`throw_on_error`**。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after determining tmp storage " "requirements for exclusive_scan"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L182)

<a id="api-eea8875b99c8a"></a> **`throw_on_error`**。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after dispatching exclusive_scan kernel"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L198)

<a id="api-93cb2ac00554a"></a> **`throw_on_error`**。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"parallel_for failed"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/parallel_for.h#L42)

<a id="api-95f0da3dbf3a3"></a> **`throw_on_error`**。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"parallel_for: failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/parallel_for.h#L44)

<a id="api-43f9f16c3acbe"></a> **`throw_on_error`**。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `thrust::cuda_cub::synchronize_optional(policy)`, `"exclusive_scan failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L199)

<a id="api-ba49f4ee7d737"></a> **`throw_on_error`**（`::THRUST_RUNTIME_FUNCTION adjacent_difference`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"adjacent_difference failed on 1st step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/adjacent_difference.h#L144)

<a id="api-d3609fa03eecf"></a> **`throw_on_error`**（`::THRUST_RUNTIME_FUNCTION adjacent_difference`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"adjacent_difference failed on 2nd step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/adjacent_difference.h#L158)

<a id="api-f0b987f36e8bd"></a> **`throw_on_error`**（`::THRUST_RUNTIME_FUNCTION adjacent_difference`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"adjacent_difference failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/adjacent_difference.h#L161)

<a id="api-5085b97afffb7"></a> **`throw_on_error`**（`::copy_if`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"copy_if failed on 1st step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy_if.h#L183)

<a id="api-cf006b7f96051"></a> **`throw_on_error`**（`::copy_if`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"copy_if failed on 2nd step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy_if.h#L192)

<a id="api-89d28480ba49d"></a> **`throw_on_error`**（`::extrema`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"extrema failed on 1st alias storage"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/extrema.h#L312)

<a id="api-7cea4aa203d41"></a> **`throw_on_error`**（`::extrema`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"extrema failed on 1st step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/extrema.h#L305)

<a id="api-17f867843210a"></a> **`throw_on_error`**（`::extrema`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"extrema failed on 2nd alias storage"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/extrema.h#L319)

<a id="api-25bcf8698a496"></a> **`throw_on_error`**（`::extrema`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"extrema failed on 2nd step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/extrema.h#L328)

<a id="api-d5a27693485b2"></a> **`throw_on_error`**（`::extrema`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"extrema failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/extrema.h#L331)

<a id="api-c4cce2ce30311"></a> **`throw_on_error`**（`::find_if_n_impl`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"find_if: failed to get temp storage size"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/find.h#L66)

<a id="api-976356752fff6"></a> **`throw_on_error`**（`::find_if_n_impl`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"find_if: failed to run algorithm"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/find.h#L76)

<a id="api-875d53ba0d8a3"></a> **`throw_on_error`**（`::free`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"device free failed"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/malloc_and_free.h#L94)

<a id="api-41f8d73a3842b"></a> **`throw_on_error`**（`::free`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"device free failed"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/malloc_and_free.h#L100)

<a id="api-748caf7496564"></a> **`throw_on_error`**（`::get_per_device_resource`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `cudaGetDevice(&device_id)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/per_device_resource.h#L37)

<a id="api-eea641a7fcd98"></a> **`throw_on_error`**（`::merge_sort`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"merge_sort: failed on 1st step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L138)

<a id="api-801463e59d762"></a> **`throw_on_error`**（`::merge_sort`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"merge_sort: failed on 2nd step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L145)

<a id="api-82f06892adebe"></a> **`throw_on_error`**（`::merge_sort`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"merge_sort: failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L148)

<a id="api-b2f0edd93d7c2"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after determining tmp storage " "requirements for exclusive_scan_by_key"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan_by_key.h#L223)

<a id="api-636d78d093cbb"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after determining tmp storage " "requirements for inclusive_scan"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L65)

<a id="api-f83de5b258e75"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after determining tmp storage " "requirements for inclusive_scan"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L126)

<a id="api-1487c975bd5d4"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after determining tmp storage " "requirements for inclusive_scan_by_key"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan_by_key.h#L114)

<a id="api-9f26d6288b766"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after dispatching exclusive_scan_by_key kernel"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan_by_key.h#L250)

<a id="api-b8b8d16dc491c"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after dispatching inclusive_scan kernel"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L81)

<a id="api-84fd58c4987e9"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after dispatching inclusive_scan kernel"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L142)

<a id="api-afde7c117c2f3"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after dispatching inclusive_scan_by_key kernel"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan_by_key.h#L141)

<a id="api-1eedf4517f1d2"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"parallel_for failed"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/for_each.h#L40)

<a id="api-dca7b6c30326d"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"parallel_for: failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/for_each.h#L42)

<a id="api-2e4a9606732be"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `thrust::cuda_cub::synchronize_optional(policy)`, `"exclusive_scan_by_key failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan_by_key.h#L252)

<a id="api-2bdeec5c79e32"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `thrust::cuda_cub::synchronize_optional(policy)`, `"inclusive_scan failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L82)

<a id="api-515fe9f3c4260"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `thrust::cuda_cub::synchronize_optional(policy)`, `"inclusive_scan failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L143)

<a id="api-9732b509f1182"></a> **`throw_on_error`**（`::namespace`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `thrust::cuda_cub::synchronize_optional(policy)`, `"inclusive_scan_by_key failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan_by_key.h#L143)

<a id="api-f04a6f601994a"></a> **`throw_on_error`**（`::radix_sort`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"radix_sort: failed on 1st step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L245)

<a id="api-585ec32e21bfd"></a> **`throw_on_error`**（`::radix_sort`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"radix_sort: failed on 2nd step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L261)

<a id="api-fabd82c7a1dbb"></a> **`throw_on_error`**（`::select_unique`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"unique failed on 1st step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/unique.h#L180)

<a id="api-027504a4eb419"></a> **`throw_on_error`**（`::select_unique`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"unique failed on 2nd step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/unique.h#L189)

<a id="api-604762c4c960e"></a> **`throw_on_error`**（`::smart_sort`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `cuda_cub::synchronize_optional(policy)`, `"smart_sort: failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L367)

<a id="api-bae6e8cc46495"></a> **`throw_on_error`**（`::std::size_t partition`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"partition failed on 1st step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/partition.h#L164)

<a id="api-4038c61035cbd"></a> **`throw_on_error`**（`::std::size_t partition`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"partition failed on 2nd step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/partition.h#L177)

<a id="api-fa2caba92458e"></a> **`throw_on_error`**（`::transform_reduce_n_impl`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after reduction step 1"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/transform_reduce.h#L58)

<a id="api-a515f191b1d10"></a> **`throw_on_error`**（`::transform_reduce_n_impl`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"after reduction step 2"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/transform_reduce.h#L81)

<a id="api-461128ae30adb"></a> **`throw_on_error`**（`::transform_reduce_n_impl`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"reduce failed to synchronize"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/transform_reduce.h#L86)

<a id="api-7d81c3bccb5b3"></a> **`throw_on_error`**（`::trivial_cross_system_copy_n`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"__copy::trivial_device_copy H->D: failed"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L70)

<a id="api-c87a767d35674"></a> **`throw_on_error`**（`::trivial_cross_system_copy_n`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"trivial_device_copy D->H failed"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L78)

<a id="api-5748e0fe2ae74"></a> **`throw_on_error`**（`::unique_by_key`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"unique_by_key: failed on 1st step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/unique_by_key.h#L191)

<a id="api-a498790dd7f95"></a> **`throw_on_error`**（`::unique_by_key`）。检查传入的错误状态，失败才沿该后端的异常/错误路径传播。实参 `status`, `"unique_by_key: failed on 2nd step"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/unique_by_key.h#L213)

<a id="api-363a85e7d3524"></a> **`transform`**（`::grayscale`）。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `thrust::make_zip_iterator(r_data.begin(), g_data.begin(), b_data.begin())`, `thrust::make_zip_iterator(r_data.end(), g_data.end(), b_data.end())`, `input.begin()`, `thrust::make_zip_function([] __device__(T r, T g, T b) { return pixel_t{r, g, b}; })`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L62)

<a id="api-7ab07e97f6805"></a> **`transform`**（`::main`）。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `thrust::make_zip_iterator(A0.begin(), A1.begin(), A2.begin())`, `thrust::make_zip_iterator(A0.end(), A1.end(), A2.end())`, `thrust::make_zip_iterator(B0.begin(), B1.begin(), B2.begin())`, `result.begin()`, `DotProduct()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/dot_products_with_zip.cu#L91)

<a id="api-1195791034abb"></a> **`transform`**（`TestZipFunctionTransform::operator()`）。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `thrust::make_zip_iterator(d_data0.begin(), d_data1.begin(), d_data2.begin())`, `thrust::make_zip_iterator(d_data0.end(), d_data1.end(), d_data2.end())`, `d_result_zip.begin()`, `thrust::make_zip_function(SumThree{})`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_function.cu#L69)

<a id="api-db4252b7c0209"></a> **`transform`**（`TestZipFunctionTransform::operator()`）。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `thrust::make_zip_iterator(h_data0.begin(), h_data1.begin(), h_data2.begin())`, `thrust::make_zip_iterator(h_data0.end(), h_data1.end(), h_data2.end())`, `h_result_tuple.begin()`, `SumThreeTuple{}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_function.cu#L60)

<a id="api-6e1e9e85b964c"></a> **`transform`**（`TestZipFunctionTransform::operator()`）。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `thrust::make_zip_iterator(h_data0.begin(), h_data1.begin(), h_data2.begin())`, `thrust::make_zip_iterator(h_data0.end(), h_data1.end(), h_data2.end())`, `h_result_zip.begin()`, `thrust::make_zip_function(SumThree{})`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_function.cu#L65)

<a id="api-40b4946f2a4da"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `d_input.begin()`, `d_input.end()`, `d_output.begin()`, `::cuda::std::negate<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L443)

<a id="api-fd86b8a017e04"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `d_input.begin()`, `d_input.end()`, `d_stencil.begin()`, `d_output.begin()`, `::cuda::std::negate<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L465)

<a id="api-4f43eca82ea5b"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `d_input.begin()`, `d_input.end()`, `d_stencil.begin()`, `thrust::make_discard_iterator()`, `::cuda::std::negate<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L491)

<a id="api-df71dc97fc1ce"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `d_input1.begin()`, `d_input1.end()`, `d_input2.begin()`, `d_stencil.begin()`, `d_output.begin()`, `::cuda::std::minus<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L579)

<a id="api-2529957539b25"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `d_input1.begin()`, `d_input1.end()`, `d_input2.begin()`, `d_stencil.begin()`, `d_output.begin()`, `::cuda::std::multiplies<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L602)

<a id="api-2bf37cd0ab96f"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `d_input1.begin()`, `d_input1.end()`, `d_input2.begin()`, `d_stencil.begin()`, `thrust::make_discard_iterator()`, `::cuda::std::minus<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L637)

<a id="api-0f3ed0fd5c993"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `h_input.begin()`, `h_input.end()`, `h_output.begin()`, `::cuda::std::negate<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L442)

<a id="api-340785933f98d"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `h_input.begin()`, `h_input.end()`, `h_stencil.begin()`, `h_output.begin()`, `::cuda::std::negate<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L462)

<a id="api-97b2f9a2e0361"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `h_input.begin()`, `h_input.end()`, `h_stencil.begin()`, `thrust::make_discard_iterator()`, `::cuda::std::negate<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L483)

<a id="api-a0b4fbe85904c"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `h_input1.begin()`, `h_input1.end()`, `h_input2.begin()`, `h_stencil.begin()`, `h_output.begin()`, `::cuda::std::minus<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L570)

<a id="api-c76aa6592d109"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `h_input1.begin()`, `h_input1.end()`, `h_input2.begin()`, `h_stencil.begin()`, `h_output.begin()`, `::cuda::std::multiplies<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L593)

<a id="api-a8fdd4d69b28f"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `h_input1.begin()`, `h_input1.end()`, `h_input2.begin()`, `h_stencil.begin()`, `thrust::make_discard_iterator()`, `::cuda::std::minus<T>()`, `is_positive()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L628)

<a id="api-708f54027aeb2"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `input.begin()`, `input.end()`, `output.begin()`, `::cuda::std::negate<T>()`, `::cuda::std::identity{}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L77)

<a id="api-2c6b0f67e05ea"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `input.begin()`, `input.end()`, `stencil.begin()`, `output.begin()`, `::cuda::std::negate<T>()`, `::cuda::std::identity{}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L134)

<a id="api-27430e8b82d44"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `input1.begin()`, `input1.end()`, `input2.begin()`, `stencil.begin()`, `output.begin()`, `::cuda::std::minus<T>()`, `::cuda::std::not_fn(identity)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L259)

<a id="api-74a7892893990"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `sys`, `vec.begin()`, `vec.begin()`, `vec.begin()`, `vec.begin()`, `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L96)

[返回cccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
