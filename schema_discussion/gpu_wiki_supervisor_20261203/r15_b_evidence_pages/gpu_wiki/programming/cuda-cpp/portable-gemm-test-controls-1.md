# PORTABLE gemm · 验证的输入与具体预期（1）

这些是原库的测试定义。静态检查、host 测试和设备执行日志分开解释；不把测试名所含参数当作实测。

<a id="check-f5bf9a396a7ddad"></a> **`Array, Bin1x128`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::bin1_t, 128`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L257)

<a id="check-b91f87b2f72ce42"></a> **`Array, Float16x8`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::half_t, 8`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L232)

<a id="check-e2cce0ce521801b"></a> **`Array, FloatBF16x8`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::bfloat16_t, 8`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L237)

<a id="check-30d5680a8eaf0e7"></a> **`Array, FloatTF32x4`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::tfloat32_t, 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L241)

<a id="check-cc57d6697bf363f"></a> **`Array, Int32x4`**。驱动针对下列实参分别实例化：`TestArray` 取 `int, 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L227)

<a id="check-1bb5da3cc09f75b"></a> **`Array, Int4x32`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::int4b_t, 32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L249)

<a id="check-cea128a93c1d535"></a> **`Array, Uint4x32`**。驱动针对下列实参分别实例化：`TestArray` 取 `cutlass::uint4b_t, 32`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L253)

<a id="check-a1d798bb938146d"></a> **`CuTe_algorithm, TensorBatchReduce`**。该测试的具体谓词为 核两值相等 `dst_tensor(i)` 和 `correct[i]`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L50)

<a id="check-6f2ba01cad13374"></a> **`CuTe_algorithm, TensorLogicalReduce`**。该测试的具体谓词为 核两值相等 `dst_tensor(i)` 和 `reduce(src_tensor(_,i), int(0))`；核两值相等 `dst_tensor(i)` 和 `reduce(src_tensor(i,_), int(0))`；核两值相等 `dst_tensor(i)` 和 `reduce(src_tensor, int(0))`；核两值相等 `dst_tensor(i)` 和 `src_tensor(i)`；核两值相等 `dst_tensor(i)` 和 `correct[i]`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L72)

<a id="check-7cc12c4b86036b1"></a> **`CuTe_core, CompactColMajor_Static`**。该测试的具体谓词为 `compact_col_major(Int<1>{})` 必须等于 `Int<0>{}`；`compact_col_major(Int<1>{}, Int<3>{})` 必须等于 `Int<0>{}`；`compact_col_major(Int<8>{})` 必须等于 `Int<1>{}`；`compact_col_major(Int<8>{}, Int<3>{})` 必须等于 `Int<3>{}`；`compact_col_major(1)` 必须等于 `Int<1>{}`；`compact_col_major(8)` 必须等于 `Int<1>{}`；`compact_col_major(test)` 必须等于 `result`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L37)

<a id="check-466ede1fd4f2710"></a> **`CuTe_core, CompactRowMajor_Static`**。该测试的具体谓词为 `compact_row_major(Int<1>{})` 必须等于 `Int<0>{}`；`compact_row_major(Int<1>{}, Int<3>{})` 必须等于 `Int<0>{}`；`compact_row_major(Int<8>{})` 必须等于 `Int<1>{}`；`compact_row_major(Int<8>{}, Int<3>{})` 必须等于 `Int<3>{}`；`compact_row_major(1)` 必须等于 `Int<1>{}`；`compact_row_major(8)` 必须等于 `Int<1>{}`；`compact_row_major(test)` 必须等于 `result`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L135)

<a id="check-ea41654aeb6a0f8"></a> **`CuTe_core, Compare_hierarchical_3d_GenColMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `colex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L129)

<a id="check-cf09a638f6148d1"></a> **`CuTe_core, Compare_hierarchical_3d_GenRowMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `lex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L150)

<a id="check-5f04e597350f172"></a> **`CuTe_core, Compare_simple_2d_GenColMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `colex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L37)

<a id="check-ae9236da84819b2"></a> **`CuTe_core, Compare_simple_2d_GenRowMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `lex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L63)

