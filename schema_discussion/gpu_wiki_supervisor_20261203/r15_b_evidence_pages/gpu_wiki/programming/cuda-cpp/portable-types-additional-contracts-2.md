# PORTABLE · 被选中的实际类型（2）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-977169a94e94ce1"></a> 模板 `warp_scan_t` 选择 `WarpScan`；实例参数依此版声明顺序为 `T`, `LOGICAL_WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L15)

<a id="contract-c809144e24d9b74"></a> 模板 `warp_scan_t` 选择 `WarpScan`；实例参数依此版声明顺序为 `T`, `LOGICAL_WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L53)

<a id="contract-d268f8223e935ff"></a> 模板 `warp_scan_t` 选择 `WarpScan`；实例参数依此版声明顺序为 `T`, `LogicalWarpThreads`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_helper.cuh#L17)

<a id="contract-f1b5aa60f5233b1"></a> 模板 `warp_scan_t` 选择 `WarpScan`；实例参数依此版声明顺序为 `T`, `LogicalWarpThreads`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_helper.cuh#L63)

<a id="contract-be0921696f309ca"></a> 模板 `warp_scan_t` 选择 `WarpScan`；实例参数依此版声明顺序为 `int`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L120)

<a id="contract-3f521443ffdabd2"></a> 模板 `warp_store_t` 选择 `WarpStore`；实例参数依此版声明顺序为 `T`, `ITEMS_PER_THREAD`, `StoreAlgorithm`, `LOGICAL_WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_store.cu#L20)

<a id="contract-49c47405da62006"></a> 模板 `warp_store_t` 选择 `WarpStore`；实例参数依此版声明顺序为 `int`, `items_per_thread`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L123)

<a id="contract-5dce1a3a49f2910"></a> 矩阵/存储 atom 选 `MMA_Atom`，其参与范围、元素、几何或主序的参数依此版顺序绑定 `mma_traits`。其是否执行仍取决于上层 dispatch。 [源中定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L25)

<a id="contract-fdb4f518af18be0"></a> 矩阵/存储 atom 选 `MMA_Atom`，其参与范围、元素、几何或主序的参数依此版顺序绑定 `mma_traits`。其是否执行仍取决于上层 dispatch。 [源中定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L253)

<a id="contract-ea83ff063119f95"></a> 矩阵/存储 atom 选 `MMA_Traits`，其参与范围、元素、几何或主序的参数依此版顺序绑定 `mma_op`。其是否执行仍取决于上层 dispatch。 [源中定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L24)

<a id="contract-8ef390b3fa65ddc"></a> 矩阵/存储 atom 选 `MMA_Traits`，其参与范围、元素、几何或主序的参数依此版顺序绑定 `mma_op`。其是否执行仍取决于上层 dispatch。 [源中定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L252)

<a id="contract-9dd85218369616a"></a> 类型 `ExtentsRet` 由 `cuda::std::is_same_v<Level, cuda::warp_level>` 选择。条件为真用 `cuda::std::extents<unsigned, 32>`，为假用 `cuda::std::dims<3, unsigned>`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_query_signatures.compile.pass.cpp#L32)

<a id="contract-f2bf9408bb5350e"></a> `(* NvtxFunctionPointer)(void)`。`(* NvtxFunctionPointer)(void)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L265)

<a id="contract-f4c9bb7625626f1"></a> `(*cccl_host_op_fn_ptr_t)(void*, cccl_increment_t)`。`(*cccl_host_op_fn_ptr_t)(void*, cccl_increment_t)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/include/cccl/c/types.h#L137)

<a id="contract-3972d28633ce604"></a> `(*ncclDebugLogger_t)(ncclDebugLogLevel level, unsigned long flags, const char *file, int line, const char *fmt, ...)`。`(*ncclDebugLogger_t)(ncclDebugLogLevel level, unsigned long flags, const char *file, int line, const char *fmt, ...)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/nccl/common.h#L18)

<a id="contract-a12da902ddee4da"></a> `(*ncclDebugLogger_t)(ncclDebugLogLevel level, unsigned long flags, const char *file, int line, const char *fmt, ...)`。`(*ncclDebugLogger_t)(ncclDebugLogLevel level, unsigned long flags, const char *file, int line, const char *fmt, ...)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/tuner/basic/nccl/common.h#L14)

