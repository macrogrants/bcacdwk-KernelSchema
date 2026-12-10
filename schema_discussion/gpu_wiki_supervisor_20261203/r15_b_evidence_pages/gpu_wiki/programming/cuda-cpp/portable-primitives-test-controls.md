# PORTABLE primitives · 验证的输入与具体预期

这些是原库的测试定义。静态检查、host 测试和设备执行日志分开解释；不把测试名所含参数当作实测。

<a id="check-346fdc6d3418049"></a> **`Array, Bin1x128`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::bin1_t, 128`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L257)

<a id="check-ae3cb2a8d896b92"></a> **`Array, Float16x8`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::half_t, 8`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L232)

<a id="check-822c900fc79bb8f"></a> **`Array, FloatBF16x8`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::bfloat16_t, 8`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L237)

<a id="check-fa4932672a301ac"></a> **`Array, FloatTF32x4`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::tfloat32_t, 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L241)

<a id="check-969b4676ceadd3b"></a> **`Array, Int32x4`**。驱动针对下列实参分别实例化：`TestArray` 取 `int, 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L227)

<a id="check-2c990c14e77ef78"></a> **`Array, Int4x32`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::int4b_t, 32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L249)

<a id="check-5f2913e92a36e25"></a> **`Array, Uint4x32`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::uint4b_t, 32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L253)

<a id="check-e9c42356355e9b9"></a> **`CuTe_algorithm, TensorBatchReduce`**。该测试的具体谓词为 核两值相等 `dst_tensor(i)` 和 `correct[i]`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L50)

<a id="check-fffd9ccc9dd355a"></a> **`CuTe_algorithm, TensorLogicalReduce`**。该测试的具体谓词为 核两值相等 `dst_tensor(i)` 和 `reduce(src_tensor(_,i), int(0))`；核两值相等 `dst_tensor(i)` 和 `reduce(src_tensor(i,_), int(0))`；核两值相等 `dst_tensor(i)` 和 `reduce(src_tensor, int(0))`；核两值相等 `dst_tensor(i)` 和 `src_tensor(i)`；核两值相等 `dst_tensor(i)` 和 `correct[i]`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L72)

<a id="check-ffea93195db5405"></a> **`CuTe_core, CompactColMajor_Static`**。该测试的具体谓词为 `compact_col_major(Int<1>{})` 必须等于 `Int<0>{}`；`compact_col_major(Int<1>{}, Int<3>{})` 必须等于 `Int<0>{}`；`compact_col_major(Int<8>{})` 必须等于 `Int<1>{}`；`compact_col_major(Int<8>{}, Int<3>{})` 必须等于 `Int<3>{}`；`compact_col_major(1)` 必须等于 `Int<1>{}`；`compact_col_major(8)` 必须等于 `Int<1>{}`；`compact_col_major(test)` 必须等于 `result`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L37)

<a id="check-26481b638932c44"></a> **`CuTe_core, CompactRowMajor_Static`**。该测试的具体谓词为 `compact_row_major(Int<1>{})` 必须等于 `Int<0>{}`；`compact_row_major(Int<1>{}, Int<3>{})` 必须等于 `Int<0>{}`；`compact_row_major(Int<8>{})` 必须等于 `Int<1>{}`；`compact_row_major(Int<8>{}, Int<3>{})` 必须等于 `Int<3>{}`；`compact_row_major(1)` 必须等于 `Int<1>{}`；`compact_row_major(8)` 必须等于 `Int<1>{}`；`compact_row_major(test)` 必须等于 `result`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compact_xmajor.cpp#L135)

<a id="check-5eb97e012fb9e34"></a> **`CuTe_core, Compare_hierarchical_3d_GenColMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `colex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L129)

<a id="check-a9f5e7cf301b1c5"></a> **`CuTe_core, Compare_hierarchical_3d_GenRowMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `lex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L150)

<a id="check-3dffaf3e0ca28ff"></a> **`CuTe_core, Compare_simple_2d_GenColMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `colex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L37)

<a id="check-4d80ff14ce53322"></a> **`CuTe_core, Compare_simple_2d_GenRowMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `lex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L63)

<a id="check-9eb65e05d962198"></a> **`CuTe_core, Compare_simple_3d_GenColMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `colex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L85)

<a id="check-b4a768788d1c018"></a> **`CuTe_core, Compare_simple_3d_GenRowMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `lex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L107)

<a id="check-7efe9be7cc97ba1"></a> **`CuTe_core, Complement`**。用补布局填入原映射未覆盖的坐标；检查与原布局组合后的覆盖与有无重叠。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/complement.cpp#L85)

