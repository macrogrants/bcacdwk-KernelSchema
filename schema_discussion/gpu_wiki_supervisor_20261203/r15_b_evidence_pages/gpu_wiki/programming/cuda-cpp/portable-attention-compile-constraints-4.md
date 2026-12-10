# PORTABLE attention · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## math · `::TEST`

<a id="gate-e8563930adcc0adc"></a> `CuTe_core / lcm_returns_common_type`。 `int(six)` 必须等于 `6`。 [cutlass@71275920 第 94 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/math.cpp#L94)

## mixed_dtype_utils · `::compute_memory_reordering_atom`

<a id="gate-e12761bbd2315868"></a> `AtomLayout` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 357 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L357)

<a id="gate-386feb2e8d022ec0"></a> `ValLayout` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 356 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L356)

<a id="gate-bef6dee300850fa8"></a> `tv_layout_mma 的 mode 1 长度 % size(val_layout)` 必须等于 `0`。 [cutlass@71275920 第 365 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L365)

## mixed_dtype_utils · `::reorder_tensor`

<a id="gate-b2ca3f9edbd63d82"></a> `remove_const_t<typename EngineSrc::value_type>`、`T` 必须满足“类型相同”。 [cutlass@71275920 第 414 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L414)

## mixed_dtype_utils · `packed_scale_t`

<a id="gate-d74be77e5297c1d3"></a> `sizeof_bits_v<T>` 必须等于 `8`。 [cutlass@71275920 第 181 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L181)

## numeric_conversion · `FastNumericArrayConverter<int8_t, float, N, Round>`

<a id="gate-c9661ff9fb99ebaa"></a> `N` 可被 `4` 整除。 [cutlass@71275920 第 7020 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L7020)

## numeric_conversion · `NumericArrayConverter`

<a id="gate-b932941951a1c64d"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@71275920 第 856 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L856)

## numeric_conversion · `NumericArrayConverter<T, T, N, Round, Transform>`

<a id="gate-105c1a3932ad12ce"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@71275920 第 896 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L896)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-7059a309a04369f5"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [cutlass@71275920 第 6368 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6368)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-5d5873b41660fcc2"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [cutlass@71275920 第 6622 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6622)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-bab76992b01266a1"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [cutlass@71275920 第 6502 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6502)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-435a6bde641451a6"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [cutlass@71275920 第 6750 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6750)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, int8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-fe0ec895d4f4fa22"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@71275920 第 6844 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6844)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, uint8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-4582fb07b70b55dc"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@71275920 第 6907 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6907)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-c156874a7a62922e"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@71275920 第 4528 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4528)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-9399448b5642c54b"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@71275920 第 4984 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4984)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-32280eb13c364e1e"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@71275920 第 4621 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4621)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-bc4cc8ba5f616fff"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@71275920 第 5198 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5198)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-3b6bc46ba13064b6"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@71275920 第 4714 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4714)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-8157461a48ffaf49"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [cutlass@71275920 第 5091 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5091)

## numeric_conversion · `NumericArrayConverter<cutlass::float_e5m2_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-b62264667cb92b75"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [cutlass@71275920 第 4807 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4807)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-a49af8668e3ff313"></a> `RegArray::kElements` 最大为 `8`。 [cutlass@71275920 第 5635 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5635)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-82671116f71fe117"></a> `RegArray::kElements` 最大为 `4`。 [cutlass@71275920 第 5906 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5906)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-b272ca4742486de3"></a> `RegArray::kElements` 最大为 `8`。 [cutlass@71275920 第 5773 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5773)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-6b2f9e0003fa7a92"></a> `RegArray::kElements` 最大为 `4`。 [cutlass@71275920 第 6046 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6046)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, int8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-831aba790116172b"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@71275920 第 6145 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6145)

## numeric_conversion · `NumericArrayConverter<cutlass::half_t, uint8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-cc544979e11601f5"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@71275920 第 6256 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L6256)

## numeric_conversion · `NumericArrayConverter<float, cutlass::float_e2m1_t, N, Round>`

<a id="gate-dd5b4aa083cdc270"></a> `N` 可被 `8` 整除。 [cutlass@71275920 第 3756 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L3756)

