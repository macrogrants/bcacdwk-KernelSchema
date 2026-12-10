# PORTABLE primitives · 编译时的形状与类型条件（7）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## cuda_safe_call · `cuda_exception::cuda_exception`

<a id="gate-84175492ed9a38c7"></a> 同时满足：（`cudaSuccess` 必须等于 `0`）；（`CUDA_SUCCESS` 必须等于 `0 #if __has_include(<cublas_v2.h>)`）；（`CUBLAS_STATUS_SUCCESS` 必须等于 `0 #endif #if __has_include(<cusolverDn.h>)`）；（`CUSOLVER_STATUS_SUCCESS` 必须等于 `0 #endif`）。 [cccl@87686768 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cuda_safe_call.cuh#L115)

## cuda_safe_call · `first_param_impl`

<a id="gate-067f4664207fa763"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`reserved::first_param<test1>`、`int` 必须满足“类型相同”。 [cccl@87686768 第 257 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cuda_safe_call.cuh#L257)

<a id="gate-64a53c6974e34753"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`reserved::first_param<test2>`、`double` 必须满足“类型相同”。 [cccl@87686768 第 259 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cuda_safe_call.cuh#L259)

## cuda_stream · `exec_place_cuda_stream::exec_place_cuda_stream`

<a id="gate-c1a2c6f71a6a47ce"></a> `exec_place_cuda_stream 的字节数` 必须等于 `exec_place 的字节数`。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/exec/cuda_stream.cuh#L109)

## cuda_types · `::get`

<a id="gate-b00f2a7322b6fa0e"></a> `I` 必须小于 `3`。 [cutlass@e8ecfad7 第 55 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/cuda_types.hpp#L55)

<a id="gate-29f2975db2fff9f3"></a> `I` 必须小于 `3`。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/cuda_types.hpp#L74)

<a id="gate-9a1392346a21dc80"></a> `I` 必须小于 `3`。 [cutlass@e8ecfad7 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/cuda_types.hpp#L93)

<a id="gate-9576c9b65ec3e8aa"></a> `I` 必须小于 `3`。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/cuda_types.hpp#L127)

<a id="gate-333d4fd0e172e2d6"></a> `I` 必须小于 `3`。 [cutlass@e8ecfad7 第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/cuda_types.hpp#L143)

<a id="gate-4f1bc0387ee9c2e4"></a> `I` 必须小于 `3`。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/cuda_types.hpp#L159)

## cudnn_sdpa_kernel_launcher · `alternate(ifdef CUDNN_SDPA_CUBIN_PATH) else`

<a id="gate-7fd05eea3c2c4cd1"></a> 当 `编译分支 CUDNN_SDPA_CUBIN_PATH，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 35 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L35)

## cutlass_fused_moe_kernels · `::doActivationKernel`

<a id="gate-09301cb7a5df036b"></a> 当 `条件分支 (IsNVFP4 &#124;&#124; IsMXFP8)` 生效时，`res 的字节数` 必须等于 `*output_vec 的字节数`。 [flashinfer@0cb2bc9b 第 2282 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2282)

## cutlass_fused_moe_kernels · `::expandInputRowsKernel`

<a id="gate-fcf357376f705c70"></a> 当 `条件分支 (is_nvfp4 &#124;&#124; is_mxfp8)，前项的 else 分支，条件分支 (PRE_QUANT_AWQ)` 生效时，同时满足：（`is_nvfp4` 必须为假）；（`is_mxfp8` 必须为假）。 [flashinfer@0cb2bc9b 第 1569 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1569)

<a id="gate-a00a98d4f3076107"></a> 当 `条件分支 (is_nvfp4 &#124;&#124; is_mxfp8)，前项的 else 分支，条件分支 (PRE_QUANT_AWQ)` 生效时，`InputActivationsType`、`ExpandedActivationsType` 必须不满足“类型相同”。 [flashinfer@0cb2bc9b 第 1570 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1570)

<a id="gate-67e558611db29f94"></a> 以下任选一项：（`BlockScalingType` 必须等于 `TmaWarpSpecializedGroupedGemmInput::FpXBlockScalingType::NONE`）；（`PRE_QUANT_AWQ` 必须为假）。 [flashinfer@0cb2bc9b 第 1439 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1439)

<a id="gate-8fb6bfdcd8d07e8f"></a> 当 `条件分支 (is_nvfp4 &#124;&#124; is_mxfp8)` 生效时，`ELEM_PER_THREAD` 必须等于 `8`。 [flashinfer@0cb2bc9b 第 1524 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1524)

<a id="gate-23a2fdc33d62e1e9"></a> 以下任选一项：（`need_nvfp4_quant` 必须为真）；（`need_mxfp8_quant` 必须为真）；（`PRE_QUANT_AWQ` 必须为真）；（`InputActivationsType`、`ExpandedActivationsType` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 1462 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1462)

<a id="gate-9aa30e07e21187e9"></a> 当 `条件分支 (is_nvfp4 &#124;&#124; is_mxfp8)，条件分支 (need_nvfp4_quant &#124;&#124; need_mxfp8_quant)` 生效时，`res 的字节数` 必须等于 `*dest_row_ptr 的字节数`。 [flashinfer@0cb2bc9b 第 1544 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1544)

## cutlass_fused_moe_kernels · `::fusedBuildExpertMapsSortFirstTokenKernel`

<a id="gate-456886476327f47f"></a> `BlockRadixRank::BINS_TRACKED_PER_THREAD * BLOCK_SIZE` 最小为 `(1 << LOG2_NUM_EXPERTS)`。 [flashinfer@0cb2bc9b 第 403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L403)

## cutlass_fused_moe_kernels · `::quantizePackedFPXValue`

<a id="gate-2afa3b42e65f90a0"></a> `ComputeElem::kElements` 必须等于 `CVT_ELTS_PER_THREAD`。 [flashinfer@0cb2bc9b 第 1032 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1032)

<a id="gate-619b7209bfb8e589"></a> 当 `条件分支 (is_fp8)` 生效时，`TmaWarpSpecializedGroupedGemmInput::MXFPXBlockScaleVectorSize` 必须等于 `VecSize`。 [flashinfer@0cb2bc9b 第 1056 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1056)

<a id="gate-e4affd3695c816d6"></a> 以下任选一项：（`GemmOutputType`、`__nv_bfloat16` 必须满足“类型相同”）；（`GemmOutputType`、`half` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 1030 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1030)

## cutlass_utils · `::compileTimeDebug`

<a id="gate-2be71c1815fbafe8"></a> 当 `编译分支 FLASHINFER_CUTLASS_UTILS_CUH_` 生效时，`T 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 96 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/cutlass_utils.cuh#L96)

## data_interface · `::to_rw_type_of`

<a id="gate-7250cfb3fcde883c"></a> 当 `条件分支 (::cuda::std::is_default_constructible_v<Accessor<T>>)，前项的 else 分支，条件分支 (::cuda::std::is_constructible_v<Accessor<T>, const Accessor<const T>&>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/data_interface.cuh#L122)

## debug · `::print_type`

<a id="gate-d857c737dec6913d"></a> `sizeof...(T)` 必须小于 `0`。 [cutlass@e8ecfad7 第 104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/debug.hpp#L104)

<a id="gate-297b539dc2a86e1c"></a> `sizeof...(T)` 必须小于 `0`。 [cutlass@e8ecfad7 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/debug.hpp#L110)

## deduction.pass · `::mixin_accessor`

<a id="gate-c2de634d4697a92d"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 170 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L170)

<a id="gate-535f8a8cf76c1369"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 184 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L184)



<a id="gate-7adf667bffefa128"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 170 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L170)

<a id="gate-964bc4df34ab160b"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 184 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L184)

## deduction.pass · `::test`

<a id="gate-67f1883158207b40"></a> `decltype(cuda::device_mdspan(a))`、`cuda::device_mdspan<float, cuda::std::extents<size_t, 12>>` 必须满足“类型相同”。 [cccl@87686768 第 197 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L197)


<a id="gate-e5ac9fde9d828126"></a> `decltype(cuda::managed_mdspan(a))`、`cuda::managed_mdspan<float, cuda::std::extents<size_t, 12>>` 必须满足“类型相同”。 [cccl@87686768 第 197 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L197)

<a id="gate-1507202bb3728e9c"></a> `decltype(cuda::restrict_mdspan(a))`、`cuda::restrict_mdspan<float, cuda::std::extents<size_t, 12>>` 必须满足“类型相同”。 [cccl@87686768 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/deduction.pass.cpp#L183)

<a id="gate-b84765c088492179"></a> `decltype(cuda::shared_memory_mdspan(a))`、`cuda::shared_memory_mdspan<float, cuda::std::extents<size_t, 12>>` 必须满足“类型相同”。 [cccl@87686768 第 185 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/deduction.pass.cpp#L185)

## deduction.pass · `::test_deduction`

<a id="gate-5330962025013c62"></a> `T`、`typename decltype(c)::value_type` 必须满足“类型相同”。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/deduction.pass.cpp#L31)

<a id="gate-644e051249809e8b"></a> `T`、`typename decltype(c)::value_type` 必须满足“类型相同”。 [cccl@87686768 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/deduction.pass.cpp#L37)

<a id="gate-851603644c844484"></a> `T`、`typename decltype(c)::value_type` 必须满足“类型相同”。 [cccl@87686768 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/deduction.pass.cpp#L43)

<a id="gate-d4b7f0ac0b0cd8e5"></a> `T`、`typename decltype(c)::value_type` 必须满足“类型相同”。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/deduction.pass.cpp#L49)

<a id="gate-acc06bb84057afbd"></a> 当 `编译分支 _CCCL_STD_VER >= 2020` 生效时，`T`、`typename decltype(c1)::value_type` 必须满足“类型相同”。 [cccl@87686768 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/deduction.pass.cpp#L69)

<a id="gate-f2562ad45de5cd25"></a> 当 `编译分支 _CCCL_STD_VER >= 2020` 生效时，`T`、`typename decltype(c2)::value_type` 必须满足“类型相同”。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/deduction.pass.cpp#L72)

<a id="gate-f1e5c915b20fd5e5"></a> 当 `编译分支 _CCCL_STD_VER >= 2020` 生效时，`T`、`typename decltype(c3)::value_type` 必须满足“类型相同”。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/deduction.pass.cpp#L75)

## deduction.pass · `::test_mdspan_types`

<a id="gate-e5ce19dbdcfe222b"></a> 当 `条件分支 (cuda::std::is_same<A, cuda::std::default_accessor<typename A::element_type>>::value)` 生效时，`decltype(cuda::device_mdspan(handle`、`map)), MDS` 必须满足“类型相同”。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L72)

<a id="gate-766cf41d51f6f405"></a> `decltype(cuda::device_mdspan(handle`、`map, acc)), MDS` 必须满足“类型相同”。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L66)

<a id="gate-e9972b7747ff0882"></a> 当 `条件分支 (cuda::std::is_same<A, cuda::std::default_accessor<typename A::element_type>>::value)，条件分支 (cuda::std::is_same<typename M::layout_type, cuda::std::layout_right>::value)` 生效时，`decltype(cuda::device_mdspan(handle`、`map.extents())), MDS` 必须满足“类型相同”。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L76)




<a id="gate-c95e5a9c82616804"></a> 当 `条件分支 (cuda::std::is_same<A, cuda::std::default_accessor<typename A::element_type>>::value)` 生效时，`decltype(cuda::managed_mdspan(handle`、`map)), MDS` 必须满足“类型相同”。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L72)

<a id="gate-167f898e070dfff9"></a> `decltype(cuda::managed_mdspan(handle`、`map, acc)), MDS` 必须满足“类型相同”。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L66)

<a id="gate-65923ae9c11e8ae2"></a> 当 `条件分支 (cuda::std::is_same<A, cuda::std::default_accessor<typename A::element_type>>::value)，条件分支 (cuda::std::is_same<typename M::layout_type, cuda::std::layout_right>::value)` 生效时，`decltype(cuda::managed_mdspan(handle`、`map.extents())), MDS` 必须满足“类型相同”。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L76)

<a id="gate-adc21982269cbe04"></a> 当 `条件分支 (cuda::std::is_same<A, cuda::std::default_accessor<typename A::element_type>>::value)` 生效时，`decltype(cuda::restrict_mdspan(handle`、`map)), MDS` 必须满足“类型相同”。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/deduction.pass.cpp#L72)

<a id="gate-86f047cacd2c75ea"></a> `decltype(cuda::restrict_mdspan(handle`、`map, acc)), MDS` 必须满足“类型相同”。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/deduction.pass.cpp#L66)

<a id="gate-a5506b08ee211bdf"></a> 当 `条件分支 (cuda::std::is_same<A, cuda::std::default_accessor<typename A::element_type>>::value)，条件分支 (cuda::std::is_same<typename M::layout_type, cuda::std::layout_right>::value)` 生效时，`decltype(cuda::restrict_mdspan(handle`、`map.extents())), MDS` 必须满足“类型相同”。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/deduction.pass.cpp#L76)

<a id="gate-ba36fe088cbfc77b"></a> 当 `条件分支 (cuda::std::is_same_v<A, cuda::std::default_accessor<typename A::element_type>>)` 生效时，`decltype(cuda::shared_memory_mdspan(handle`、`map)), MDS` 必须满足“类型相同”。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/deduction.pass.cpp#L73)

<a id="gate-716e66b98d127a18"></a> `decltype(cuda::shared_memory_mdspan(handle`、`map, acc)), MDS` 必须满足“类型相同”。 [cccl@87686768 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/deduction.pass.cpp#L67)

<a id="gate-e56ac2d0ef7a1640"></a> 当 `条件分支 (cuda::std::is_same_v<A, cuda::std::default_accessor<typename A::element_type>>)，条件分支 (cuda::std::is_same_v<typename M::layout_type, cuda::std::layout_right>)` 生效时，`decltype(cuda::shared_memory_mdspan(handle`、`map.extents())), MDS` 必须满足“类型相同”。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/deduction.pass.cpp#L77)

## deduction.pass · `::test_no_layout_deduction_guides`

<a id="gate-4ebb2e2284020591"></a> `decltype(cuda::device_mdspan(handle`、`cuda::std::integral_constant<size_t, 5>{}, cuda::std::dynamic_extent)), cuda::device_mdspan<T, cuda::std::extents<size_t, 5, cuda::std::dynamic_extent>>` 必须满足“类型相同”。 [cccl@87686768 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L122)


<a id="gate-cef92c73ebc645a6"></a> `decltype(cuda::managed_mdspan(handle`、`cuda::std::integral_constant<size_t, 5>{}, cuda::std::dynamic_extent)), cuda::managed_mdspan<T, cuda::std::extents<size_t, 5, cuda::std::dynamic_extent>>` 必须满足“类型相同”。 [cccl@87686768 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L122)

<a id="gate-d8b1b3d5964e5381"></a> `decltype(cuda::restrict_mdspan(handle`、`cuda::std::integral_constant<size_t, 5>{}, cuda::std::dynamic_extent)), cuda::restrict_mdspan<T, cuda::std::extents<size_t, 5, cuda::std::dynamic_extent>>` 必须满足“类型相同”。 [cccl@87686768 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/deduction.pass.cpp#L122)

<a id="gate-b0a103734fe81f32"></a> `decltype(cuda::device_mdspan(handle))`、`cuda::device_mdspan<T, cuda::std::extents<size_t>>` 必须满足“类型相同”。 [cccl@87686768 第 113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L113)

<a id="gate-cc743dea5787a027"></a> `decltype(cuda::device_mdspan(handle`、`5, SizeTIntType(6))), cuda::device_mdspan<T, cuda::std::dextents<size_t, 2>>` 必须满足“类型相同”。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L116)

<a id="gate-6b654886c6ab630d"></a> `decltype(cuda::device_mdspan(handle`、`cuda::std::integral_constant<size_t, 5>{})), cuda::device_mdspan<T, cuda::std::extents<size_t, 5>>` 必须满足“类型相同”。 [cccl@87686768 第 120 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L120)

<a id="gate-ce767f4b667ef24b"></a> `decltype(cuda::device_mdspan(handle`、`cuda::std::integral_constant<size_t, 5>{}, cuda::std::dynamic_extent, cuda::std::integral_constant<size_t, 7>{})), cuda::device_mdspan<T, cuda::std::extents<size_t, 5, cuda::std::dynamic_extent, 7>>` 必须满足“类型相同”。 [cccl@87686768 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L126)

<a id="gate-d960eec00c92825a"></a> `decltype(cuda::device_mdspan(handle`、`cuda::std::span(exts))), cuda::device_mdspan<T, cuda::std::dextents<size_t, 3>>` 必须满足“类型相同”。 [cccl@87686768 第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L138)

<a id="gate-07a6ac2f04de0d96"></a> `decltype(cuda::device_mdspan(handle`、`exts)), cuda::device_mdspan<T, cuda::std::dextents<size_t, 3>>` 必须满足“类型相同”。 [cccl@87686768 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/deduction.pass.cpp#L135)







<a id="gate-b6885fa5edda123d"></a> `decltype(cuda::managed_mdspan(handle))`、`cuda::managed_mdspan<T, cuda::std::extents<size_t>>` 必须满足“类型相同”。 [cccl@87686768 第 113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L113)

<a id="gate-92ff57fa88b1934b"></a> `decltype(cuda::managed_mdspan(handle`、`5, SizeTIntType(6))), cuda::managed_mdspan<T, cuda::std::dextents<size_t, 2>>` 必须满足“类型相同”。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L116)

<a id="gate-f586029241a63f9e"></a> `decltype(cuda::managed_mdspan(handle`、`cuda::std::integral_constant<size_t, 5>{})), cuda::managed_mdspan<T, cuda::std::extents<size_t, 5>>` 必须满足“类型相同”。 [cccl@87686768 第 120 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L120)

<a id="gate-616b2f9083c3c56b"></a> `decltype(cuda::managed_mdspan(handle`、`cuda::std::integral_constant<size_t, 5>{}, cuda::std::dynamic_extent, cuda::std::integral_constant<size_t, 7>{})), cuda::managed_mdspan<T, cuda::std::extents<size_t, 5, cuda::std::dynamic_extent, 7>>` 必须满足“类型相同”。 [cccl@87686768 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L126)

<a id="gate-1290e0a38a6048b8"></a> `decltype(cuda::managed_mdspan(handle`、`cuda::std::span(exts))), cuda::managed_mdspan<T, cuda::std::dextents<size_t, 3>>` 必须满足“类型相同”。 [cccl@87686768 第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L138)

<a id="gate-3922f2a46c079822"></a> `decltype(cuda::managed_mdspan(handle`、`exts)), cuda::managed_mdspan<T, cuda::std::dextents<size_t, 3>>` 必须满足“类型相同”。 [cccl@87686768 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/deduction.pass.cpp#L135)

<a id="gate-ba6ea455f7d7a770"></a> `decltype(cuda::restrict_mdspan(handle))`、`cuda::restrict_mdspan<T, cuda::std::extents<size_t>>` 必须满足“类型相同”。 [cccl@87686768 第 113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/deduction.pass.cpp#L113)

<a id="gate-a8d8cc78ac13e01d"></a> `decltype(cuda::restrict_mdspan(handle`、`5, SizeTIntType(6))), cuda::restrict_mdspan<T, cuda::std::dextents<size_t, 2>>` 必须满足“类型相同”。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/deduction.pass.cpp#L116)

<a id="gate-a4740aa284af416a"></a> `decltype(cuda::restrict_mdspan(handle`、`cuda::std::integral_constant<size_t, 5>{})), cuda::restrict_mdspan<T, cuda::std::extents<size_t, 5>>` 必须满足“类型相同”。 [cccl@87686768 第 120 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/deduction.pass.cpp#L120)

<a id="gate-564023dd3be6658b"></a> `decltype(cuda::restrict_mdspan(handle`、`cuda::std::integral_constant<size_t, 5>{}, cuda::std::dynamic_extent, cuda::std::integral_constant<size_t, 7>{})), cuda::restrict_mdspan<T, cuda::std::extents<size_t, 5, cuda::std::dynamic_extent, 7>>` 必须满足“类型相同”。 [cccl@87686768 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/deduction.pass.cpp#L126)

<a id="gate-28be8b742c928ab3"></a> `decltype(cuda::restrict_mdspan(handle`、`cuda::std::span(exts))), cuda::restrict_mdspan<T, cuda::std::dextents<size_t, 3>>` 必须满足“类型相同”。 [cccl@87686768 第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/deduction.pass.cpp#L138)

<a id="gate-6efbb9cef07774ff"></a> `decltype(cuda::restrict_mdspan(handle`、`exts)), cuda::restrict_mdspan<T, cuda::std::dextents<size_t, 3>>` 必须满足“类型相同”。 [cccl@87686768 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/deduction.pass.cpp#L135)

<a id="gate-dea5a13c283ec5bc"></a> `decltype(cuda::shared_memory_mdspan( handle`、`cuda::std::integral_constant<size_t, 5>{}, cuda::std::dynamic_extent)), cuda::shared_memory_mdspan<T, cuda::std::extents<size_t, 5, cuda::std::dynamic_extent>>` 必须满足“类型相同”。 [cccl@87686768 第 124 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/deduction.pass.cpp#L124)

<a id="gate-9bccfcd7b6667d82"></a> `decltype(cuda::shared_memory_mdspan(handle))`、`cuda::shared_memory_mdspan<T, cuda::std::extents<size_t>>` 必须满足“类型相同”。 [cccl@87686768 第 114 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/deduction.pass.cpp#L114)

<a id="gate-24d251d74d4fb15e"></a> `decltype(cuda::shared_memory_mdspan(handle`、`5, SizeTIntType(6))), cuda::shared_memory_mdspan<T, cuda::std::dextents<size_t, 2>>` 必须满足“类型相同”。 [cccl@87686768 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/deduction.pass.cpp#L117)

<a id="gate-5893726d69244a5b"></a> `decltype(cuda::shared_memory_mdspan(handle`、`cuda::std::integral_constant<size_t, 5>{})), cuda::shared_memory_mdspan<T, cuda::std::extents<size_t, 5>>` 必须满足“类型相同”。 [cccl@87686768 第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/deduction.pass.cpp#L121)

<a id="gate-435dc8b926c58fa2"></a> `decltype(cuda::shared_memory_mdspan(handle`、`cuda::std::integral_constant<size_t, 5>{}, cuda::std::dynamic_extent, cuda::std::integral_constant<size_t, 7>{})), cuda::shared_memory_mdspan<T, cuda::std::extents<size_t, 5, cuda::std::dynamic_extent, 7>>` 必须满足“类型相同”。 [cccl@87686768 第 128 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/deduction.pass.cpp#L128)

<a id="gate-084eee5872aa0c19"></a> `decltype(cuda::shared_memory_mdspan(handle`、`cuda::std::span(exts))), cuda::shared_memory_mdspan<T, cuda::std::dextents<size_t, 3>>` 必须满足“类型相同”。 [cccl@87686768 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/deduction.pass.cpp#L140)

<a id="gate-eaac9ca648552f52"></a> `decltype(cuda::shared_memory_mdspan(handle`、`exts)), cuda::shared_memory_mdspan<T, cuda::std::dextents<size_t, 3>>` 必须满足“类型相同”。 [cccl@87686768 第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/deduction.pass.cpp#L137)

## default.pass · `::test_default_constructor`

<a id="gate-a2f81279b31f387b"></a> `cuda::std::is_trivially_default_constructible_v<C>` 必须等于 `cuda::std::is_trivially_default_constructible_v<T>`。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/default.pass.cpp#L29)

## defines · `if LOW_PREC_OUTPUT`

<a id="gate-07d406b312876e87"></a> 当 `编译分支 LOW_PREC_OUTPUT` 生效时，`CACHE_ELEM_ENUM` 必须不同于 `0`。 [flashinfer@0cb2bc9b 第 170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/defines.h#L170)

## defines · `ifdef SPEC_Q_SEQ_LEN`

<a id="gate-ca2f1e101c1f3b42"></a> 当 `编译分支 SPEC_Q_SEQ_LEN` 生效时，`SPEC_DEC` 必须为真。 [flashinfer@0cb2bc9b 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/defines.h#L83)

## determine_arg_t.compile.pass · `::test_arg_of_v`

<a id="gate-927ab7be7207882c"></a> `__fmt_determine_arg_t<Context, CharT*>()` 必须等于 `__fmt_arg_t::__const_char_type_ptr`。 [cccl@87686768 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L79)

<a id="gate-ff8d14757014568a"></a> `__fmt_determine_arg_t<Context, CharT>()` 必须等于 `__fmt_arg_t::__char_type`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L46)

<a id="gate-fcfd6bd0bbd44657"></a> `__fmt_determine_arg_t<Context, CharT[10]>()` 必须等于 `__fmt_arg_t::__string_view`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L83)

<a id="gate-75b8110b22c79102"></a> `__fmt_determine_arg_t<Context, CharT[]>()` 必须等于 `__fmt_arg_t::__none`。 [cccl@87686768 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L106)

<a id="gate-767d9068507b602e"></a> `__fmt_determine_arg_t<Context, FormattableType>()` 必须等于 `__fmt_arg_t::__handle`。 [cccl@87686768 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L98)

<a id="gate-0ea02a028e02a98f"></a> `__fmt_determine_arg_t<Context, UnformattableType>()` 必须等于 `__fmt_arg_t::__none`。 [cccl@87686768 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L108)

<a id="gate-edfd5b65e81606bb"></a> 当 `编译分支 _CCCL_HAS_INT128()` 生效时，`__fmt_determine_arg_t<Context, __int128_t>()` 必须等于 `__fmt_arg_t::__handle`。 [cccl@87686768 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L100)

<a id="gate-f7f511c3b80754ce"></a> 当 `编译分支 _CCCL_HAS_INT128()` 生效时，`__fmt_determine_arg_t<Context, __uint128_t>()` 必须等于 `__fmt_arg_t::__handle`。 [cccl@87686768 第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L101)

<a id="gate-2a0c27c655884cf0"></a> `__fmt_determine_arg_t<Context, bool>()` 必须等于 `__fmt_arg_t::__boolean`。 [cccl@87686768 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L43)

<a id="gate-0641ab3f16c0445f"></a> 当 `编译分支 _CCCL_HAS_WCHAR_T()，条件分支 (cuda::std::is_same_v<CharT, wchar_t>)` 生效时，`__fmt_determine_arg_t<Context, char>()` 必须等于 `__fmt_arg_t::__char_type`。 [cccl@87686768 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L50)

<a id="gate-b9a8ef4e3bbdaced"></a> `__fmt_determine_arg_t<Context, const CharT*>()` 必须等于 `__fmt_arg_t::__const_char_type_ptr`。 [cccl@87686768 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L80)

<a id="gate-24abffa7fd3a89e0"></a> `__fmt_determine_arg_t<Context, const void*>()` 必须等于 `__fmt_arg_t::__ptr`。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L94)

<a id="gate-c2fbe3c287eff688"></a> `__fmt_determine_arg_t<Context, cuda::std::basic_string_view<CharT, TestCharTraits>>()` 必须等于 `__fmt_arg_t::__string_view`。 [cccl@87686768 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L88)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
