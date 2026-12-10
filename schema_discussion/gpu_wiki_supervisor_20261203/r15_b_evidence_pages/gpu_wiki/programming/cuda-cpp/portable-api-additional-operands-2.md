# PORTABLE · 算法实参和分发对象（2）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-e7ad353e04ab71f"></a> 接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_right.cu#L337)

<a id="operand-397331808b4d183"></a> 以当前初始值和运算归约输入范围。实参 `d_range_sizes.cbegin(), d_range_sizes.cend()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L139)

<a id="operand-8510302ee741178"></a> 按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(range_offset_t{0}), offset_to_index_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L157)

<a id="operand-5bb672dabba1e6a"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `range_offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L157)

<a id="operand-e10d2917e76d3d6"></a> 按需对被解引用的底层值应用 unary 函子。实参 `d_range_dst_offsets.begin(), dst_transform_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L162)

<a id="operand-cbaf360ee5dc3b7"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `data_t{42}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L194)

<a id="operand-616e704fcb982f7"></a> 以当前初始值和运算归约输入范围。实参 `d_range_sizes.cbegin(), d_range_sizes.cend()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L249)

<a id="operand-97549c918e48972"></a> 按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(range_offset_t{0}), skip_first_n_sizes_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L255)

<a id="operand-4c80a62faf0f9c7"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `range_offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L255)

<a id="operand-a267e2039f369e5"></a> 按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(item_offset_t{42}), mod_n<item_t>{200}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L258)

<a id="operand-c641361c2c678d4"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `item_offset_t{42}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L258)

<a id="operand-a7ad40d2e152a9b"></a> 输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `d_range_sizes.cbegin(), d_range_sizes.cend(), d_range_offsets.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L263)

<a id="operand-50f22f59e61324e"></a> 按需对被解引用的底层值应用 unary 函子。实参 `thrust::raw_pointer_cast(d_range_offsets.data()), src_transform_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L267)

<a id="operand-f78164960492dad"></a> 按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(range_offset_t{0}), src_skip_first_n_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L273)

<a id="operand-f01c159bbb37c00"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `range_offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L273)

<a id="operand-b93a94523d50d77"></a> 按需对被解引用的底层值应用 unary 函子。实参 `d_range_offsets.cbegin(), dst_transform_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L282)

<a id="operand-2cb76016ef510d0"></a> 按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(range_offset_t{0}), dst_skip_first_n_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L286)

<a id="operand-c6f47d475fb93d1"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `range_offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L286)

<a id="operand-aa8c3bee5314f96"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, input.begin(), input.end(), offset_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L81)

<a id="operand-ad81eff9c138b82"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, counts.begin(), counts.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L88)

<a id="operand-b3324f42868acf0"></a> 按元素比较给定的两个范围。实参 `c2h::device_policy, input.begin(), input.end(), cuda::counting_iterator(std::size_t{})`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L111)

<a id="operand-3a18409a05580ed"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `std::size_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L111)

<a id="operand-372ee5d43ebc847"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, input.begin() + offset, input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L130)

<a id="operand-c7967a0561b41a6"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, counts.begin(), counts.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L138)

<a id="operand-1d998ad60e4acff"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, input.begin(), input.end(), offset_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L160)

<a id="operand-58cfee50d81711a"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, counts.begin(), counts.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L168)

<a id="operand-eb28c7075fc87d3"></a> 按元素比较给定的两个范围。实参 `c2h::device_policy, input.begin(), input.end(), cuda::counting_iterator(std::size_t{})`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L193)

<a id="operand-a5707f1d5cc76d6"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `std::size_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L193)

<a id="operand-ff8da3be8763f88"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, input.begin() + offset, input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L214)

<a id="operand-9d413fd25d47cda"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, counts.begin(), counts.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L222)

<a id="operand-aaf3b997818a803"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L239)

<a id="operand-4e2d5faf7e375e3"></a> 计算与给定值相等的元素数。实参 `counts.begin(), counts.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L243)

<a id="operand-0255eb119b88a5e"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, input.begin(), input.end(), offset_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L66)

<a id="operand-62c69c94c99535b"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, counts.begin(), counts.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L74)

<a id="operand-32f3d406f73c3c4"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, input.begin() + offset, input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L95)

<a id="operand-e570d0410ae5150"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, counts.begin(), counts.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L103)

<a id="operand-d5d6a098f60d365"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, input.begin(), input.end(), offset_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L123)

<a id="operand-bc93c759546d830"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, counts.begin(), counts.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L131)

<a id="operand-410faec22dd1c8a"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, input.begin() + offset, input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L154)

<a id="operand-d5ff61a55f07065"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, counts.begin(), counts.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L162)

<a id="operand-9d884a0bec8f570"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L179)

<a id="operand-375daeb22424567"></a> 计算与给定值相等的元素数。实参 `counts.begin(), counts.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_copy.cu#L183)

