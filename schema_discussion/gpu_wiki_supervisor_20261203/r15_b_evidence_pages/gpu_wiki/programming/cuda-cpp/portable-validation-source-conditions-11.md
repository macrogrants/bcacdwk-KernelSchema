# PORTABLE · 输入与测试条件（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-6e6d9fb6655c7"></a> `CuTe_core / Subbyte_iterator`。测试要求 `a[i]` 等于 `uint8_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L146)

<a id="rule-88f27d1426b14"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `a[i]` 等于 `uint8_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L215)

<a id="rule-b80ae96867e8e"></a> `CuTe_core / Subbyte_iterator`。测试要求 `a[i]` 等于 `uint8_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L146)

<a id="rule-d97338b2d5acc"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `a[i]` 等于 `uint8_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L202)

<a id="rule-181954349504b"></a> `CuTe_core / Subbyte_iterator`。测试要求 `a[i]` 等于 `uint8_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L146)

<a id="rule-fa090750d43af"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `a[i]` 等于 `uint8_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L215)

<a id="rule-6a70055bb82b2"></a> `complex / absolute_value_real_and_imag`。测试要求 `abs_d` 等于 `5.0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L137)

<a id="rule-f8139b5e61790"></a> `complex / absolute_value_real_and_imag`。测试要求 `abs_d` 等于 `5.0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L136)

<a id="rule-6a439c09e88ea"></a> `complex / absolute_value_real_and_imag`。测试要求 `abs_d` 等于 `5.0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L137)

<a id="rule-9da6028bcd4a0"></a> `complex / absolute_value_real_and_imag`。测试要求 `abs_f` 等于 `5.0f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L153)

<a id="rule-d9f90abc3bea9"></a> `complex / absolute_value_real_and_imag`。测试要求 `abs_f` 等于 `5.0f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L152)

<a id="rule-c1bfec7def944"></a> `complex / absolute_value_real_and_imag`。测试要求 `abs_f` 等于 `5.0f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L153)

<a id="rule-45078ca2540e8"></a> `complex / absolute_value_real_and_imag`。测试要求 `abs_tf32` 等于 `cutlass::tfloat32_t{5.0f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L168)

<a id="rule-50b086cd00dd5"></a> `complex / absolute_value_real_and_imag`。测试要求 `abs_tf32` 等于 `cutlass::tfloat32_t{5.0f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L167)

<a id="rule-ce837ac76eb13"></a> `complex / absolute_value_real_and_imag`。测试要求 `abs_tf32` 等于 `cutlass::tfloat32_t{5.0f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L168)

<a id="rule-24bd5ed5ce888"></a> `CuTe_core / Subbyte_iterator`。测试要求 `bool(tensor(i))` 等于 `bool(1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L196)

<a id="rule-24294d7cb2b54"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `bool(tensor(i))` 等于 `bool(1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L252)

<a id="rule-30e729f2735d8"></a> `CuTe_core / Subbyte_iterator`。测试要求 `bool(tensor(i))` 等于 `bool(1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L183)

<a id="rule-fdc8e5c2de92e"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `bool(tensor(i))` 等于 `bool(1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L239)

<a id="rule-e3736e80ea31a"></a> `CuTe_core / Subbyte_iterator`。测试要求 `bool(tensor(i))` 等于 `bool(1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L196)

<a id="rule-204c695b25931"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `bool(tensor(i))` 等于 `bool(1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L252)

<a id="rule-043c67e93621e"></a> 测试要求 `coalesce_layout(i)` 等于 `layout(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/coalesce.cpp#L53)

<a id="rule-5c1748aff5fd9"></a> 测试要求 `coalesce_layout(i)` 等于 `layout(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/coalesce.cpp#L53)

<a id="rule-acbd3334d1a59"></a> 测试要求 `cudaDeviceSynchronize()` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L102)

<a id="rule-d758bcd13a78c"></a> 测试要求 `cudaDeviceSynchronize()` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L102)

<a id="rule-bacccbe8ac56d"></a> 测试要求 `cudaDeviceSynchronize()` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L118)

<a id="rule-97778e0a3c846"></a> 测试要求 `cudaDeviceSynchronize()` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L118)