<a id="check-fef48c0263bc35c"></a> **`CuTe_core, Compare_simple_3d_GenColMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `colex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L85)

<a id="check-1cf2a08650688d1"></a> **`CuTe_core, Compare_simple_3d_GenRowMajor`**。该测试的具体谓词为 要求 `elem_less(coord_i, shape(layout))` 成立；要求 `elem_less(coord_j, shape(layout))` 成立；核两值相等 `(i < j)` 和 `lex_less(coord_i,coord_j)`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L107)

<a id="check-532b94a50448b96"></a> **`CuTe_core, Complement`**。用补布局填入原映射未覆盖的坐标；检查与原布局组合后的覆盖与有无重叠。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/complement.cpp#L85)

<a id="check-65824b084da06e7"></a> **`CuTe_core, Complement`**。用补布局填入原映射未覆盖的坐标；检查与原布局组合后的覆盖与有无重叠。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/complement.cpp#L80)

<a id="check-4300532af55f558"></a> **`CuTe_core, Composition`**。组合两份 CuTe 布局后按原 domain 检查坐标到偏移的映射。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/composition.cpp#L68)

<a id="check-4fc095a50590d8e"></a> **`CuTe_core, Composition`**。组合两份 CuTe 布局后按原 domain 检查坐标到偏移的映射。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/composition.cpp#L70)

<a id="check-920e2ba4acde718"></a> **`CuTe_core, Inverse_left`**。逆映射在该例选择的 domain 内必须与原布局相容，分别核左、右复合的方向。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/inverse_left.cpp#L62)

<a id="check-f7e398a6b9b1627"></a> **`CuTe_core, Inverse_left`**。逆映射在该例选择的 domain 内必须与原布局相容，分别核左、右复合的方向。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/inverse_left.cpp#L60)

<a id="check-7b97740361eedcc"></a> **`CuTe_core, Inverse_right`**。逆映射在该例选择的 domain 内必须与原布局相容，分别核左、右复合的方向。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/inverse_right.cpp#L66)

<a id="check-359968dd0cf16bc"></a> **`CuTe_core, Inverse_right`**。逆映射在该例选择的 domain 内必须与原布局相容，分别核左、右复合的方向。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/inverse_right.cpp#L62)

<a id="check-a70634c881e1030"></a> **`CuTe_core, PackedTupleGetValueCategory`**。该测试的具体谓词为 `decltype(t0)`、`Nonempty<int>&` 必须满足“类型相同”；`decltype(t1)`、`int&` 必须满足“类型相同”；`decltype(t2)`、`Empty<42>` 必须满足“类型相同”；`decltype(ct0)`、`Nonempty<int> const&` 必须满足“类型相同”；`decltype(ct1)`、`int const&` 必须满足“类型相同”；`decltype(ct2)`、`Empty<42>` 必须满足“类型相同”；要求 `(cute::is_same_v<decltype(r0), Nonempty<int>&&>)` 成立；要求 `(cute::is_same_v<decltype(r1), int&&>)` 成立；`decltype(r2)`、`Empty<42>` 必须满足“类型相同”。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L681)

<a id="check-03e41b6f2681578"></a> **`CuTe_core, Pointer`**。该测试的具体谓词为 要求 `cute::is_same_v<decltype(gmem_p0)` 成立；要求 `cute::is_same_v<decltype(gmem_p1)` 成立。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/pointer.cpp#L38)

