# PORTABLE primitives · 测试驱动与形状（1）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-f8ce210ad6680b"></a> **`Array, Float32x4`**。测试体实际使用的元素/中间表示为 `float`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L245)

<a id="test-d4283baf2a8c32"></a> **`Array, Int8x16`**。测试体实际使用的元素/中间表示为 `int8_t`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L223)

<a id="test-1a6121a5518a25"></a> **`CuTe_algorithm, TensorTransform`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tensor_algs.cpp#L38)

<a id="test-4e0a1915a7462b"></a> **`CuTe_core, ArraySubbyte`**。测试体实际使用的元素/中间表示为 `uint8_t`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L42)

<a id="test-d345328bb7cb7b"></a> **`CuTe_core, Bitfield`**。测试体实际使用的元素/中间表示为 `uint64_t`, `float`；固定的参数 `num_bits`=`remove_cvref_t<decltype(NumBits)>::value`, `bit_start`=`remove_cvref_t<decltype(BitStart)>::value`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/bitfield.cpp#L47)

<a id="test-97e6c4a4cede62"></a> **`CuTe_core, Const_subbyte_iterator`**。测试体实际使用的元素/中间表示为 `uint8_t`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L203)

<a id="test-9b7a649dfad202"></a> **`CuTe_core, Divides`**。以 `test_evenly_divides` 驱动比较；检查方式为 `EXPECT_TRUE`, `EXPECT_FALSE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L102)

<a id="test-05c21c78cc4946"></a> **`CuTe_core, Logical_divide`**。以 `test_logical_divide` 驱动比较；检查方式为 `ASSERT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L58)

<a id="test-05dd56aaba85e8"></a> **`CuTe_core, MakeIntegerSequence`**。测试体实际使用的元素/中间表示为 `uint32_t`, `int64_t`；固定的参数 `c_value`=`c_type::value`, `c_value`=`c_type::value`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/constants.cpp#L38)

<a id="test-baa39bed3fb0ad"></a> **`CuTe_core, MixedBits`**。测试体实际使用的元素/中间表示为 `uint32_t`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/mixedbits.cpp#L37)

<a id="test-e1eb80f0390baf"></a> **`CuTe_core, PackedTupleConvertingConstruction`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L755)

<a id="test-df531eda74e450"></a> **`CuTe_core, PackedTupleGet`**。测试体实际使用的元素/中间表示为 `double`, `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L525)

<a id="test-e29eb3d7213a83"></a> **`CuTe_core, Reverse_Array`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/reverse.cpp#L90)

<a id="test-7bafeb42c4f215"></a> **`CuTe_core, Subbyte_iterator`**。测试体实际使用的元素/中间表示为 `uint8_t`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/array_subbyte.cpp#L134)

<a id="test-c872bf14015d11"></a> **`CuTe_core, Tuple`**。测试体实际使用的元素/中间表示为 `int32_t`；检查方式为 `ASSERT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L44)

<a id="test-bebffc70dc7338"></a> **`FUnction, maximum_half_device`**。参与的存储布局包括 `RowMajor`；以 `cutlass_test::test_cutlass_maximum` 驱动比较；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L544)

<a id="test-7c914eb98340a0"></a> **`Layout_Matrix, column_major_32_53`**。固定的参数 `row_size`=`32`, `column_size`=`53`, `ldm`=`55`；以 `test::layout::test_column_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/matrix.cu#L114)

<a id="test-51b3520d316681"></a> **`Layout_Matrix, row_major_32_53`**。固定的参数 `row_size`=`32`, `column_size`=`53`, `ldm`=`55`；以 `test::layout::test_row_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/matrix.cu#L105)

<a id="test-be428750d47609"></a> **`Matrix, elementwise_add`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L45)

<a id="test-9396827f89d9b6"></a> **`Matrix, elementwise_multiply`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L77)

<a id="test-831350c9a8c540"></a> **`Matrix, product_4x4`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L153)

<a id="test-9249dfbaf496ec"></a> **`Matrix, product_4x4_overloads`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L109)

