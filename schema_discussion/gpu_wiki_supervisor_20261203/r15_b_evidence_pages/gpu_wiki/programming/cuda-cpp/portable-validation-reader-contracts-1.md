# PORTABLE · 调用与编译的必要条件（1）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-028339a73ffa16"></a> `!(Shape::kContiguous % ThreadAccessShape::kContiguous)`。该模板的必要谓词：`Shape::kContiguous` 可被 `ThreadAccessShape::kContiguous` 整除。 [pitch_linear_thread_map.h 第 813 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L813)

<a id="read-01cd16bb7ae4b5"></a> `!(Shape::kContiguous % ThreadAccessShape::kContiguous)`。该模板的必要谓词：`Shape::kContiguous` 可被 `ThreadAccessShape::kContiguous` 整除。 [pitch_linear_thread_map.h 第 813 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L813)

<a id="read-8b587516b6802f"></a> `!(Shape::kContiguous % ThreadAccessShape::kContiguous)`。该模板的必要谓词：`Shape::kContiguous` 可被 `ThreadAccessShape::kContiguous` 整除。 [pitch_linear_thread_map.h 第 813 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L813)

<a id="read-b7e390699afb00"></a> `!(Shape::kContiguous % ThreadAccessShape::kContiguous)`。该模板的必要谓词：`Shape::kContiguous` 可被 `ThreadAccessShape::kContiguous` 整除。 [pitch_linear_thread_map.h 第 813 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L813)

<a id="read-51541c3457a7b5"></a> `!(Shape::kContiguous % kElementsPerAccess)`。该模板的必要谓词：`Shape::kContiguous` 可被 `kElementsPerAccess` 整除。 [pitch_linear_thread_map.h 第 89 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L89)

<a id="read-c0f3c95f95fab5"></a> `!(Shape::kContiguous % kElementsPerAccess)`。该模板的必要谓词：`Shape::kContiguous` 可被 `kElementsPerAccess` 整除。 [pitch_linear_thread_map.h 第 89 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L89)

<a id="read-9d0b7585b8b87b"></a> `!(Shape::kContiguous % kElementsPerAccess)`。该模板的必要谓词：`Shape::kContiguous` 可被 `kElementsPerAccess` 整除。 [pitch_linear_thread_map.h 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L89)

<a id="read-036487d187b43b"></a> `!(Shape::kContiguous % kElementsPerAccess)`。该模板的必要谓词：`Shape::kContiguous` 可被 `kElementsPerAccess` 整除。 [pitch_linear_thread_map.h 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L89)

<a id="read-42662f51d33371"></a> `!(ThreadAccessShape::kContiguous % 4)`。该模板的必要谓词：`ThreadAccessShape::kContiguous` 可被 `4` 整除。 [pitch_linear_thread_map.h 第 811 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L811)

<a id="read-f4d96c4fa87d2f"></a> `!(ThreadAccessShape::kContiguous % 4)`。该模板的必要谓词：`ThreadAccessShape::kContiguous` 可被 `4` 整除。 [pitch_linear_thread_map.h 第 811 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L811)

<a id="read-bcd45b84c45f07"></a> `!(ThreadAccessShape::kContiguous % 4)`。该模板的必要谓词：`ThreadAccessShape::kContiguous` 可被 `4` 整除。 [pitch_linear_thread_map.h 第 811 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L811)

<a id="read-e8cd58a6796f27"></a> `!(ThreadAccessShape::kContiguous % 4)`。该模板的必要谓词：`ThreadAccessShape::kContiguous` 可被 `4` 整除。 [pitch_linear_thread_map.h 第 811 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L811)

