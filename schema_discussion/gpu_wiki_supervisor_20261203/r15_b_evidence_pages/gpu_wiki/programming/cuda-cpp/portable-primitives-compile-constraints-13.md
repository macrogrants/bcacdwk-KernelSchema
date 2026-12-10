# PORTABLE primitives · 编译时的形状与类型条件（13）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## layout · `::upcast`

<a id="gate-aa99d3aa6b649cc0"></a> 当 `条件分支 (is_tuple<Shape>::value)，前项的 else 分支，条件分支 (is_constant<0, Stride>::value)，前项的 else 分支，条件分支 (is_static<Stride>::value)` 生效时，以下任选一项：（`Stride::value` 可被 `N` 整除）；（`N` 可被 `Stride::value` 整除）。 [cutlass@e8ecfad7 第 1816 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1816)

## layout_composed · `::composition`

<a id="gate-80997758a45c95d4"></a> `b.offset()` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 386 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout_composed.hpp#L386)

## lazy · `__lazy_box_`

<a id="gate-c44609946b77fba5"></a> 当 `编译分支 __CUDAX_EXECUTION_LAZY` 生效时，`_Size` 必须不同于 `0`。 [cccl@87686768 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/lazy.cuh#L50)

## lazy_metafunctions.pass · `::LazyAndTest`

<a id="gate-9dc6db54580aa3a1"></a> `cuda::std::_And<LazyFalseT, CannotInst<int>>::value` 必须等于 `false`。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L97)

<a id="gate-3db3198a00fdfeb1"></a> `cuda::std::_And<LazyFalseT, LazyFalseT>::value` 必须等于 `false`。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L94)

<a id="gate-7d05861326bd2bfe"></a> `cuda::std::_And<LazyFalseT, LazyTrueT>::value` 必须等于 `false`。 [cccl@87686768 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L93)

<a id="gate-dabc38ca4dcec616"></a> `cuda::std::_And<LazyFalseT>::value` 必须等于 `false`。 [cccl@87686768 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L87)

<a id="gate-10b456b3fbb50087"></a> `cuda::std::_And<LazyTrueT, LazyFalseT, CannotInst<int>>::value` 必须等于 `false`。 [cccl@87686768 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L98)

<a id="gate-7b5a431edb8fc378"></a> `cuda::std::_And<LazyTrueT, LazyFalseT>::value` 必须等于 `false`。 [cccl@87686768 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L92)

<a id="gate-20cf1b16120916a5"></a> `cuda::std::_And<LazyTrueT, LazyTrueT>::value` 必须等于 `true`。 [cccl@87686768 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L91)

<a id="gate-399cd4705e8af241"></a> `cuda::std::_And<LazyTrueT>::value` 必须等于 `true`。 [cccl@87686768 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L88)

## lazy_metafunctions.pass · `::LazyNotTest`

<a id="gate-594e535412c321fc"></a> `NotT::value` 必须等于 `false`。 [cccl@87686768 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L69)

<a id="gate-4eb1eb8e46206faf"></a> `NotT::value` 必须等于 `true`。 [cccl@87686768 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L74)

<a id="gate-7865fdca320230ed"></a> `NotT`、`NotT` 必须满足“类型相同”。 [cccl@87686768 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L80)

<a id="gate-33116c5c53bcf39e"></a> `typename NotT::type`、`FalseT` 必须满足“类型相同”。 [cccl@87686768 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L68)

<a id="gate-44b0faa1de0a4c91"></a> `typename NotT::type`、`TrueT` 必须满足“类型相同”。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L73)

## lazy_metafunctions.pass · `::LazyOrTest`

<a id="gate-e62cd47142686377"></a> `cuda::std::_Or<LazyFalseT, LazyFalseT>::value` 必须等于 `false`。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L112)

<a id="gate-1cb60b64942c9c4e"></a> `cuda::std::_Or<LazyFalseT, LazyTrueT, CannotInst<int>>::value` 必须等于 `true`。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L116)

<a id="gate-c5ff7787ca9c6fed"></a> `cuda::std::_Or<LazyFalseT, LazyTrueT>::value` 必须等于 `true`。 [cccl@87686768 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L111)

<a id="gate-af9c626c493079ec"></a> `cuda::std::_Or<LazyFalseT>::value` 必须等于 `false`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L105)

<a id="gate-9ae94f00cb2647f3"></a> `cuda::std::_Or<LazyTrueT, CannotInst<int>>::value` 必须等于 `true`。 [cccl@87686768 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L115)

