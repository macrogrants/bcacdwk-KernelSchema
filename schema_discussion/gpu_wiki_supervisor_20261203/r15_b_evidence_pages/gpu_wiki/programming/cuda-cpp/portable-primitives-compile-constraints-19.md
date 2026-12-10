# PORTABLE primitives · 编译时的形状与类型条件（19）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## segmented_sort · `device_three_way_partition_policy`

<a id="gate-bd35e7d82f5eaefa"></a> `OffsetT 的字节数` 必须等于 `cuda::std::int64_t 的字节数`。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/segmented_sort.cu#L47)

<a id="gate-c204b8121a26e258"></a> `cub::detail::choose_signed_offset_t<OffsetT>`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/segmented_sort.cu#L43)

## set_exp.pass · `::test_fp_set_exp`

<a id="gate-3a966b53686155f5"></a> `decltype(cuda::std::__fp_set_exp(cuda::std::declval<T>()`、`int{0})), T` 必须满足“类型相同”。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/decompose/set_exp.pass.cpp#L31)

## sign_mask.pass · `::test_fp_sign_mask`

<a id="gate-f7bef9a6ef6550ef"></a> `cuda::std::remove_cv_t<decltype(cuda::std::__fp_sign_mask_of_v<T>)>`、`cuda::std::__fp_storage_t<Fmt>` 必须满足“类型相同”。 [cccl@87686768 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L24)

<a id="gate-ec82e7823efaa8ab"></a> `cuda::std::remove_cv_t<decltype(cuda::std::__fp_sign_mask_v<Fmt>)>`、`cuda::std::__fp_storage_t<Fmt>` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L22)

## sincos.pass · `::test_type`

<a id="gate-e7452ba358e7d7f4"></a> `Result`、`decltype(result.cos)` 必须满足“类型相同”。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/sincos.pass.cpp#L62)