<a id="contract-a8427d6d86074d6"></a> `(*ncclDebugLogger_t)(ncclDebugLogLevel level, unsigned long flags, const char *file, int line, const char *fmt, ...)`。`(*ncclDebugLogger_t)(ncclDebugLogLevel level, unsigned long flags, const char *file, int line, const char *fmt, ...)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/nccl/common.h#L71)

<a id="contract-28a801a842f5963"></a> `(*ncclDebugLogger_t)(ncclDebugLogLevel level, unsigned long flags, const char *file, int line, const char *fmt, ...)`。`(*ncclDebugLogger_t)(ncclDebugLogLevel level, unsigned long flags, const char *file, int line, const char *fmt, ...)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/nccl/common.h#L16)

<a id="contract-32292524f19f904"></a> `(NVTX_API * nvtxDomainDestroy_impl_fntype)(nvtxDomainHandle_t domain)`。`(NVTX_API * nvtxDomainDestroy_impl_fntype)(nvtxDomainHandle_t domain)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L112)

<a id="contract-959b2abc89a7014"></a> `(NVTX_API * nvtxDomainMarkEx_impl_fntype)(nvtxDomainHandle_t domain, const nvtxEventAttributes_t* eventAttrib)`。`(NVTX_API * nvtxDomainMarkEx_impl_fntype)(nvtxDomainHandle_t domain, const nvtxEventAttributes_t* eventAttrib)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L99)

<a id="contract-e42a5f08db97709"></a> `(NVTX_API * nvtxDomainNameCategoryA_impl_fntype)(nvtxDomainHandle_t domain, uint32_t category, const char* name)`。`(NVTX_API * nvtxDomainNameCategoryA_impl_fntype)(nvtxDomainHandle_t domain, uint32_t category, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L106)

<a id="contract-5d79ccbe07012ce"></a> `(NVTX_API * nvtxDomainNameCategoryW_impl_fntype)(nvtxDomainHandle_t domain, uint32_t category, const wchar_t* name)`。`(NVTX_API * nvtxDomainNameCategoryW_impl_fntype)(nvtxDomainHandle_t domain, uint32_t category, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L107)

<a id="contract-acade75d73e518b"></a> `(NVTX_API * nvtxDomainRangeEnd_impl_fntype)(nvtxDomainHandle_t domain, nvtxRangeId_t id)`。`(NVTX_API * nvtxDomainRangeEnd_impl_fntype)(nvtxDomainHandle_t domain, nvtxRangeId_t id)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L101)

<a id="contract-031189055aced5d"></a> `(NVTX_API * nvtxDomainResourceDestroy_impl_fntype)(nvtxResourceHandle_t resource)`。`(NVTX_API * nvtxDomainResourceDestroy_impl_fntype)(nvtxResourceHandle_t resource)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L105)

<a id="contract-f24e7b14dd3c98e"></a> `(NVTX_API * nvtxDomainSyncUserAcquireFailed_impl_fntype)(nvtxSyncUser_t handle)`。`(NVTX_API * nvtxDomainSyncUserAcquireFailed_impl_fntype)(nvtxSyncUser_t handle)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L118)

<a id="contract-70f6a587d0f51b4"></a> `(NVTX_API * nvtxDomainSyncUserAcquireStart_impl_fntype)(nvtxSyncUser_t handle)`。`(NVTX_API * nvtxDomainSyncUserAcquireStart_impl_fntype)(nvtxSyncUser_t handle)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L117)

<a id="contract-d5f4c4b3f65b38f"></a> `(NVTX_API * nvtxDomainSyncUserAcquireSuccess_impl_fntype)(nvtxSyncUser_t handle)`。`(NVTX_API * nvtxDomainSyncUserAcquireSuccess_impl_fntype)(nvtxSyncUser_t handle)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L119)

<a id="contract-d517a97fc5b4834"></a> `(NVTX_API * nvtxDomainSyncUserDestroy_impl_fntype)(nvtxSyncUser_t handle)`。`(NVTX_API * nvtxDomainSyncUserDestroy_impl_fntype)(nvtxSyncUser_t handle)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L116)

