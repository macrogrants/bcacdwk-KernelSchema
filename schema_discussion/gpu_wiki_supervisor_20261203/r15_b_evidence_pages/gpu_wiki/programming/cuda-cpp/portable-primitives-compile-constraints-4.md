# PORTABLE primitives · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## compute_capability.pass · `::test`

<a id="gate-4ea4c39e7058a583"></a> `noexcept(operator` 最大为 `(cuda::compute_capability{}, cuda::compute_capability{}))`。 [cccl@87686768 第 200 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L200)

<a id="gate-f76776746442775b"></a> `noexcept(operator` 必须等于 `(cuda::compute_capability{}, cuda::compute_capability{}))`。 [cccl@87686768 第 197 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L197)

<a id="gate-fbd6a3fa66e09f11"></a> `noexcept(operator` 最小为 `(cuda::compute_capability{}, cuda::compute_capability{}))`。 [cccl@87686768 第 202 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L202)

## compute_capability.pass · `::test_current`

<a id="gate-b8136c0d4f879d86"></a> `cuda::compute_capability`、`decltype(cuda::device::current_compute_capability())` 必须满足“类型相同”。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L20)

## concat_mla · `::ConcatMLAKKernel`

<a id="gate-fd9656b495da5fa3"></a> 当 `编译分支 FLASHINFER_CONCAT_MLA_CUH_` 生效时，`NopeVec 的字节数 * 32` 必须等于 `QK_NOPE_HEAD_DIM * DType 的字节数`。 [flashinfer@0cb2bc9b 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/concat_mla.cuh#L162)

<a id="gate-5c08e8395a8b9304"></a> 当 `编译分支 FLASHINFER_CONCAT_MLA_CUH_` 生效时，`RopeVec 的字节数 * 32` 必须等于 `QK_ROPE_HEAD_DIM * DType 的字节数`。 [flashinfer@0cb2bc9b 第 163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/concat_mla.cuh#L163)

## configuration · `::dynamic_shared_memory`

<a id="gate-f67328fd41d73e52"></a> 当 `编译分支 _CUDA___LAUNCH_CONFIGURATION_H，编译分支 _CCCL_HAS_CTK() && !_CCCL_COMPILER(NVRTC)，编译分支 _CCCL_CUDA_COMPILATION()` 生效时，`_Opt`、`__detail::option_not_found` 必须不满足“类型相同”。 [cccl@87686768 第 800 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/configuration.h#L800)

## configuration · `S`

<a id="gate-f50d43214bb40720"></a> `cuda::block.count(cuda::grid, config)` 必须等于 `2`。 [cccl@87686768 第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/configuration.cu#L204)

<a id="gate-8911a3f90aae2827"></a> `::cuda::std::remove_cvref_t<decltype(config_no_dims.hierarchy())>`、`cuda::__empty_hierarchy` 必须满足“类型相同”。 [cccl@87686768 第 213 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/configuration.cu#L213)

<a id="gate-e73307f1a1cfe767"></a> `decltype(combined)`、`decltype(combined_other_way)` 必须满足“类型相同”。 [cccl@87686768 第 232 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/configuration.cu#L232)

<a id="gate-9b259f2b42d25558"></a> `decltype(combined)`、`decltype(combined_with_empty)` 必须满足“类型相同”。 [cccl@87686768 第 233 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/configuration.cu#L233)

<a id="gate-2a3fb156042741aa"></a> `decltype(combined)`、`decltype(cuda::make_config(grid, block, cuda::launch_priority(2)))` 必须满足“类型相同”。 [cccl@87686768 第 230 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/configuration.cu#L230)

<a id="gate-d13aec0d49bccd48"></a> `decltype(combined)`、`decltype(empty_with_combined)` 必须满足“类型相同”。 [cccl@87686768 第 234 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/configuration.cu#L234)

<a id="gate-f92af0df9c3c2513"></a> `decltype(combined.hierarchy())`、`decltype(combined_with_extra_option.hierarchy())` 必须满足“类型相同”。 [cccl@87686768 第 250 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/configuration.cu#L250)

<a id="gate-56135947315ef996"></a> `cuda::std::tuple_size_v<::cuda::std::remove_cvref_t<decltype(combined_with_extra_option.options())>>` 必须等于 `2`。 [cccl@87686768 第 252 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/configuration.cu#L252)

## configuration · `_CCCL_DECLSPEC_EMPTY_BASES`

<a id="gate-b0e4c7a301b9d8bf"></a> 当 `编译分支 _CUDA___LAUNCH_CONFIGURATION_H，编译分支 _CCCL_HAS_CTK() && !_CCCL_COMPILER(NVRTC)` 生效时，`::cuda::std::rank_v<_Tp>` 最大为 `1`。 [cccl@87686768 第 248 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/configuration.h#L248)

<a id="gate-64974196e0e7ce4e"></a> 当 `编译分支 _CUDA___LAUNCH_CONFIGURATION_H，编译分支 _CCCL_HAS_CTK() && !_CCCL_COMPILER(NVRTC)` 生效时，`_Tp 的字节数` 最大为 `__max_portable_dyn_smem_size`。 [cccl@87686768 第 386 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/configuration.h#L386)

## constants · `::TEST`

<a id="gate-e4b5c041e2fba5d1"></a> `CuTe_core / MakeIntegerSequence`。 `c_type`、`expected_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 43 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/constants.cpp#L43)

<a id="gate-4180c0078f38e5d8"></a> `CuTe_core / MakeIntegerSequence`。 `c_type`、`expected_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 54 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/constants.cpp#L54)

<a id="gate-b3d0cad81ba689f0"></a> `CuTe_core / MakeIntegerSequence`。 `typename c_type::value_type`、`int64_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 55 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/constants.cpp#L55)

<a id="gate-f59f7b40aa8bc08b"></a> `CuTe_core / MakeIntegerSequence`。 `typename c_type::value_type`、`uint32_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 44 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/constants.cpp#L44)

## constructor.pass · `::test`

<a id="gate-1968bac4c7318df8"></a> `cuda::std::is_default_constructible_v<zip_function>` 必须等于 `cuda::std::is_default_constructible_v<Fn>`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/zip_function/constructor.pass.cpp#L46)

<a id="gate-aa9644803c8efa76"></a> `cuda::std::is_nothrow_constructible_v<zip_function, const Fn&>` 必须等于 `cuda::std::is_nothrow_copy_constructible_v<Fn>`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/zip_function/constructor.pass.cpp#L52)

<a id="gate-a48dcc22fa550063"></a> `cuda::std::is_nothrow_default_constructible_v<zip_function>` 必须等于 `cuda::std::is_nothrow_default_constructible_v<Fn>`。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/zip_function/constructor.pass.cpp#L47)

## context · `unified_task`

<a id="gate-a84ce429fe09739f"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 !defined(CUDASTF_DISABLE_CODE_GENERATION) && _CCCL_CUDA_COMPILATION()` 生效时，`decltype(A)`、`slice<const double>` 必须满足“类型相同”。 [cccl@87686768 第 1416 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/context.cuh#L1416)

<a id="gate-626e60fc4eec1a12"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(t1)`、`::std::tuple<int, int>` 必须满足“类型相同”。 [cccl@87686768 第 1473 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/context.cuh#L1473)

<a id="gate-7cd07df5f5df00fb"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(t2)`、`::std::tuple<int, int>` 必须满足“类型相同”。 [cccl@87686768 第 1486 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/context.cuh#L1486)

## contraction · `ContractionKernel::make_stride_tuple`

<a id="gate-4e364316bb02c094"></a> `Rank` 必须大于 `1`。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/kernel/thread/contraction.hpp#L71)

## cp_async · `::cp_async`

<a id="gate-addd4142068d40a5"></a> 以下任选一项：（`kBytes` 必须等于 `16`）；（`kBytes` 必须等于 `8`）。 [ffpa-attn@3f960c61 第 32 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/cp_async.cuh#L32)

## cp_async · `::cp_async_zfill`

<a id="gate-ee9936a77fd749dd"></a> 以下任选一项：（`kBytes` 必须等于 `16`）；（`kBytes` 必须等于 `8`）。 [ffpa-attn@3f960c61 第 56 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/cp_async.cuh#L56)

## cp_async · `::load`

<a id="gate-01857eec3e885023"></a> 当 `编译分支 FLASHINFER_CP_ASYNC_CUH_` 生效时，以下任选一项：（`num_bits` 必须等于 `128`）；（`num_bits` 必须等于 `256`）。 [flashinfer@0cb2bc9b 第 152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/cp_async.cuh#L152)

## cp_async · `::pred_load`

<a id="gate-b7349d2031dff853"></a> 当 `编译分支 FLASHINFER_CP_ASYNC_CUH_` 生效时，以下任选一项：（`num_bits` 必须等于 `128`）；（`num_bits` 必须等于 `256`）。 [flashinfer@0cb2bc9b 第 175 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/cp_async.cuh#L175)

## cp_async_shared_global · `::__cp_async_shared_global`

<a id="gate-cf17e61584f066ac"></a> 当 `编译分支 _CCCL_CUDA_COMPILATION()，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 1)` 生效时，以下任选一项：（`_Copy_size` 必须等于 `4`）；（`_Copy_size` 必须等于 `8`）；（`_Copy_size` 必须等于 `16`）。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/cp_async_shared_global.h#L47)

<a id="gate-d1e40b564a4658ad"></a> 当 `编译分支 _CCCL_CUDA_COMPILATION()，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 1)，前项的 else 分支` 生效时，以下任选一项：（`_Copy_size` 必须等于 `4`）；（`_Copy_size` 必须等于 `8`）；（`_Copy_size` 必须等于 `16`）。 [cccl@87686768 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/cp_async_shared_global.h#L95)

## cp_async_shared_global · `::__cp_async_shared_global_mechanism`

<a id="gate-34f416a554284d2f"></a> 当 `编译分支 _CCCL_CUDA_COMPILATION()` 生效时，`4` 最大为 `_Alignment`。 [cccl@87686768 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/cp_async_shared_global.h#L127)

## ctor.default.pass · `::mixin_accessor`

<a id="gate-06736073339c4f6d"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.default.pass.cpp#L112)

<a id="gate-14e4059d3b2f2d12"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.default.pass.cpp#L131)



<a id="gate-e082f11e9e34494d"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.default.pass.cpp#L112)

<a id="gate-388e29e87310f1ba"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.default.pass.cpp#L131)

<a id="gate-1d904e67cf9c0a35"></a> `cuda::std::is_default_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须不同于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.default.pass.cpp#L115)

<a id="gate-9d36741492a10dea"></a> `cuda::std::is_default_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须不同于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.default.pass.cpp#L134)



<a id="gate-e9777fecc3ca2304"></a> `cuda::std::is_default_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须不同于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.default.pass.cpp#L115)

<a id="gate-c7cac88f2e9db30f"></a> `cuda::std::is_default_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须不同于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.default.pass.cpp#L134)

## ctor.default.pass · `::test`

<a id="gate-a8d82c05689ec331"></a> `cuda::std::is_nothrow_default_constructible_v<box<T, int, int>>` 必须等于 `is_nothrow`。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.default.pass.cpp#L42)

<a id="gate-fbf088e2ef408ca7"></a> `cuda::std::is_nothrow_default_constructible_v<box<T, int>>` 必须等于 `is_nothrow`。 [cccl@87686768 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.default.pass.cpp#L37)

<a id="gate-3b537337eaba4b15"></a> `cuda::std::is_nothrow_default_constructible_v<box<T>>` 必须等于 `is_nothrow`。 [cccl@87686768 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.default.pass.cpp#L32)

## ctor.default.pass · `::test_mdspan_types`

<a id="gate-a61df248731ab6f8"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.default.pass.cpp#L48)

<a id="gate-f4ca0cac2746f587"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.default.pass.cpp#L72)



<a id="gate-109b366f74d96647"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.default.pass.cpp#L48)

<a id="gate-0a8d48ee594afbdd"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.default.pass.cpp#L72)

<a id="gate-ce11517f8bb64eff"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.default.pass.cpp#L47)

<a id="gate-e56a37e40b66e2fb"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.default.pass.cpp#L71)

<a id="gate-97e0f24645c0dc02"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.default.pass.cpp#L49)

<a id="gate-0ff2fc29603929dd"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.default.pass.cpp#L74)

<a id="gate-3cddbd8b22427aff"></a> `hc` 必须等于 `cuda::std::is_default_constructible<H>::value`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.default.pass.cpp#L46)

<a id="gate-e562aeb9b0cb29ba"></a> `hc` 必须等于 `cuda::std::is_default_constructible<H>::value`。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.default.pass.cpp#L70)



<a id="gate-041064c5d09431c8"></a> `hc` 必须等于 `cuda::std::is_default_constructible<H>::value`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.default.pass.cpp#L46)

<a id="gate-617f286f2fabe1a2"></a> `hc` 必须等于 `cuda::std::is_default_constructible<H>::value`。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.default.pass.cpp#L70)

<a id="gate-2b43113d1dc13546"></a> `hc` 必须等于 `cuda::std::is_default_constructible<H>::value`。 [cccl@87686768 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.default.pass.cpp#L45)

<a id="gate-c36fd58ae794e0f5"></a> `hc` 必须等于 `cuda::std::is_default_constructible<H>::value`。 [cccl@87686768 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.default.pass.cpp#L69)

<a id="gate-eca54ec7accbe166"></a> `hc` 必须等于 `cuda::std::is_default_constructible_v<H>`。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.default.pass.cpp#L47)

<a id="gate-9800b0da2df6480f"></a> `hc` 必须等于 `cuda::std::is_default_constructible_v<H>`。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.default.pass.cpp#L72)

<a id="gate-734bbcdd70cc8f7f"></a> `mc` 必须等于 `cuda::std::is_default_constructible<M>::value`。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.default.pass.cpp#L47)

<a id="gate-4895cd9bb8dfcadb"></a> `mc` 必须等于 `cuda::std::is_default_constructible<M>::value`。 [cccl@87686768 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.default.pass.cpp#L71)



<a id="gate-2141bae27bf89a7c"></a> `mc` 必须等于 `cuda::std::is_default_constructible<M>::value`。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.default.pass.cpp#L47)

<a id="gate-1a191829f2c5241d"></a> `mc` 必须等于 `cuda::std::is_default_constructible<M>::value`。 [cccl@87686768 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.default.pass.cpp#L71)

<a id="gate-c092d8e932cb3abe"></a> `mc` 必须等于 `cuda::std::is_default_constructible<M>::value`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.default.pass.cpp#L46)

<a id="gate-766d14be80ebadc0"></a> `mc` 必须等于 `cuda::std::is_default_constructible<M>::value`。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.default.pass.cpp#L70)

<a id="gate-278640a854587dba"></a> `mc` 必须等于 `cuda::std::is_default_constructible_v<M>`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.default.pass.cpp#L48)

<a id="gate-940b86efb656df1b"></a> `mc` 必须等于 `cuda::std::is_default_constructible_v<M>`。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.default.pass.cpp#L73)

<a id="gate-5d9b6f2798c3be3b"></a> 当 `编译分支 !TEST_COMPILER(GCC)` 生效时，`noexcept(MDS())` 必须等于 `(noexcept(H()) && noexcept(M()) && noexcept(A()))`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.default.pass.cpp#L52)


<a id="gate-690bc8c549a37051"></a> 当 `编译分支 !TEST_COMPILER(GCC)` 生效时，`noexcept(MDS())` 必须等于 `(noexcept(H()) && noexcept(M()) && noexcept(A()))`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.default.pass.cpp#L52)

<a id="gate-6f389fe68350bc6e"></a> 当 `编译分支 !TEST_COMPILER(GCC)` 生效时，`noexcept(MDS())` 必须等于 `(noexcept(H()) && noexcept(M()) && noexcept(A()))`。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.default.pass.cpp#L51)

<a id="gate-80d965d469dbf7c1"></a> 当 `编译分支 !TEST_COMPILER(GCC)` 生效时，`noexcept(MDS())` 必须等于 `(noexcept(H()) && noexcept(M()) && noexcept(A()))`。 [cccl@87686768 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.default.pass.cpp#L53)

## ctor.dh_array.pass · `::mixin_accessor`

<a id="gate-ca548bf8a466cc02"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L189)

<a id="gate-972cdbbfc46e2711"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L204)



<a id="gate-3f09c8285c6c25c8"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L189)

<a id="gate-2ad5c17a721d9a58"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L204)

## ctor.dh_array.pass · `::test`

<a id="gate-140a40f43d52df23"></a> `const IntType&`、`unsigned` 必须不满足“可转换到后者”。 [cccl@87686768 第 228 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L228)


<a id="gate-6964f627da9d1b4b"></a> `const IntType&`、`unsigned` 必须不满足“可转换到后者”。 [cccl@87686768 第 228 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L228)

<a id="gate-757f69d80dabfc71"></a> `const IntType&`、`unsigned` 必须不满足“可转换到后者”。 [cccl@87686768 第 211 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_array.pass.cpp#L211)

<a id="gate-063e5696c98969a0"></a> `const IntTypeNC&`、`int` 必须不满足“可转换到后者”。 [cccl@87686768 第 241 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L241)


<a id="gate-ef6715b50844239c"></a> `const IntTypeNC&`、`int` 必须不满足“可转换到后者”。 [cccl@87686768 第 241 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L241)

<a id="gate-94c60466646072ce"></a> `const IntTypeNC&`、`int` 必须不满足“可转换到后者”。 [cccl@87686768 第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_array.pass.cpp#L224)

<a id="gate-660c213ebc7da352"></a> `const IntType&`、`unsigned` 必须不满足“可转换到后者”。 [cccl@87686768 第 218 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L218)

<a id="gate-59a13bfe73e0e2dd"></a> `const IntTypeNC&`、`int` 必须不满足“可转换到后者”。 [cccl@87686768 第 231 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L231)

<a id="gate-db72d955afef5203"></a> `IntType`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 233 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L233)


<a id="gate-0c459acd845b645a"></a> `IntType`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 233 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L233)

<a id="gate-4f34909d034d318b"></a> `IntType`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 216 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_array.pass.cpp#L216)

<a id="gate-58a85960ade9a4a1"></a> `IntTypeNC`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L240)


<a id="gate-1b520e22ac2b783d"></a> `IntTypeNC`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L240)

<a id="gate-f989ff21da8e25cb"></a> `IntTypeNC`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 223 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_array.pass.cpp#L223)

<a id="gate-6b942e4aae820dbc"></a> `const IntType&`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 227 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L227)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