<a id="operand-cf54cbfb6c6ef24"></a> 用给定值填充整个目标范围。实参 `d_output2.begin(), d_output2.end(), data_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L64)

<a id="operand-e55b05e0ffd63e4"></a> 以当前初始值和运算归约输入范围。实参 `d_buffer_sizes.cbegin(), d_buffer_sizes.cend()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L69)

<a id="operand-85523e01a755c82"></a> 按需对被解引用的底层值应用 unary 函子。实参 `thrust::raw_pointer_cast(d_buffer_src_offsets.data()), src_transform_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L92)

<a id="operand-15f78297e3f65ed"></a> 按需对被解引用的底层值应用 unary 函子。实参 `thrust::raw_pointer_cast(d_buffer_dst_offsets.data()), dst_transform_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L97)

<a id="operand-c3e1b052b8db6fe"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `data_t{42}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L130)

<a id="operand-9a8adbdbefbf202"></a> 按原输入范围次序搬到目标起点。实参 `input_data_it, input_data_it + num_items, d_in.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L131)

<a id="operand-ce0d25bc2cb9aa5"></a> 按元素比较给定的两个范围。实参 `d_out.cbegin(), d_out.cend(), input_data_it`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L139)

<a id="operand-2ed8643484a1376"></a> 以当前初始值和运算归约输入范围。实参 `d_buffer_sizes.cbegin(), d_buffer_sizes.cend()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L167)

<a id="operand-5300c2ebea9f49a"></a> 按需对被解引用的底层值应用 unary 函子。实参 `thrust::raw_pointer_cast(d_buffer_src_offsets.data()), src_transform_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L188)

<a id="operand-cf5d54caa850d49"></a> 按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(buffer_offset_t{0}), src_skip_first_n_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L194)

<a id="operand-367e1394730de22"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `buffer_offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L194)

<a id="operand-348b33bbeb9ca9d"></a> 按需对被解引用的底层值应用 unary 函子。实参 `offset_to_ptr_op<dst_ptr_t>, byte_offset_t*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L198)

<a id="operand-c71ebbd5b24b547"></a> 按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(buffer_offset_t{0}), dst_skip_first_n_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L205)

<a id="operand-35b631a8983d87e"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `buffer_offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L205)

<a id="operand-e261dc75bebc6ea"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `buffer_offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L209)

<a id="operand-055d99db0448e36"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `key_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge.cu#L358)

<a id="operand-05273fd089adde2"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `key_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge.cu#L359)

<a id="operand-cbf1bd6397bdda0"></a> 从 init 按步长填充序列。实参 `keys_vec.begin(), keys_vec.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge.cu#L362)

<a id="operand-9d3e5e695552e91"></a> 从 init 按步长填充序列。实参 `values_vec.begin(), values_vec.end(), values_start`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge.cu#L364)

<a id="operand-b9bc6274941f62d"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `key_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L40)

<a id="operand-32d680002ac9f34"></a> 按元素比较给定的两个范围。实参 `c2h::device_policy, keys_out.cbegin(), keys_out.cend(), keys_expected_it`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L49)

<a id="operand-fd1ec7d688a9b5b"></a> 按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(key_t{}), mod_op_t<key_t>{128}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L60)

<a id="operand-a83cce9c97b9f9f"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `key_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L60)

<a id="operand-aba6eb1b411db57"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `offset_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L61)

<a id="operand-fad3a4189b4a206"></a> 按原输入范围次序搬到目标起点。实参 `keys_in_it, keys_in_it + num_items, keys_expected.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L71)

<a id="operand-fd4513e857d6a78"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, keys_in_out.begin(), keys_in_out.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L85)

<a id="operand-d339ae4c2cf7744"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `key_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L92)

<a id="operand-2a8035fc8f9e047"></a> 按元素比较给定的两个范围。实参 `keys_in_out.cbegin(), keys_in_out.cend(), keys_expected_it`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L94)

<a id="operand-0bfeba54dd8be2d"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, keys_in_out.begin(), keys_in_out.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L106)

