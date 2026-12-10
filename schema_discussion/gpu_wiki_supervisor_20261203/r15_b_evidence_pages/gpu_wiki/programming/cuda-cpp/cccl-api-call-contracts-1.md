# cccl · 按真实参数检查库调用（1）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-2a5148f7d68d1"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestBinaryFunctional`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `output`, `std_output`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_logical.cu#L29)

<a id="api-410075864ef2a"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestBinaryFunctional`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `output`, `std_output`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_arithmetic.cu#L32)

<a id="api-0f1726f554ee5"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestBinaryFunctional`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `output`, `std_output`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L61)

<a id="api-4db938209c1e6"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestBinaryFunctional`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `output`, `std_output`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_bitwise.cu#L32)

<a id="api-1880fd85a846e"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestInnerProductPlaceholders`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `result`, `200.f`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/inner_product.cu#L153)

<a id="api-8a687ca2501f9"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestNvccIndependenceReduce`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/nvcc_independence.cpp#L41)

<a id="api-6b9687ec32bc7"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestReduceCountingIterator`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L176)

<a id="api-a095319125541"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestReduceIntoCountingIterator`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L203)

<a id="api-bd7aa7f1be945"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestReplace`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_data`, `d_data`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L81)

<a id="api-171472ffde416"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestReplaceCopy`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_data`, `d_data`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L155)

<a id="api-ce1d112e27a18"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestReplaceCopy`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_dest`, `d_dest`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L156)

<a id="api-2d805e8dddf9b"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestReplaceCopyIf`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_data`, `d_data`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L444)

<a id="api-f431502b09836"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestReplaceCopyIf`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_dest`, `d_dest`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L445)

<a id="api-160dd81ad53c7"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestReplaceCopyIfStencil`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_data`, `d_data`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L483)

<a id="api-a5965b50a85b5"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestReplaceCopyIfStencil`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_dest`, `d_dest`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L484)

<a id="api-74e2edfd13717"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestReplaceIf`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_data`, `d_data`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L298)

<a id="api-ec19ebe152841"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestReplaceIfStencil`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_data`, `d_data`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L314)

<a id="api-308b427c65952"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestTransformReduce`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `cpu_result`, `gpu_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L71)

<a id="api-b64380b97d425"></a> **`ASSERT_ALMOST_EQUAL`**（`::TestTransformReduceFromConst`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `cpu_result`, `gpu_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L88)

<a id="api-6c7fa8aae37bc"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexArithmeticTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L218)

<a id="api-47baa1b8a95a8"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexExponentialTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L283)

<a id="api-fb480d326cebd"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexExponentialTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L287)

<a id="api-7c0bb3b5830f4"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexExponentialTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L291)

<a id="api-27813e3f3ae13"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexPlaneTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L237)

<a id="api-42768c82e0dea"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexPowerTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L264)

<a id="api-f644b40e5967a"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L310)

<a id="api-43ceba77e9efb"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L314)

<a id="api-9711142c5c17c"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L318)

<a id="api-298bdd2fc2400"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L322)

<a id="api-0c454133ed113"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L326)

<a id="api-a5be14fd1cf19"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L330)

<a id="api-81c454ed88290"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L334)

<a id="api-5f6547c62dba2"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L338)

<a id="api-82efc20171292"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L342)

<a id="api-28a41620c02f8"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L346)

<a id="api-e519b30b08129"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L350)

<a id="api-c1503bfc0717c"></a> **`ASSERT_ALMOST_EQUAL`**（`TestComplexTrigonometricTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_result`, `d_result`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L354)

<a id="api-b5479d64d35d3"></a> **`ASSERT_ALMOST_EQUAL`**（`TestTupleStableSort::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_keys`, `d_keys`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_sort.cu#L64)

<a id="api-de7a89bd3069f"></a> **`ASSERT_ALMOST_EQUAL`**（`TestTupleStableSort::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_values`, `d_values`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_sort.cu#L65)

<a id="api-35b83bd3141d2"></a> **`ASSERT_ALMOST_EQUAL`**（`TestTupleTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_t1`, `d_t1`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_transform.cu#L51)

