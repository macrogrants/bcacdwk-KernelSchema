# PORTABLE conv · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-d1160ce1273fd7df"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [cutlass@147f5673 第 6750 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6750)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, int8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-b6ccd08b1ec161c7"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 7794 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7794)

<a id="gate-ba7ddd572c21746e"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 7775 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7775)

<a id="gate-9a1859c265f58b28"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@147f5673 第 6844 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6844)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, uint8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-19826514d62194ec"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 7857 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7857)

<a id="gate-45abb83c01483806"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 7838 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7838)

<a id="gate-aded6814877afdbc"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@147f5673 第 6907 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6907)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::float_e2m1_t, N, Round>::PackedResultType packed_convert`

<a id="gate-0f50de9a9de5f757"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 5717 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5717)

<a id="gate-18a5288ae3219f16"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 5698 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5698)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-0190320a904cfcee"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 5258 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5258)

<a id="gate-280f4d78cfc623ed"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 5239 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5239)

<a id="gate-94034a60b5b5f39d"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@147f5673 第 4528 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4528)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-53c1abaef88e8ba3"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 5910 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5910)

<a id="gate-f68bb74a78b64a6f"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 5891 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5891)

<a id="gate-0a2671b261e0951c"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@147f5673 第 4984 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4984)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-caa934a35bdf8099"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 5351 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5351)

<a id="gate-7d27608686ba49cb"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 5332 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5332)

<a id="gate-8e65e1fe237a72e0"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@147f5673 第 4621 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4621)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-190f85c88850e8c2"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 6148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6148)

<a id="gate-737520d7c021a232"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 6129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6129)

<a id="gate-04ab41b72e3c8f93"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@147f5673 第 5198 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5198)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e5m2_t, cutlass::float_e2m1_t, N, Round>::PackedResultType packed_convert`

<a id="gate-e4b2a5379a454f3d"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 5814 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5814)

<a id="gate-e62f678104b45074"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 5795 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5795)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-0d525b328c86aa4a"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 5444 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5444)

<a id="gate-418b045efc243d8e"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 5425 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5425)

<a id="gate-df1fc97515936fcd"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@147f5673 第 4714 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4714)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-7413fc1f9359f099"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 6029 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6029)

<a id="gate-f99dd2ffd7b59c1a"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 6010 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6010)

<a id="gate-cddb740a7d3edcb6"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@147f5673 第 5091 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5091)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e5m2_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-707610c6ef086041"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 5537 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5537)

<a id="gate-8f88d1b3b77d4c3f"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 5518 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5518)

<a id="gate-8346bf091f7f4b1f"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@147f5673 第 4807 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4807)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-16b61b85925069ed"></a> `RegArray::kElements` 最大为 `8`。 [cutlass@e8ecfad7 第 6585 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6585)

<a id="gate-0ec56eab443082df"></a> `RegArray::kElements` 最大为 `8`。 [hpc-ops@383b07ad 第 6566 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6566)

<a id="gate-fab8a28c4dbfb0e7"></a> `RegArray::kElements` 最大为 `8`。 [cutlass@147f5673 第 5635 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5635)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-39d861414dea74c8"></a> `RegArray::kElements` 最大为 `4`。 [cutlass@e8ecfad7 第 6856 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6856)

<a id="gate-faa0df2554007da4"></a> `RegArray::kElements` 最大为 `4`。 [hpc-ops@383b07ad 第 6837 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6837)

<a id="gate-6cc72453a43af3f2"></a> `RegArray::kElements` 最大为 `4`。 [cutlass@147f5673 第 5906 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5906)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-933cec351a3ef4a3"></a> `RegArray::kElements` 最大为 `8`。 [cutlass@e8ecfad7 第 6723 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6723)

<a id="gate-3421ba7f494b5bc5"></a> `RegArray::kElements` 最大为 `8`。 [hpc-ops@383b07ad 第 6704 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6704)

<a id="gate-6a757f7b8a1c93cb"></a> `RegArray::kElements` 最大为 `8`。 [cutlass@147f5673 第 5773 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5773)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-49133f106bdc0ce7"></a> `RegArray::kElements` 最大为 `4`。 [cutlass@e8ecfad7 第 6996 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6996)

<a id="gate-ad2b2f3191b34319"></a> `RegArray::kElements` 最大为 `4`。 [hpc-ops@383b07ad 第 6977 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6977)

<a id="gate-6d042b35e2aa1327"></a> `RegArray::kElements` 最大为 `4`。 [cutlass@147f5673 第 6046 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6046)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, int8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-d17ceb202741b9b6"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 7095 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7095)

<a id="gate-f06f338022bcafef"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 7076 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7076)

<a id="gate-76e76cf7e1515a45"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@147f5673 第 6145 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6145)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, uint8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-e7b615f1b24db686"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 7206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7206)

<a id="gate-676aeb244bb2ca64"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 7187 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7187)

<a id="gate-12de02767a237b10"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@147f5673 第 6256 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6256)

## numeric_conversion · `NumericArrayConverter<float, cutlass::float_e2m1_t, N, Round>`