## numeric_conversion · `NumericArrayConverter<float, cutlass::int4b_t, N, Round>::packed_convert_vec`

<a id="gate-31534b7478a4ecf6"></a> 以下任选一项：（`offset` 必须等于 `0`）；（`offset` 必须等于 `4`）。 [cutlass@71275920 第 5311 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5311)

## numeric_conversion · `NumericArrayConverter<float, int8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-09663673b18aaccb"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@71275920 第 5433 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5433)

## numeric_conversion · `NumericArrayConverter<float, uint8_t, N, Round>::PackedResultType packed_convert`

<a id="gate-a7b4b0b4af05dd38"></a> 以下任选一项：（同时满足：（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））；（同时满足：（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）；（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））。 [cutlass@71275920 第 5524 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L5524)

## numeric_conversion · `NumericArrayConverter<float_e2m1_t, float, N, Round>`

<a id="gate-f66e281fed506f11"></a> `N` 可被 `8` 整除。 [cutlass@71275920 第 3941 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L3941)

## numeric_conversion · `NumericArrayConverter<int4b_t, int, N, Round>`

<a id="gate-76591defd6fec9ea"></a> `N` 可被 `8` 整除。 [cutlass@71275920 第 4187 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4187)

## numeric_conversion · `NumericArrayConverter<int8_t, int, N, Round>`

<a id="gate-f048ff51e0641fef"></a> `N` 可被 `4` 整除。 [cutlass@71275920 第 1268 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L1268)

## numeric_conversion · `NumericArrayConverter<int8_t, int4b_t, N, Round>`

<a id="gate-5e97c6f68bbcdfbd"></a> `N` 可被 `8` 整除。 [cutlass@71275920 第 4876 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4876)

## numeric_conversion · `NumericArrayConverter<uint4b_t, int, N, Round>`

<a id="gate-326bcab3408a6136"></a> `N` 可被 `8` 整除。 [cutlass@71275920 第 4258 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4258)

## numeric_conversion · `NumericArrayConverter<uint8_t, int, N, Round>`

<a id="gate-44669e60a0b64177"></a> `N` 可被 `4` 整除。 [cutlass@71275920 第 1391 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L1391)

## numeric_conversion · `NumericArrayConverterPacked4Element`

<a id="gate-36e9cc22f51b3558"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@71275920 第 2002 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L2002)

## numeric_conversion · `NumericConverter<integer_subbyte<Bits, /* Signed = */ false>, float, Round>::convert`

<a id="gate-91eff8649ef28137"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [cutlass@71275920 第 354 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L354)

## numeric_conversion · `NumericConverter<integer_subbyte<Bits, /* Signed = */ true>, float, Round>::convert`

<a id="gate-8437e677b3c1cd6c"></a> `8 * middle_type 的字节数` 必须大于 `Bits`。 [cutlass@71275920 第 327 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L327)

## numeric_conversion · `PackPredicates`

<a id="gate-9f0f8dde1d3763b1"></a> `N` 可被 `4` 整除。 [cutlass@71275920 第 7072 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L7072)

## numeric_conversion · `UnpackPredicates`

<a id="gate-73bb5998b202af40"></a> `N` 可被 `4` 整除。 [cutlass@71275920 第 7100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L7100)

## numeric_conversion · `VectorizedConverter::convert_helper`

<a id="gate-e62c9181f42d10c9"></a> 同时满足：（`Offset` 最小为 `0`）；（`Offset` 最大为 `ArrayConverter::result_type::kElements`）。 [cutlass@71275920 第 4331 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4331)

<a id="gate-4b06768865347805"></a> 以下任选一项：（`ParentWidth` 必须等于 `0`）；（`ParentWidth` 必须大于 `ResultVectorArray::kElements`）。 [cutlass@71275920 第 4333 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4333)

<a id="gate-a0ae8588b7912ac6"></a> `ResultVectorArray::kElements` 必须等于 `SourceVectorArray::kElements`。 [cutlass@71275920 第 4326 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4326)

<a id="gate-358c7aa12c8a9020"></a> `typename ArrayConverter::result_type::Element`、`typename ResultVectorArray::Element` 必须满足“类型相同”。 [cutlass@71275920 第 4327 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4327)