<a id="check-5bf1d1231b5af17"></a> **`CuTe_core, Composition`**。组合两份 CuTe 布局后按原 domain 检查坐标到偏移的映射。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/composition.cpp#L70)

<a id="check-b90863c8b6bab4d"></a> **`CuTe_core, Inverse_left`**。逆映射在该例选择的 domain 内必须与原布局相容，分别核左、右复合的方向。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/inverse_left.cpp#L62)

<a id="check-2259f17522723e6"></a> **`CuTe_core, Inverse_right`**。逆映射在该例选择的 domain 内必须与原布局相容，分别核左、右复合的方向。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/inverse_right.cpp#L62)

<a id="check-342fd99b6d5e57a"></a> **`CuTe_core, PackedTupleGetValueCategory`**。该测试的具体谓词为 `decltype(t0)`、`Nonempty<int>&` 必须满足“类型相同”；`decltype(t1)`、`int&` 必须满足“类型相同”；`decltype(t2)`、`Empty<42>` 必须满足“类型相同”；`decltype(ct0)`、`Nonempty<int> const&` 必须满足“类型相同”；`decltype(ct1)`、`int const&` 必须满足“类型相同”；`decltype(ct2)`、`Empty<42>` 必须满足“类型相同”；要求 `(cute::is_same_v<decltype(r0), Nonempty<int>&&>)` 成立；要求 `(cute::is_same_v<decltype(r1), int&&>)` 成立；`decltype(r2)`、`Empty<42>` 必须满足“类型相同”。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L681)

<a id="check-b5fa33f2a779469"></a> **`CuTe_core, Pointer`**。该测试的具体谓词为 要求 `cute::is_same_v<decltype(gmem_p0)` 成立；要求 `cute::is_same_v<decltype(gmem_p1)` 成立。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/pointer.cpp#L38)

<a id="check-0b4690d6c9e4a95"></a> **`CuTe_core, Reverse_Tuple`**。该测试的具体谓词为 `tuple_size_v<decltype(t_r)>` 必须等于 `0`；`tuple_size_v<decltype(t_r)>` 必须等于 `1`；核两值相等 `get<0>(t_r)` 和 `123`；`tuple_size_v<decltype(t_r)>` 必须等于 `2`；核两值相等 `get<0>(t_r)` 和 `456`；核两值相等 `get<1>(t_r)` 和 `123`；`tuple_size_v<decltype(t_r)>` 必须等于 `5`；核两值相等 `get<0>(t_r)` 和 `5`；核两值相等 `get<1>(t_r)` 和 `4`；核两值相等 `get<2>(t_r)` 和 `3`；核两值相等 `get<3>(t_r)` 和 `2`；核两值相等 `get<4>(t_r)` 和 `1`；`tuple_size_v<decltype(t_r)>` 必须等于 `3`；要求 `cute::is_same_v<cute::remove_cvref_t<decltype(get<0>(t_r))>` 成立；要求 `cute::is_same_v<cute::remove_cvref_t<decltype(get<1>(t_r))>` 成立；要求 `cute::is_same_v<cute::remove_cvref_t<decltype(get<2>(t_r))>` 成立；核两值相等 `get<0>(t_r)` 和 `3`；核两值相等 `get<1>(t_r)` 和 `cute::Int<2>{}`；核两值相等 `get<2>(t_r)` 和 `cute::Int<1>{}`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L39)

<a id="check-b440adb37ca5909"></a> **`CuTe_core, TupleFind`**。驱动针对下列实参分别实例化：`test::test_tuple_find_all` 取 `cute::tuple`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L896)