<a id="test-18b32ffdf86111"></a> **`PredicateVector, Basic`**。固定的参数 `Bits`=`32`, `Words`=`(Bits + 31) / 32`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/predicate_vector.cu#L80)

<a id="test-ad1acf99b8f665"></a> **`Quaternion, add_f32`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L48)

<a id="test-e80fcc1d2c3c9a"></a> **`Quaternion, as_rotation_matrix3x3`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L133)

<a id="test-9a4063fd59752c"></a> **`Quaternion, as_rotation_matrix4x4`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L151)

<a id="test-c0e55996825525"></a> **`Quaternion, rotation`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L65)

<a id="test-c9ba6cec30837a"></a> **`Quaternion, rotation_inv`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L82)

<a id="test-6294dbc578f1ac"></a> **`Quaternion, spinor_rotation`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L99)

<a id="test-37a53cf20d73ff"></a> **`Quaternion, spinor_rotation_inv`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L116)

<a id="test-7405ff4189e76f"></a> **`Reduce_thread_device, Reduce_half_t_1`**。使用的专门测试/构造类型为 `Testbed_reduce_device`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/reduction_thread.cu#L42)

<a id="test-03a306c03b12ea"></a> **`Reduce_thread_device, Reduce_half_t_16`**。使用的专门测试/构造类型为 `Testbed_reduce_device`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/reduction_thread.cu#L50)

<a id="test-3f41548e9a1f97"></a> **`Reduce_thread_device, Reduce_half_t_31`**。使用的专门测试/构造类型为 `Testbed_reduce_device`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/reduction_thread.cu#L58)

<a id="test-1e401a827b2b63"></a> **`Reduce_thread_host, Reduce_float_1`**。测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed_reduce_host`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/reduction_thread.cu#L67)

<a id="test-f83e5c7e577755"></a> **`Reduce_thread_host, Reduce_float_16`**。测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed_reduce_host`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/reduction_thread.cu#L75)

<a id="test-dd44d1ae8d1802"></a> **`Reduce_thread_host, Reduce_half_t_1`**。使用的专门测试/构造类型为 `Testbed_reduce_host`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/reduction_thread.cu#L84)

<a id="test-c457559aa927be"></a> **`Reduce_thread_host, Reduce_half_t_16`**。使用的专门测试/构造类型为 `Testbed_reduce_host`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/reduction_thread.cu#L92)

<a id="test-b858c01632a97c"></a> **`SM70_CuTe_Volta, SimpleVec`**。测试体实际使用的元素/中间表示为 `float`；以 `test_copy_vectorization` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/vectorization_auto.cu#L114)

<a id="test-b0ef69155a544d"></a> **`SM75_CuTe_Turing, Movm`**。测试体实际使用的元素/中间表示为 `uint16_t`, `uint32_t`；固定的参数 `count`=`1024`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/turing/movm.cu#L101)

<a id="test-948e60d289dbc3"></a> **`SM80_CuTe_Ampere, CpSync`**。测试体实际使用的元素/中间表示为 `double`；固定的参数 `count`=`32`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cp_sync.cu#L77)

<a id="test-6d5f7ac4691690"></a> **`SM80_CuTe_Ampere, Ldsm`**。测试体实际使用的元素/中间表示为 `uint16_t`, `uint32_t`, `uint64_t`；固定的参数 `count`=`1024`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L124)

<a id="test-cfb92edcf823e2"></a> **`SM80_CuTe_tiled_cp_async, no_swizzle_k_single_tile`**。测试体实际使用的元素/中间表示为 `double`；以 `test_cp_async_no_swizzle` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async.cu#L74)

<a id="test-79bc97fc71ccb4"></a> **`SM80_CuTe_tiled_cp_async, no_swizzle_mn_single_tile`**。测试体实际使用的元素/中间表示为 `double`；以 `test_cp_async_no_swizzle` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async.cu#L51)

<a id="test-6d220004ecca27"></a> **`SM80_CuTe_tiled_cp_async, swizzle_k_single_tile`**。测试体实际使用的元素/中间表示为 `double`, `tfloat32_t`；以 `test_cp_async_with_swizzle` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async.cu#L112)