<a id="gate-a2dd6fca948a7be6"></a> `Result`、`decltype(result.sin)` 必须满足“类型相同”。 [cccl@87686768 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/sincos.pass.cpp#L61)

<a id="gate-3f3993c0440c7be8"></a> `cuda::sincos_result<Result>`、`decltype(cuda::sincos(T{}))` 必须满足“类型相同”。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/sincos.pass.cpp#L55)

## slice · `::make_slice`

<a id="gate-6555f138306e3d96"></a> `sizeof...(Extents)` 必须等于 `Result::rank()`。 [cccl@87686768 第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/slice.cuh#L171)

<a id="gate-e8a92bfd3d86b3ff"></a> `sizeof...(Extents)` 必须等于 `sizeof...(Strides) + 1`。 [cccl@87686768 第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/slice.cuh#L148)

## slice · `::pin`

<a id="gate-b405e74e79bc1c92"></a> 当 `条件分支 (rank == 0)，前项的 else 分支，条件分支 (rank == 1)，前项的 else 分支，条件分支 (rank == 2)，前项的 else 分支` 生效时，`rank` 必须等于 `3`。 [cccl@87686768 第 854 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/slice.cuh#L854)

## slice · `::unpin`

<a id="gate-87e8ac60f4bf2fef"></a> 当 `条件分支 (rank == 0)，前项的 else 分支，条件分支 (rank == 1)，前项的 else 分支，条件分支 (rank == 2)，前项的 else 分支` 生效时，`rank` 必须等于 `3`。 [cccl@87686768 第 928 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/slice.cuh#L928)

## slice · `shape_of`

<a id="gate-39612d1bae52d426"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 STF_HAS_UNITTEST_WITH_ARGS` 生效时，`s::rank()` 必须等于 `3`。 [cccl@87686768 第 635 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/slice.cuh#L635)

## slice · `shape_of<mdspan<T, P...>>::get_data_dims`

<a id="gate-29ba0d6075fd87d2"></a> `rank()` 必须小于 `5`。 [cccl@87686768 第 563 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/slice.cuh#L563)

## slice · `shape_of<mdspan<T, P...>>::shape_of`

<a id="gate-3cd4ee00d615a1a2"></a> `sizeof...(sizes) + 1` 必须等于 `rank()`。 [cccl@87686768 第 459 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/slice.cuh#L459)

## slice · `slice_graph_interface::data_allocate`

<a id="gate-1a56068a55c97ddd"></a> `dimensions` 最大为 `4`。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/interfaces/slice.cuh#L109)

## slice · `slice_stream_interface::data_allocate`

<a id="gate-e6880cb7b67e67da"></a> `dimensions` 最大为 `4`。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/slice.cuh#L116)

## slice · `slice_stream_interface::slice_stream_interface`

<a id="gate-260c3835adb105bc"></a> `dimensions` 必须等于 `0`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/slice.cuh#L52)

## slice_reduction_ops · `::slice_reduction_op_init_kernel`

<a id="gate-ce5164c5fe9b64e8"></a> 当 `编译分支 _CCCL_DOXYGEN_INVOKED，条件分支 (dimensions == 1)，前项的 else 分支，条件分支 (dimensions == 2)，前项的 else 分支` 生效时，以下任选一项：（`dimensions` 必须等于 `1`）；（`dimensions` 必须等于 `2`）。 [cccl@87686768 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/slice_reduction_ops.cuh#L88)

## slice_reduction_ops · `::slice_reduction_op_kernel`

<a id="gate-88e0f161b5b75f19"></a> 当 `编译分支 _CCCL_DOXYGEN_INVOKED，条件分支 (dimensions == 1)，前项的 else 分支，条件分支 (dimensions == 2)，前项的 else 分支` 生效时，以下任选一项：（`dimensions` 必须等于 `1`）；（`dimensions` 必须等于 `2`）。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/slice_reduction_ops.cuh#L59)

## slice_reduction_ops · `slice_reduction_op::init_op`

<a id="gate-a523688747d49169"></a> 当 `条件分支 (e.affine_data_place().is_host())，条件分支 (dimensions == 1)，前项的 else 分支，条件分支 (dimensions == 2)，前项的 else 分支` 生效时，以下任选一项：（`dimensions` 必须等于 `1`）；（`dimensions` 必须等于 `2`）。 [cccl@87686768 第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/slice_reduction_ops.cuh#L182)

## slice_reduction_ops · `slice_reduction_op::op`

<a id="gate-f2c08ca57218a606"></a> 当 `条件分支 (e.affine_data_place().is_host())，条件分支 (dimensions == 1)，前项的 else 分支，条件分支 (dimensions == 2)，前项的 else 分支` 生效时，以下任选一项：（`dimensions` 必须等于 `1`）；（`dimensions` 必须等于 `2`）。 [cccl@87686768 第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/slice_reduction_ops.cuh#L141)

## spec_chrono_abi.pass · `::test`

<a id="gate-5f2c1e27870e053a"></a> `cuda::std::__fmt_spec_chrono 的字节数` 必须等于 `2`。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.formatter/format.formatter.spec/spec_chrono_abi.pass.cpp#L59)

## spec_fields_abi.pass · `::test`

<a id="gate-43982e49f565446b"></a> `cuda::std::__fmt_spec_fields 的字节数` 必须等于 `2`。 [cccl@87686768 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.formatter/format.formatter.spec/spec_fields_abi.pass.cpp#L61)

## spec_parser_abi.pass · `::test_type`

<a id="gate-97e38ddcb0602062"></a> `cuda::std::__fmt_spec_parser<CharT> 的字节数` 必须等于 `16`。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.formatter/format.formatter.spec/spec_parser_abi.pass.cpp#L97)

## spec_std_abi.pass · `::test`

<a id="gate-66d5475a0efd4cee"></a> `cuda::std::__fmt_spec_std 的字节数` 必须等于 `2`。 [cccl@87686768 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.formatter/format.formatter.spec/spec_std_abi.pass.cpp#L54)

## star.pass · `::testType`

<a id="gate-adb8329ad933d7ba"></a> `noexcept(*iter)` 必须等于 `!cuda::std::same_as<T, NotNoexceptCopy>`。 [cccl@87686768 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/star.pass.cpp#L89)

<a id="gate-ddf177b7f40ef61e"></a> `noexcept(*iter)` 必须等于 `!cuda::std::same_as<T, NotNoexceptCopy>`。 [cccl@87686768 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/star.pass.cpp#L98)

<a id="gate-4603049f7f633e0a"></a> `noexcept(*iter)` 必须等于 `!cuda::std::same_as<T, NotNoexceptCopy>`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/star.pass.cpp#L105)

<a id="gate-1c564bf56ad2be8b"></a> `noexcept(*iter)` 必须等于 `!cuda::std::same_as<T, NotNoexceptCopy>`。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/star.pass.cpp#L112)

## static · `::main`

<a id="gate-565d1c9c4cfd6e4b"></a> `0` 必须为真。 [cccl@87686768 第 17 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/static_error_checks/static.cu#L17)

## static_for.pass · `Op::operator()`

<a id="gate-9b2fb2d9450e5ffd"></a> `ExpectedType`、`decltype(index())` 必须满足“类型相同”。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utility/static_for.pass.cpp#L29)

## stem_kernels · `::stem_prep_paged_kv_qkpertoken_perhead_vperhead_kernel`

<a id="gate-1f008db6d7b33ae9"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kBlockSize` 可被 `kRowsPerScaleChunk` 整除。 [hpc-ops@383b07ad 第 192 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L192)

<a id="gate-14a146a14f7c1fa9"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kDimQK` 可被 `32` 整除。 [hpc-ops@383b07ad 第 188 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L188)

<a id="gate-2418254bfc67dc0e"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kDimV` 可被 `32` 整除。 [hpc-ops@383b07ad 第 189 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L189)

<a id="gate-7861aaa64246e80b"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，同时满足：（`kSamplePerBlock` 最小为 `1`）；（`kSamplePerBlock` 最大为 `32`）。 [hpc-ops@383b07ad 第 190 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L190)

<a id="gate-74fa1d42598d53bd"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kStemBlockSize` 可被 `kBlockSize` 整除。 [hpc-ops@383b07ad 第 187 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L187)

<a id="gate-94bc700a6426152e"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kStemBlockSize` 可被 `kStride` 整除。 [hpc-ops@383b07ad 第 186 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L186)

## stem_kernels · `::stem_prep_paged_kv_qpertoken_perhead_kvpertensor_kernel`

<a id="gate-4cd25c84c2542c66"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kDimQK` 可被 `32` 整除。 [hpc-ops@383b07ad 第 46 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L46)

<a id="gate-63fc8afe934bc080"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kDimV` 可被 `32` 整除。 [hpc-ops@383b07ad 第 47 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L47)

<a id="gate-81a4181a64292a5a"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，同时满足：（`kSamplePerBlock` 最小为 `1`）；（`kSamplePerBlock` 最大为 `32`）。 [hpc-ops@383b07ad 第 48 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L48)

<a id="gate-ef057a28f4d66ee3"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kStemBlockSize` 可被 `kBlockSize` 整除。 [hpc-ops@383b07ad 第 45 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L45)

<a id="gate-294d8ab624aab872"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kStemBlockSize` 可被 `kStride` 整除。 [hpc-ops@383b07ad 第 44 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L44)

## stem_kernels · `::stem_prep_varlen_kv_kernel`

<a id="gate-1dc3028d138aa563"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kDimQK` 可被 `32` 整除。 [hpc-ops@383b07ad 第 341 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L341)

<a id="gate-522f9b541339ba38"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kDimV` 可被 `32` 整除。 [hpc-ops@383b07ad 第 342 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L342)

<a id="gate-b598f88fb1773330"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，同时满足：（`kSamplePerBlock` 最小为 `1`）；（`kSamplePerBlock` 最大为 `32`）。 [hpc-ops@383b07ad 第 343 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L343)

<a id="gate-dd1fdc12d7d42031"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kStemBlockSize` 可被 `kStride` 整除。 [hpc-ops@383b07ad 第 340 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L340)

## stem_kernels · `::stem_prep_varlen_q_kernel`

<a id="gate-6e5fcba0028cc152"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kDimQK` 可被 `32` 整除。 [hpc-ops@383b07ad 第 573 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L573)

<a id="gate-b33df61785fa0a7e"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kElemsPerThread` 必须等于 `4`。 [hpc-ops@383b07ad 第 576 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L576)

<a id="gate-3222ddcdbc35b1c7"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，同时满足：（`kSamplePerBlock` 最小为 `1`）；（`kSamplePerBlock` 最大为 `32`）。 [hpc-ops@383b07ad 第 574 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L574)

<a id="gate-57203d4cfa156e59"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，`kStemBlockSize` 可被 `kStride` 整除。 [hpc-ops@383b07ad 第 572 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L572)

## stem_kernels · `::stem_tpd_kernel`

<a id="gate-fe9ecf754c7475cb"></a> 当 `编译分支 SRC_STEM_STEM_KERNELS_CUH_` 生效时，以下任选一项：（`kWPR` 必须等于 `1`）；（`kWPC` 必须等于 `kWPR`）。 [hpc-ops@383b07ad 第 1142 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L1142)

## storage.pass · `::test_fp_storage`

<a id="gate-d4a9f0480cb1d23a"></a> `alignof(Storage)` 必须等于 `alignof(T)`。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/storage.pass.cpp#L29)

<a id="gate-fb1109e171e4a946"></a> `Storage` 必须满足整型条件。 [cccl@87686768 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/storage.pass.cpp#L27)

<a id="gate-b3dc6c72a6cff62a"></a> `Storage`、`decltype(cuda::std::__fp_get_storage(T{}))` 必须满足“类型相同”。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/storage.pass.cpp#L31)

<a id="gate-df10153224a8e2ae"></a> `T`、`decltype(cuda::std::__fp_from_storage<T>(Storage{}))` 必须满足“类型相同”。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/storage.pass.cpp#L36)

<a id="gate-fe9713af6f211afd"></a> `Storage 的字节数` 必须等于 `T 的字节数`。 [cccl@87686768 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/storage.pass.cpp#L28)

## stream_ref.equality.pass · `::test`

<a id="gate-5244b8f3eaab54de"></a> `noexcept(left` 必须不同于 `right)`。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.equality.pass.cpp#L21)

<a id="gate-56340f499cc49590"></a> `noexcept(left` 必须等于 `right)`。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.equality.pass.cpp#L20)

## stream_task · `stream_task::operator->*`

<a id="gate-d3257e4984b04767"></a> 当 `条件分支 (::std::is_invocable_v<Fun, cudaStream_t, Data...>)，前项的 else 分支，条件分支 (reserved::is_applicable_v<Fun, reserved::remove_void_interface_from_pack_t<cudaStream_t, Data...>>)，前项的 else 分支` 生效时，以下任选一项：（`fun_invocable_task_deps` 必须为真）；（`fun_invocable_task_non_void_deps` 必须为真）。 [cccl@87686768 第 597 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_task.cuh#L597)

## stream_task · `stream_task::stream_task`

<a id="gate-ac34bcc876ad0ee0"></a> `*this 的字节数` 必须等于 `stream_task<> 的字节数`。 [cccl@87686768 第 481 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_task.cuh#L481)

## stride · `::compact_major`

<a id="gate-838b2884a36a605c"></a> 当 `条件分支 (is_tuple<Current>::value)` 生效时，`Shape` 必须满足元组类型条件。 [cutlass@e8ecfad7 第 352 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L352)

<a id="gate-425cb4c19af22720"></a> 当 `条件分支 (is_tuple<Current>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Current>::value`。 [cutlass@e8ecfad7 第 353 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L353)

## stride · `::compact_order`

<a id="gate-5b04bfc2c6324165"></a> 当 `条件分支 (is_tuple<Order>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Order>::value`。 [cutlass@e8ecfad7 第 416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L416)

## stride · `::crd2crd`

<a id="gate-8a47c1f536e1da9f"></a> 当 `条件分支 (is_tuple<Coord>::value && is_tuple<SShape>::value && is_tuple<DShape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<DShape>::value`。 [cutlass@e8ecfad7 第 262 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L262)

<a id="gate-c48309453cd32d3e"></a> 当 `条件分支 (is_tuple<Coord>::value && is_tuple<SShape>::value && is_tuple<DShape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<SShape>::value`。 [cutlass@e8ecfad7 第 261 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L261)

## stride · `::crd2idx`

<a id="gate-25fac40a18739613"></a> 当 `条件分支 (is_integral<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L158)

<a id="gate-43408102efa975e0"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Coord 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L112)

<a id="gate-5134e256f4ca66e7"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size< Shape>::value`。 [cutlass@e8ecfad7 第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L108)

<a id="gate-5cbce1463c15385e"></a> 当 `条件分支 (is_integral<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value)，前项的 else 分支` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<Shape>::value`。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L160)

<a id="gate-2e6ba92777573276"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@e8ecfad7 第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L109)

<a id="gate-c86e69032432735b"></a> 当 `条件分支 (is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@e8ecfad7 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L116)

## stride · `::idx2crd`

<a id="gate-fc0524168ef53951"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Index 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L195)

<a id="gate-0f539b78e232d3d3"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Index 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 236 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L236)

<a id="gate-4dcb14b792e9cee7"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size< Shape>::value`。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L191)

<a id="gate-d3a8eb44931448d0"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size<Shape>::value`。 [cutlass@e8ecfad7 第 233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L233)

<a id="gate-3926286ca9f5deec"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L192)

<a id="gate-fbc8ba1abd852dcb"></a> 当 `条件分支 (is_tuple<Index>::value)，前项的 else 分支，条件分支 (is_tuple<Shape>::value)，条件分支 (is_tuple<Stride>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@e8ecfad7 第 200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L200)

## string.cons.pass · `::test_with_custom_type_traits`

<a id="gate-2907001a5cba15b4"></a> `typename CudaSV::traits_type`、`custom_type_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L87)

<a id="gate-55df5c6e217f49e9"></a> `typename CudaSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L86)

<a id="gate-96fbd57de9649a89"></a> `typename HostS::traits_type`、`custom_type_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L85)

<a id="gate-72a872e628b8e7f7"></a> `typename HostS::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L84)

## string.cons.pass · `::test_with_default_type_traits`

<a id="gate-2904a52facde8a02"></a> `typename CudaSV::traits_type`、`cuda::std::char_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L35)

<a id="gate-e061179e105115a8"></a> `typename CudaSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L34)

<a id="gate-02482fbad7d856f0"></a> `typename HostS::traits_type`、`std::char_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L33)

<a id="gate-ef8d218446615f00"></a> `typename HostS::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L32)

## string.view.cons.pass · `::test_with_custom_type_traits`

<a id="gate-7c2a7e3ac0486552"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::traits_type`、`custom_type_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L88)