<a id="gate-55304c8341424b66"></a> `cuda::std::_Or<LazyTrueT, LazyFalseT>::value` 必须等于 `true`。 [cccl@87686768 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L110)

<a id="gate-d5ebe9c6a285a1db"></a> `cuda::std::_Or<LazyTrueT, LazyTrueT>::value` 必须等于 `true`。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L109)

<a id="gate-2cadd297bda6c59a"></a> `cuda::std::_Or<LazyTrueT>::value` 必须等于 `true`。 [cccl@87686768 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L106)

## lazy_metafunctions.pass · `CannotInst`

<a id="gate-37a450e53cb2ff78"></a> `cuda::std::is_same<T, T>::value` 必须等于 `false`。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/lazy_metafunctions.pass.cpp#L34)

## ldgsts · `::copyAsync`

<a id="gate-f48d8de5f776bbcc"></a> 以下任选一项：（`size` 必须等于 `4`）；（`size` 必须等于 `8`）；（`size` 必须等于 `16`）。 [flashinfer@0cb2bc9b 第 32 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/ldgsts.cuh#L32)

## literal · `::_test_int_literal_char_to_digit`


## ln_fwd_silu_kernel · `::ln_fwd_kernel`

<a id="gate-960a5708bf9961ee"></a> 当 `条件分支 (isBlockScaleOut)` 生效时，以下任选一项：（`isBlockScaleOut` 必须为假）；（`Ktraits::COLS` 可被 `mxfp8_block_size` 整除）。 [flashinfer@0cb2bc9b 第 388 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_fwd_silu_kernel.cuh#L388)

<a id="gate-17a3ba72fa313b61"></a> 当 `编译分支 LN_USE_CLUSTER，条件分支 (CTAS_PER_ROW > 1)，编译分支 (__CUDA_ARCH__ >= 900) && (CUDART_VERSION >= 12080)，前项的 else 分支` 生效时，此静态谓词恒真；本条不额外限制可用输入。 [flashinfer@0cb2bc9b 第 102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_fwd_silu_kernel.cuh#L102)

## ln_silu_headers · `::warp_reduce_max`

<a id="gate-a76a69a223b2aa3c"></a> 同时满足：（`GROUP_SIZE` 必须大于 `0`）；（`GROUP_SIZE` 最大为 `WARP_SIZE`）。 [flashinfer@0cb2bc9b 第 472 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L472)

## ln_silu_headers · `Reducer`

<a id="gate-7688d893c982a70b"></a> 当 `条件分支 (USE_CLUSTER)，编译分支 (__CUDA_ARCH__ >= 900) && (CUDART_VERSION >= 12080)，前项的 else 分支` 生效时，此静态谓词恒真；本条不额外限制可用输入。 [flashinfer@0cb2bc9b 第 768 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L768)

## ln_silu_headers · `Stats`

<a id="gate-76976e376894fc16"></a> 此静态谓词恒真；本条不额外限制可用输入。 [flashinfer@0cb2bc9b 第 1095 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1095)

## logical_data · `logical_data::logical_data`

<a id="gate-2f819c0b283ae427"></a> `T`、`typename U::element_type` 必须满足“类型相同”。 [cccl@87686768 第 2327 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/logical_data.cuh#L2327)

<a id="gate-e83ccd9fe3c88596"></a> `shape_of<T>`、`typename U::shape_t` 必须满足“类型相同”。 [cccl@87686768 第 2328 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/logical_data.cuh#L2328)

<a id="gate-ee0fa6c512d45c52"></a> `logical_data 的字节数` 必须等于 `logical_data_untyped 的字节数`。 [cccl@87686768 第 2323 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/logical_data.cuh#L2323)

## managed_memory_resource · `managed_memory_resource`

<a id="gate-e0db94b34ea40930"></a> `decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L104)

<a id="gate-5a4f35570185a3b1"></a> `decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L112)

<a id="gate-4f5fbd748c31fa4a"></a> 当 `条件分支 (cuda::mr::resource<managed_resource>)` 生效时，`decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L122)

<a id="gate-88a4517a0ade100b"></a> 当 `条件分支 (cuda::mr::resource<managed_resource>)` 生效时，`decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L132)

## mant_mask.pass · `::test_fp_mant_mask`

<a id="gate-cb3d74dcd0bf17c9"></a> `cuda::std::remove_cv_t<decltype(cuda::std::__fp_mant_mask_of_v<T>)>`、`cuda::std::__fp_storage_t<Fmt>` 必须满足“类型相同”。 [cccl@87686768 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L24)

<a id="gate-abf437139befac14"></a> `cuda::std::remove_cv_t<decltype(cuda::std::__fp_mant_mask_v<Fmt>)>`、`cuda::std::__fp_storage_t<Fmt>` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L22)

## mat_transpose_cute · `::mat_transpose_cute_col2row_reg`

<a id="gate-71308322ae9efcaa"></a> `size(tA)` 必须等于 `size(tB)`。 [LeetCUDA@a7d8838d 第 80 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L80)

## mat_transpose_cute · `::mat_transpose_cute_col_smem`

<a id="gate-d48eb978e00e8b33"></a> `size(tA)` 必须等于 `size(tB)`。 [LeetCUDA@a7d8838d 第 162 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L162)

## mat_transpose_cute · `::mat_transpose_cute_col_smem_swizzled`

<a id="gate-523d048b6f47706e"></a> `size(tA)` 必须等于 `size(tB)`。 [LeetCUDA@a7d8838d 第 206 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L206)

## mat_transpose_cute · `::mat_transpose_cute_row2col_reg`

<a id="gate-6a35b0ddd1c6e130"></a> `size(tA)` 必须等于 `size(tB)`。 [LeetCUDA@a7d8838d 第 65 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L65)

## mat_transpose_cute · `::mat_transpose_cute_row_cvectorized`

<a id="gate-cc337ae2ecaab751"></a> `BM` 可被 `4` 整除。 [LeetCUDA@a7d8838d 第 293 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L293)

<a id="gate-3053e9256f3dc591"></a> `BN` 可被 `4` 整除。 [LeetCUDA@a7d8838d 第 294 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L294)

<a id="gate-7f6ee007d8e94f46"></a> `size(tile_copy_a)` 必须等于 `size(tile_copy_b)`。 [LeetCUDA@a7d8838d 第 309 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L309)

## mat_transpose_cute · `::mat_transpose_cute_row_cvectorized_swizzled`

<a id="gate-6377cbe2cd453b8b"></a> `BM` 可被 `4` 整除。 [LeetCUDA@a7d8838d 第 331 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L331)

<a id="gate-4b5aacda2a7ec359"></a> `BN` 可被 `4` 整除。 [LeetCUDA@a7d8838d 第 332 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L332)

<a id="gate-8af3fb53f56684e1"></a> `size(tile_copy_a)` 必须等于 `size(tile_copy_b)`。 [LeetCUDA@a7d8838d 第 353 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L353)

## mat_transpose_cute · `::mat_transpose_cute_row_rvectorized`

<a id="gate-2db52d2678fc060c"></a> `BM` 可被 `4` 整除。 [LeetCUDA@a7d8838d 第 374 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L374)

<a id="gate-5b8c96fd02623bd7"></a> `BN` 可被 `4` 整除。 [LeetCUDA@a7d8838d 第 375 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L375)

<a id="gate-d9df78a2ef01bd29"></a> `size(tile_copy_a)` 必须等于 `size(tile_copy_b)`。 [LeetCUDA@a7d8838d 第 390 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L390)

## mat_transpose_cute · `::mat_transpose_cute_row_rvectorized_swizzled`

<a id="gate-5c1eb478ff69a395"></a> `BM` 可被 `4` 整除。 [LeetCUDA@a7d8838d 第 412 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L412)

<a id="gate-c6695f5f927cc488"></a> `BN` 可被 `4` 整除。 [LeetCUDA@a7d8838d 第 413 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L413)

<a id="gate-f94ce21dd97148df"></a> `size(tile_copy_a)` 必须等于 `size(tile_copy_b)`。 [LeetCUDA@a7d8838d 第 434 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L434)

## mat_transpose_cute · `::mat_transpose_cute_row_rvectorized_swizzled_optimized`

<a id="gate-673874d03e2ffe13"></a> `BM` 可被 `4` 整除。 [LeetCUDA@a7d8838d 第 496 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L496)

<a id="gate-dfc9cb2bc861bd1b"></a> `BN` 可被 `4` 整除。 [LeetCUDA@a7d8838d 第 497 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L497)

<a id="gate-68bad608f0527eeb"></a> `size(tile_copy_a)` 必须等于 `size(tile_copy_b)`。 [LeetCUDA@a7d8838d 第 526 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L526)

## mat_transpose_cute · `::mat_transpose_cute_row_smem`

<a id="gate-5e848eb9555405a5"></a> `size(tA)` 必须等于 `size(tB)`。 [LeetCUDA@a7d8838d 第 181 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L181)

## mat_transpose_cute · `::mat_transpose_cute_row_smem_swizzled`

<a id="gate-9fd3c322b7c3d0cd"></a> `size(tA)` 必须等于 `size(tB)`。 [LeetCUDA@a7d8838d 第 231 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose_cute.cu#L231)

## math · `::TEST`

<a id="gate-d945878b0ed325f0"></a> `CuTe_core / gcd_returns_common_type`。 `decltype(fifteen)::value_type`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 54 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L54)

<a id="gate-ba5f05248b9a146d"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(fifteen)::value_type`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L97)

<a id="gate-a9f215a7c4ecd0b4"></a> `CuTe_core / gcd_returns_common_type`。 `decltype(forty_two)::value_type`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 58 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L58)

<a id="gate-ea8d4d9b6ea0ce70"></a> `CuTe_core / gcd_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 67 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L67)

<a id="gate-b824043bf89675e7"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L106)

<a id="gate-80b044d2af1a4a05"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L113)

