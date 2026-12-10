# PORTABLE · 输入与测试条件（13）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-aa771a08c74e5"></a> `TensorRef / basic_rank2`。测试要求 `matrix_data[m * N + n]` 等于 `int(m * N + n)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L56)

<a id="rule-517525b42394e"></a> `TensorRef / rank2_row_major`。测试要求 `matrix_data[m * N + n]` 等于 `int(m * N + n)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L103)

<a id="rule-394aa62cec79d"></a> `TensorRef / rank2_column_major_interleaved`。测试要求 `matrix_data[m * kInterleave + n * M + i]` 等于 `int(m + (n + i) * M)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_ref.cu#L183)

<a id="rule-24152005b5bf7"></a> `TensorRef / rank2_column_major_interleaved`。测试要求 `matrix_data[m * kInterleave + n * M + i]` 等于 `int(m + (n + i) * M)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L183)

<a id="rule-250301b48ea7f"></a> `TensorView / rank2_contiguous_dynamic`。测试要求 `matrix_data[m * row_stride + n * col_stride]` 等于 `expected`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_view.cu#L93)

<a id="rule-65817100016c0"></a> `TensorView / rank2_contiguous_dynamic`。测试要求 `matrix_data[m * row_stride + n * col_stride]` 等于 `expected`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_view.cu#L93)

<a id="rule-2cab9e20af652"></a> `TensorRef / rank2_contiguous_dynamic`。测试要求 `matrix_data[m * row_stride + n * col_stride]` 等于 `int(m * N + n)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_ref.cu#L150)

<a id="rule-17c94ba70b2a2"></a> `TensorRef / rank2_contiguous_dynamic`。测试要求 `matrix_data[m * row_stride + n * col_stride]` 等于 `int(m * N + n)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L150)

<a id="rule-375e9f6e4f404"></a> `TensorRef / rank2_column_major`。测试要求 `matrix_data[m + n * M]` 等于 `int(m * N + n)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_ref.cu#L79)

<a id="rule-4a94bd07d692d"></a> `TensorRef / rank2_column_major`。测试要求 `matrix_data[m + n * M]` 等于 `int(m * N + n)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L79)

<a id="rule-9a4c879e2e880"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_d` 等于 `3.0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L141)

<a id="rule-30c96f8e71fe2"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_d` 等于 `3.0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L197)

<a id="rule-a42493f138b30"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_d` 等于 `3.0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L140)

<a id="rule-ab11de57a6519"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_d` 等于 `3.0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L196)

<a id="rule-a536a314a239b"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_d` 等于 `3.0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L141)

<a id="rule-033dba33afbdc"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_d` 等于 `3.0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L197)

<a id="rule-3c7931901a8af"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_f` 等于 `3.0f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L157)

<a id="rule-c50817247ba3b"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_f` 等于 `3.0f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L209)

<a id="rule-35ee019c2cb03"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_f` 等于 `3.0f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L156)

<a id="rule-b1c8b9e6660fd"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_f` 等于 `3.0f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L208)

<a id="rule-42a90666e9b3a"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_f` 等于 `3.0f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L157)

<a id="rule-c737a35d96179"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_f` 等于 `3.0f`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L209)

<a id="rule-11d699af26dc1"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_i` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L185)

<a id="rule-04afc5a019147"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_i` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L233)

<a id="rule-e10f4d3b02609"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_i` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L184)

<a id="rule-2c5162128bfe0"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_i` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L232)

<a id="rule-325eed9259ab7"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_i` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L185)

<a id="rule-b0cf3f2ce0b57"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_i` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L233)

<a id="rule-6e2b3d8332d09"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_tf32` 等于 `cutlass::tfloat32_t{3.0f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L172)

<a id="rule-f5b44557c5dbd"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_tf32` 等于 `cutlass::tfloat32_t{3.0f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L221)

<a id="rule-de1a1a14e01b5"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_tf32` 等于 `cutlass::tfloat32_t{3.0f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L171)

<a id="rule-a5b77363bd255"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_tf32` 等于 `cutlass::tfloat32_t{3.0f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L220)

<a id="rule-ebc94546e8f3d"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_tf32` 等于 `cutlass::tfloat32_t{3.0f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L172)

