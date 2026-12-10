# PORTABLE cub · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## test_param_fail · `::main`

<a id="gate-73cc3eef91d97e6b"></a> 当 `编译分支 TEST_ERR == 0` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 6 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_param_fail.cu#L6)

<a id="gate-08f4dd6fd5f50389"></a> 当 `编译分支 TEST_ERR == 0，编译分支 TEST_ERR == 1` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 8 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_param_fail.cu#L8)

## test_param_general_fail · `alternate(alternate(if TEST_ERR == 0) elif TEST_ERR == 1) elif TEST_ERR == 2`

<a id="gate-c481e292d9a818bb"></a> 当 `编译分支 TEST_ERR == 0，编译分支 TEST_ERR == 1，编译分支 TEST_ERR == 2` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 16 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_param_general_fail.cu#L16)

## test_param_general_fail · `test_param_general_fail`

<a id="gate-ef4bd71f9dca0eeb"></a> 当 `编译分支 TEST_ERR == 0，编译分支 TEST_ERR == 1，编译分支 TEST_ERR == 2，编译分支 TEST_ERR == 3` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_param_general_fail.cu#L18)

## test_param_return_code_fail · `::main`

<a id="gate-80a92fb0c2709734"></a> 当 `编译分支 TEST_ERR == 0` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 6 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_param_return_code_fail.cu#L6)

<a id="gate-f3412420f1597b80"></a> 当 `编译分支 TEST_ERR == 0，编译分支 TEST_ERR == 1` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 8 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_param_return_code_fail.cu#L8)

## test_return_code_fail · `::main`

<a id="gate-95401d09fd4ae629"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 3 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_return_code_fail.cu#L3)

## thread_scan · `::ThreadScanExclusivePartial`

<a id="gate-a286d6d281cc76f8"></a> `static_size_v<Output>` 必须等于 `length`。 [cccl@87686768 第 197 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_scan.cuh#L197)

## thread_scan · `::ThreadScanInclusivePartial`

<a id="gate-8ecc0743f03be4e8"></a> `static_size_v<Output>` 必须等于 `length`。 [cccl@87686768 第 447 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_scan.cuh#L447)

## tuning_scan · `ScanPolicyWrapper`

<a id="gate-3bd10c1c606dfb72"></a> `LoadModifier()` 必须不同于 `CacheLoadModifier::LOAD_LDG`。 [cccl@87686768 第 417 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_scan.cuh#L417)

## tuning_segmented_scan · `::CheckLoadModifier`

<a id="gate-4333527ad5a3f1c1"></a> `LoadModifier()` 必须不同于 `CacheLoadModifier::LOAD_LDG`。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_scan.cuh#L62)

## tuning_transform · `policy_selector_from_types::namespace detail::transform`

<a id="gate-d71c23735a4a4dbc"></a> `RandomAccessIteratorTupleIn 的字节数` 必须等于 `0`。 [cccl@87686768 第 472 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_transform.cuh#L472)

## unsafe_bitcast · `::unsafe_bitcast`

<a id="gate-c1c11a62bfe527a2"></a> 当 `编译分支 _CCCL_DOXYGEN_INVOKED` 生效时，`input 的字节数` 必须等于 `output 的字节数`。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/unsafe_bitcast.cuh#L26)

## util_arch · `ifndef _CCCL_DOXYGEN_INVOKED // Do not document`

<a id="gate-e3b1bde8dc2b4e3c"></a> 当 `编译分支 _CCCL_DOXYGEN_INVOKED` 生效时，`CUB_MAX_DEVICES` 必须大于 `0`。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_arch.cuh#L58)

## util_math · `::safe_add_bound_to_max`

<a id="gate-bec324b94f521451"></a> `OffsetT` 必须满足整型条件。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_math.cuh#L47)

<a id="gate-28d14fb8da97f7e4"></a> `OffsetT 的字节数` 最小为 `4`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_math.cuh#L48)

## value · `value<V>::emit`

<a id="gate-2bed95c522080722"></a> `V` 最小为 `0`。 [cccl@87686768 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/ptx-json/value.cuh#L53)

## version · `version`

<a id="gate-729b261e30ae4194"></a> `CUB_MAJOR_VERSION` 必须等于 `CCCL_MAJOR_VERSION`。 [cccl@87686768 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/version.cuh#L63)

<a id="gate-b8317e6f7c330da2"></a> `CUB_MINOR_VERSION` 必须等于 `CCCL_MINOR_VERSION`。 [cccl@87686768 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/version.cuh#L64)

<a id="gate-1571736f5229302e"></a> `CUB_SUBMINOR_VERSION` 必须等于 `CCCL_PATCH_VERSION`。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/version.cuh#L65)

## warp_exchange_shfl · `WarpExchangeShfl::ScatterToStriped`

<a id="gate-d64cdca6b0ca9988"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 285 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_exchange_shfl.cuh#L285)

<a id="gate-afb64a585b38e5c4"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 295 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_exchange_shfl.cuh#L295)

## warp_exchange_shfl · `WarpExchangeShfl::namespace`

<a id="gate-658e3db2112249e1"></a> `ITEMS_PER_THREAD` 必须等于 `LOGICAL_WARP_THREADS`。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_exchange_shfl.cuh#L31)

[返回PORTABLE cub 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