<a id="gate-3b011a6e18a5f0e3"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L87)

<a id="gate-20281c6b679ebf11"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostSV::traits_type`、`custom_type_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L86)

<a id="gate-ce1472cd0677e0ba"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L85)

## string.view.cons.pass · `::test_with_default_type_traits`

<a id="gate-2d83690b9fc1ad14"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::traits_type`、`cuda::std::char_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L36)

<a id="gate-c7636054d3140795"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L35)

<a id="gate-bf76cffac58ebd63"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostSV::traits_type`、`std::char_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L34)

<a id="gate-e5b38dca4de707c6"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L33)

## sub_overflow.pass · `::test`

<a id="gate-3d0753dc43e07a5e"></a> `decltype(cuda::sub_overflow<unsigned>(cuda::std::declval<unsigned&>()`、`int{}, int{})), bool` 必须满足“类型相同”。 [cccl@87686768 第 208 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/sub_overflow.pass.cpp#L208)

## sub_overflow.pass · `::test_type`

<a id="gate-3da566e47c6fa3d5"></a> `decltype(cuda::sub_overflow<Result>(Lhs{}`、`Rhs{})), cuda::overflow_result<Result>` 必须满足“类型相同”。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/sub_overflow.pass.cpp#L51)

## subbyte_reference · `ConstSubbyteReference`

<a id="gate-19080527745cdb5e"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [cutlass@e8ecfad7 第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L113)

<a id="gate-fd99a032120a8122"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [hpc-ops@383b07ad 第 113 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L113)

<a id="gate-0c98db1f3fb17baa"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<StorageVec>::value`。 [cutlass@e8ecfad7 第 1059 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L1059)

<a id="gate-1bdfdf23828bb741"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<StorageVec>::value`。 [hpc-ops@383b07ad 第 1056 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L1056)

## subbyte_reference · `StorageContainerCalculator`

<a id="gate-041aa091bcba7271"></a> `kContainerTypeNumBits` 必须不同于 `0`。 [cutlass@e8ecfad7 第 73 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L73)

<a id="gate-769bcb8af0261226"></a> `kContainerTypeNumBits` 必须不同于 `0`。 [hpc-ops@383b07ad 第 73 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L73)

<a id="gate-c8b9f5cfc0655526"></a> `kContainerTypeNumBits % sizeof_bits<Element>::value` 必须等于 `0`。 [cutlass@e8ecfad7 第 65 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L65)

<a id="gate-f6d98cd48bc288ee"></a> `kContainerTypeNumBits % sizeof_bits<Element>::value` 必须等于 `0`。 [hpc-ops@383b07ad 第 65 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L65)

<a id="gate-4963fcd82203444e"></a> `kContainerTypeNumBytes` 必须不同于 `0`。 [cutlass@e8ecfad7 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L75)

<a id="gate-d4767fd184c02048"></a> `kContainerTypeNumBytes` 必须不同于 `0`。 [hpc-ops@383b07ad 第 75 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L75)

<a id="gate-e1845846fe5e86c2"></a> `kContainerTypeNumLogicalElements` 必须不同于 `0`。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L74)

<a id="gate-7574efa129650d43"></a> `kContainerTypeNumLogicalElements` 必须不同于 `0`。 [hpc-ops@383b07ad 第 74 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L74)

## subbyte_reference · `SubbyteReference`

<a id="gate-3a26bb2fd543285e"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [cutlass@e8ecfad7 第 359 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L359)

<a id="gate-1781830324fd70e1"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [hpc-ops@383b07ad 第 359 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L359)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