<a id="check-941b7d53b12d7cb"></a> **`CuTe_core, WeaklyCongruent`**。该测试的具体谓词为 要求 `weakly_congruent(a, a)` 成立；要求 `weakly_congruent(b, b)` 成立；要求 `weakly_congruent(a, b)` 成立；要求 `weakly_congruent(a , a0)` 成立；要求 `weakly_congruent(b , b0)` 成立；要求 `weakly_congruent(a , b0)` 成立；要求 `weakly_congruent(b , a0)` 成立；要求 `weakly_congruent(a0, a )` 为假；要求 `weakly_congruent(b0, b )` 为假；要求 `weakly_congruent(a0, b )` 为假；要求 `weakly_congruent(b0, a )` 为假；要求 `weakly_congruent(a0, a0)` 成立；要求 `weakly_congruent(b0, b0)` 成立；要求 `weakly_congruent(a0, b0)` 成立；要求 `weakly_congruent(a , a1)` 成立；要求 `weakly_congruent(a0, a1)` 为假；要求 `weakly_congruent(a1, a1)` 成立；要求 `weakly_congruent(a , a2)` 成立；要求 `weakly_congruent(a0, a2)` 为假；要求 `weakly_congruent(a1, a2)` 成立；要求 `weakly_congruent(b , b1)` 成立；要求 `weakly_congruent(b0, b1)` 为假；要求 `weakly_congruent(a1, b1)` 成立；要求 `weakly_congruent(a2, b0)` 为假；要求 `weakly_congruent(a2, a1)` 为假；要求 `weakly_congruent(a2, b2)` 成立；要求 `weakly_congruent(a0, b3)` 为假；要求 `weakly_congruent(a1, b3)` 成立；要求 `weakly_congruent(a2, b3)` 成立。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L38)

<a id="check-a5384236a771489"></a> **`CuTe_core, gcd_returns_common_type`**。该测试的具体谓词为 要求 `cute::is_same_v<decltype(fifteen)::value_type` 成立；`int(fifteen)` 必须等于 `15`；要求 `cute::is_same_v<decltype(forty_two)::value_type` 成立；`int(forty_two)` 必须等于 `42`；要求 `cute::is_same_v<decltype(result)::value_type` 成立；`int(result)` 必须等于 `3`；`int(result)` 必须等于 `1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L49)

<a id="check-b1e47cc9b2dc890"></a> **`CuTe_core, lcm_returns_common_type`**。该测试的具体谓词为 要求 `cute::is_same_v<decltype(six)::value_type` 成立；`int(six)` 必须等于 `6`；要求 `cute::is_same_v<decltype(fifteen)::value_type` 成立；`int(fifteen)` 必须等于 `15`；要求 `cute::is_same_v<decltype(result)::value_type` 成立；`int(result)` 必须等于 `30`；`int(result)` 必须等于 `6`；`int(result)` 必须等于 `1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L88)