<a id="contract-6eaf07b029437b1"></a> `(NVTX_API * nvtxDomainSyncUserReleasing_impl_fntype)(nvtxSyncUser_t handle)`。`(NVTX_API * nvtxDomainSyncUserReleasing_impl_fntype)(nvtxSyncUser_t handle)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L120)

<a id="contract-60c2119b9680575"></a> `(NVTX_API * nvtxInitialize_impl_fntype)(const void* reserved)`。`(NVTX_API * nvtxInitialize_impl_fntype)(const void* reserved)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L113)

<a id="contract-99f54826d60e945"></a> `(NVTX_API * nvtxMarkA_impl_fntype)(const char* message)`。`(NVTX_API * nvtxMarkA_impl_fntype)(const char* message)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L50)

<a id="contract-2a2955da0b08ab4"></a> `(NVTX_API * nvtxMarkEx_impl_fntype)(const nvtxEventAttributes_t* eventAttrib)`。`(NVTX_API * nvtxMarkEx_impl_fntype)(const nvtxEventAttributes_t* eventAttrib)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L49)

<a id="contract-9c3345a5b1d8481"></a> `(NVTX_API * nvtxMarkW_impl_fntype)(const wchar_t* message)`。`(NVTX_API * nvtxMarkW_impl_fntype)(const wchar_t* message)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L51)

<a id="contract-cbc4df1c13d906a"></a> `(NVTX_API * nvtxNameCategoryA_impl_fntype)(uint32_t category, const char* name)`。`(NVTX_API * nvtxNameCategoryA_impl_fntype)(uint32_t category, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L60)

<a id="contract-ad3eb259c60699e"></a> `(NVTX_API * nvtxNameCategoryW_impl_fntype)(uint32_t category, const wchar_t* name)`。`(NVTX_API * nvtxNameCategoryW_impl_fntype)(uint32_t category, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L61)

<a id="contract-642f3a5d7f8cbf8"></a> `(NVTX_API * nvtxNameClCommandQueueA_fakeimpl_fntype)(nvtx_cl_command_queue command_queue, const char* name)`。`(NVTX_API * nvtxNameClCommandQueueA_fakeimpl_fntype)(nvtx_cl_command_queue command_queue, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L80)

<a id="contract-dd6255153dac1e7"></a> `(NVTX_API * nvtxNameClCommandQueueW_fakeimpl_fntype)(nvtx_cl_command_queue command_queue, const wchar_t* name)`。`(NVTX_API * nvtxNameClCommandQueueW_fakeimpl_fntype)(nvtx_cl_command_queue command_queue, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L81)

<a id="contract-b42225975fbceb8"></a> `(NVTX_API * nvtxNameClContextA_fakeimpl_fntype)(nvtx_cl_context context, const char* name)`。`(NVTX_API * nvtxNameClContextA_fakeimpl_fntype)(nvtx_cl_context context, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L78)

<a id="contract-0f2de3a132a357a"></a> `(NVTX_API * nvtxNameClContextW_fakeimpl_fntype)(nvtx_cl_context context, const wchar_t* name)`。`(NVTX_API * nvtxNameClContextW_fakeimpl_fntype)(nvtx_cl_context context, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L79)

<a id="contract-53662e8d5ac8027"></a> `(NVTX_API * nvtxNameClDeviceA_fakeimpl_fntype)(nvtx_cl_device_id device, const char* name)`。`(NVTX_API * nvtxNameClDeviceA_fakeimpl_fntype)(nvtx_cl_device_id device, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L76)

<a id="contract-32e5843c30dc0c8"></a> `(NVTX_API * nvtxNameClDeviceW_fakeimpl_fntype)(nvtx_cl_device_id device, const wchar_t* name)`。`(NVTX_API * nvtxNameClDeviceW_fakeimpl_fntype)(nvtx_cl_device_id device, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L77)

<a id="contract-36db7cab8e38c8d"></a> `(NVTX_API * nvtxNameClEventA_fakeimpl_fntype)(nvtx_cl_event evnt, const char* name)`。`(NVTX_API * nvtxNameClEventA_fakeimpl_fntype)(nvtx_cl_event evnt, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L88)

