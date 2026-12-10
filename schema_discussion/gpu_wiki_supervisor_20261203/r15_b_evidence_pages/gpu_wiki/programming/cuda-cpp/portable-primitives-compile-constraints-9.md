# PORTABLE primitives · 编译时的形状与类型条件（9）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## fast_math · `::Coord<Rank> CoordinateDecomposition`

<a id="gate-6e1d4c41d34df503"></a> `Rank` 必须大于 `0`。 [cutlass@e8ecfad7 第 650 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/fast_math.h#L650)

## fast_math · `::Coord<Rank> CoordinateDecompositionLittleEndian`

<a id="gate-b0895151e9509672"></a> `Rank` 必须大于 `0`。 [cutlass@e8ecfad7 第 671 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/fast_math.h#L671)

<a id="gate-49b2786037fa4182"></a> `Rank` 必须大于 `0`。 [cutlass@e8ecfad7 第 693 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/fast_math.h#L693)

## fast_math · `divide_assert`

<a id="gate-3f8b11207ec5f8bb"></a> `Dividend` 可被 `Divisor` 整除。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/fast_math.h#L140)

## fast_topk_clusters_exact · `::fast_topk_cuda_v4`

<a id="gate-d81c33ed2d108adb"></a> 当 `编译分支 FLASHINFER_TOPK_CLUSTERS_CUH_，编译分支 !defined(__CUDA_ARCH__) &#124;&#124; __CUDA_ARCH__ >= 900` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `2`）。 [flashinfer@0cb2bc9b 第 87 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L87)

## ffpa_attn_fwd · `::ffpa_attn_persistent_d_fwd_template`

<a id="gate-9e57c35c303fd8ed"></a> `(kRegPipeKV & kPersistVs2r)` 必须等于 `0`。 [ffpa-attn@3f960c61 第 1710 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1710)

<a id="gate-a51e3508a6a5eb70"></a> `kHeadDim` 最大为 `256`。 [ffpa-attn@3f960c61 第 1316 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1316)

<a id="gate-066c4fb4ff9cf31e"></a> 同时满足：（`kStageQK` 必须等于 `1`）；（`kStagePV` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 1317 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1317)

<a id="gate-dcb42e2fc6971237"></a> `kValTileSeqLenP` 必须等于 `1`。 [ffpa-attn@3f960c61 第 1565 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1565)

<a id="gate-ff2737f3ab713547"></a> `kValTileSeqLenP` 必须等于 `1`。 [ffpa-attn@3f960c61 第 1684 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1684)

<a id="gate-10239ff718dd7f5a"></a> `kValTileSeqLenP` 必须等于 `1`。 [ffpa-attn@3f960c61 第 1800 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1800)

<a id="gate-3c5d834323d463a6"></a> `kValTileSeqLenP` 必须等于 `1`。 [ffpa-attn@3f960c61 第 1807 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1807)

<a id="gate-04eb1c2c368c8361"></a> `kValTileSeqLenQ` 必须等于 `1`。 [ffpa-attn@3f960c61 第 1498 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1498)

<a id="gate-fece03820c1ea4e3"></a> `kValTileSeqLenQ` 必须等于 `1`。 [ffpa-attn@3f960c61 第 1528 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1528)

<a id="gate-a3ef7266fca803f3"></a> `kValTileSeqLenQ` 必须等于 `1`。 [ffpa-attn@3f960c61 第 1595 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1595)

## ffpa_attn_fwd · `::ffpa_attn_split_d_fwd_template`

<a id="gate-de6f4e4558e682b1"></a> `kValTileSeqLenP` 必须等于 `1`。 [ffpa-attn@3f960c61 第 462 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L462)

<a id="gate-647e74fbe5fbbae9"></a> `kValTileSeqLenP` 必须等于 `1`。 [ffpa-attn@3f960c61 第 571 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L571)

<a id="gate-109d19014525c753"></a> `kValTileSeqLenP` 必须等于 `1`。 [ffpa-attn@3f960c61 第 754 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L754)

<a id="gate-3142098a4e7ae612"></a> `kValTileSeqLenP` 必须等于 `1`。 [ffpa-attn@3f960c61 第 761 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L761)

<a id="gate-6ea4287fb8e562bc"></a> `kValTileSeqLenQ` 必须等于 `1`。 [ffpa-attn@3f960c61 第 351 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L351)

<a id="gate-d07a57e260c39019"></a> `kValTileSeqLenQ` 必须等于 `1`。 [ffpa-attn@3f960c61 第 414 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L414)

<a id="gate-b4da630014129843"></a> `kValTileSeqLenQ` 必须等于 `1`。 [ffpa-attn@3f960c61 第 491 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L491)

## ffpa_attn_fwd · `::ffpa_attn_splitkv_decode_stage1_template`

<a id="gate-2347bd7224346f4d"></a> `kHeadDim` 可被 `kElemsPerThread` 整除。 [ffpa-attn@3f960c61 第 806 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L806)

<a id="gate-c4acceac741f6416"></a> `kHeadDim` 可被 `kVecF32` 整除。 [ffpa-attn@3f960c61 第 1053 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1053)

<a id="gate-b2769fbd5937f3d6"></a> `kHeadDim` 可被 `kVecRow` 整除。 [ffpa-attn@3f960c61 第 855 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L855)

<a id="gate-c4275522cdc0c29f"></a> `kUseGemv` 必须为真。 [ffpa-attn@3f960c61 第 813 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L813)

## ffpa_attn_fwd · `::ffpa_attn_splitkv_decode_stage2_template`

<a id="gate-c3aceefe49f2d9a4"></a> `kHeadDim` 可被 `kVecF32` 整除。 [ffpa-attn@3f960c61 第 1158 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1158)

<a id="gate-e0c07d0d129380ed"></a> `kHeadDim` 可被 `kVecO` 整除。 [ffpa-attn@3f960c61 第 1217 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1217)

## filter_format_transformer · `ConvFilterFormatTransformer`

<a id="gate-300a07d037b6ddf1"></a> 同时满足：（`AlignmentBytes` 必须大于 `0`）；（`AlignmentBytes % static_cast<int>(Element 的字节数)` 必须等于 `0`）。 [cutlass@e8ecfad7 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L72)

<a id="gate-c55fea78b45dd5b5"></a> 以下任选一项：（`DstFormat` 必须等于 `FilterFormat::CTRSK`）；（`DstFormat` 必须等于 `FilterFormat::KTRSC`）。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L71)

<a id="gate-65a0c7b2e05f7cf5"></a> `SrcFormat` 必须等于 `FilterFormat::CKTRS`。 [cutlass@e8ecfad7 第 70 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L70)

## float8 · `mx_float8_t`

<a id="gate-78b6771ee795b1d7"></a> 以下任选一项：（`F8Type`、`cutlass::float_e5m2_t` 必须满足“类型相同”）；（`F8Type`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`F8Type`、`type_erased_dynamic_float8_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 1321 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L1321)

<a id="gate-bd282781707b48cc"></a> 以下任选一项：（`F8Type`、`cutlass::float_e5m2_t` 必须满足“类型相同”）；（`F8Type`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`F8Type`、`type_erased_dynamic_float8_t` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 1307 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/float8.h#L1307)

## float_subbyte · `mx_float4_t`

<a id="gate-77ebba827fcf3827"></a> 以下任选一项：（`F4Type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`F4Type`、`type_erased_dynamic_float4_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 496 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float_subbyte.h#L496)

## float_subbyte · `mx_float6_t`

<a id="gate-4ba5fc04a4186dac"></a> 以下任选一项：（`F6Type`、`cutlass::float_e2m3_t` 必须满足“类型相同”）；（`F6Type`、`cutlass::float_e3m2_t` 必须满足“类型相同”）；（`F6Type`、`type_erased_dynamic_float6_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 483 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float_subbyte.h#L483)

## float_subbyte · `nv_float4_t`

<a id="gate-7c4ab180a9771423"></a> 以下任选一项：（`F4Type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`F4Type`、`type_erased_dynamic_float4_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 508 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float_subbyte.h#L508)

## floating_point.pass · `::test_fp_constructor`

<a id="gate-b74db7e3f0871160"></a> `cuda::std::__fp_is_explicit_conversion_v<Fp, T>` 必须等于 `!cuda::std::is_convertible_v<Fp, T>`。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/constructors/floating_point.pass.cpp#L29)

<a id="gate-3c110eecb06d9168"></a> `cuda::std::__fp_is_implicit_conversion_v<Fp, T>` 必须等于 `cuda::std::is_convertible_v<Fp, T>`。 [cccl@87686768 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/constructors/floating_point.pass.cpp#L28)

## for · `device_reduce_policy`

<a id="gate-4d2187f554e18fd4"></a> `cub::detail::choose_offset_t<OffsetT>`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/for.cu#L33)

## for_op_helper · `ActivePolicy`

<a id="gate-bd5d1a477af21cd2"></a> `calculate_kernel_state_sizes(16, 8, 8)` 必须等于 `std::tuple<size_t, size_t>{24, 16}`。 [cccl@87686768 第 196 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/for/for_op_helper.cpp#L196)

<a id="gate-d8b1bacec41e564d"></a> `calculate_kernel_state_sizes(2, 8, 8)` 必须等于 `std::tuple<size_t, size_t>{16, 8}`。 [cccl@87686768 第 195 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/for/for_op_helper.cpp#L195)

<a id="gate-1cd9c0f77fc161cb"></a> `calculate_kernel_state_sizes(4, 8, 8)` 必须等于 `std::tuple<size_t, size_t>{16, 8}`。 [cccl@87686768 第 194 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/for/for_op_helper.cpp#L194)

<a id="gate-8f72f87e1ff8d8e9"></a> `calculate_kernel_state_sizes(8, 16, 16)` 必须等于 `std::tuple<size_t, size_t>{32, 16}`。 [cccl@87686768 第 199 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/for/for_op_helper.cpp#L199)

<a id="gate-ea1439b2e23c0301"></a> `calculate_kernel_state_sizes(8, 16, 8)` 必须等于 `std::tuple<size_t, size_t>{24, 8}`。 [cccl@87686768 第 198 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/for/for_op_helper.cpp#L198)

<a id="gate-eb107e069a8ac667"></a> `calculate_kernel_state_sizes(8, 8, 8)` 必须等于 `std::tuple<size_t, size_t>{16, 8}`。 [cccl@87686768 第 197 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/for/for_op_helper.cpp#L197)

## from_complex.pass · `::test_assignment_from_complex`

<a id="gate-1af156ec1c68f013"></a> 以下任选一项：（`T`、`U` 必须不满足“类型相同”）；（`cuda::std::is_trivially_assignable_v<T&, const U&>` 必须等于 `cuda::std::is_trivially_assignable_v<cuda::complex<T>&, const cuda::complex<U>&>`）。 [cccl@87686768 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/assignment_operators/from_complex.pass.cpp#L32)

## from_complex.pass · `::test_constructor_from_complex`

<a id="gate-de91dd532856c0df"></a> `cuda::std::is_convertible_v<const C&, cuda::complex<T>>` 必须等于 `is_implicit_conversion<U, T>()`。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/from_complex.pass.cpp#L51)

## from_tuple_like.pass · `::test_constructor_from_tuple_like`

<a id="gate-ed182bb433cf27f2"></a> `const TupleLike&`、`C` 必须不满足“可转换到后者”。 [cccl@87686768 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/from_tuple_like.pass.cpp#L122)

<a id="gate-915f2afec7da31ca"></a> `noexcept(C{tuple_like})` 必须等于 `is_noexcept`。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/from_tuple_like.pass.cpp#L119)

## functional · `::TEST`

<a id="gate-4dd52bec941b589f"></a> `Functional / maximum_half_host_propagate_NaN`。 `decltype(result)`、`cutlass::half_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 525 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L525)

<a id="gate-85887fb64a8d3520"></a> `Functional / maximum_half_host_dont_propagate_NaN`。 `decltype(result)`、`cutlass::half_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 538 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L538)

## functional · `reciprocal_approximate<cutlass::float_ue8m0_t>::maximum_absolute_value_zero_mantissa_reduction::discard_sign_mantissa`

<a id="gate-c9c1b74f6d038bb6"></a> 当 `条件分支 (cute::is_same_v<T_, float>)，前项的 else 分支，条件分支 (cute::is_same_v<T_, double>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 571 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L571)

## fused_dit_layernorm · `::cvt_quant_get_sf_out_offset`

<a id="gate-319efd7ce4c04a99"></a> 当 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_，编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)` 生效时，以下任选一项：（`CVT_NUM_THREADS_PER_SF` 必须等于 `1`）；（`CVT_NUM_THREADS_PER_SF` 必须等于 `2`）；（`CVT_NUM_THREADS_PER_SF` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 267 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L267)

## fused_dit_layernorm · `::layernorm_mode_impl`

<a id="gate-e79f5cea0368a5d9"></a> `(3072 / 2)` 可被 `block_size` 整除。 [flashinfer@0cb2bc9b 第 802 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L802)

## fused_dit_layernorm · `::meta_fused_layernorm`

<a id="gate-ab2d6db70fb7e59d"></a> `elem_per_thread` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 518 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L518)

## fused_dit_layernorm · `FP4Converter`

<a id="gate-59a00bda4f67b7ad"></a> 当 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_` 生效时，`NUM_THREADS_PER_SF` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 326 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L326)

<a id="gate-0a878e5d25114e13"></a> 当 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_` 生效时，`TPacked 的字节数` 必须等于 `TIn 的字节数 * ELTS_PER_THREAD_T`。 [flashinfer@0cb2bc9b 第 324 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L324)

## fused_dit_layernorm · `FP8Converter`

<a id="gate-a0975abd8a46a1e8"></a> 当 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_` 生效时，`NUM_THREADS_PER_SF` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 416 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L416)

<a id="gate-a8f0ef5c301e8f9a"></a> 当 `编译分支 FLASHINFER_FUSED_DIT_LAYERNORM_CUH_` 生效时，`TPacked 的字节数` 必须等于 `TIn 的字节数 * ELTS_PER_THREAD_T`。 [flashinfer@0cb2bc9b 第 414 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L414)

## fused_qk_rmsnorm_rope · `::fusedQKNormRopeKernel`

<a id="gate-de53a457120881e8"></a> 当 `编译分支 FLASHINFER_FUSED_QK_RMSNORM_ROPE_CUH_` 生效时，`(head_dim & (head_dim - 1))` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 329 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L329)

<a id="gate-b49d9d735f47f27e"></a> 当 `编译分支 FLASHINFER_FUSED_QK_RMSNORM_ROPE_CUH_` 生效时，`elemSizeBytes` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 339 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L339)

<a id="gate-429ae9db2a240eb3"></a> 当 `编译分支 FLASHINFER_FUSED_QK_RMSNORM_ROPE_CUH_` 生效时，`head_dim % (THREADS_PER_WARP * 2)` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 331 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L331)

<a id="gate-efd52d4dc0b66229"></a> 当 `编译分支 FLASHINFER_FUSED_QK_RMSNORM_ROPE_CUH_` 生效时，`numElemsPerThread` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 336 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L336)

## fused_qk_rmsnorm_rope · `packed_as`

<a id="gate-44998e542ffec421"></a> 当 `编译分支 FLASHINFER_FUSED_QK_RMSNORM_ROPE_CUH_` 生效时，`N` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L156)

## fused_sampler · `::stage2_kernel`

<a id="gate-4b8bacc5539149ea"></a> `kItemsPerLane` 最大为 `4`。 [hpc-ops@383b07ad 第 476 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L476)

## fused_sampler_temperature · `fused_sampler_temperature`

<a id="gate-a7aa707bc9d2c720"></a> `::hpc::sampler::rng::kPerLaunchOffsetIncrement` 最小为 `static_cast<uint64_t>(kMaxItersPerBlock * kItemsPerThread)`。 [hpc-ops@383b07ad 第 348 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L348)

## generators · `::init_key_segments`

<a id="gate-0fcaafbe4f0b73f7"></a> 当 `编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA，前项的 else 分支` 生效时，`OffsetT 的字节数` 必须等于 `0`。 [cccl@87686768 第 256 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/generators.cu#L256)

## get_completion_signatures · `::get_completion_signatures`

<a id="gate-a4de08116410cf8d"></a> 当 `编译分支 __CUDAX_EXECUTION_GET_COMPLETION_SIGNATURES` 生效时，`sizeof...(_Env)` 最大为 `1`。 [cccl@87686768 第 292 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/get_completion_signatures.cuh#L292)

## get_exp.pass · `::test_fp_get_exp`

<a id="gate-cb21dc25ca7def7e"></a> `decltype(cuda::std::__fp_get_exp(cuda::std::declval<T>()))`、`int` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/decompose/get_exp.pass.cpp#L22)

## get_memory_resource.pass · `::test`

<a id="gate-bb6f0c643979e385"></a> `::cuda::mr::get_memory_resource_t, const env_with_query_non_const&` 必须不满足 `is_invocable_v` 类型判定。 [cccl@87686768 第 160 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_memory_resource/get_memory_resource.pass.cpp#L160)

<a id="gate-b5def5c514cc4275"></a> `::cuda::mr::get_memory_resource_t, const with_get_resource_non_async&` 必须不满足 `is_invocable_v` 类型判定。 [cccl@87686768 第 221 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_memory_resource/get_memory_resource.pass.cpp#L221)

<a id="gate-7561405c4442796d"></a> `::cuda::mr::get_memory_resource_t, const with_get_resource_non_const&` 必须不满足 `is_invocable_v` 类型判定。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_memory_resource/get_memory_resource.pass.cpp#L104)

<a id="gate-1e1185a230b1acb3"></a> `decltype(pol_with_other_resource)`、`policy_t` 必须满足“类型相同”。 [cccl@87686768 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/execution_policy/get_memory_resource.pass.cpp#L91)

<a id="gate-fec0465324af260b"></a> `decltype(res)`、`const test_resource&` 必须满足“类型相同”。 [cccl@87686768 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_memory_resource/get_memory_resource.pass.cpp#L68)

<a id="gate-20db6ad0915656c0"></a> `decltype(res)`、`const test_resource&` 必须满足“类型相同”。 [cccl@87686768 第 123 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_memory_resource/get_memory_resource.pass.cpp#L123)

<a id="gate-8883f1c78c9a708e"></a> `decltype(res)`、`const test_resource&` 必须满足“类型相同”。 [cccl@87686768 第 185 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_memory_resource/get_memory_resource.pass.cpp#L185)

## get_stream.pass · `::test`

<a id="gate-41f4319807df1e0c"></a> `::cuda::get_stream_t, const returns_not_convertible_to_stream_ref&` 必须不满足 `is_invocable_v` 类型判定。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/get_stream.pass.cpp#L118)

<a id="gate-9e303a0698030733"></a> `::cuda::get_stream_t, const with_mutable_get_stream&` 必须不满足 `is_invocable_v` 类型判定。 [cccl@87686768 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/get_stream.pass.cpp#L85)

<a id="gate-b283f8bdb777b979"></a> `::cuda::get_stream_t, const with_query_not_convertible_to_stream_ref&` 必须不满足 `is_invocable_v` 类型判定。 [cccl@87686768 第 187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/get_stream.pass.cpp#L187)

<a id="gate-fa38fef74ee39ecf"></a> `decltype(pol_with_other_stream)`、`stream_policy_t` 必须满足“类型相同”。 [cccl@87686768 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/execution_policy/get_stream.pass.cpp#L53)

## gett · `::Gemm3x`

<a id="gate-2aab17c7d42675ed"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `rank(typename EpilogueParams::LayoutD{})`。 [cutlass@e8ecfad7 第 844 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L844)

<a id="gate-7986b6e5d552da21"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename EpilogueParams::LayoutC{})`。 [cutlass@e8ecfad7 第 845 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L845)

<a id="gate-301598f18912f8a9"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename MainloopParams::LayoutB{})`。 [cutlass@e8ecfad7 第 843 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L843)

## gett · `::gett`

<a id="gate-33e565a54f8b9c47"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gett.hpp#L129)

## gett · `::gett_epilogue`

<a id="gate-0d5c84e3e444c3eb"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 617 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L617)

<a id="gate-0410ab002973091a"></a> `rank(typename EpilogueParams::LayoutD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 618 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L618)

## gett · `::gett_kernel`

<a id="gate-ed6aec690c81c2c2"></a> `ATensor::rank` 必须等于 `3`。 [cutlass@e8ecfad7 第 60 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gett.hpp#L60)

<a id="gate-8a5df90305a49bff"></a> `BTensor::rank` 必须等于 `3`。 [cutlass@e8ecfad7 第 61 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gett.hpp#L61)

<a id="gate-dff59cd4f371f689"></a> `CTensor::rank` 必须等于 `3`。 [cutlass@e8ecfad7 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gett.hpp#L62)

<a id="gate-8a13c80c596b0e50"></a> `DTensor::rank` 必须等于 `3`。 [cutlass@e8ecfad7 第 59 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gett.hpp#L59)

## gett · `::gett_mainloop`

<a id="gate-0366efb14793ad7d"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 525 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L525)

<a id="gate-c300819d0c925283"></a> `rank(typename MainloopParams::LayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 526 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L526)

## graph_task · `graph_task::graph_task`

<a id="gate-c863df654b525f2c"></a> `*this 的字节数` 必须等于 `graph_task<> 的字节数`。 [cccl@87686768 第 533 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/graph_task.cuh#L533)

## graph_task · `graph_task::operator->*`

<a id="gate-b72f63ef956281da"></a> 当 `条件分支 (fun_invocable_stream_deps &#124;&#124; fun_invocable_stream_non_void_deps)，前项的 else 分支` 生效时，以下任选一项：（`fun_invocable_graph_deps` 必须为真）；（`fun_invocable_graph_non_void_deps` 必须为真）。 [cccl@87686768 第 662 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/graph_task.cuh#L662)

## green_context · `exec_place_green_ctx::exec_place_green_ctx`

<a id="gate-c15aa211b91332cc"></a> 当 `编译分支 _CCCL_CTK_AT_LEAST(12, 4)` 生效时，`exec_place_green_ctx 的字节数` 最大为 `exec_place 的字节数`。 [cccl@87686768 第 465 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/exec/green_context.cuh#L465)

<a id="gate-23c1678b3833faad"></a> 当 `编译分支 _CCCL_CTK_AT_LEAST(12, 4)` 生效时，`exec_place_green_ctx 的字节数` 最大为 `exec_place 的字节数`。 [cccl@87686768 第 472 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/exec/green_context.cuh#L472)

## group_memcpy_async · `::test_fully_specialized`

<a id="gate-1b6ffec1440b0599"></a> 当 `条件分支 (warps.meta_group_rank() == 1)` 生效时，`thread_block_size` 最小为 `64`。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/group_memcpy_async.h#L119)

<a id="gate-156ac0884d5b4a70"></a> 当 `条件分支 (threadIdx.x < 8)` 生效时，`thread_block_size` 最小为 `8`。 [cccl@87686768 第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/group_memcpy_async.h#L137)

## group_memcpy_async · `storage`

<a id="gate-f8e97687d3fc00c2"></a> `size` 最小为 `thread_block_size`。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/group_memcpy_async.h#L29)

## half · `half_t::float`

<a id="gate-3ce7d9b1327c50e9"></a> `float 的字节数` 必须等于 `std::uint32_t 的字节数`。 [cccl@87686768 第 187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/half.cuh#L187)

## half_sqrt_comparison.pass · `if !_LIBCUDACXX_HAS_NVFP16()`

<a id="gate-11735b44724291aa"></a> 当 `编译分支 !_LIBCUDACXX_HAS_NVFP16()` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 17 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/float/half_sqrt_comparison.pass.cpp#L17)

## hash · `::hash_all`

<a id="gate-7672c61d997812ad"></a> 当 `条件分支 (sizeof...(Ts) == 1)，前项的 else 分支` 生效时，`sizeof...(Ts)` 必须不同于 `0`。 [cccl@87686768 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/hash.cuh#L134)

## hashtable_linearprobing · `hashtable_stream_interface::stream_data_allocate`

<a id="gate-9bf796d3f311dbee"></a> 当 `条件分支 (memory_node.is_host())，前项的 else 分支` 生效时，`reserved::kEmpty` 必须等于 `0xffffffff`。 [cccl@87686768 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/hashtable_linearprobing.cuh#L108)

## hgemv_cute · `HgemvConfig`

<a id="gate-3f13c1897f1edd28"></a> 同时满足：（`size(TiledMMA{})` 必须等于 `NumThreads`）；（`size(TiledMMA{})` 最大为 `1024`）。 [LeetCUDA@a7d8838d 第 34 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L34)

## hierarchy_custom_types · `custom_level_test::run`

<a id="gate-35260895fb3bb73b"></a> `cuda::gpu_thread.count(custom_level(), custom_hierarchy)` 必须等于 `2048`。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_custom_types.cu#L66)

<a id="gate-46c2cc3bcf62aa7a"></a> `cuda::gpu_thread.dims(custom_level(), custom_hierarchy)` 必须等于 `dim3(512, 2, 2)`。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_custom_types.cu#L65)

## hierarchy_queries · `::test_static_dims`

<a id="gate-1342608b5087bb9a"></a> 当 `编译分支 SUPPORT_HIERARCHY_QUERIES_H` 生效时，`level.static_dims(args...).x` 必须不同于 `0`。 [cccl@87686768 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/hierarchy_queries.h#L50)

## hierarchy_query_result.pass · `::test`

<a id="gate-e411570ba27206d1"></a> `T&`、`decltype(cuda::std::declval<HQR>()[cuda::std::size_t{}])` 必须满足“类型相同”。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy_query_result.pass.cpp#L52)

<a id="gate-cb3fd8f0168bc8a9"></a> `const T&`、`decltype(cuda::std::declval<const HQR>()[cuda::std::size_t{}])` 必须满足“类型相同”。 [cccl@87686768 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy_query_result.pass.cpp#L41)

<a id="gate-4cded51385b4d067"></a> `typename HQR::value_type`、`T` 必须满足“类型相同”。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy_query_result.pass.cpp#L26)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