<a id="gate-b552ac8065cb76e9"></a> `N` 可被 `8` 整除。 [cutlass@147f5673 第 3756 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3756)

## numeric_conversion · `NumericArrayConverter<float, cutlass::int4b_t, N, Round>::packed_convert_vec`

<a id="gate-23c9cb8252999fe3"></a> 以下任选一项：（`offset` 必须等于 `0`）；（`offset` 必须等于 `4`）。 [cutlass@e8ecfad7 第 6261 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6261)

<a id="gate-077fdf134155c95c"></a> 以下任选一项：（`offset` 必须等于 `0`）；（`offset` 必须等于 `4`）。 [hpc-ops@383b07ad 第 6242 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6242)

<a id="gate-e0d6307b99e50e9d"></a> 以下任选一项：（`offset` 必须等于 `0`）；（`offset` 必须等于 `4`）。 [cutlass@147f5673 第 5311 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5311)

## numeric_conversion · `NumericArrayConverter<float, int8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-b287033568ff90d9"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 6383 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6383)

<a id="gate-25551cad5786bee6"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 6364 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6364)

<a id="gate-4050bda08b48e241"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@147f5673 第 5433 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5433)

## numeric_conversion · `NumericArrayConverter<float, uint8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-ee37671cf06366ed"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 6474 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6474)

<a id="gate-5b3b003b286f7823"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 6455 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6455)

<a id="gate-23fe3342268e9f20"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@147f5673 第 5524 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5524)

## numeric_conversion · `NumericArrayConverter<float_e2m1_t, float, N, Round>`

<a id="gate-3d3fc852af90cce8"></a> `N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 4589 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4589)

<a id="gate-c5cee6a563225788"></a> `N` 可被 `8` 整除。 [hpc-ops@383b07ad 第 4570 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4570)

<a id="gate-4bc24f2ba337ee55"></a> `N` 可被 `8` 整除。 [cutlass@147f5673 第 3941 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3941)

## numeric_conversion · `NumericArrayConverter<int4b_t, int, N, Round>`

<a id="gate-2c07fa016a2ae83e"></a> `N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 4835 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4835)

<a id="gate-71fe0929072d3cb5"></a> `N` 可被 `8` 整除。 [hpc-ops@383b07ad 第 4816 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4816)

<a id="gate-f9f366cf8fb5e7ca"></a> `N` 可被 `8` 整除。 [cutlass@147f5673 第 4187 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4187)

## numeric_conversion · `NumericArrayConverter<int8_t, int, N, Round>`

<a id="gate-0d5bfd3a33f2bb41"></a> `N` 可被 `4` 整除。 [cutlass@e8ecfad7 第 1268 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1268)

<a id="gate-448d429766240d19"></a> `N` 可被 `4` 整除。 [hpc-ops@383b07ad 第 1268 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1268)

<a id="gate-8bd3c94b54787acc"></a> `N` 可被 `4` 整除。 [cutlass@147f5673 第 1268 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1268)

## numeric_conversion · `NumericArrayConverter<int8_t, int4b_t, N, Round>`

<a id="gate-0bf8d8960222b438"></a> `N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 5606 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5606)

<a id="gate-37db7c3722ff2e57"></a> `N` 可被 `8` 整除。 [hpc-ops@383b07ad 第 5587 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5587)

<a id="gate-6f8380f2569507a3"></a> `N` 可被 `8` 整除。 [cutlass@147f5673 第 4876 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4876)

## numeric_conversion · `NumericArrayConverter<uint4b_t, int, N, Round>`

<a id="gate-4860da609f364ff4"></a> `N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 4906 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4906)

<a id="gate-cf682c412868495e"></a> `N` 可被 `8` 整除。 [hpc-ops@383b07ad 第 4887 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4887)

<a id="gate-8e34f1eaf32ec9e6"></a> `N` 可被 `8` 整除。 [cutlass@147f5673 第 4258 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4258)

## numeric_conversion · `NumericArrayConverter<uint8_t, int, N, Round>`

<a id="gate-936738344af3ce59"></a> `N` 可被 `4` 整除。 [cutlass@e8ecfad7 第 1391 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1391)

<a id="gate-2a3ff2cfeb92411d"></a> `N` 可被 `4` 整除。 [hpc-ops@383b07ad 第 1391 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1391)

<a id="gate-67432098163f8cce"></a> `N` 可被 `4` 整除。 [cutlass@147f5673 第 1391 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1391)

## numeric_conversion · `NumericArrayConverterPacked4Element`

<a id="gate-42a1070d450fe6fe"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 2009 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2009)

<a id="gate-0278447fbc4117e0"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 2002 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2002)

<a id="gate-8167bfda52b46893"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@147f5673 第 2002 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2002)

## numeric_conversion · `NumericConverter<integer_subbyte<Bits, /* Signed = */ false>, float, Round>::convert`

<a id="gate-d7879d8c3da0088c"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [cutlass@e8ecfad7 第 354 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L354)

<a id="gate-0f8e386a67550495"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [hpc-ops@383b07ad 第 354 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L354)

<a id="gate-b88a5c0fc19f5e2a"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [cutlass@147f5673 第 354 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L354)