<a id="test-d7117e76b3841d"></a> **`SM80_CuTe_tiled_cp_async, swizzle_mn_single_tile`**。测试体实际使用的元素/中间表示为 `double`；以 `test_cp_async_with_swizzle` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async.cu#L87)

<a id="test-a3f874710be557"></a> **`SM90_ClusterLaunch, Kernel_0`**。固定的参数 `smem_size_in_bytes`=`0`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L216)

<a id="test-bf74f35dd47e49"></a> **`SM90_ClusterLaunch, Kernel_1`**。固定的参数 `smem_size_in_bytes`=`0`, `expected_p0`=`42`, `p0`=`expected_p0`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L246)

<a id="test-8dc06237471baa"></a> **`SM90_ClusterLaunch, Kernel_2`**。固定的参数 `smem_size_in_bytes`=`0`, `expected_p0`=`42`, `expected_p2`=`43`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L280)

<a id="test-1cb53c82da4ad4"></a> **`SM90_ClusterLaunch, Kernel_3`**。固定的参数 `smem_size_in_bytes`=`0`, `expected_p0`=`42`, `expected_p1_x`=`1`, `expected_p1_y`=`2`, `expected_p1_z`=`3`, `expected_p1_w`=`4`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L320)

<a id="test-e3c85a50c89987"></a> **`SingleWriteTest, MultipleWorkersPut`**。测试体实际使用的元素/中间表示为 `uint32_t`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L424)

<a id="test-eb11bba9863f7e"></a> **`SingleWriteTest, SingleWorkerPut`**。测试体实际使用的元素/中间表示为 `uint32_t`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L375)

<a id="test-816a9498cd56b2"></a> **`SingleWriteTest, SingleWorkerPutGap`**。测试体实际使用的元素/中间表示为 `uint32_t`；检查方式为 `ASSERT_EQ`, `ASSERT_NE`, `EXPECT_EQ`。 [原测试体](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L502)

<a id="test-8b46b4e83572c2"></a> **`TensorRef, basic_rank2`**。固定的参数 `M`=`8`, `N`=`16`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_ref.cu#L38)

<a id="test-833bf14c9640b7"></a> **`TensorRef, rank2_column_major`**。参与的存储布局包括 `ColumnMajor`；固定的参数 `M`=`8`, `N`=`8`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_ref.cu#L63)

<a id="test-c7b69c1b757768"></a> **`TensorRef, rank2_column_major_interleaved`**。参与的存储布局包括 `ColumnMajorInterleaved`；固定的参数 `M`=`16`, `N`=`16`, `kInterleave`=`4`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_ref.cu#L158)

<a id="test-b12b7ab902f337"></a> **`TensorRef, rank2_contiguous_dynamic`**。固定的参数 `M`=`8`, `N`=`16`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_ref.cu#L110)

<a id="test-7e5a04fd9e7af4"></a> **`TensorRef, rank2_row_major`**。参与的存储布局包括 `RowMajor`；固定的参数 `M`=`8`, `N`=`16`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_ref.cu#L87)

<a id="test-3ee91853d88638"></a> **`TensorRef, rank2_row_major_interleaved`**。参与的存储布局包括 `RowMajorInterleaved`；固定的参数 `M`=`16`, `N`=`16`, `kInterleave`=`4`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_ref.cu#L191)

<a id="test-321e5214a7d177"></a> **`TensorView, contiguous`**。测试体实际使用的元素/中间表示为 `int32_t`；固定的参数 `M`=`8`, `N`=`16`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_view.cu#L114)

<a id="test-cf2a99876f0aac"></a> **`TensorView, int4`**。参与的存储布局包括 `RowMajor`；固定的参数 `M`=`4`, `N`=`8`；检查方式为 `EXPECT_TRUE`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_view.cu#L237)

<a id="test-6551b19bd4f074"></a> **`TensorView, rank2_column_major_interleaved`**。参与的存储布局包括 `ColumnMajorInterleaved`, `RowMajor`；固定的参数 `M`=`16`, `N`=`16`, `kInterleave`=`4`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_view.cu#L190)