<a id="gate-75a21b98c08cdf0e"></a> `typename ArrayConverter::source_type::Element`、`typename SourceVectorArray::Element` 必须满足“类型相同”。 [cutlass@71275920 第 4329 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4329)

<a id="gate-e79805ecc709b0a4"></a> `remainder == (total_elements` 可被 `ParentWidth` 整除。 [cutlass@71275920 第 4313 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4313)

<a id="gate-839b41c3d8f1aa3a"></a> `sizeof...(OtherVectorArrays)` 可被 `2` 整除。 [cutlass@71275920 第 4325 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4325)

<a id="gate-66c4ceb9c738ffe4"></a> `vector_bits_res` 可被 `8` 整除。 [cutlass@71275920 第 4344 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4344)

<a id="gate-e83990ceb7d267e3"></a> `vector_bits_src` 可被 `8` 整除。 [cutlass@71275920 第 4345 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/numeric_conversion.h#L4345)

## nvrtc_contraction · `ifndef CUDA_INCLUDE_DIR`

<a id="gate-ba677ff9a8415038"></a> 当 `编译分支 CUDA_INCLUDE_DIR` 生效时，`0` 必须为真。 [cutlass@71275920 第 43 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/nvrtc/thread/nvrtc_contraction.cu#L43)

## packed_stride · `::cute::Stride<IntT, cute::Int<1>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-7d1d52f60cfefc61"></a> `RankT_` 最小为 `3u`。 [cutlass@71275920 第 156 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L156)

<a id="gate-8fd791bbd0ed115a"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 154 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L154)

## packed_stride · `::cute::Stride<IntT, cute::Int<1>, int64_t> make_cute_packed_stride`

<a id="gate-4584fd0f78337b19"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 79 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L79)

## packed_stride · `::cute::Stride<IntT, cute::Int<1>> make_cute_packed_stride`

<a id="gate-5a38adf23cefc8b3"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 53 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L53)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT, IntT, IntT>> make_cute_packed_stride`

<a id="gate-2bbf9c22e3a90a4b"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 279 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L279)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT, IntT>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-8509e505e7ff5e36"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 470 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L470)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT, IntT>> make_cute_packed_stride`

<a id="gate-6d2ebd77dc9067b5"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 259 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L259)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-7f22fba9615321a5"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 451 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L451)

## packed_stride · `::cute::Stride<IntT, cute::Stride<cute::Int<1>, IntT>> make_cute_packed_stride`

<a id="gate-994856e4de51497b"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 241 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L241)

## packed_stride · `::cute::Stride<StrideIntT, cute::Int<1>, cute::Int<0>> make_cute_packed_stride`

<a id="gate-d9c653742fb360bf"></a> `StrideIntT` 必须满足整型条件。 [cutlass@71275920 第 119 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L119)

## packed_stride · `::cute::Stride<cute::Int<1>, IntT, int64_t> make_cute_packed_stride`

<a id="gate-c0f797538d24a59d"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 97 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L97)

## packed_stride · `::cute::Stride<cute::Int<1>, IntT> make_cute_packed_stride`

<a id="gate-21f8183bc5eb4189"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 64 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L64)

<a id="gate-23543f334ba0ba7c"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 393 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L393)

<a id="gate-bbbc7d71aec72747"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 410 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L410)

<a id="gate-d06ec2962212a825"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 427 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L427)

## packed_stride · `::cute::Stride<cute::Int<1>, StrideIntT, cute::Int<0>> make_cute_packed_stride`

<a id="gate-f051d66853fe6773"></a> `StrideIntT` 必须满足整型条件。 [cutlass@71275920 第 130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L130)

## packed_stride · `::cute::Stride<cute::Int<1>, cute::Stride<IntT, IntT, IntT, IntT>> make_cute_packed_stride`

<a id="gate-4b9dca2563f54cb1"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 361 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L361)

## packed_stride · `::cute::Stride<cute::Int<1>, cute::Stride<IntT, IntT, IntT>> make_cute_packed_stride`

<a id="gate-a5be3043bb53956d"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 332 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L332)