<a id="gate-4dbcc10d595f5a38"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L118)

<a id="gate-073efa29b64ca853"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(six)::value_type`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L93)

<a id="gate-96c3c7c29a16a1f2"></a> `CuTe_core / max_alignment`。 `max_alignment(swizzle)` 必须等于 `1 << 4`。 [cutlass@e8ecfad7 第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L133)

<a id="gate-93d71bb08bc2f355"></a> `CuTe_core / gcd_returns_common_type`。 `int(fifteen)` 必须等于 `15`。 [cutlass@e8ecfad7 第 55 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L55)

<a id="gate-6d91061982e20867"></a> `CuTe_core / lcm_returns_common_type`。 `int(fifteen)` 必须等于 `15`。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L98)

<a id="gate-6f019701f585ca48"></a> `CuTe_core / gcd_returns_common_type`。 `int(forty_two)` 必须等于 `42`。 [cutlass@e8ecfad7 第 59 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L59)

<a id="gate-5f283aba5a30be6d"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L74)

<a id="gate-3a9db1019883f2a9"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L78)

<a id="gate-89660a16b0c54604"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L84)

<a id="gate-36bf58d6f9074572"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@e8ecfad7 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L125)

<a id="gate-f95804b2f8de3d77"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `3`。 [cutlass@e8ecfad7 第 68 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L68)

<a id="gate-9cdea4c0189e77c3"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `30`。 [cutlass@e8ecfad7 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L107)

<a id="gate-1aa647f570433099"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `6`。 [cutlass@e8ecfad7 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L114)

<a id="gate-5eaa5d47b0913fe6"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `6`。 [cutlass@e8ecfad7 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L119)

<a id="gate-c63246d6803e9446"></a> `CuTe_core / lcm_returns_common_type`。 `int(six)` 必须等于 `6`。 [cutlass@e8ecfad7 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/math.cpp#L94)

## maximum.pass · `::test_op`

<a id="gate-22f6556551a03eb9"></a> `decltype(OpT{}(lhs`、`rhs)), Result` 必须满足“类型相同”。 [cccl@87686768 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/maximum.pass.cpp#L24)

## member_typedefs.compile.pass · `::test`

<a id="gate-356e24190f980c4e"></a> `Iter::difference_type 的字节数` 必须大于 `char 的字节数`。 [cccl@87686768 第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/member_typedefs.compile.pass.cpp#L121)

<a id="gate-ba6a412e70e66e1b"></a> `Iter::difference_type 的字节数` 必须大于 `int 的字节数`。 [cccl@87686768 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/member_typedefs.compile.pass.cpp#L143)

<a id="gate-0c623fd54e067f0e"></a> `Iter::difference_type 的字节数` 必须大于 `short 的字节数`。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/member_typedefs.compile.pass.cpp#L132)

<a id="gate-cc8710f1cf277031"></a> `Iter::difference_type 的字节数` 最小为 `long long 的字节数`。 [cccl@87686768 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/member_typedefs.compile.pass.cpp#L174)

<a id="gate-27c5eb0896fc2b65"></a> `Iter::difference_type 的字节数` 最小为 `long 的字节数`。 [cccl@87686768 第 161 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/member_typedefs.compile.pass.cpp#L161)

## memcpy_async_block.pass · `::test_fully_specialized`

<a id="gate-bc3255bb08f7574d"></a> 当 `条件分支 (threadIdx.x == 42)` 生效时，`42` 必须小于 `thread_block_size`。 [cccl@87686768 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/memcpy_async_block.pass.cpp#L69)

<a id="gate-4f53b2b5c2b27b5e"></a> 当 `条件分支 (threadIdx.x < 3)` 生效时，`thread_block_size` 最小为 `64`。 [cccl@87686768 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/memcpy_async_block.pass.cpp#L82)

## memcpy_async_tx · `::async_contract_fulfillment memcpy_async_tx`

<a id="gate-0b26b45ca6222200"></a> 当 `编译分支 _CCCL_CUDA_COMPILATION()，编译分支 __cccl_ptx_isa >= 800` 生效时，`16` 最大为 `_Alignment`。 [cccl@87686768 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async_tx.h#L60)

<a id="gate-9b76da16f0099689"></a> 当 `编译分支 _CCCL_CUDA_COMPILATION()，编译分支 __cccl_ptx_isa >= 800` 生效时，`_Alignment` 最小为 `alignof(_Tp)`。 [cccl@87686768 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async_tx.h#L61)

## memcpy_async_tx.pass · `if defined(__CUDA_MINIMUM_ARCH__) && __CUDA_MINIMUM_ARCH__ < 900`

<a id="gate-e29dd9863f77faa3"></a> 当 `编译分支 defined(__CUDA_MINIMUM_ARCH__) && __CUDA_MINIMUM_ARCH__ < 900` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/memcpy_async_tx.pass.cpp#L29)

## memoryUtils · `::flat_index`

<a id="gate-cda0709d5ed49a0f"></a> `sizeof...(TIndices)` 必须小于 `N - skip`。 [flashinfer@0cb2bc9b 第 140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/memoryUtils.h#L140)

<a id="gate-ddd4aec749a7f8ff"></a> `sizeof...(TIndices)` 必须小于 `N - skip`。 [flashinfer@0cb2bc9b 第 148 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/memoryUtils.h#L148)

<a id="gate-813543c5bd252f63"></a> `sizeof...(TIndices)` 必须小于 `N - skip`。 [flashinfer@0cb2bc9b 第 156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/memoryUtils.h#L156)

<a id="gate-03449c2ceb354853"></a> `sizeof...(TIndices)` 必须小于 `N - skip`。 [flashinfer@0cb2bc9b 第 164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/memoryUtils.h#L164)

<a id="gate-39c04a52f9096baa"></a> `skip` 必须小于 `N`。 [flashinfer@0cb2bc9b 第 139 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/memoryUtils.h#L139)

<a id="gate-b0da1a66062ae767"></a> `skip` 必须小于 `N`。 [flashinfer@0cb2bc9b 第 147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/memoryUtils.h#L147)

<a id="gate-4859ba3ea770819d"></a> `skip` 必须小于 `N`。 [flashinfer@0cb2bc9b 第 155 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/memoryUtils.h#L155)

<a id="gate-92ee22cda2ff7ac3"></a> `skip` 必须小于 `N`。 [flashinfer@0cb2bc9b 第 163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/memoryUtils.h#L163)

## merge_sort · `device_merge_sort_policy`

<a id="gate-5e317482c29e4e03"></a> `cub::detail::choose_offset_t<OffsetT>`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/merge_sort.cu#L33)

## mha · `::GemmOutRegTile loadGemmOutTile`

<a id="gate-b4b072c19c1bdddb"></a> `src 的字节数` 必须等于 `dst 的字节数 * warp_size`。 [flashinfer@0cb2bc9b 第 783 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L783)

<a id="gate-944b9d7524cbb888"></a> 当 `编译分支 __CUDA_ARCH__ >= 900` 生效时，`storeUnits.x * storeUnits.y` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 786 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L786)

## mha · `::InstInMatWTrans<kEx, mnEx, transOuter> loadInstInMat`

<a id="gate-d560d16ade6cf1c9"></a> `kEx * mnEx` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 910 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L910)

<a id="gate-c4a983041ed976da"></a> `Dst 的字节数` 必须等于 `data 的字节数`。 [flashinfer@0cb2bc9b 第 932 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L932)

## mha · `::reorderAndStoreGemmOutTile`

<a id="gate-530fee944f0eaa79"></a> `cvtExpansion` 最大为 `LdGrain::size`。 [flashinfer@0cb2bc9b 第 759 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L759)

<a id="gate-b41cfbdf503a05f9"></a> `dst 的字节数` 必须等于 `src 的字节数 * warp_size`。 [flashinfer@0cb2bc9b 第 737 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L737)

## mha · `::rescaleAcc`

<a id="gate-373a6408ff36d919"></a> `WarpAcc::rows * InstAcc::rows * 8` 最大为 `ThrdRegRowMax::size * warp_size`。 [flashinfer@0cb2bc9b 第 1377 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L1377)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