<a id="rule-149f7c05b7724"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `14*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L66)

<a id="rule-e5c002a2cd462"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `14*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L66)

<a id="rule-71a2fb3d5ce34"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `14*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L66)

<a id="rule-d51478db5f76b"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `14/2*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L84)

<a id="rule-d01bd3436e9eb"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `14/2*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L84)

<a id="rule-dcb989473ab5a"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `14/2*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L84)

<a id="rule-c0e0888c1f9a9"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `2*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L120)

<a id="rule-afd714be9d831"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `2*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L120)

<a id="rule-265a1d041c4b4"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `2*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L120)

<a id="rule-3d3d5aba7c325"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `4*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L102)

<a id="rule-3a6c811859326"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `4*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L102)

<a id="rule-e9e80789d3b04"></a> `CuTe_core / ArraySubbyte`。测试要求 `cute::sizeof_bits_v<decltype(a)>` 等于 `4*8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L102)

<a id="rule-409e60a07dd6f"></a> `CuTe_algorithm / TensorBatchReduce`。测试要求 `dst_tensor(i)` 等于 `correct[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L67)

<a id="rule-3db1465e2e1ac"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `correct[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L176)

<a id="rule-26b256d002623"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `correct[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L196)

<a id="rule-a4b26b5828512"></a> `CuTe_algorithm / TensorBatchReduce`。测试要求 `dst_tensor(i)` 等于 `correct[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L67)

<a id="rule-f88fb41e1e36f"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `correct[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L176)

<a id="rule-74f860d268d30"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `correct[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L196)

<a id="rule-5a226f9460913"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `reduce(src_tensor(_,i), int(0))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L85)

<a id="rule-41a30f6cdd17a"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `reduce(src_tensor(_,i), int(0))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L85)

<a id="rule-b1e23ae5ee83d"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `reduce(src_tensor(i,_), int(0))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L99)

<a id="rule-5c83a7d5400cf"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `reduce(src_tensor(i,_), int(0))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L99)

<a id="rule-b66bec09a8d9f"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `reduce(src_tensor, int(0))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L113)

<a id="rule-430e9707eeafd"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `reduce(src_tensor, int(0))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L142)

<a id="rule-753ab4b1fb25e"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `reduce(src_tensor, int(0))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L113)

<a id="rule-fb3b913a5b8bf"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `reduce(src_tensor, int(0))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L142)

<a id="rule-cf4aaf3409c8e"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `src_tensor(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L126)

<a id="rule-23bf9745995f0"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `src_tensor(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L156)

<a id="rule-a79a51fe3c844"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `src_tensor(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L126)

<a id="rule-11c91b687e383"></a> `CuTe_algorithm / TensorLogicalReduce`。测试要求 `dst_tensor(i)` 等于 `src_tensor(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L156)

<a id="rule-c84e6f7ee8886"></a> `bfloat16_t / device_conversion`。测试要求 `errors` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L130)

<a id="rule-d9c479ead79a6"></a> `bfloat16_t / device_conversion`。测试要求 `errors` 等于 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L130)

<a id="rule-23bcbc5b8ae6d"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<0>(t_r)` 等于 `123`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L53)

<a id="rule-c69315f268b0d"></a> `CuTe_core / Reverse_Array`。测试要求 `get<0>(t_r)` 等于 `123`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L107)

<a id="rule-ffac2402f875f"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<0>(t_r)` 等于 `123`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L53)

<a id="rule-84fef2947d22a"></a> `CuTe_core / Reverse_Array`。测试要求 `get<0>(t_r)` 等于 `123`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L107)

<a id="rule-08296e97588ef"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<0>(t_r)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L84)

<a id="rule-3fa55f73a5933"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<0>(t_r)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L84)

<a id="rule-0e6415d6b3719"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<0>(t_r)` 等于 `456`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L60)

<a id="rule-791db1a5c50ec"></a> `CuTe_core / Reverse_Array`。测试要求 `get<0>(t_r)` 等于 `456`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L117)

<a id="rule-072d4023c08f2"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<0>(t_r)` 等于 `456`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L60)

<a id="rule-b7795543ef083"></a> `CuTe_core / Reverse_Array`。测试要求 `get<0>(t_r)` 等于 `456`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L117)