## packed_stride · `::cute::Stride<cute::Int<1>, cute::Stride<IntT, IntT>> make_cute_packed_stride`

<a id="gate-a9b21cfdac50979c"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 306 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L306)

## packed_stride · `::cute::Stride<cute::Stride<IntT, IntT, IntT, IntT>, cute::Int<1>> make_cute_packed_stride`

<a id="gate-84617dc684053f52"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 218 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L218)

## packed_stride · `::cute::Stride<cute::Stride<IntT, IntT, IntT>, cute::Int<1>> make_cute_packed_stride`

<a id="gate-cca36f9ae45d2ab6"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 200 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L200)

## packed_stride · `::cute::Stride<cute::Stride<IntT, IntT>, cute::Int<1>> make_cute_packed_stride`

<a id="gate-8b877370d02e296d"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 183 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L183)

## packed_stride · `::cute::Stride<cute::Stride<cute::Int<1>, IntT, IntT>, IntT, cute::Int<0>> make_cute_packed_stride`

<a id="gate-853f1fab0fde87a5"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 536 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L536)

## packed_stride · `::cute::Stride<cute::Stride<cute::Int<1>, IntT>, IntT, cute::Int<0>> make_cute_packed_stride`

<a id="gate-d4427b9ece84ab2f"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 517 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L517)

## packed_stride · `packed_stride`

<a id="gate-43447653d09351e7"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 491 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L491)

<a id="gate-9d975a242fbab7f7"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 557 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/packed_stride.hpp#L557)

## persistent · `::BatchPagedAttentionPersistent`

<a id="gate-4f2270baee60b2c1"></a> 当 `编译分支 FLASHINFER_PERSISTENT_CUH_` 生效时，同时满足：（`HEAD_DIM_VO` 最大为 `256`）；（`HEAD_DIM_QK` 最大为 `256`）。 [flashinfer@0cb2bc9b 第 644 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L644)

## persistent · `::write_o_`

