# PORTABLE attention · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-ca95e92d26caba9"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 1059 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L1059)

<a id="pred-933007d2b5d1a32"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 686 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L686)

<a id="pred-254d8008816e5a8"></a> `::DEFINE_FLASH_BACKWARD_KERNEL`。编译分支 defined(ARCH_SUPPORTS_FLASH) 生效时，排除以下情形（（`Is_causal` 必须为真）且（`Is_local` 必须为真））。 [原特化第 44 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L44)

<a id="pred-2167c8ff1a3db8f"></a> `::DEFINE_FLASH_FORWARD_KERNEL`。编译分支 defined(ARCH_SUPPORTS_FLASH) 生效时，排除以下情形（（`Is_causal` 必须为真）且（`Is_local` 必须为真））。 [原特化第 34 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L34)

<a id="pred-0150fa7751a8dae"></a> `::DEFINE_FLASH_FORWARD_KERNEL`。编译分支 defined(ARCH_SUPPORTS_FLASH) 生效时，排除以下情形（（`Is_causal` 必须为真）且（`Is_local` 必须为真））。 [原特化第 34 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L34)

<a id="pred-a269892dc97b7b6"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(c * Int<0>{})`。 [原特化第 46 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/constants.cpp#L46)

<a id="pred-93526975c545233"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(c * Int<0>{})`。 [原特化第 57 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/constants.cpp#L57)

<a id="pred-6687e9e8f2151ed"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `2*c_value, decltype(c * Int<2>{})`。 [原特化第 47 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/constants.cpp#L47)

<a id="pred-8f82cef8906fb5a"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `2*c_value, decltype(c * Int<2>{})`。 [原特化第 58 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/constants.cpp#L58)

<a id="pred-0f60e31b684ecbd"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `c_value, c_type`。 [原特化第 45 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/constants.cpp#L45)

<a id="pred-471dcd59151786a"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `c_value, c_type`。 [原特化第 56 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/constants.cpp#L56)

<a id="pred-0df630c19b8e3f5"></a> `SM90_ClusterLaunch / Kernel_3`。编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED) 生效时，排除以下情形（`decltype(&p1)`、`OverloadedOperatorAmpersand*` 必须满足“类型相同”）。 [原特化第 342 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cluster_launch/cluster_launch.cu#L342)

<a id="pred-5e25f55812ad3a0"></a> `::bit_width`。要求无符号整数；实际模板参数 `T`。 [原特化第 148 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/math.hpp#L148)

<a id="pred-e3a607c5f85fdfb"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1203 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1203)

<a id="pred-1c799b7681799d9"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1213 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/layout.hpp#L1213)

<a id="pred-889a4da558b497e"></a> `::conj_tester`。条件分支 (is_cuComplex) 生效时，（排除以下情形（编译期类型判定 `is_arithmetic` 必须对 `T` 成立））且（（编译期类型判定 `has_unqualified_conj` 必须对 `T` 成立）或（编译期类型判定 `has_cutlass_conj` 必须对 `T` 成立））。 [原特化第 385 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/complex.cu#L385)

<a id="pred-676b95f7b24277c"></a> `::copy`。排除以下情形（（`Clear_OOB_MN` 必须为真）且（排除以下情形（`Clear_OOB_K` 必须为真）））。 [原特化第 308 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L308)

<a id="pred-614d5dbbdacf7dd"></a> `::forward`。排除以下情形（编译期类型判定 `is_lvalue_reference` 必须对 `T` 成立）。 [原特化第 190 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/type_traits.hpp#L190)

<a id="pred-5b205cb8c038313"></a> `::log_2`。要求无符号整数；实际模板参数 `T`。 [原特化第 323 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/math.hpp#L323)

<a id="pred-ad215673e8e62db"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 560 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L560)

<a id="pred-4f797f015a116fe"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 575 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L575)

<a id="pred-be1f8e1ccccf89e"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Order, Coord`。 [原特化第 561 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L561)

<a id="pred-35ce2422188fec9"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Order, Shape`。 [原特化第 562 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L562)

<a id="pred-13f27406f4b27c8"></a> `::make_tensor`。参数包中的元素按折叠运算逐项检查 `(not has_dereference<Args>::value && ...)`。 [原特化第 400 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/tensor_impl.hpp#L400)

<a id="pred-de65e7840b1e0c0"></a> `::make_tensor`。参数包中的元素按折叠运算逐项检查 `(not has_dereference<Args>::value && ...)`。 [原特化第 412 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/tensor_impl.hpp#L412)

<a id="pred-04c12122ae5846d"></a> `::make_tensor`。编译期类型判定 `has_dereference` 必须对 `Iterator` 成立。 [原特化第 411 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/tensor_impl.hpp#L411)

<a id="pred-d786122a71ef7f2"></a> `::make_tensor`。迭代器须采用所需的稀疏指针表示；实际模板参数 `Iterator`。 [原特化第 142 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_flagged.hpp#L142)

<a id="pred-c211943e218f443"></a> `::operator""_c`。参数包中的元素按折叠运算逐项检查 `(('0' <= digits && digits <= '9') && ...)`。 [原特化第 521 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/integral_constant.hpp#L521)

<a id="pred-fcad3d8c2a9a3fa"></a> `::reorder_tensor`。（调用判定 `has_major_mode` 的结果须为真；判定实参 `stride<0>(LayoutDst{})`）与此项恰有一项成立：（调用判定 `has_major_mode` 的结果须为真；判定实参 `stride<1>(LayoutDst{})`）。 [原特化第 421 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L421)

<a id="pred-5d803462f6283c9"></a> `::vosplit_compute_pv`。编译分支 (__CUDA_ARCH__ < 800) 生效时，排除以下情形（编译期类型判定 `is_fp4_type` 必须对 `DTypeKV` 成立）。 [原特化第 2721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2721)

<a id="pred-42624ae83e64946"></a> `ClusterLauncher::checked_addressof`。编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED)，前项的 else 分支 生效时，（排除以下情形（编译期类型判定 `is_rvalue_reference` 必须对 `Arg` 成立））或（排除以下情形（编译期类型判定 `is_const` 必须对 `Arg` 成立））。 [原特化第 309 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/cluster_launch.hpp#L309)

<a id="pred-6039201d2d7070c"></a> `ConstSubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 116 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L116)

<a id="pred-6dd607070d29886"></a> `ForwardCoordIterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 533 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L533)

<a id="pred-da60bc5080cee35"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。排除以下情形（（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Cooperative` 必须满足“类型相同”）或（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Pingpong` 必须满足“类型相同”））。 [原特化第 81 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/dispatch_policy.hpp#L81)

<a id="pred-f9012710d1d467c"></a> `MakeTensor::operator()`。条件分支 (has_dereference<Arg0>::value)，前项的 else 分支 生效时，参数包中的元素按折叠运算逐项检查 `(is_static<Arg0>::value && ... && is_static<Args>::value)`。 [原特化第 370 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/tensor_impl.hpp#L370)

<a id="pred-2ead9a904408e0b"></a> `Mask::apply_mask`。排除以下情形（（`Causal_mask` 必须为真）且（`Is_local` 必须为真））。 [原特化第 134 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/mask.h#L134)

<a id="pred-7001d6aa780798b"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 6348 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6348)

<a id="pred-6fa8a3f51102806"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 6604 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6604)

<a id="pred-951990e4a8c123d"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 6482 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6482)

<a id="pred-6aeb5540a91a4a1"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 6728 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6728)

<a id="pred-5a8880a6c37b2de"></a> `NumericArrayConverter<cutlass::half_t, cutlass::float_e2m1_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 4452 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4452)

<a id="pred-951d81521d08351"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 5607 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5607)

<a id="pred-1c22e48daec567d"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 5883 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5883)

<a id="pred-588816c5577ed31"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 5745 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5745)

<a id="pred-2ac7d1190bc8c9e"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 6026 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6026)

<a id="pred-b39841a3f6170fd"></a> `NumericArrayConverter<float, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 5348 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5348)

<a id="pred-f38c5085b8642ff"></a> `NumericArrayFP32ToIntConverter`。此特化执行编译期谓词 `cutlass::platform::numeric_limits<T>::is_integer`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 4034 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4034)

<a id="pred-45139c02b360c4b"></a> `SubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 362 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L362)

<a id="pred-63ed81073802290"></a> `TestbedGemvFp4SFDBase`。编译期类型判定 `sizeof_bits` 必须对 `ElementSFD` 成立。 [原特化第 170 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/91_fp4_gemv/91_fp4_gemv.cu#L170)

<a id="pred-f887e2be02fe377"></a> `TllmGenFmhaRunnerParams::TllmGenFmhaRunnerParams`。编译期类型判定 `is_standard_layout` 必须对 `TllmGenFmhaRunnerParams` 成立。 [原特化第 378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaRunnerParams.h#L378)

<a id="pred-450798a0e7d1303"></a> `VectorizedConverter::convert_helper`。取值须是 2 的幂；判定实参 `vector_width`。 [原特化第 4336 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4336)

<a id="pred-5761d0f454abdec"></a> `ZipLayout`。参数包中的元素按折叠运算逐项检查 `((Layouts::rank == rank) && ...)`。 [原特化第 113 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/tensor_zip.hpp#L113)

<a id="pred-a31811c00f5cb7c"></a> `ZipLayout`。参数包中的元素按折叠运算逐项检查 `(is_layout<Layouts>::value && ...)`。 [原特化第 112 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/tensor_zip.hpp#L112)

<a id="pred-511718dfb6d731b"></a> `sparse_ptr`。排除以下情形（迭代器须采用所需的稀疏指针表示；实际模板参数 `Iterator`）。 [原特化第 110 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_sparse.hpp#L110)

[返回PORTABLE attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