<a id="rule-77cfaefd9086b"></a> `complex / absolute_value_real_and_imag`。测试要求 `real_tf32` 等于 `cutlass::tfloat32_t{3.0f}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L221)

<a id="rule-b18b24b899191"></a> 测试要求 `result(i)` 等于 `ref(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/vectorization_auto.cu#L100)

<a id="rule-a9dd9140c2964"></a> 测试要求 `result(i)` 等于 `ref(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/vectorization_auto.cu#L100)

<a id="rule-e7057f4ae76fe"></a> 测试要求 `size(complement(completed))` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/complement.cpp#L71)

<a id="rule-636056a49de03"></a> 测试要求 `size(complement(completed))` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/complement.cpp#L69)

<a id="rule-3f05891938e9c"></a> 测试要求 `size(complement(completed))` 等于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/complement.cpp#L71)

<a id="rule-622f4b914fa8c"></a> 测试要求 `size(ker_layout)` 等于 `size(layout) / size(filter(layout))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/nullspace.cpp#L45)

<a id="rule-dcd13b37acb76"></a> 测试要求 `size(ker_layout)` 等于 `size(layout) / size(filter(layout))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/nullspace.cpp#L45)

<a id="rule-b43694f073cdd"></a> 测试要求 `status` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L101)

<a id="rule-8a838c039215b"></a> 测试要求 `status` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L101)

<a id="rule-4ea217d647e70"></a> 测试要求 `status` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L117)

<a id="rule-6565e9e6a2a68"></a> 测试要求 `status` 等于 `cutlass::Status::kSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L117)

<a id="rule-5acc42d36de04"></a> 测试要求 `sw_tensor(i,j)` 等于 `sliced_tensor(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/swizzle_layout.cpp#L75)

<a id="rule-2a242800d78f4"></a> 测试要求 `sw_tensor(i,j)` 等于 `sliced_tensor(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/swizzle_layout.cpp#L87)

<a id="rule-522e77dabaea3"></a> 测试要求 `sw_tensor(i,j)` 等于 `sliced_tensor(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/swizzle_layout.cpp#L75)

<a id="rule-27a7332296ff8"></a> 测试要求 `sw_tensor(i,j)` 等于 `sliced_tensor(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/swizzle_layout.cpp#L87)

<a id="rule-3263907179630"></a> 测试要求 `sw_tensor(i,j)` 等于 `sliced_tensor(j)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/swizzle_layout.cpp#L54)

<a id="rule-ef2abd5a1f8d5"></a> 测试要求 `sw_tensor(i,j)` 等于 `sliced_tensor(j)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/swizzle_layout.cpp#L66)

<a id="rule-d8b1fd1b5fc23"></a> 测试要求 `sw_tensor(i,j)` 等于 `sliced_tensor(j)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/swizzle_layout.cpp#L54)

<a id="rule-ed41b3616f944"></a> 测试要求 `sw_tensor(i,j)` 等于 `sliced_tensor(j)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/swizzle_layout.cpp#L66)

<a id="rule-13c5106779dd6"></a> `CuTe_algorithm / TensorTransform`。测试要求 `tensor(i)` 等于 `correct[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L46)

<a id="rule-01381cf9a22e4"></a> `CuTe_algorithm / TensorTransform`。测试要求 `tensor(i)` 等于 `correct[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L46)

<a id="rule-e7bf30a949cd9"></a> `CuTe_core / Transform`。测试要求 `tensor(i)` 等于 `correct[i]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/transform.cpp#L47)

<a id="rule-820d64ab98faa"></a> `TensorView / int4`。测试要求 `tensor.size()` 等于 `M * N`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_view.cu#L260)

<a id="rule-e3a57e97a946a"></a> `TensorView / uint4`。测试要求 `tensor.size()` 等于 `M * N`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_view.cu#L286)

<a id="rule-c729572259950"></a> `TensorView / int4`。测试要求 `tensor.size()` 等于 `M * N`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_view.cu#L260)

<a id="rule-a4631733f3084"></a> `TensorView / uint4`。测试要求 `tensor.size()` 等于 `M * N`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_view.cu#L286)

<a id="rule-0252ea6952fa0"></a> `CuTe_core / ArraySubbyte`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(-5)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L107)

<a id="rule-f2f29c8b4f27e"></a> `CuTe_core / ArraySubbyte`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(-5)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L107)

<a id="rule-8f9aa0ad797e5"></a> `CuTe_core / ArraySubbyte`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(-5)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L107)

<a id="rule-cb8a05577aa8b"></a> `CuTe_core / ArraySubbyte`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L110)

<a id="rule-7e27c4e31fccc"></a> `CuTe_core / ArraySubbyte`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L110)

<a id="rule-72ede3c4d37b6"></a> `CuTe_core / ArraySubbyte`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L110)

<a id="rule-31cc352a34ada"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L185)

<a id="rule-1c020b407ca7e"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L241)

<a id="rule-4959cd09cd86b"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L172)

<a id="rule-dc50d8bba3b36"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L228)

<a id="rule-25d62bda94447"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L185)

<a id="rule-eb73810fea3a6"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `uint2_t(a[i])` 等于 `uint2_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L241)

<a id="rule-ef275c03f560d"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint2_t(tensor(i))` 等于 `uint2_t(-5)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L183)