<a id="read-96a5fdc6e63c4b"></a> `!(WarpShape::kM % MmaSimtPolicy::WarpShape::kRow)`。该模板的必要谓词：`WarpShape::kM` 可被 `MmaSimtPolicy::WarpShape::kRow` 整除。 [simt_policy.h 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/simt_policy.h#L72)

<a id="read-5247466eb43687"></a> `!(WarpShape::kM % MmaSimtPolicy::WarpShape::kRow)`。该模板的必要谓词：`WarpShape::kM` 可被 `MmaSimtPolicy::WarpShape::kRow` 整除。 [simt_policy.h 第 72 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/simt_policy.h#L72)

<a id="read-1154df7e8620a6"></a> `!(WarpShape::kM % MmaSimtPolicy::WarpShape::kRow)`。该模板的必要谓词：`WarpShape::kM` 可被 `MmaSimtPolicy::WarpShape::kRow` 整除。 [simt_policy.h 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/simt_policy.h#L72)

<a id="read-b0e7eb97668d4e"></a> `!(WarpShape::kN % MmaSimtPolicy::WarpShape::kColumn)`。该模板的必要谓词：`WarpShape::kN` 可被 `MmaSimtPolicy::WarpShape::kColumn` 整除。 [simt_policy.h 第 73 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/simt_policy.h#L73)

<a id="read-b0f48f10ec4db0"></a> `!(WarpShape::kN % MmaSimtPolicy::WarpShape::kColumn)`。该模板的必要谓词：`WarpShape::kN` 可被 `MmaSimtPolicy::WarpShape::kColumn` 整除。 [simt_policy.h 第 73 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/simt_policy.h#L73)

<a id="read-2582807a6e5792"></a> `!(WarpShape::kN % MmaSimtPolicy::WarpShape::kColumn)`。该模板的必要谓词：`WarpShape::kN` 可被 `MmaSimtPolicy::WarpShape::kColumn` 整除。 [simt_policy.h 第 73 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/simt_policy.h#L73)

<a id="read-b66433800fa849"></a> `!(_CCCL_TYPEID_CONSTEXPR(int) != _CCCL_TYPEID_CONSTEXPR(int))`。该模板的必要谓词：`!(_CCCL_TYPEID_CONSTEXPR(int)` 必须不同于 `_CCCL_TYPEID_CONSTEXPR(int))`。 [typeid.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/typeid/typeid.pass.cpp#L50)

<a id="read-320e18aa384f84"></a> `!(_CCCL_TYPEID_CONSTEXPR(int) == _CCCL_TYPEID_CONSTEXPR(float))`。该模板的必要谓词：`!(_CCCL_TYPEID_CONSTEXPR(int)` 必须等于 `_CCCL_TYPEID_CONSTEXPR(float))`。 [typeid.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/typeid/typeid.pass.cpp#L52)

<a id="read-994a6c7150ba76"></a> `!(kElementCount % TransposeShape::kCount)`。该模板的必要谓词：`kElementCount` 可被 `TransposeShape::kCount` 整除。 [transpose.h 第 58 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/thread/transpose.h#L58)

<a id="read-e29b2604039e3f"></a> `!(kElementCount % TransposeShape::kCount)`。该模板的必要谓词：`kElementCount` 可被 `TransposeShape::kCount` 整除。 [transpose.h 第 58 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/thread/transpose.h#L58)

<a id="read-8626fef891a837"></a> `!(kElementCount % TransposeShape::kCount)`。该模板的必要谓词：`kElementCount` 可被 `TransposeShape::kCount` 整除。 [transpose.h 第 58 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/thread/transpose.h#L58)

<a id="read-daf678da747f09"></a> `!(kElementsPerAccess % 4)`。该模板的必要谓词：`kElementsPerAccess` 可被 `4` 整除。 [pitch_linear_thread_map.h 第 806 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L806)

<a id="read-294f621536638c"></a> `!(kElementsPerAccess % 4)`。该模板的必要谓词：`kElementsPerAccess` 可被 `4` 整除。 [pitch_linear_thread_map.h 第 806 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L806)

<a id="read-706cd36cadf018"></a> `!(kElementsPerAccess % 4)`。该模板的必要谓词：`kElementsPerAccess` 可被 `4` 整除。 [pitch_linear_thread_map.h 第 806 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L806)

<a id="read-5db92aac13cf9a"></a> `!(kElementsPerAccess % 4)`。该模板的必要谓词：`kElementsPerAccess` 可被 `4` 整除。 [pitch_linear_thread_map.h 第 806 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L806)

<a id="read-9d2e631dffd22c"></a> `!(p1 <= p2)`。该模板的必要谓词：`!(p1` 最大为 `p2)`。 [comparison.pass.cpp 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/pairs/pairs.spec/comparison.pass.cpp#L91)

<a id="read-934dcb12588729"></a> `!(p1 == p2)`。该模板的必要谓词：`!(p1` 必须等于 `p2)`。 [comparison.pass.cpp 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/pairs/pairs.spec/comparison.pass.cpp#L88)

<a id="read-a959328f1abb45"></a> `!(t1 == t2)`。该模板的必要谓词：`!(t1` 必须等于 `t2)`。 [eq.pass.cpp 第 151 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.rel/eq.pass.cpp#L151)

<a id="read-4a645855b3adc5"></a> `!(t1 >= t2)`。该模板的必要谓词：`!(t1` 最小为 `t2)`。 [lt.pass.cpp 第 220 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.rel/lt.pass.cpp#L220)

<a id="read-1f9f4d3c39c2fe"></a> `!cuda::std::is_same<cuda::std::byte, char>::value`。该模板的必要谓词：`cuda::std::byte`、`char` 必须不满足“类型相同”。 [byte.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.types/byte.pass.cpp#L24)

<a id="read-85c72f6949e78c"></a> `!cuda::std::is_same<cuda::std::byte, signed char>::value`。该模板的必要谓词：`cuda::std::byte`、`signed char` 必须不满足“类型相同”。 [byte.pass.cpp 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.types/byte.pass.cpp#L25)

<a id="read-3f1606df77d2b1"></a> `!cuda::std::is_same<cuda::std::byte, unsigned char>::value`。该模板的必要谓词：`cuda::std::byte`、`unsigned char` 必须不满足“类型相同”。 [byte.pass.cpp 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/language.support/support.types/byte.pass.cpp#L26)

<a id="read-3a7c5e6413d936"></a> `!is_same_v<_T1, _T1>`。该模板的必要谓词：`_T1`、`_T1` 必须不满足“类型相同”。 [get.h 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__tuple_dir/get.h#L86)

<a id="read-c10ba115e5321b"></a> `!is_same_v<_Up, in_place_t>`。该模板的必要谓词：`_Up`、`in_place_t` 必须不满足“类型相同”。 [optional.h 第 487 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__optional/optional.h#L487)

<a id="read-b78f3fbf392ac8"></a> `!is_same_v<_Up, nullopt_t>`。该模板的必要谓词：`_Up`、`nullopt_t` 必须不满足“类型相同”。 [optional.h 第 488 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__optional/optional.h#L488)

<a id="read-1f39d1477d7854"></a> `!is_same_v<void, remove_cv_t<_Tp>>`。该模板的必要谓词：`void`、`remove_cv_t<_Tp>` 必须不满足“类型相同”。 [launder.h 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__new/launder.h#L41)

<a id="read-fb833d435a58f5"></a> `!std::is_same<First, First>::value`。该模板的必要谓词：`First`、`First` 必须不满足“类型相同”。 [uses_alloc_types.h 第 344 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/uses_alloc_types.h#L344)

<a id="read-57a45c0ecbe716"></a> `&_CCCL_TYPEID_CONSTEXPR(int) != &_CCCL_TYPEID_CONSTEXPR(float)`。该模板的必要谓词：`&_CCCL_TYPEID_CONSTEXPR(int)` 必须不同于 `&_CCCL_TYPEID_CONSTEXPR(float)`。 [typeid.pass.cpp 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/typeid/typeid.pass.cpp#L57)

<a id="read-c079af6f2a1b9c"></a> `&_CCCL_TYPEID_CONSTEXPR(int) == &_CCCL_TYPEID_CONSTEXPR(int)`。该模板的必要谓词：`&_CCCL_TYPEID_CONSTEXPR(int)` 必须等于 `&_CCCL_TYPEID_CONSTEXPR(int)`。 [typeid.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/utility/typeid/typeid.pass.cpp#L56)

<a id="read-9e952b0847d835"></a> `(!cuda::std::is_base_of<cuda::std::input_iterator_tag, cuda::std::output_iterator_tag>::value)`。该模板的必要谓词：`cuda::std::input_iterator_tag`、`cuda::std::output_iterator_tag` 必须不满足“为后者的基类”。 [output_iterator_tag.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/std.iterator.tags/output_iterator_tag.pass.cpp#L23)

<a id="read-bd6e1fe0caea0a"></a> `(!cuda::std::is_base_of<cuda::std::output_iterator_tag, cuda::std::forward_iterator_tag>::value)`。该模板的必要谓词：`cuda::std::output_iterator_tag`、`cuda::std::forward_iterator_tag` 必须不满足“为后者的基类”。 [forward_iterator_tag.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/std.iterator.tags/forward_iterator_tag.pass.cpp#L24)

<a id="read-16da4a6e934095"></a> `(!cuda::std::is_base_of<cuda::std::output_iterator_tag, cuda::std::input_iterator_tag>::value)`。该模板的必要谓词：`cuda::std::output_iterator_tag`、`cuda::std::input_iterator_tag` 必须不满足“为后者的基类”。 [input_iterator_tag.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/std.iterator.tags/input_iterator_tag.pass.cpp#L23)

<a id="read-768389943ccd2d"></a> `(!is_same_v<remove_cv_t<_Tp>, bool>)`。该模板的必要谓词：`remove_cv_t<_Tp>`、`bool` 必须不满足“类型相同”。 [gcd_lcm.h 第 48 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__numeric/gcd_lcm.h#L48)

<a id="read-b2e9a7edf05d8b"></a> `(!is_same_v<remove_cv_t<_Up>, bool>)`。该模板的必要谓词：`remove_cv_t<_Up>`、`bool` 必须不满足“类型相同”。 [gcd_lcm.h 第 49 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__numeric/gcd_lcm.h#L49)

<a id="read-2d730c7fa5e0cc"></a> `(2 / last).month() == February`。该模板的必要谓词：`(2 / last).month()` 必须等于 `February`。 [month_day_last.pass.cpp 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/month_day_last.pass.cpp#L87)

<a id="read-745bb95365849d"></a> `(2018 / Feb1stTues).month() == February`。该模板的必要谓词：`(2018 / Feb1stTues).month()` 必须等于 `February`。 [year_month_weekday.pass.cpp 第 130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday.pass.cpp#L130)

<a id="read-7a1ac7e7ee2701"></a> `(2018 / Feb1stTues).weekday() == Tuesday`。该模板的必要谓词：`(2018 / Feb1stTues).weekday()` 必须等于 `Tuesday`。 [year_month_weekday.pass.cpp 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday.pass.cpp#L131)

<a id="read-fc290a97b603a5"></a> `(2018 / Feb1stTues).year() == year{2018}`。该模板的必要谓词：`(2018 / Feb1stTues).year()` 必须等于 `year{2018}`。 [year_month_weekday.pass.cpp 第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday.pass.cpp#L129)

<a id="read-e82cd63c67ab00"></a> `(2018 / FebLastTues).month() == February`。该模板的必要谓词：`(2018 / FebLastTues).month()` 必须等于 `February`。 [year_month_weekday_last.pass.cpp 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L127)

<a id="read-2211986b142a47"></a> `(2018 / FebLastTues).weekday() == Tuesday`。该模板的必要谓词：`(2018 / FebLastTues).weekday()` 必须等于 `Tuesday`。 [year_month_weekday_last.pass.cpp 第 128 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L128)

<a id="read-1aa2cb842300a3"></a> `(2018 / FebLastTues).year() == year{2018}`。该模板的必要谓词：`(2018 / FebLastTues).year()` 必须等于 `year{2018}`。 [year_month_weekday_last.pass.cpp 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L126)

<a id="read-871c19854b76c3"></a> `(2018 / month_day_last{February}).month() == February`。该模板的必要谓词：`(2018 / month_day_last{February}).month()` 必须等于 `February`。 [year_month_day_last.pass.cpp 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day_last.pass.cpp#L106)

<a id="read-5739b1c8144fe8"></a> `(2018 / month_day_last{February}).year() == year{2018}`。该模板的必要谓词：`(2018 / month_day_last{February}).year()` 必须等于 `year{2018}`。 [year_month_day_last.pass.cpp 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day_last.pass.cpp#L107)

<a id="read-5ea3f509c10204"></a> `(2018 / month_day{February, day{2}}).day() == day{2}`。该模板的必要谓词：`(2018 / month_day{February, day{2}}).day()` 必须等于 `day{2}`。 [year_month_day.pass.cpp 第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L175)

<a id="read-89611538ffc275"></a> `(2018 / month_day{February, day{2}}).month() == February`。该模板的必要谓词：`(2018 / month_day{February, day{2}}).month()` 必须等于 `February`。 [year_month_day.pass.cpp 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L174)

<a id="read-ed1d571814cc1c"></a> `(Feb2018 / 2).day() == day{2}`。该模板的必要谓词：`(Feb2018 / 2).day()` 必须等于 `day{2}`。 [year_month_day.pass.cpp 第 86 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L86)

<a id="read-2b4e9bc3672629"></a> `(Feb2018 / 2).month() == February`。该模板的必要谓词：`(Feb2018 / 2).month()` 必须等于 `February`。 [year_month_day.pass.cpp 第 85 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L85)

<a id="read-3f41261af35093"></a> `(Feb2018 / day{2}).day() == day{2}`。该模板的必要谓词：`(Feb2018 / day{2}).day()` 必须等于 `day{2}`。 [year_month_day.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L60)

<a id="read-ff6d8d4e74280d"></a> `(Feb2018 / day{2}).month() == February`。该模板的必要谓词：`(Feb2018 / day{2}).month()` 必须等于 `February`。 [year_month_day.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day.pass.cpp#L59)

<a id="read-352677eabe8998"></a> `(Feb2018 / last).month() == February`。该模板的必要谓词：`(Feb2018 / last).month()` 必须等于 `February`。 [year_month_day_last.pass.cpp 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day_last.pass.cpp#L57)

<a id="read-4d3e1755943455"></a> `(Feb2018 / last).year() == year{2018}`。该模板的必要谓词：`(Feb2018 / last).year()` 必须等于 `year{2018}`。 [year_month_day_last.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_day_last.pass.cpp#L56)

<a id="read-0a2cef99b7071c"></a> `(Feb2018 / weekday_indexed{Tuesday, 2}).month() == February`。该模板的必要谓词：`(Feb2018 / weekday_indexed{Tuesday, 2}).month()` 必须等于 `February`。 [year_month_weekday.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday.pass.cpp#L60)

<a id="read-4b06bf7bdf6a9b"></a> `(Feb2018 / weekday_indexed{Tuesday, 2}).weekday() == Tuesday`。该模板的必要谓词：`(Feb2018 / weekday_indexed{Tuesday, 2}).weekday()` 必须等于 `Tuesday`。 [year_month_weekday.pass.cpp 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday.pass.cpp#L61)

<a id="read-fb849f2a016cfd"></a> `(Feb2018 / weekday_indexed{Tuesday, 2}).year() == year{2018}`。该模板的必要谓词：`(Feb2018 / weekday_indexed{Tuesday, 2}).year()` 必须等于 `year{2018}`。 [year_month_weekday.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday.pass.cpp#L59)

<a id="read-d8125030241b45"></a> `(Feb2018 / weekday_last{Tuesday}).month() == February`。该模板的必要谓词：`(Feb2018 / weekday_last{Tuesday}).month()` 必须等于 `February`。 [year_month_weekday_last.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L59)

<a id="read-2b77463d01b39f"></a> `(Feb2018 / weekday_last{Tuesday}).weekday() == Tuesday`。该模板的必要谓词：`(Feb2018 / weekday_last{Tuesday}).weekday()` 必须等于 `Tuesday`。 [year_month_weekday_last.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L60)

<a id="read-fecd5a30c6e3bb"></a> `(Feb2018 / weekday_last{Tuesday}).year() == year{2018}`。该模板的必要谓词：`(Feb2018 / weekday_last{Tuesday}).year()` 必须等于 `year{2018}`。 [year_month_weekday_last.pass.cpp 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L58)

<a id="read-5ef76e91d85a12"></a> `(FebLastTues / 2018).month() == February`。该模板的必要谓词：`(FebLastTues / 2018).month()` 必须等于 `February`。 [year_month_weekday_last.pass.cpp 第 130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L130)

<a id="read-5a5da9b8580eb4"></a> `(FebLastTues / 2018).weekday() == Tuesday`。该模板的必要谓词：`(FebLastTues / 2018).weekday()` 必须等于 `Tuesday`。 [year_month_weekday_last.pass.cpp 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L131)

<a id="read-215c671482fb45"></a> `(FebLastTues / 2018).year() == year{2018}`。该模板的必要谓词：`(FebLastTues / 2018).year()` 必须等于 `year{2018}`。 [year_month_weekday_last.pass.cpp 第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L129)

<a id="read-376bbd2adf8980"></a> `(FebLastTues / year{2018}).month() == February`。该模板的必要谓词：`(FebLastTues / year{2018}).month()` 必须等于 `February`。 [year_month_weekday_last.pass.cpp 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L92)

<a id="read-544e2b8d067d83"></a> `(FebLastTues / year{2018}).weekday() == Tuesday`。该模板的必要谓词：`(FebLastTues / year{2018}).weekday()` 必须等于 `Tuesday`。 [year_month_weekday_last.pass.cpp 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L93)

<a id="read-a11f14601dcc5e"></a> `(FebLastTues / year{2018}).year() == year{2018}`。该模板的必要谓词：`(FebLastTues / year{2018}).year()` 必须等于 `year{2018}`。 [year_month_weekday_last.pass.cpp 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/year_month_weekday_last.pass.cpp#L91)

<a id="read-a1c48555452e43"></a> `(February / last).month() == February`。该模板的必要谓词：`(February / last).month()` 必须等于 `February`。 [month_day_last.pass.cpp 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/month_day_last.pass.cpp#L67)

<a id="read-4edb72d720fab4"></a> `(_5() == 5)`。该模板的必要谓词：`_5()` 必须等于 `5`。 [integral_constant.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/integral_constant.pass.cpp#L24)

<a id="read-3dc084e6458487"></a> `(_f() == false)`。该模板的必要谓词：`_f()` 必须等于 `false`。 [bool_constant.pass.cpp 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/bool_constant.pass.cpp#L30)

<a id="read-30719fedabecbf"></a> `(_t() == true)`。该模板的必要谓词：`_t()` 必须等于 `true`。 [bool_constant.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/meta/meta.help/bool_constant.pass.cpp#L24)

<a id="read-ece8164336a0e3"></a> `(cc < 90 or cc in [120, 121]) and (not (kernel_auto and epilogue_auto and tile_scheduler_default))`。当 （（`cc` 小于 `90`） 或 （`cc` 属于 `[120, 121]`）） 且 （以下条件不成立（（`kernel_auto`） 且 （`epilogue_auto`） 且 （`tile_scheduler_default`））） 成立时，转到局部返回分支。 [check.py 第 207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/check.py#L207)

<a id="read-34aa22a76ecc11"></a> `(cc < 90 or cc in [120, 121]) and (not (kernel_auto and epilogue_auto and tile_scheduler_default))`。当 （（`cc` 小于 `90`） 或 （`cc` 属于 `[120, 121]`）） 且 （以下条件不成立（（`kernel_auto`） 且 （`epilogue_auto`） 且 （`tile_scheduler_default`））） 成立时，转到局部返回分支。 [check.py 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/check.py#L207)

<a id="read-06502dc1b318ce"></a> `(cuda::std::is_base_of<cuda::std::input_iterator_tag, cuda::std::forward_iterator_tag>::value)`。该模板的必要谓词：`cuda::std::input_iterator_tag`、`cuda::std::forward_iterator_tag` 必须满足“为后者的基类”。 [forward_iterator_tag.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.primitives/std.iterator.tags/forward_iterator_tag.pass.cpp#L23)

<a id="read-46f9dcf219d975"></a> `(cuda::std::is_base_of<cuda::std::true_type, cuda::std::uses_allocator<T, A>>::value)`。该模板的必要谓词：`cuda::std::true_type`、`cuda::std::uses_allocator<T, A>` 必须满足“为后者的基类”。 [uses_allocator.pass.cpp 第 28 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/tuple/tuple.tuple/tuple.traits/uses_allocator.pass.cpp#L28)

<a id="read-6eb3a46d8eec74"></a> `(cuda::std::is_same<I1::char_type, char>::value)`。该模板的必要谓词：`I1::char_type`、`char` 必须满足“类型相同”。 [types.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L44)

<a id="read-d214235c13d5f2"></a> `(cuda::std::is_same<I1::char_type, char>::value)`。该模板的必要谓词：`I1::char_type`、`char` 必须满足“类型相同”。 [types.pass.cpp 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostreambuf.iterator/types.pass.cpp#L39)

<a id="read-c1c456aeec16c7"></a> `(cuda::std::is_same<I1::char_type, char>::value)`。该模板的必要谓词：`I1::char_type`、`char` 必须满足“类型相同”。 [types.pass.cpp 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L52)

<a id="read-0888c179e03a08"></a> `(cuda::std::is_same<I1::char_type, char>::value)`。该模板的必要谓词：`I1::char_type`、`char` 必须满足“类型相同”。 [types.pass.cpp 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L41)

<a id="read-6cdeb137e77ec7"></a> `(cuda::std::is_same<I1::difference_type, cuda::std::char_traits<char>::off_type>::value)`。该模板的必要谓词：`I1::difference_type`、`cuda::std::char_traits<char>::off_type` 必须满足“类型相同”。 [types.pass.cpp 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istreambuf.iterator/types.pass.cpp#L41)

<a id="read-d8e977176e71ee"></a> `(cuda::std::is_same<I1::difference_type, cuda::std::ptrdiff_t>::value)`。该模板的必要谓词：`I1::difference_type`、`cuda::std::ptrdiff_t` 必须满足“类型相同”。 [types.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/istream.iterator/types.pass.cpp#L49)

<a id="read-454126fff8103d"></a> `(cuda::std::is_same<I1::difference_type, ptrdiff_t>::value)`。该模板的必要谓词：`I1::difference_type`、`ptrdiff_t` 必须满足“类型相同”。 [types.pass.cpp 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/stream.iterators/ostream.iterator/types.pass.cpp#L35)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