<a id="rule-445534a6706c3"></a> `CuTe_core / Reverse_Array`。测试要求 `get<0>(t_r)` 等于 `5.75f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L128)

<a id="rule-76c265251ee40"></a> `CuTe_core / Reverse_Array`。测试要求 `get<0>(t_r)` 等于 `5.75f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L128)

<a id="rule-46e2671d6b9d2"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<0>(t_r)` 等于 `5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L69)

<a id="rule-ed7b30d8a2b31"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<0>(t_r)` 等于 `5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L69)

<a id="rule-4ef84ac92476c"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<1>(t_r)` 等于 `123`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L61)

<a id="rule-79d68f8fd9126"></a> `CuTe_core / Reverse_Array`。测试要求 `get<1>(t_r)` 等于 `123`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L118)

<a id="rule-6f5efbd8b1e5d"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<1>(t_r)` 等于 `123`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L61)

<a id="rule-1af680875e3b1"></a> `CuTe_core / Reverse_Array`。测试要求 `get<1>(t_r)` 等于 `123`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L118)

<a id="rule-10139d4340a57"></a> `CuTe_core / Reverse_Array`。测试要求 `get<1>(t_r)` 等于 `4.625f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L129)

<a id="rule-f10e3c10134c7"></a> `CuTe_core / Reverse_Array`。测试要求 `get<1>(t_r)` 等于 `4.625f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L129)

<a id="rule-1e11632a97bb3"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<1>(t_r)` 等于 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L70)

<a id="rule-88f3736508f66"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<1>(t_r)` 等于 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L70)

<a id="rule-781f4ec96c444"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<1>(t_r)` 等于 `cute::Int<2>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L85)

<a id="rule-93bcc3817e7cb"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<1>(t_r)` 等于 `cute::Int<2>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L85)

<a id="rule-30ec9fd0bf303"></a> `CuTe_core / Reverse_Array`。测试要求 `get<2>(t_r)` 等于 `3.5f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L130)

<a id="rule-192f3c0e04ac8"></a> `CuTe_core / Reverse_Array`。测试要求 `get<2>(t_r)` 等于 `3.5f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L130)

<a id="rule-fddf762276189"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<2>(t_r)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L71)

<a id="rule-c34a6dc3097ba"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<2>(t_r)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L71)

<a id="rule-763346b43a08c"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<2>(t_r)` 等于 `cute::Int<1>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L86)

<a id="rule-b29cab00aa1fd"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<2>(t_r)` 等于 `cute::Int<1>{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L86)

<a id="rule-35dac11734094"></a> `CuTe_core / Reverse_Array`。测试要求 `get<3>(t_r)` 等于 `2.25f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L131)

<a id="rule-3dab40933f85a"></a> `CuTe_core / Reverse_Array`。测试要求 `get<3>(t_r)` 等于 `2.25f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L131)

<a id="rule-545c5cfea447d"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<3>(t_r)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L72)

<a id="rule-36fa83d517b39"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<3>(t_r)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L72)

<a id="rule-fb5729461378a"></a> `CuTe_core / Reverse_Array`。测试要求 `get<4>(t_r)` 等于 `1.125f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L132)

<a id="rule-6b4c230fb89bb"></a> `CuTe_core / Reverse_Array`。测试要求 `get<4>(t_r)` 等于 `1.125f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L132)

<a id="rule-02ebf704e7f38"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<4>(t_r)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L73)

<a id="rule-b7ee0563ad4c2"></a> `CuTe_core / Reverse_Tuple`。测试要求 `get<4>(t_r)` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L73)

<a id="rule-d56d161364918"></a> `uint128_t / device_arithmetic`。测试要求 `got.hilo_.hi` 等于 `expected_hi`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/uint128.cu#L123)

<a id="rule-3f7faf7914e03"></a> `uint128_t / device_arithmetic`。测试要求 `got.hilo_.hi` 等于 `expected_hi`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/uint128.cu#L118)

<a id="rule-a66e3cebdc947"></a> `uint128_t / device_arithmetic`。测试要求 `got.hilo_.hi` 等于 `expected_hi`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/uint128.cu#L123)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