<a id="gate-ff788251da5d90fd"></a> 当 `编译分支 FLASHINFER_PERSISTENT_CUH_` 生效时，`DTypeO 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 86 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L86)

## persistent · `StateReductionKernelTraits`

<a id="gate-ed857eda729b885a"></a> 当 `编译分支 FLASHINFER_PERSISTENT_CUH_` 生效时，`NUM_THREADS` 可被 `bdx` 整除。 [flashinfer@0cb2bc9b 第 517 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L517)

## pipeline_tma_async_warp_specialized · `::384, 1) __global__ static void`

<a id="gate-0256d6c9cd756aeb"></a> 当 `条件分支 (warp_group_idx == 0)，前项的 else 分支，条件分支 (warp_group_idx == 1)` 生效时，`K_PIPE_MMAS` 必须小于 `Stages`。 [cutlass@71275920 第 179 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L179)

## pipeline_tma_async_warp_specialized_persistent · `CollectiveSimulation::math_wg_simulation`

<a id="gate-99aee0d77884f2d7"></a> `K_PIPE_MMAS` 必须小于 `Stages`。 [cutlass@71275920 第 126 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L126)

## platform · `::CUTLASS_HOST_DEVICE bit_cast`

<a id="gate-9ded2e1ab6e36cfc"></a> `To 的字节数` 必须等于 `From 的字节数`。 [cutlass@71275920 第 550 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/platform/platform.h#L550)

## pod · `::PODWithKVCacheTensorDispatched`

<a id="gate-0782de3388f053b3"></a> 当 `编译分支 FLASHINFER_POD_CUH_` 生效时，`typename PrefillParams::DTypeKV`、`typename DecodeParams::DTypeKV` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L182)

<a id="gate-e100856a95b309a7"></a> 当 `编译分支 FLASHINFER_POD_CUH_` 生效时，`typename PrefillParams::DTypeO`、`typename DecodeParams::DTypeO` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 184 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L184)

<a id="gate-47bd83b5ac1cf8c7"></a> 当 `编译分支 FLASHINFER_POD_CUH_` 生效时，`typename PrefillParams::DTypeQ`、`typename DecodeParams::DTypeQ` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 181 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L181)

## pointer · `::TEST`

<a id="gate-e0117776f1e6cfe3"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@71275920 第 54 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/pointer.cpp#L54)

<a id="gate-9300478728e26ef9"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@71275920 第 67 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/pointer.cpp#L67)

<a id="gate-9cca862acd7cb417"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@71275920 第 82 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/pointer.cpp#L82)

<a id="gate-12535f6ad495f241"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@71275920 第 90 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/pointer.cpp#L90)

<a id="gate-04810d88537e252d"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@71275920 第 99 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/pointer.cpp#L99)

<a id="gate-b049087f71d1a355"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@71275920 第 106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/pointer.cpp#L106)

<a id="gate-73b6073509b96392"></a> `CuTe_core / Pointer`。 `decltype(gmem_p1)`、`expected_type` 必须满足“类型相同”。 [cutlass@71275920 第 58 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/pointer.cpp#L58)

<a id="gate-6fc90dd9d42ed31b"></a> `CuTe_core / Pointer`。 `decltype(gmem_p1)`、`expected_type` 必须满足“类型相同”。 [cutlass@71275920 第 71 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/pointer.cpp#L71)

## pointer · `tmem_ptr::operator*`

<a id="gate-2d00ed2d26bff0ba"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 301 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer.hpp#L301)

## pointer_flagged · `::as_position_independent_swizzle_tensor`

<a id="gate-78b961eb44084cd8"></a> `remove_cvref_t<Tensor>` 必须满足共享内存条件。 [cutlass@71275920 第 103 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_flagged.hpp#L103)

## pointer_flagged · `::downcast`

<a id="gate-b3bde55b66f15030"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 163 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_flagged.hpp#L163)

## pointer_flagged · `::make_tensor`

<a id="gate-c4e4adcb850f8077"></a> `B` 必须等于 `sizeof_bits<iter_value_t<Iterator>>::value`。 [cutlass@71275920 第 64 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_flagged.hpp#L64)

<a id="gate-a90d73daa654bcbd"></a> `B` 必须等于 `sizeof_bits<typename iter_value_t<Iterator>::raw_type>::value`。 [cutlass@71275920 第 145 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_flagged.hpp#L145)

<a id="gate-78d35b15e97bafaa"></a> `S` 必须等于 `iter_value_t<Iterator>::sparsity`。 [cutlass@71275920 第 144 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_flagged.hpp#L144)

<a id="gate-0fc77f52f0bd1bb1"></a> `Iterator` 必须满足共享内存条件。 [cutlass@71275920 第 63 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_flagged.hpp#L63)

<a id="gate-22f5d93aa9b40bd7"></a> `Iterator` 必须满足共享内存条件。 [cutlass@71275920 第 141 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_flagged.hpp#L141)

<a id="gate-5d09683104dd4789"></a> `iter_value_t<Iterator>` 必须满足稀疏元素类型条件。 [cutlass@71275920 第 143 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_flagged.hpp#L143)

## pointer_flagged · `::upcast`

<a id="gate-4bff86f4522f417d"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 155 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_flagged.hpp#L155)

## pointer_sparse · `::recast_ptr`

<a id="gate-d8bc98720afb5afa"></a> `NewT` 必须排除稀疏元素类型条件。 [cutlass@71275920 第 150 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_sparse.hpp#L150)

## pointer_sparse · `sparse_ptr`

<a id="gate-5075e2ddb9a17f7a"></a> `Sparsity` 必须等于 `iter_value_t<Iterator>::sparsity`。 [cutlass@71275920 第 109 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_sparse.hpp#L109)

<a id="gate-8d55686394dc8b1c"></a> `value_type` 必须满足稀疏元素类型条件。 [cutlass@71275920 第 108 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/pointer_sparse.hpp#L108)

## predicated_tile_access_iterator_residual_last · `::CUTLASS_HOST_DEVICE PredicatedTileAccessIteratorResidualLast`

<a id="gate-95edec858ddbde95"></a> `ThreadMap::kElementsPerAccess` 可被 `AccessType::kElements` 整除。 [cutlass@e8ecfad7 第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L134)

[返回PORTABLE attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