<a id="check-b497783aea00553"></a> **`CuTe_core, Reverse_Tuple`**。该测试的具体谓词为 `tuple_size_v<decltype(t_r)>` 必须等于 `0`；`tuple_size_v<decltype(t_r)>` 必须等于 `1`；核两值相等 `get<0>(t_r)` 和 `123`；`tuple_size_v<decltype(t_r)>` 必须等于 `2`；核两值相等 `get<0>(t_r)` 和 `456`；核两值相等 `get<1>(t_r)` 和 `123`；`tuple_size_v<decltype(t_r)>` 必须等于 `5`；核两值相等 `get<0>(t_r)` 和 `5`；核两值相等 `get<1>(t_r)` 和 `4`；核两值相等 `get<2>(t_r)` 和 `3`；核两值相等 `get<3>(t_r)` 和 `2`；核两值相等 `get<4>(t_r)` 和 `1`；`tuple_size_v<decltype(t_r)>` 必须等于 `3`；要求 `cute::is_same_v<cute::remove_cvref_t<decltype(get<0>(t_r))>` 成立；要求 `cute::is_same_v<cute::remove_cvref_t<decltype(get<1>(t_r))>` 成立；要求 `cute::is_same_v<cute::remove_cvref_t<decltype(get<2>(t_r))>` 成立；核两值相等 `get<0>(t_r)` 和 `3`；核两值相等 `get<1>(t_r)` 和 `cute::Int<2>{}`；核两值相等 `get<2>(t_r)` 和 `cute::Int<1>{}`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L39)

<a id="check-7ecbd524da5aceb"></a> **`CuTe_core, TupleFind`**。驱动针对下列实参分别实例化：`test::test_tuple_find_all` 取 `cute::tuple`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L896)

<a id="check-7f3cb61e4b09f09"></a> **`CuTe_core, TupleFind`**。驱动针对下列实参分别实例化：`test::test_tuple_find_all` 取 `cute::tuple`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L860)

<a id="check-68e9a89e8d66574"></a> **`CuTe_core, WeaklyCongruent`**。该测试的具体谓词为 要求 `weakly_congruent(a, a)` 成立；要求 `weakly_congruent(b, b)` 成立；要求 `weakly_congruent(a, b)` 成立；要求 `weakly_congruent(a , a0)` 成立；要求 `weakly_congruent(b , b0)` 成立；要求 `weakly_congruent(a , b0)` 成立；要求 `weakly_congruent(b , a0)` 成立；要求 `weakly_congruent(a0, a )` 为假；要求 `weakly_congruent(b0, b )` 为假；要求 `weakly_congruent(a0, b )` 为假；要求 `weakly_congruent(b0, a )` 为假；要求 `weakly_congruent(a0, a0)` 成立；要求 `weakly_congruent(b0, b0)` 成立；要求 `weakly_congruent(a0, b0)` 成立；要求 `weakly_congruent(a , a1)` 成立；要求 `weakly_congruent(a0, a1)` 为假；要求 `weakly_congruent(a1, a1)` 成立；要求 `weakly_congruent(a , a2)` 成立；要求 `weakly_congruent(a0, a2)` 为假；要求 `weakly_congruent(a1, a2)` 成立；要求 `weakly_congruent(b , b1)` 成立；要求 `weakly_congruent(b0, b1)` 为假；要求 `weakly_congruent(a1, b1)` 成立；要求 `weakly_congruent(a2, b0)` 为假；要求 `weakly_congruent(a2, a1)` 为假；要求 `weakly_congruent(a2, b2)` 成立；要求 `weakly_congruent(a0, b3)` 为假；要求 `weakly_congruent(a1, b3)` 成立；要求 `weakly_congruent(a2, b3)` 成立。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L38)

<a id="check-f97cbd649efc3bc"></a> **`CuTe_core, gcd_returns_common_type`**。该测试的具体谓词为 要求 `cute::is_same_v<decltype(fifteen)::value_type` 成立；`int(fifteen)` 必须等于 `15`；要求 `cute::is_same_v<decltype(forty_two)::value_type` 成立；`int(forty_two)` 必须等于 `42`；要求 `cute::is_same_v<decltype(result)::value_type` 成立；`int(result)` 必须等于 `3`；`int(result)` 必须等于 `1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L49)

<a id="check-bf72123d074d0ed"></a> **`CuTe_core, lcm_returns_common_type`**。该测试的具体谓词为 要求 `cute::is_same_v<decltype(six)::value_type` 成立；`int(six)` 必须等于 `6`；要求 `cute::is_same_v<decltype(fifteen)::value_type` 成立；`int(fifteen)` 必须等于 `15`；要求 `cute::is_same_v<decltype(result)::value_type` 成立；`int(result)` 必须等于 `30`；`int(result)` 必须等于 `6`；`int(result)` 必须等于 `1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L88)