<a id="operand-f24db9b576d11bb"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `key_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L113)

<a id="operand-3d9fafde82b67b1"></a> 按元素比较给定的两个范围。实参 `c2h::device_policy, keys_in_out.cbegin(), keys_in_out.cend(), keys_expected_it`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L115)

<a id="operand-e6c5a708859196c"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `key_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L127)

<a id="operand-27252e8968a9cad"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `data_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L129)

<a id="operand-385b1930bddb9a4"></a> 按元素比较给定的两个范围。实参 `c2h::device_policy, keys_out.cbegin(), keys_out.cend(), keys_expected_it`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L139)

<a id="operand-9d5fbdbcd18b1e9"></a> 按元素比较给定的两个范围。实参 `c2h::device_policy, values_out.cbegin(), values_out.cend(), values_expected_it`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L140)

<a id="operand-a9259ece2590805"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, keys_in_out.begin(), keys_in_out.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L155)

<a id="operand-90de150c2232324"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, values_in_out.begin(), values_in_out.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L156)

<a id="operand-283b0e1b99ce086"></a> 将范围内元素按逆序排列。实参 `c2h::device_policy, values_in_out.begin(), values_in_out.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L157)

<a id="operand-0fc4d986b969d11"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `key_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L164)

<a id="operand-5e0fc6599da12fa"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `data_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L166)

<a id="operand-badb3b869c4573b"></a> 按元素比较给定的两个范围。实参 `c2h::device_policy, keys_in_out.cbegin(), keys_in_out.cend(), keys_expected_it`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L167)

<a id="operand-44ffe0385e2b1b9"></a> 按元素比较给定的两个范围。实参 `c2h::device_policy, values_in_out.cbegin(), values_in_out.cend(), values_expected_it`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L169)

<a id="operand-b89c5110a994ec7"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, keys_in_out.begin(), keys_in_out.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L184)

<a id="operand-862bdac5a5f0bbe"></a> 从 init 按步长填充序列。实参 `c2h::device_policy, values_in_out.begin(), values_in_out.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L185)

<a id="operand-a0faf1ed57a0ba8"></a> 将范围内元素按逆序排列。实参 `c2h::device_policy, values_in_out.begin(), values_in_out.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L186)

<a id="operand-7ea7537b9966bc7"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `key_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L193)

<a id="operand-19fe2afcd4d4668"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `data_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L195)

<a id="operand-0884fe7fea184aa"></a> 按元素比较给定的两个范围。实参 `c2h::device_policy, keys_in_out.cbegin(), keys_in_out.cend(), keys_expected_it`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L196)

<a id="operand-49458ce59010886"></a> 按元素比较给定的两个范围。实参 `c2h::device_policy, values_in_out.cbegin(), values_in_out.cend(), values_expected_it`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L198)

<a id="operand-fa0ccde10859dbb"></a> 将范围内元素按逆序排列。实参 `c2h::device_policy, out.begin(), out.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L147)

<a id="operand-48352ae56f5e3a4"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, flags.begin(), flags.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L165)

<a id="operand-0b4d43d63b15d3b"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, flags.begin(), flags.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L192)

<a id="operand-4724ea3864251c6"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, flags.begin(), flags.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L217)

<a id="operand-e2138267a7d0ef8"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, flags.begin(), flags.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L242)

<a id="operand-59df613a2e906f7"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, flags.begin(), flags.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L296)

<a id="operand-1865ca44c9c69b1"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, flags.begin(), flags.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L319)

<a id="operand-7197b56a6d42ef2"></a> 计算与给定值相等的元素数。实参 `c2h::device_policy, flags.begin(), flags.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L372)

<a id="operand-5ac2de9f0b0cd89"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L403)

<a id="operand-3a2936b24069a6f"></a> 按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(offset_t{0}), less_than_t<type>{static_cast<type>(cut_off_index)}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L405)

<a id="operand-cb5db9cc1971653"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L405)

<a id="operand-7a81f78b344e2c7"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L408)

<a id="operand-a03759c6b5446af"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `num_items`。 模板 `offset_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L409)

<a id="operand-4804690da707a02"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `offset_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L409)

<a id="operand-7ac419be1a45a3b"></a> 按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(offset_t{0}), expected_result_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L412)

<a id="operand-3a5c143ddcd7454"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L412)

<a id="operand-0b0d418552dfcad"></a> 将范围内元素按逆序排列。实参 `c2h::device_policy, out.begin(), out.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L131)

<a id="operand-6cfba00b3141d11"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L313)

<a id="operand-08e0aab1f9cc419"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `offset_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L319)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
