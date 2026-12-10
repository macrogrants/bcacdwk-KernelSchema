# PORTABLE gemm · 复合类型与条件选择（3）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-5a8880a6c37b2de"></a> `NumericArrayConverter<cutlass::half_t, cutlass::float_e2m1_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 4452 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4452)

<a id="pred-89637473f5e1313"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 5491 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5491)

<a id="pred-951d81521d08351"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 5607 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5607)

<a id="pred-9a299c96d14c8b2"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 3006 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3006)

<a id="pred-0e75d8e9822964e"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 5767 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5767)

<a id="pred-1c22e48daec567d"></a> `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 5883 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5883)

<a id="pred-c8b377f0fc701a5"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 5629 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5629)

<a id="pred-588816c5577ed31"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 5745 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5745)

<a id="pred-1beb6ed90470b1b"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 5910 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5910)

<a id="pred-2ac7d1190bc8c9e"></a> `NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 6026 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6026)

<a id="pred-d047c799444cc84"></a> `NumericArrayConverter<float, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 2767 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2767)

<a id="pred-dbceff8520f686f"></a> `NumericArrayConverter<float, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 5232 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5232)

<a id="pred-b39841a3f6170fd"></a> `NumericArrayConverter<float, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 5348 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5348)

<a id="pred-c03e2794f9e140b"></a> `NumericArrayFP32ToIntConverter`。此特化执行编译期谓词 `cutlass::platform::numeric_limits<T>::is_integer`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 4035 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4035)

<a id="pred-f38c5085b8642ff"></a> `NumericArrayFP32ToIntConverter`。此特化执行编译期谓词 `cutlass::platform::numeric_limits<T>::is_integer`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 4034 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4034)

<a id="pred-3cd5894d35e288d"></a> `SubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 325 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L325)

<a id="pred-45139c02b360c4b"></a> `SubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 362 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L362)

<a id="pred-63ed81073802290"></a> `TestbedGemvFp4SFDBase`。编译期类型判定 `sizeof_bits` 必须对 `ElementSFD` 成立。 [原特化第 170 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L170)

<a id="pred-dee25bac20f67cd"></a> `TiledMMA`。编译期类型判定 `is_tile` 必须对 `PermutationMNK` 成立。 [原特化第 216 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L216)

<a id="pred-016ce87280e7e28"></a> `VectorizedConverter::convert_helper`。取值须是 2 的幂；判定实参 `vector_width`。 [原特化第 2542 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2542)

<a id="pred-70a03bb674c6430"></a> `VectorizedConverter::convert_helper`。取值须是 2 的幂；判定实参 `vector_width`。 [原特化第 4337 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4337)

<a id="pred-450798a0e7d1303"></a> `VectorizedConverter::convert_helper`。取值须是 2 的幂；判定实参 `vector_width`。 [原特化第 4336 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4336)

<a id="pred-5761d0f454abdec"></a> `ZipLayout`。参数包中的元素按折叠运算逐项检查 `((Layouts::rank == rank) && ...)`。 [原特化第 113 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_zip.hpp#L113)

<a id="pred-a31811c00f5cb7c"></a> `ZipLayout`。参数包中的元素按折叠运算逐项检查 `(is_layout<Layouts>::value && ...)`。 [原特化第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_zip.hpp#L112)

<a id="pred-8104a71605a85a0"></a> `genericMoeGemmKernelLauncher::call`。（（`T`、`WeightType` 必须满足“类型相同”）或（`WeightType`、`uint8_t` 必须满足“类型相同”））或（`ENABLE_FP4` 必须为真）。 [原特化第 97 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L97)

<a id="pred-511718dfb6d731b"></a> `sparse_ptr`。排除以下情形（迭代器须采用所需的稀疏指针表示；实际模板参数 `Iterator`）。 [原特化第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_sparse.hpp#L110)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