<a id="check-ba2ff9f178e6502"></a> **`CuTe_core, max_alignment`**。该测试的具体谓词为 `max_alignment(swizzle)` 必须等于 `1 << 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L129)

<a id="check-1a8fc54bd2336c5"></a> **`CuTe_core_msvc_compilation, TupleAssignment`**。该测试的具体谓词为 `val41` 必须等于 `41`；`val43` 必须等于 `size_t{43u}`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/msvc_compilation/tuple.cpp#L56)

<a id="check-f01c61e54591eaa"></a> **`CuTe_core_msvc_compilation, TupleGetRecursive`**。该测试的具体谓词为 要求 `std::is_same_v<decltype(t0_outer_0)` 成立；要求 `std::is_same_v<decltype(t0_outer_1)` 成立；要求 `std::is_same_v<decltype(t0_outer_2)` 成立；`t0_outer_2` 必须等于 `size_t(44u)`；要求 `std::is_same_v<decltype(t0_outer_10)` 成立；`t0_outer_10` 必须等于 `41`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/msvc_compilation/tuple.cpp#L107)

<a id="check-bd68630bb5bc8b3"></a> **`CuTe_core_msvc_compilation, TupleGetSingleInteger`**。该测试的具体谓词为 要求 `std::is_same_v<decltype(t0_0)` 成立；`t0_0` 必须等于 `41`；要求 `std::is_same_v<decltype(t0_1)` 成立；要求 `std::is_same_v<decltype(t0_2)` 成立。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/msvc_compilation/tuple.cpp#L88)

<a id="check-5c009e67bbe7226"></a> **`Functional, divides_f16x16`**。该半精度向量测试在 16 个元素上检查 `divides`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L345)

<a id="check-6ab5ab4722b76a8"></a> **`Functional, divides_f16x17`**。该半精度向量测试在 17 个元素上检查 `divides`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L350)

<a id="check-e4ae6421cca4ea4"></a> **`Functional, maximum_half_host_dont_propagate_NaN`**。该测试的具体谓词为 要求 `std::is_same_v<decltype(result)` 成立；核两值相等 `result` 和 `y`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L531)

<a id="check-b05b65a2f9a653a"></a> **`Functional, maximum_half_host_propagate_NaN`**。该测试的具体谓词为 要求 `std::is_same_v<decltype(result)` 成立；核两值相等 `result` 和 `y`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L518)

<a id="check-4f963e93af730ae"></a> **`Functional, minus_f16x16`**。该半精度向量测试在 16 个元素上检查 `minus`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L214)

<a id="check-29fd4a21f65786c"></a> **`Functional, minus_f16x17`**。该半精度向量测试在 17 个元素上检查 `minus`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L218)

<a id="check-6f8708730d4c1fa"></a> **`Functional, multiplies_f16x16`**。该半精度向量测试在 16 个元素上检查 `multiplies`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L272)

<a id="check-ca2b97d1ac081ab"></a> **`Functional, multiplies_f16x17`**。该半精度向量测试在 17 个元素上检查 `multiplies`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L277)

<a id="check-3e86672752cfbaf"></a> **`Functional, plus_f16x16`**。该半精度向量测试在 16 个元素上检查 `plus`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L156)

<a id="check-4bca8c74ccf0afb"></a> **`Functional, plus_f16x17`**。该半精度向量测试在 17 个元素上检查 `plus`，可用非向量宽度整数倍的长度检验尾部处理。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L160)

<a id="check-743551474b19fae"></a> **`Layout_Tensor, NCHW_32_12_10_14`**。固定输入 `n_size`=32, `c_size`=12, `h_size`=10, `w_size`=14。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor.cu#L143)

<a id="check-f2abf6fb0c8a34b"></a> **`Layout_Tensor, NCHW_32_12_10_14`**。固定输入 `n_size`=32, `c_size`=12, `h_size`=10, `w_size`=14。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor.cu#L143)

<a id="check-9fcadc5d48a4318"></a> **`Layout_Tensor, NHWC_32_12_10_14`**。固定输入 `n_size`=32, `h_size`=12, `w_size`=10, `c_size`=14。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor.cu#L131)

<a id="check-e5b6d86829c82a6"></a> **`Layout_Tensor, NHWC_32_12_10_14`**。固定输入 `n_size`=32, `h_size`=12, `w_size`=10, `c_size`=14。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor.cu#L131)

<a id="check-7c420ddd6918492"></a> **`Layout_TensorNHWC, NHWC_1_16_8_32`**。固定输入 `n_size`=1, `h_size`=16, `w_size`=8, `c_size`=32。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor_nhwc.cu#L170)

<a id="check-3a4f2398b0bf70f"></a> **`Layout_TensorNHWC, NHWC_1_16_8_32`**。固定输入 `n_size`=1, `h_size`=16, `w_size`=8, `c_size`=32。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor_nhwc.cu#L170)

<a id="check-d6644efb959db49"></a> **`Layout_TensorNHWC, NHWC_2_16_8_128`**。固定输入 `n_size`=2, `h_size`=16, `w_size`=8, `c_size`=128。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor_nhwc.cu#L191)

<a id="check-57f2f8d19194463"></a> **`Layout_TensorNHWC, NHWC_2_16_8_128`**。固定输入 `n_size`=2, `h_size`=16, `w_size`=8, `c_size`=128。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor_nhwc.cu#L191)

<a id="check-5ffb697b5bd244c"></a> **`Layout_TensorNHWC, NHWC_2_16_8_32`**。固定输入 `n_size`=2, `h_size`=16, `w_size`=8, `c_size`=32。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor_nhwc.cu#L181)

<a id="check-22bdad17e01532d"></a> **`Layout_TensorNHWC, NHWC_2_16_8_32`**。固定输入 `n_size`=2, `h_size`=16, `w_size`=8, `c_size`=32。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor_nhwc.cu#L181)

<a id="check-df3d4ffa8659880"></a> **`Layout_TensorNHWC, NHWC_4_8_16_128`**。固定输入 `n_size`=4, `h_size`=8, `w_size`=16, `c_size`=128。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor_nhwc.cu#L202)

<a id="check-6b89fc4982fbf51"></a> **`Layout_TensorNHWC, NHWC_4_8_16_128`**。固定输入 `n_size`=4, `h_size`=8, `w_size`=16, `c_size`=128。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor_nhwc.cu#L202)

<a id="check-606f9e5e8cc4c50"></a> **`Matrix_Coord, basic_row12_column24`**。固定输入 `row`=12, `column`=24。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix_coord.cu#L173)

<a id="check-a55f2f520a8585c"></a> **`PredicateVector, Count`**。该测试的具体谓词为 核两值相等 `int(PredicateVector::kWordCount)` 和 `1`；核两值相等 `int(PredicateVector::kWordCount)` 和 `2`；核两值相等 `int(PredicateVector::kWordCount)` 和 `4`；核两值相等 `int(PredicateVector::kWordCount)` 和 `8`；核两值相等 `int(PredicateVector::kWordCount)` 和 `16`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L128)

<a id="check-cf24c35e7b9e917"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 128x32_w1`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<128, 32>, 1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L259)

<a id="check-7fa06ef03d7620f"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 128x32_w4`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<128, 32>, 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L267)

<a id="check-6b05abe577cb470"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 128x8_w1`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<128, 8>, 1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L243)

<a id="check-6c6acae3198b252"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 256x32_w4`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<256, 32>, 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L275)

<a id="check-597ac59bf26379c"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 256x32_w8`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<256, 32>, 8`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L283)

<a id="check-47f1efeac820652"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 64x16_w1`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<64, 16>, 1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L227)

<a id="check-b1ee63775575db4"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 64x16_w2`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<64, 16>, 2`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L235)

<a id="check-3230f9fade96624"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 64x32_w4`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<64, 32>, 4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L251)

<a id="check-ccd78624c5d93cc"></a> **`SM75_gemm_threadblock_tensor_op_multplicand_iterator_congruous_16b, 64x8_w1`**。驱动针对下列实参分别实例化：`test::gemm::threadblock::MultiplicandTileIteratorTestbed` 取 `cutlass::layout::PitchLinearShape<64, 8>, 1`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L219)

[返回PORTABLE gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