<a id="api-0979e8451c7ac"></a> **`ASSERT_ALMOST_EQUAL`**（`TestTupleTransform::operator()`）。按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例。实参 `h_t2`, `d_t2`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_transform.cu#L52)

<a id="api-139bd850da141"></a> **`ASSERT_EQUAL`**（`::TestAllocatorTraitsRebindCpp11`）。用测试框架比较两个值相等。实参 `(::cuda::std::is_same< typename cuda::std::allocator_traits<thrust::device_malloc_allocator<int>>::template rebind_alloc<float>, thrust::device_malloc_allocator<float>>::value)`, `true`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/allocator.cu#L203)

<a id="api-e2e5fb4b83da3"></a> **`ASSERT_EQUAL`**（`::test_pp_arity`）。用测试框架比较两个值相等。实参 `THRUST_PP_ARITY( 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55 )`, `56`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L625)

<a id="api-8bdf3fbb1d5aa"></a> **`ASSERT_EQUAL`**（`::test_pp_arity`）。用测试框架比较两个值相等。实参 `THRUST_PP_ARITY( 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56 )`, `57`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L632)

<a id="api-36f1eceb50bdb"></a> **`ASSERT_EQUAL`**（`::test_pp_arity`）。用测试框架比较两个值相等。实参 `THRUST_PP_ARITY( 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57 )`, `58`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L639)

<a id="api-634c939093198"></a> **`ASSERT_EQUAL`**（`::test_pp_arity`）。用测试框架比较两个值相等。实参 `THRUST_PP_ARITY( 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58 )`, `59`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L646)

<a id="api-0667ba1266ae2"></a> **`ASSERT_EQUAL`**（`::test_pp_arity`）。用测试框架比较两个值相等。实参 `THRUST_PP_ARITY( 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59 )`, `60`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L653)

<a id="api-2a1f053b7f27a"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::CopyInvalidatesIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `*i_next`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L288)

<a id="api-f65cedc2cffdd"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::CopyInvalidatesIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `*i`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L294)

<a id="api-264d245756297"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::CopyInvalidatesIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C2.erase(i)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L292)

<a id="api-18a39a0350874"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::CopyInvalidatesIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C2.erase_after(i)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L286)

<a id="api-93998aca6b4d3"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::DecrementBegin`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `--ci`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L231)

<a id="api-e3576cd92ed42"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::DecrementBegin`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `--i`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L229)

<a id="api-00f3bf180d586"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::DecrementBegin`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `ci--`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L232)

<a id="api-a53cde3aa1c2f"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::DecrementBegin`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `i--`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L230)

<a id="api-80549b3640000"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::DerefEndIterator`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `*ci`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L266)

<a id="api-b1d45eb8c3435"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::DerefEndIterator`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `*i`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L265)

<a id="api-6017061b1670d"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::DerefEndIterator`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `ci.operator->()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L270)

<a id="api-91480ad4ddb42"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::DerefEndIterator`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `i.operator->()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L269)

<a id="api-ff526237742bd"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::EraseIter`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C1.erase(it1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L331)

<a id="api-bb946df59839b"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::EraseIter`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C1.erase(it1_next)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L329)

<a id="api-bbecc51108144"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::EraseIter`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C2.erase(C2.end())`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L327)

<a id="api-b3ee551ff4491"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::EraseIter`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C2.erase(it1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L326)

<a id="api-b5e27b11cb2fe"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::EraseIterIter`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C2.erase(it1, it1_next)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L345)

<a id="api-eb3398372291e"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::EraseIterIter`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C2.erase(it1, it2_next)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L346)

<a id="api-5029cf85ed530"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::EraseIterIter`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C2.erase(it2, it1_next)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L347)

<a id="api-d813c9df7e95e"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::IncrementEnd`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `++ci`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L246)

<a id="api-655bf8f1abd63"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::IncrementEnd`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `++i`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L244)

<a id="api-b8a2dd3ff59ee"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::IncrementEnd`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `ci++`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L247)

<a id="api-6c9fe36bffd1e"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::IncrementEnd`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `i++`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L245)

<a id="api-fd1c139172a5e"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::MoveInvalidatesIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `*i`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L314)