<a id="rule-afa4b028971d3"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `uint2_t(tensor(i))` 等于 `uint2_t(-5)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L239)

<a id="rule-eeb8350b573ee"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint2_t(tensor(i))` 等于 `uint2_t(-5)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L170)

<a id="rule-8fc5fac7bc57c"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `uint2_t(tensor(i))` 等于 `uint2_t(-5)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L226)

<a id="rule-8c47998ca10eb"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint2_t(tensor(i))` 等于 `uint2_t(-5)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L183)

<a id="rule-30022709049d1"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `uint2_t(tensor(i))` 等于 `uint2_t(-5)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L239)

<a id="rule-d77b88fef8155"></a> `CuTe_core / MixedBits`。测试要求 `uint32_t(m0 & m1)` 等于 `uint32_t(m0) & uint32_t(m1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/mixedbits.cpp#L50)

<a id="rule-5ea8ca49de8d1"></a> `CuTe_core / MixedBits`。测试要求 `uint32_t(m0 & m1)` 等于 `uint32_t(m0) & uint32_t(m1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/mixedbits.cpp#L50)

<a id="rule-194a8c8536863"></a> `CuTe_core / MixedBits`。测试要求 `uint32_t(m0 &#124; m1)` 等于 `uint32_t(m0) &#124; uint32_t(m1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/mixedbits.cpp#L52)

<a id="rule-9d76aefb159c0"></a> `CuTe_core / MixedBits`。测试要求 `uint32_t(m0 &#124; m1)` 等于 `uint32_t(m0) &#124; uint32_t(m1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/mixedbits.cpp#L52)

<a id="rule-a692aac761daa"></a> `CuTe_core / MixedBits`。测试要求 `uint32_t(m0 ^ m1)` 等于 `uint32_t(m0) ^ uint32_t(m1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/mixedbits.cpp#L54)

<a id="rule-c325e09b6419a"></a> `CuTe_core / MixedBits`。测试要求 `uint32_t(m0 ^ m1)` 等于 `uint32_t(m0) ^ uint32_t(m1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/mixedbits.cpp#L54)

<a id="rule-b94a557e61ccc"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint6b_t(a[i])` 等于 `uint6b_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L159)

<a id="rule-566844b02c0cc"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint6b_t(a[i])` 等于 `uint6b_t(tensor(i))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L159)

<a id="rule-e04011007e449"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint6b_t(tensor(i))` 等于 `uint6b_t(13)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L157)

<a id="rule-1170056562b8a"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint6b_t(tensor(i))` 等于 `uint6b_t(13)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L157)

<a id="rule-a6c347546dd27"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint8_t(tensor(i))` 等于 `13`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L144)

<a id="rule-1964a2e56e7b8"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `uint8_t(tensor(i))` 等于 `13`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L213)

<a id="rule-c720c72178251"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint8_t(tensor(i))` 等于 `13`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L144)

<a id="rule-f896584b4d132"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `uint8_t(tensor(i))` 等于 `13`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L200)

<a id="rule-d4e29c27bcc79"></a> `CuTe_core / Subbyte_iterator`。测试要求 `uint8_t(tensor(i))` 等于 `13`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L144)

<a id="rule-e917746117499"></a> `CuTe_core / Const_subbyte_iterator`。测试要求 `uint8_t(tensor(i))` 等于 `13`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L213)

<a id="rule-da11511ed17e0"></a> `CuTe_core / Bitfield`。测试要求 `v` 等于 `uint64_t(bf)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/bitfield.cpp#L73)

<a id="rule-29022a4488251"></a> `CuTe_core / Bitfield`。测试要求 `v` 等于 `uint64_t(bf)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/bitfield.cpp#L73)

<a id="rule-6f5fa74fbf1cf"></a> `uint128_t / host_arithmetic`。测试要求 `z.hilo_.hi` 等于 `static_cast<uint64_t>(0x1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/uint128.cu#L77)

<a id="rule-8020255bc55bb"></a> `uint128_t / host_arithmetic`。测试要求 `z.hilo_.hi` 等于 `static_cast<uint64_t>(0x1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/uint128.cu#L72)

<a id="rule-0c1244f7ad6a1"></a> `uint128_t / host_arithmetic`。测试要求 `z.hilo_.hi` 等于 `static_cast<uint64_t>(0x1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/uint128.cu#L77)

<a id="rule-91b6e73577b82"></a> `uint128_t / host_arithmetic`。测试要求 `z.hilo_.lo` 等于 `i`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/uint128.cu#L78)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