<a id="check-7528e0775a404b9"></a> **`CuTe_core, max_alignment`**。该测试的具体谓词为 `max_alignment(swizzle)` 必须等于 `1 << 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L129)

<a id="check-7ffbf9f45110ee0"></a> **`CuTe_core_msvc_compilation, TupleAssignment`**。该测试的具体谓词为 `val41` 必须等于 `41`；`val43` 必须等于 `size_t{43u}`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/msvc_compilation/tuple.cpp#L56)

<a id="check-0b85a4253aa2c44"></a> **`CuTe_core_msvc_compilation, TupleGetRecursive`**。该测试的具体谓词为 要求 `std::is_same_v<decltype(t0_outer_0)` 成立；要求 `std::is_same_v<decltype(t0_outer_1)` 成立；要求 `std::is_same_v<decltype(t0_outer_2)` 成立；`t0_outer_2` 必须等于 `size_t(44u)`；要求 `std::is_same_v<decltype(t0_outer_10)` 成立；`t0_outer_10` 必须等于 `41`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/msvc_compilation/tuple.cpp#L107)

<a id="check-47982f2156fa411"></a> **`CuTe_core_msvc_compilation, TupleGetSingleInteger`**。该测试的具体谓词为 要求 `std::is_same_v<decltype(t0_0)` 成立；`t0_0` 必须等于 `41`；要求 `std::is_same_v<decltype(t0_1)` 成立；要求 `std::is_same_v<decltype(t0_2)` 成立。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/msvc_compilation/tuple.cpp#L88)

<a id="check-64c3ba6e08edc87"></a> **`Functional, divides_f16x16`**。该半精度向量测试在 16 个元素上检查 `divides`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L345)

<a id="check-1c4d0dba1f8f2ed"></a> **`Functional, divides_f16x17`**。该半精度向量测试在 17 个元素上检查 `divides`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L350)

<a id="check-a4404f6b0d8e598"></a> **`Functional, maximum_half_host_dont_propagate_NaN`**。该测试的具体谓词为 要求 `std::is_same_v<decltype(result)` 成立；核两值相等 `result` 和 `y`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L531)

<a id="check-5fea1ea55e1cf5a"></a> **`Functional, maximum_half_host_propagate_NaN`**。该测试的具体谓词为 要求 `std::is_same_v<decltype(result)` 成立；核两值相等 `result` 和 `y`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L518)

<a id="check-8514f039d139caf"></a> **`Functional, minus_f16x16`**。该半精度向量测试在 16 个元素上检查 `minus`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L214)

<a id="check-2d9c4b1e96617e5"></a> **`Functional, minus_f16x17`**。该半精度向量测试在 17 个元素上检查 `minus`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L218)

<a id="check-aa7d3efe0225fc3"></a> **`Functional, multiplies_f16x16`**。该半精度向量测试在 16 个元素上检查 `multiplies`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L272)

<a id="check-8b83e178aee561c"></a> **`Functional, multiplies_f16x17`**。该半精度向量测试在 17 个元素上检查 `multiplies`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L277)

<a id="check-51b989b7c1d3fc9"></a> **`Functional, plus_f16x16`**。该半精度向量测试在 16 个元素上检查 `plus`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L156)

<a id="check-50e86c6506b7271"></a> **`Functional, plus_f16x17`**。该半精度向量测试在 17 个元素上检查 `plus`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L160)

<a id="check-f193903447a287d"></a> **`Layout_Tensor, NCHW_32_12_10_14`**。固定输入 `n_size`=32, `c_size`=12, `h_size`=10, `w_size`=14。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor.cu#L143)

<a id="check-6b2dbcb52044829"></a> **`Layout_Tensor, NHWC_32_12_10_14`**。固定输入 `n_size`=32, `h_size`=12, `w_size`=10, `c_size`=14。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor.cu#L131)

<a id="check-85d85b2e76518db"></a> **`Layout_TensorNHWC, NHWC_1_16_8_32`**。固定输入 `n_size`=1, `h_size`=16, `w_size`=8, `c_size`=32。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor_nhwc.cu#L170)

<a id="check-85b0b53ac5e1c50"></a> **`Layout_TensorNHWC, NHWC_2_16_8_128`**。固定输入 `n_size`=2, `h_size`=16, `w_size`=8, `c_size`=128。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor_nhwc.cu#L191)

<a id="check-3335694985307d2"></a> **`Layout_TensorNHWC, NHWC_2_16_8_32`**。固定输入 `n_size`=2, `h_size`=16, `w_size`=8, `c_size`=32。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor_nhwc.cu#L181)

<a id="check-2cd3896110f1b26"></a> **`Layout_TensorNHWC, NHWC_4_8_16_128`**。固定输入 `n_size`=4, `h_size`=8, `w_size`=16, `c_size`=128。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor_nhwc.cu#L202)

<a id="check-8ff87c0758b095b"></a> **`Matrix_Coord, basic_row12_column24`**。固定输入 `row`=12, `column`=24。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix_coord.cu#L173)

<a id="check-47c7c2437b984b3"></a> **`PredicateVector, Count`**。该测试的具体谓词为 核两值相等 `int(PredicateVector::kWordCount)` 和 `1`；核两值相等 `int(PredicateVector::kWordCount)` 和 `2`；核两值相等 `int(PredicateVector::kWordCount)` 和 `4`；核两值相等 `int(PredicateVector::kWordCount)` 和 `8`；核两值相等 `int(PredicateVector::kWordCount)` 和 `16`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L128)

<a id="check-81db5ac76d78c8c"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 128x32_w1`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<128, 32>, 1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L259)

<a id="check-fb13c3c1ab672ec"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 128x32_w4`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<128, 32>, 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L267)

<a id="check-301eec92155b63b"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 128x8_w1`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<128, 8>, 1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L243)

<a id="check-10ae2650f565437"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 256x32_w4`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<256, 32>, 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L275)

<a id="check-7708cdce3d41f98"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 256x32_w8`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<256, 32>, 8`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L283)

<a id="check-d698e08d2f65f5f"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 64x16_w1`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<64, 16>, 1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L227)

<a id="check-b736fa74e441e0f"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 64x16_w2`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<64, 16>, 2`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L235)

<a id="check-78b40f13418ecf5"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 64x32_w4`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<64, 32>, 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L251)

<a id="check-820573236198116"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 64x8_w1`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<64, 8>, 1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L219)

<a id="check-9f9079928e0d71c"></a> **`TestTransferTelemetry, GetXferTelemetryAPICfg`**。该测试的具体谓词为 核两值相等 `lig.getIgnoredCount()` 和 `2`。 [固定测试及预期](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L636)

<a id="check-e5d3fbf462849ca"></a> **`setupObjDellTestFixture, DellVramXferTest`**。固定输入 `device_count`=0。 [固定测试及预期](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/obj_cuobj_plugin.cpp#L195)

[返回PORTABLE primitives 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
