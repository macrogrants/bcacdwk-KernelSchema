# PORTABLE cub · 复合类型与条件选择（2）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-3c68bea3b612e4d"></a> `WarpLoad`。调用判定 `is_power_of_two` 的结果须为真；判定实参 `LOGICAL_WARP_THREADS`。 [原特化第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_load.cuh#L204)

<a id="pred-34bf3653ce7e95f"></a> `WarpStore`。调用判定 `is_power_of_two` 的结果须为真；判定实参 `LOGICAL_WARP_THREADS`。 [原特化第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_store.cuh#L210)

<a id="pred-36582bfddd075d1"></a> `agent_t::is_aligned_and_full_tile`。条件分支 (CanVectorize) 生效时，编译期类型判定 `is_pointer` 必须对 `Iterator` 成立。 [原特化第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_find.cuh#L79)

<a id="pred-b23de13ad487dab"></a> `bicyclic_monoid_op`。要求无符号整数；实际模板参数 `UnsignedIntegralT`。 [原特化第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/non-commutative-bicyclic-monoid.cu#L78)

<a id="pred-a0346e5c590313b"></a> `bicyclic_monoid_op`。要求无符号整数；实际模板参数 `UnsignedIntegralT`。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_noncommutative.cu#L35)

<a id="pred-82163900e583cb8"></a> `bicyclic_monoid_op`。要求无符号整数；实际模板参数 `UnsignedIntegralT`。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan_noncommutative.cu#L40)

<a id="pred-196411a627a8a55"></a> `check`。编译分支 CUDA_SM_LIST 生效时，参数包中的元素按折叠运算逐项检查 `((SelectedPolicyArch == ArchList * CUDA_SM_LIST_SCALE) &#124;&#124; ...)`。 [原特化第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_util_device.cu#L137)

<a id="pred-5615c03b5011f4d"></a> `fast_div_mod::_CCCL_FORCEINLINE result<R> operator()`。编译期类型判定 `supported_integral` 必须对 `R` 成立。 [原特化第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/fast_modulo_division.cuh#L176)

<a id="pred-f88e3bb91b9b1fe"></a> `fast_div_mod::namespace`。编译期类型判定 `supported_integral` 必须对 `T1` 成立。 [原特化第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/fast_modulo_division.cuh#L125)

<a id="pred-41d5ff88084e3cd"></a> `populate_input`。要求无符号整数；实际模板参数 `UnsignedIntegralT`。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan_noncommutative.cu#L58)

<a id="pred-2469eced3c29721"></a> `static_constant_param::get_param`。此特化执行编译期谓词 `static_bounds_mixin<T, Value, Value>::is_exact`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/segmented_params.cuh#L63)

<a id="pred-6efef21e8ba05f7"></a> `total_num_items_guarantee::dispatch_batched_topk::invoke_fixed_segment_size`。排除以下情形（编译期类型判定 `is_per_segment_param` 必须对 `NumSegmentsParameterT` 成立）。 [原特化第 222 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batched_topk.cuh#L222)

<a id="pred-be4853dcf1eb4db"></a> `total_num_items_guarantee::dispatch_batched_topk::invoke_fixed_segment_size`。排除以下情形（编译期类型判定 `is_per_segment_param` 必须对 `SegmentSizeParameterT` 成立）。 [原特化第 206 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batched_topk.cuh#L206)

[返回PORTABLE cub 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