<a id="test-124ee0ba8c3927"></a> **`TensorView, rank2_contiguous_dynamic`**。固定的参数 `M`=`8`, `N`=`16`；检查方式为 `ASSERT_TRUE`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_view.cu#L41)

<a id="test-71224d7180bbbb"></a> **`TensorView, uint4`**。参与的存储布局包括 `RowMajor`；固定的参数 `M`=`4`, `N`=`8`；检查方式为 `EXPECT_TRUE`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tensor_view.cu#L263)

<a id="test-309aa5399159f4"></a> **`Transform_kernel_ConvFilterFormatTransformer, ckrs_to_crsk`**。测试体实际使用的元素/中间表示为 `int8_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/kernel/filter_format_transformer.cu#L198)

<a id="test-8dc769c6aee160"></a> **`Transform_kernel_ConvFilterFormatTransformer, ckrs_to_krsc`**。测试体实际使用的元素/中间表示为 `int8_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/kernel/filter_format_transformer.cu#L230)

<a id="test-e509c5e0eefbef"></a> **`bfloat16_t, device_conversion`**。参与的存储布局包括 `RowMajor`；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float`；固定的参数 `N`=`256`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L72)

<a id="test-201186d7dc68b5"></a> **`bfloat16_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `bfloat16_t`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L159)

<a id="test-bfe2f85780130e"></a> **`bfloat16_t, host_conversion`**。测试体实际使用的元素/中间表示为 `bfloat16_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L140)

<a id="test-11e5912551cbe9"></a> **`bfloat16_t, host_round`**。测试体实际使用的元素/中间表示为 `bfloat16_t`, `uint32_t`, `uint16_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L172)

<a id="test-4ab43a44c68802"></a> **`complex, absolute_value_real_and_imag`**。测试体实际使用的元素/中间表示为 `double`, `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L131)

<a id="test-4da8e8eecddbc0"></a> **`complex, exp_f32`**。测试体实际使用的元素/中间表示为 `float`, `double`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L98)

<a id="test-14b4f37e13522f"></a> **`complex, f16_to_f32_conversion`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L86)

<a id="test-ff29ebfb0d0ceb"></a> **`complex, f32_to_f64_conversion`**。测试体实际使用的元素/中间表示为 `float`, `double`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L61)

<a id="test-bde59e025f3869"></a> **`complex, f64_to_f32_conversion`**。测试体实际使用的元素/中间表示为 `double`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L49)

<a id="test-bb0115f01a345a"></a> **`complex, s32_to_f64_conversion`**。测试体实际使用的元素/中间表示为 `double`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L73)

<a id="test-6557369d86d92d"></a> **`float_e4m3_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `float_e4m3_t`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L105)

<a id="test-01c0056dd4963b"></a> **`float_e4m3_t, host_conversion`**。测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L43)

<a id="test-3022ebb1746aaa"></a> **`float_e5m2_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `float_e5m2_t`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L117)

<a id="test-f9b1ac95189510"></a> **`float_e5m2_t, host_conversion`**。测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L74)

<a id="test-7a1627d3cf0250"></a> **`half_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `half_t`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/half.cu#L67)

<a id="test-b49c4c3b2a7183"></a> **`half_t, host_conversion`**。测试体实际使用的元素/中间表示为 `half_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/half.cu#L48)

<a id="test-ea952b6e5c04a3"></a> **`tfloat32_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `tfloat32_t`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tfloat32.cu#L68)

<a id="test-e3ac855b06f7f4"></a> **`tfloat32_t, host_conversion`**。测试体实际使用的元素/中间表示为 `tfloat32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tfloat32.cu#L49)

<a id="test-ce5a0b3c32d760"></a> **`tfloat32_t, host_round_half_ulp`**。测试体实际使用的元素/中间表示为 `tfloat32_t`, `uint32_t`, `float`；使用的专门测试/构造类型为 `NumericConverter`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tfloat32.cu#L149)

<a id="test-a0e2317febce3f"></a> **`tfloat32_t, host_round_nearest`**。测试体实际使用的元素/中间表示为 `tfloat32_t`, `uint32_t`, `float`；使用的专门测试/构造类型为 `NumericConverter`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tfloat32.cu#L81)

[返回PORTABLE primitives 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