<a id="contract-2b39ace3ad7ad0e"></a> `(NVTX_API * nvtxNameClEventW_fakeimpl_fntype)(nvtx_cl_event evnt, const wchar_t* name)`。`(NVTX_API * nvtxNameClEventW_fakeimpl_fntype)(nvtx_cl_event evnt, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L89)

<a id="contract-79e62b5615064c5"></a> `(NVTX_API * nvtxNameClMemObjectA_fakeimpl_fntype)(nvtx_cl_mem memobj, const char* name)`。`(NVTX_API * nvtxNameClMemObjectA_fakeimpl_fntype)(nvtx_cl_mem memobj, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L82)

<a id="contract-03896af510c5d3c"></a> `(NVTX_API * nvtxNameClMemObjectW_fakeimpl_fntype)(nvtx_cl_mem memobj, const wchar_t* name)`。`(NVTX_API * nvtxNameClMemObjectW_fakeimpl_fntype)(nvtx_cl_mem memobj, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L83)

<a id="contract-7877e5a9c0c2c75"></a> `(NVTX_API * nvtxNameClProgramA_fakeimpl_fntype)(nvtx_cl_program program, const char* name)`。`(NVTX_API * nvtxNameClProgramA_fakeimpl_fntype)(nvtx_cl_program program, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L86)

<a id="contract-b7a044f65f799a8"></a> `(NVTX_API * nvtxNameClProgramW_fakeimpl_fntype)(nvtx_cl_program program, const wchar_t* name)`。`(NVTX_API * nvtxNameClProgramW_fakeimpl_fntype)(nvtx_cl_program program, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L87)

<a id="contract-b93f99a0a9c7b1b"></a> `(NVTX_API * nvtxNameClSamplerA_fakeimpl_fntype)(nvtx_cl_sampler sampler, const char* name)`。`(NVTX_API * nvtxNameClSamplerA_fakeimpl_fntype)(nvtx_cl_sampler sampler, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L84)

<a id="contract-ccf9758e7e1ae39"></a> `(NVTX_API * nvtxNameClSamplerW_fakeimpl_fntype)(nvtx_cl_sampler sampler, const wchar_t* name)`。`(NVTX_API * nvtxNameClSamplerW_fakeimpl_fntype)(nvtx_cl_sampler sampler, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L85)

<a id="contract-ba238a72497689f"></a> `(NVTX_API * nvtxNameCuContextA_fakeimpl_fntype)(nvtx_CUcontext context, const char* name)`。`(NVTX_API * nvtxNameCuContextA_fakeimpl_fntype)(nvtx_CUcontext context, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L68)

<a id="contract-a425b299e0bbbdb"></a> `(NVTX_API * nvtxNameCuContextW_fakeimpl_fntype)(nvtx_CUcontext context, const wchar_t* name)`。`(NVTX_API * nvtxNameCuContextW_fakeimpl_fntype)(nvtx_CUcontext context, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L69)

<a id="contract-542894980438e45"></a> `(NVTX_API * nvtxNameCuDeviceA_fakeimpl_fntype)(nvtx_CUdevice device, const char* name)`。`(NVTX_API * nvtxNameCuDeviceA_fakeimpl_fntype)(nvtx_CUdevice device, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L66)

<a id="contract-f087306a4657aa1"></a> `(NVTX_API * nvtxNameCuDeviceW_fakeimpl_fntype)(nvtx_CUdevice device, const wchar_t* name)`。`(NVTX_API * nvtxNameCuDeviceW_fakeimpl_fntype)(nvtx_CUdevice device, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L67)

<a id="contract-f5499ebb0f02464"></a> `(NVTX_API * nvtxNameCuEventA_fakeimpl_fntype)(nvtx_CUevent event, const char* name)`。`(NVTX_API * nvtxNameCuEventA_fakeimpl_fntype)(nvtx_CUevent event, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L72)