## numeric_conversion · `NumericConverter<integer_subbyte<Bits, /* Signed = */ true>, float, Round>::convert`

<a id="gate-f20e88e3bccd93fa"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [cutlass@e8ecfad7 第 327 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L327)

<a id="gate-5e22fcbf4059b9ef"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [hpc-ops@383b07ad 第 327 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L327)

<a id="gate-aa333cac7b7e2265"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [cutlass@147f5673 第 327 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L327)

## numeric_conversion · `PackPredicates`

<a id="gate-271eb5f47b6111fe"></a> `N` 可被 `4` 整除。 [cutlass@e8ecfad7 第 8022 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L8022)

<a id="gate-dcc970ab07bf35a7"></a> `N` 可被 `4` 整除。 [hpc-ops@383b07ad 第 8003 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L8003)

<a id="gate-87054560038599d8"></a> `N` 可被 `4` 整除。 [cutlass@147f5673 第 7072 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L7072)

## numeric_conversion · `UnpackPredicates`

<a id="gate-a3a7daee04a992cd"></a> `N` 可被 `4` 整除。 [cutlass@e8ecfad7 第 8050 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L8050)

<a id="gate-aadbf360b16eb48b"></a> `N` 可被 `4` 整除。 [hpc-ops@383b07ad 第 8031 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L8031)

<a id="gate-ab3b66f34fd7e299"></a> `N` 可被 `4` 整除。 [cutlass@147f5673 第 7100 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L7100)

## numeric_conversion · `VectorizedConverter::convert_helper`

<a id="gate-7138070a9474227c"></a> 同时满足：（`Offset` 最小为 `0`）；（`Offset` 最大为 `ArrayConverter::result_type::kElements`）。 [cutlass@e8ecfad7 第 4145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4145)

<a id="gate-75094467bbd04646"></a> 同时满足：（`Offset` 最小为 `0`）；（`Offset` 最大为 `ArrayConverter::result_type::kElements`）。 [hpc-ops@383b07ad 第 4126 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4126)

<a id="gate-41e2df6bf3b102c3"></a> 同时满足：（`Offset` 最小为 `0`）；（`Offset` 最大为 `ArrayConverter::result_type::kElements`）。 [cutlass@147f5673 第 4331 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4331)

<a id="gate-e725d7f1aa40e332"></a> 以下任选一项：（`ParentWidth` 必须等于 `0`）；（`ParentWidth` 必须大于 `ResultVectorArray::kElements`）。 [cutlass@e8ecfad7 第 4147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4147)

<a id="gate-df1f7a8f4cf498c3"></a> 以下任选一项：（`ParentWidth` 必须等于 `0`）；（`ParentWidth` 必须大于 `ResultVectorArray::kElements`）。 [hpc-ops@383b07ad 第 4128 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4128)

<a id="gate-ef723ddeaf08033a"></a> 以下任选一项：（`ParentWidth` 必须等于 `0`）；（`ParentWidth` 必须大于 `ResultVectorArray::kElements`）。 [cutlass@147f5673 第 4333 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4333)

<a id="gate-95162e86124d59f2"></a> `ResultVectorArray::kElements` 必须等于 `SourceVectorArray::kElements`。 [cutlass@e8ecfad7 第 4140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4140)

<a id="gate-e2327d4028f16d66"></a> `ResultVectorArray::kElements` 必须等于 `SourceVectorArray::kElements`。 [hpc-ops@383b07ad 第 4121 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4121)

<a id="gate-5422e0902c5671fc"></a> `ResultVectorArray::kElements` 必须等于 `SourceVectorArray::kElements`。 [cutlass@147f5673 第 4326 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4326)

<a id="gate-7fc573c197a59a4b"></a> `typename ArrayConverter::result_type::Element`、`typename ResultVectorArray::Element` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 4141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4141)

<a id="gate-2c70c747d69a5211"></a> `typename ArrayConverter::result_type::Element`、`typename ResultVectorArray::Element` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 4122 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4122)

<a id="gate-747d633cc9bb86d6"></a> `typename ArrayConverter::result_type::Element`、`typename ResultVectorArray::Element` 必须满足“类型相同”。 [cutlass@147f5673 第 4327 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4327)

<a id="gate-1b931709414ac899"></a> `typename ArrayConverter::source_type::Element`、`typename SourceVectorArray::Element` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 4143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4143)

<a id="gate-4a9445b4ceea7313"></a> `typename ArrayConverter::source_type::Element`、`typename SourceVectorArray::Element` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 4124 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4124)

<a id="gate-4f8b58324b157f96"></a> `typename ArrayConverter::source_type::Element`、`typename SourceVectorArray::Element` 必须满足“类型相同”。 [cutlass@147f5673 第 4329 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4329)

<a id="gate-7abb791360b1bfd2"></a> `remainder == (total_elements` 可被 `ParentWidth` 整除。 [cutlass@e8ecfad7 第 4127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4127)

<a id="gate-fcb90a3533f76d7e"></a> `remainder == (total_elements` 可被 `ParentWidth` 整除。 [hpc-ops@383b07ad 第 4108 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4108)

[返回PORTABLE conv 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