<a id="api-d5db0bbc37042"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::MoveInvalidatesIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C1.erase(i)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L312)

<a id="api-97433301f1b27"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::MoveInvalidatesIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C1.erase_after(i)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L307)

<a id="api-ad244438e5b87"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::SwapInvalidatesIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C1.erase(it1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L360)

<a id="api-048af0fda0f0f"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::SwapInvalidatesIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C1.erase(it1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L370)

<a id="api-02cfef473275f"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::SwapInvalidatesIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `C1.erase(it2)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L363)

<a id="api-ac5b8a68935d9"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::SwapNonEqualAllocators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `swap(C1, C2)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L380)

<a id="api-0411ebc68f77c"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::TestNullIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `*it`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L208)

<a id="api-27ccc0d7c567a"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::TestNullIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `++it`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L206)

<a id="api-a5094f72ce6f0"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::TestNullIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `--it`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L215)

<a id="api-d4f7816197a86"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::TestNullIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `it++`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L207)

<a id="api-0350a848e530c"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::TestNullIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `it--`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L216)

<a id="api-e8cef4635490a"></a> **`EXPECT_DEATH`**（`BasicContainerChecks::TestNullIterators`）。要求该路径以预期失败退出，并比较测试设定的失败形式。实参 `it.operator->()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L211)

<a id="api-f8b7de1928bcc"></a> **`_CCCL_ASSERT`**（`shuffle_iterator::operator[]`）。在断言启用情况下检查传入布尔条件。实参 `static_cast<value_type>(static_cast<difference_type>(__current_) + __n) < static_cast<value_type>(__bijection_.size())`, `"shuffle_iterator::operator*: Trying to subscript a shuffle_iterator past the end!"`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__iterator/shuffle_iterator.h#L144)

<a id="api-e5d5968c71e6c"></a> **`__memcpy_async_check_pre`**。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `__destination`, `__source`, `__size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L110)

<a id="api-a8f5c20c49969"></a> **`__memcpy_async_check_pre`**（`::__memcpy_async_check_pre`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `reinterpret_cast<char*>(__dst)`, `reinterpret_cast<const char*>(__src)`, `__size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/check_preconditions.h#L72)

<a id="api-1a9378484caaf"></a> **`__memcpy_async_check_pre`**（`::async_contract_fulfillment memcpy_async`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `__destination`, `__source`, `__size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L118)

<a id="api-6d02229e2221a"></a> **`__memcpy_async_check_pre`**（`::async_contract_fulfillment memcpy_async`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `__destination`, `__source`, `__size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L130)

<a id="api-87cfe2a45259e"></a> **`__memcpy_async_check_pre`**（`::async_contract_fulfillment memcpy_async`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `__destination`, `__source`, `__size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L142)

<a id="api-926d094d9067d"></a> **`__memcpy_async_check_pre`**（`::async_contract_fulfillment memcpy_async`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `__destination`, `__source`, `__size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L155)

<a id="api-8cc87983dc8ff"></a> **`__memcpy_async_check_pre`**（`::async_contract_fulfillment memcpy_async`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `__destination`, `__source`, `__size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L164)

<a id="api-730faed77c0c7"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `(void*) (a_buff + n - 1)`, `a`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L134)

<a id="api-8bd0f524c9a7f"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `(void*) (a_buff + n)`, `a`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L132)

<a id="api-1e6cc30f3749b"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a + n - 1`, `a`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L76)

<a id="api-da61edfb3e1fb"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a + n`, `a`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L74)

<a id="api-a9486763fd973"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `a`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L72)

<a id="api-7300498be81ca"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `a`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L130)

<a id="api-3646c79e0895f"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L47)

<a id="api-60cd06e3c432e"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L56)

<a id="api-d29de0011353a"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L65)

<a id="api-2350a627f6ede"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L105)

<a id="api-56b339f6118c3"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L114)

<a id="api-61d0dbaefbd5d"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L123)

<a id="api-a008ca5abd679"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b_missaligned`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L38)

<a id="api-6f40327a86ad8"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b_missaligned`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L96)

[返回cccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