<a id="contract-77fe5a0308d4977"></a> `(NVTX_API * nvtxNameCuEventW_fakeimpl_fntype)(nvtx_CUevent event, const wchar_t* name)`。`(NVTX_API * nvtxNameCuEventW_fakeimpl_fntype)(nvtx_CUevent event, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L73)

<a id="contract-5056e66ba25f91f"></a> `(NVTX_API * nvtxNameCuStreamA_fakeimpl_fntype)(nvtx_CUstream stream, const char* name)`。`(NVTX_API * nvtxNameCuStreamA_fakeimpl_fntype)(nvtx_CUstream stream, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L70)

<a id="contract-ea5fbf65daca4ce"></a> `(NVTX_API * nvtxNameCuStreamW_fakeimpl_fntype)(nvtx_CUstream stream, const wchar_t* name)`。`(NVTX_API * nvtxNameCuStreamW_fakeimpl_fntype)(nvtx_CUstream stream, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L71)

<a id="contract-84bb79f81719524"></a> `(NVTX_API * nvtxNameCudaDeviceA_impl_fntype)(int device, const char* name)`。`(NVTX_API * nvtxNameCudaDeviceA_impl_fntype)(int device, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxImplCudaRt_v3.h#L17)

<a id="contract-b317991b89bf314"></a> `(NVTX_API * nvtxNameCudaDeviceA_impl_fntype)(int device, const char* name)`。`(NVTX_API * nvtxNameCudaDeviceA_impl_fntype)(int device, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L92)

<a id="contract-f38329b7f285e09"></a> `(NVTX_API * nvtxNameCudaDeviceW_impl_fntype)(int device, const wchar_t* name)`。`(NVTX_API * nvtxNameCudaDeviceW_impl_fntype)(int device, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxImplCudaRt_v3.h#L18)

<a id="contract-34d6b332040d7fe"></a> `(NVTX_API * nvtxNameCudaDeviceW_impl_fntype)(int device, const wchar_t* name)`。`(NVTX_API * nvtxNameCudaDeviceW_impl_fntype)(int device, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L93)

<a id="contract-c9ffc2694a725f4"></a> `(NVTX_API * nvtxNameCudaEventA_fakeimpl_fntype)(nvtx_cudaEvent_t event, const char* name)`。`(NVTX_API * nvtxNameCudaEventA_fakeimpl_fntype)(nvtx_cudaEvent_t event, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L96)

<a id="contract-bb59fae7f071654"></a> `(NVTX_API * nvtxNameCudaEventA_impl_fntype)(cudaEvent_t event, const char* name)`。`(NVTX_API * nvtxNameCudaEventA_impl_fntype)(cudaEvent_t event, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxImplCudaRt_v3.h#L21)

<a id="contract-11672b57cfc461a"></a> `(NVTX_API * nvtxNameCudaEventW_fakeimpl_fntype)(nvtx_cudaEvent_t event, const wchar_t* name)`。`(NVTX_API * nvtxNameCudaEventW_fakeimpl_fntype)(nvtx_cudaEvent_t event, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L97)

<a id="contract-95f8fe66795bb7e"></a> `(NVTX_API * nvtxNameCudaEventW_impl_fntype)(cudaEvent_t event, const wchar_t* name)`。`(NVTX_API * nvtxNameCudaEventW_impl_fntype)(cudaEvent_t event, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxImplCudaRt_v3.h#L22)

<a id="contract-5f245eee82b5595"></a> `(NVTX_API * nvtxNameCudaStreamA_fakeimpl_fntype)(nvtx_cudaStream_t stream, const char* name)`。`(NVTX_API * nvtxNameCudaStreamA_fakeimpl_fntype)(nvtx_cudaStream_t stream, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L94)

<a id="contract-7706adce42d9a01"></a> `(NVTX_API * nvtxNameCudaStreamA_impl_fntype)(cudaStream_t stream, const char* name)`。`(NVTX_API * nvtxNameCudaStreamA_impl_fntype)(cudaStream_t stream, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxImplCudaRt_v3.h#L19)

<a id="contract-0fe32ad1f24ec1b"></a> `(NVTX_API * nvtxNameCudaStreamW_fakeimpl_fntype)(nvtx_cudaStream_t stream, const wchar_t* name)`。`(NVTX_API * nvtxNameCudaStreamW_fakeimpl_fntype)(nvtx_cudaStream_t stream, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L95)

<a id="contract-866c1e33e1fd054"></a> `(NVTX_API * nvtxNameCudaStreamW_impl_fntype)(cudaStream_t stream, const wchar_t* name)`。`(NVTX_API * nvtxNameCudaStreamW_impl_fntype)(cudaStream_t stream, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxImplCudaRt_v3.h#L20)

<a id="contract-7158cf4d27ceb7a"></a> `(NVTX_API * nvtxNameOsThreadA_impl_fntype)(uint32_t threadId, const char* name)`。`(NVTX_API * nvtxNameOsThreadA_impl_fntype)(uint32_t threadId, const char* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L62)

<a id="contract-c938f21ed71dd38"></a> `(NVTX_API * nvtxNameOsThreadW_impl_fntype)(uint32_t threadId, const wchar_t* name)`。`(NVTX_API * nvtxNameOsThreadW_impl_fntype)(uint32_t threadId, const wchar_t* name)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L63)

<a id="contract-7b977eae493cd49"></a> `(NVTX_API * nvtxRangeEnd_impl_fntype)(nvtxRangeId_t id)`。`(NVTX_API * nvtxRangeEnd_impl_fntype)(nvtxRangeId_t id)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L55)

<a id="contract-05b7be9ebbcd1ab"></a> `* ncclGinWindow_t`。`* ncclGinWindow_t` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/gin/gin_host_win_stub.h#L26)

<a id="contract-6e88376d1ac31b9"></a> `* nvtx_CUcontext`。`* nvtx_CUcontext` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L26)

<a id="contract-d0fab7a187ba21c"></a> `* nvtx_CUevent`。`* nvtx_CUevent` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L28)

<a id="contract-cb7259a951e0988"></a> `* nvtx_CUstream`。`* nvtx_CUstream` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L27)

<a id="contract-fe4aca3045cf932"></a> `* nvtx_cl_command_queue`。`* nvtx_cl_command_queue` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L36)

<a id="contract-583577c066cfc1b"></a> `* nvtx_cl_context`。`* nvtx_cl_context` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L35)

<a id="contract-2fbe90020522ab1"></a> `* nvtx_cl_device_id`。`* nvtx_cl_device_id` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L34)

<a id="contract-08763790317271c"></a> `* nvtx_cl_event`。`* nvtx_cl_event` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L40)

<a id="contract-fd7fa1bc40bdc30"></a> `* nvtx_cl_kernel`。`* nvtx_cl_kernel` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L39)

<a id="contract-1c772eedff01a9a"></a> `* nvtx_cl_mem`。`* nvtx_cl_mem` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L37)

<a id="contract-29ab90e105c3ce3"></a> `* nvtx_cl_platform_id`。`* nvtx_cl_platform_id` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L33)

<a id="contract-1f96bbbd86cb158"></a> `* nvtx_cl_program`。`* nvtx_cl_program` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L38)

<a id="contract-4f019e5b3807520"></a> `* nvtx_cl_sampler`。`* nvtx_cl_sampler` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L41)

<a id="contract-0bc8a4f06046ccc"></a> `* nvtx_cudaEvent_t`。`* nvtx_cudaEvent_t` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L31)

<a id="contract-a196bf2b199fdf6"></a> `* nvtx_cudaStream_t`。`* nvtx_cudaStream_t` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L30)

<a id="contract-f87ce51005d4807"></a> `*(NVTX_API * NvtxGetExportTableFunc_t)(uint32_t exportTableId)`。`*(NVTX_API * NvtxGetExportTableFunc_t)(uint32_t exportTableId)` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvtxDetail/nvtxTypes.h#L124)

<a id="contract-adbebf45c21036f"></a> `*doca_gpu_verbs_service_t`。`*doca_gpu_verbs_service_t` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/host/doca_gpunetio.h#L110)

<a id="contract-ef863ca16fd5f16"></a> `AgentBatchMemcpy`。`BlockBufferOffsetT` 绑定 `uint16_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L548)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
