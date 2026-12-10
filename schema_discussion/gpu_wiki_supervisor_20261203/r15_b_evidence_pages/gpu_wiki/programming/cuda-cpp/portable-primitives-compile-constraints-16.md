# PORTABLE primitives · 编译时的形状与类型条件（16）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## packed_stride · `::cute::Stride<cute::Int<1>, IntT, int64_t> make_cute_packed_stride`

<a id="gate-5a06c92d0500f3e2"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L97)

## packed_stride · `::cute::Stride<cute::Int<1>, IntT> make_cute_packed_stride`

<a id="gate-f27d044467ee0be8"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L64)

<a id="gate-539ccbe88a8d32bd"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 393 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L393)

<a id="gate-160c052e6328da12"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L410)

<a id="gate-e8dbdc08cf091556"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 427 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L427)

## packed_stride · `::cute::Stride<cute::Int<1>, StrideIntT, cute::Int<0>> make_cute_packed_stride`

<a id="gate-0cba2fda50d02342"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L130)

## packed_stride · `::cute::Stride<cute::Int<1>, cute::Stride<IntT, IntT, IntT, IntT>> make_cute_packed_stride`

<a id="gate-cd6730cc5502abf4"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 361 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L361)

## packed_stride · `::cute::Stride<cute::Int<1>, cute::Stride<IntT, IntT, IntT>> make_cute_packed_stride`

<a id="gate-dfea66c7524aa221"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 332 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L332)

## packed_stride · `::cute::Stride<cute::Int<1>, cute::Stride<IntT, IntT>> make_cute_packed_stride`

<a id="gate-97da32aadccfbcf5"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 306 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L306)

## packed_stride · `::cute::Stride<cute::Stride<IntT, IntT, IntT, IntT>, cute::Int<1>> make_cute_packed_stride`

<a id="gate-1dfbaba1d2986689"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L218)

## packed_stride · `::cute::Stride<cute::Stride<IntT, IntT, IntT>, cute::Int<1>> make_cute_packed_stride`

<a id="gate-59f06b83a4d7892e"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L200)

## packed_stride · `::cute::Stride<cute::Stride<IntT, IntT>, cute::Int<1>> make_cute_packed_stride`

<a id="gate-bd3251ac83082b9e"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L183)

## packed_stride · `::cute::Stride<cute::Stride<cute::Int<1>, IntT, IntT>, IntT, cute::Int<0>> make_cute_packed_stride`

<a id="gate-696c29dc64513d02"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 536 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L536)

## packed_stride · `::cute::Stride<cute::Stride<cute::Int<1>, IntT>, IntT, cute::Int<0>> make_cute_packed_stride`

<a id="gate-cf03db4fc739cff2"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 517 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L517)

## packed_stride · `packed_stride`

<a id="gate-34021ce68166acca"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 491 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L491)

<a id="gate-3cb97d7549dec29a"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 557 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L557)

## parallel_for_scope · `::fill_results`

<a id="gate-cf2e1788db36e2f8"></a> 当 `编译分支 !defined(CUDASTF_DISABLE_CODE_GENERATION) && _CCCL_CUDA_COMPILATION()，条件分支 (!::std::is_same_v<typename op_is::first_type, ::std::monostate>)，条件分支 (::std::is_same_v<typename op_is::second_type, ::std::true_type>)，前项的 else 分支` 生效时，`typename op_is::second_type`、`::std::false_type` 必须满足“类型相同”。 [cccl@87686768 第 212 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L212)

## parallel_for_scope · `redux_vars::redux_buffer_tup<::std::tuple<Ai...>, ::std::tuple<Oi...>>::init`

<a id="gate-e0beadc53d2505d4"></a> 当 `编译分支 !defined(CUDASTF_DISABLE_CODE_GENERATION) && _CCCL_CUDA_COMPILATION()` 生效时，`sizeof...(Ai)` 必须等于 `sizeof...(Oi)`。 [cccl@87686768 第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L125)

## parsed_spec_abi.pass · `::test`

<a id="gate-d67c453dbb9d6a9f"></a> `cuda::std::__fmt_parsed_spec<CharT> 的字节数` 必须等于 `16`。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.formatter/format.formatter.spec/parsed_spec_abi.pass.cpp#L65)

## permuted_smem · `::advance_offset_by_column`

<a id="gate-52ba7d926358d11e"></a> 当 `编译分支 FLASHINFER_PERMUTED_SMEM_CUH_，条件分支 (swizzle_mode == SwizzleMode::k128B)，前项的 else 分支` 生效时，`step_size` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 101 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/permuted_smem.cuh#L101)

<a id="gate-b608e71fec4dfca2"></a> 当 `编译分支 FLASHINFER_PERMUTED_SMEM_CUH_，条件分支 (swizzle_mode == SwizzleMode::k128B)` 生效时，以下任选一项：（`step_size` 必须等于 `2`）；（`step_size` 必须等于 `4`）；（`step_size` 可被 `8` 整除）。 [flashinfer@0cb2bc9b 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/permuted_smem.cuh#L89)

<a id="gate-317a2db4ac0191ce"></a> 当 `编译分支 FLASHINFER_PERMUTED_SMEM_CUH_` 生效时，`stride` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 80 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/permuted_smem.cuh#L80)

## permuted_smem · `::advance_offset_by_row`

<a id="gate-a8d77f07c6fdd633"></a> 当 `编译分支 FLASHINFER_PERMUTED_SMEM_CUH_，条件分支 (swizzle_mode == SwizzleMode::k128B)` 生效时，以下任选一项：（`step_size` 必须等于 `4`）；（`step_size` 可被 `8` 整除）。 [flashinfer@0cb2bc9b 第 109 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/permuted_smem.cuh#L109)

<a id="gate-0eef378fcc9293f9"></a> 当 `编译分支 FLASHINFER_PERMUTED_SMEM_CUH_，条件分支 (swizzle_mode == SwizzleMode::k128B)，前项的 else 分支` 生效时，以下任选一项：（`step_size` 必须等于 `4`）；（`step_size` 可被 `8` 整除）。 [flashinfer@0cb2bc9b 第 117 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/permuted_smem.cuh#L117)

## pinned_memory_resource · `pinned_memory_resource`

<a id="gate-5386cf05dc9ca923"></a> `decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L91)

<a id="gate-1dd82d4ade35163f"></a> `decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L99)

<a id="gate-8812b781980363e4"></a> 当 `条件分支 (cuda::mr::resource<pinned_resource>)` 生效时，`decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L109)

<a id="gate-8cad621757b47df1"></a> 当 `条件分支 (cuda::mr::resource<pinned_resource>)` 生效时，`decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L119)

## places · `::interpreted_execution_policy<spec...>::interpreted_execution_policy`

<a id="gate-ca60ac9415138b69"></a> 当 `条件分支 (pdepth == 1)，前项的 else 分支，条件分支 (pdepth == 2)，前项的 else 分支，条件分支 (pdepth == 3)，前项的 else 分支` 生效时，`pdepth` 必须等于 `3`。 [cccl@87686768 第 2249 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/places.cuh#L2249)

## places · `exec_place_guard::exec_place_guard`

<a id="gate-8ad6ce9dac607108"></a> `T`、`T` 必须不满足“类型相同”。 [cccl@87686768 第 1178 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/places.cuh#L1178)

## places · `exec_place_host::exec_place_host`

<a id="gate-7cf0bda78b5e7052"></a> `exec_place 的字节数` 必须等于 `exec_place_host 的字节数`。 [cccl@87686768 第 1238 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/places.cuh#L1238)

## platform · `::CUTLASS_HOST_DEVICE bit_cast`

<a id="gate-f84d951beb2e1b94"></a> `To 的字节数` 必须等于 `From 的字节数`。 [cutlass@e8ecfad7 第 552 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/platform/platform.h#L552)

<a id="gate-9223b8cf8d9e429e"></a> `To 的字节数` 必须等于 `From 的字节数`。 [cutlass@147f5673 第 550 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/platform/platform.h#L550)

## pointer · `::TEST`

<a id="gate-38c4de1f21587f49"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 54 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/pointer.cpp#L54)

<a id="gate-4808f0b94fdd0ac1"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 67 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/pointer.cpp#L67)

<a id="gate-339572b52c63dee7"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/pointer.cpp#L82)

<a id="gate-12d2f7ac9975e1a2"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/pointer.cpp#L90)

<a id="gate-a98915d5e142bad3"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/pointer.cpp#L99)

<a id="gate-5107e566695ea596"></a> `CuTe_core / Pointer`。 `decltype(gmem_p0)`、`expected_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/pointer.cpp#L106)

<a id="gate-18a33456922f4a46"></a> `CuTe_core / Pointer`。 `decltype(gmem_p1)`、`expected_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 58 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/pointer.cpp#L58)

<a id="gate-9a1c06b3c163b5c1"></a> `CuTe_core / Pointer`。 `decltype(gmem_p1)`、`expected_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/pointer.cpp#L71)

## pointer · `tmem_ptr::operator*`

<a id="gate-1437d11865c83e9b"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 301 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer.hpp#L301)

## pointer_flagged · `::as_position_independent_swizzle_tensor`

<a id="gate-ce1df83d339ceff9"></a> `remove_cvref_t<Tensor>` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_flagged.hpp#L121)

<a id="gate-1d17b6677ade91a3"></a> `remove_cvref_t<Tensor>` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 103 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/pointer_flagged.hpp#L103)

## pointer_flagged · `::downcast`

<a id="gate-09fe3842cb894485"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_flagged.hpp#L181)

<a id="gate-f328f75e71a26931"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 163 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/pointer_flagged.hpp#L163)

## pointer_flagged · `::make_tensor`

<a id="gate-b58e444973032713"></a> `B` 必须等于 `sizeof_bits<iter_value_t<Iterator>>::value`。 [cutlass@e8ecfad7 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_flagged.hpp#L64)

<a id="gate-4c293ccd84d56736"></a> `B` 必须等于 `sizeof_bits<iter_value_t<Iterator>>::value`。 [hpc-ops@383b07ad 第 64 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/pointer_flagged.hpp#L64)

<a id="gate-2ca46638be818c96"></a> `B` 必须等于 `sizeof_bits<typename iter_value_t<Iterator>::raw_type>::value`。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_flagged.hpp#L163)

<a id="gate-510b43dbaf3a255b"></a> `B` 必须等于 `sizeof_bits<typename iter_value_t<Iterator>::raw_type>::value`。 [hpc-ops@383b07ad 第 145 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/pointer_flagged.hpp#L145)

<a id="gate-1254db2f31169645"></a> `S` 必须等于 `iter_value_t<Iterator>::sparsity`。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_flagged.hpp#L162)

<a id="gate-6497b04e3bb9a12a"></a> `S` 必须等于 `iter_value_t<Iterator>::sparsity`。 [hpc-ops@383b07ad 第 144 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/pointer_flagged.hpp#L144)

<a id="gate-9308d5818a5549c6"></a> `Iterator` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 63 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_flagged.hpp#L63)

<a id="gate-e08f78fff0234be0"></a> `Iterator` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_flagged.hpp#L159)

<a id="gate-d5935de2769a595c"></a> `Iterator` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 63 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/pointer_flagged.hpp#L63)

<a id="gate-ef961008f466e658"></a> `Iterator` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/pointer_flagged.hpp#L141)

<a id="gate-440d66cdfc203ec2"></a> `iter_value_t<Iterator>` 必须满足稀疏元素类型条件。 [cutlass@e8ecfad7 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_flagged.hpp#L161)

<a id="gate-05612d30b05965a9"></a> `iter_value_t<Iterator>` 必须满足稀疏元素类型条件。 [hpc-ops@383b07ad 第 143 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/pointer_flagged.hpp#L143)

## pointer_flagged · `::upcast`

<a id="gate-af8b0cda2b6c452e"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_flagged.hpp#L173)

<a id="gate-b84e2b8764119ae7"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 155 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/pointer_flagged.hpp#L155)

## pointer_sparse · `::recast_ptr`

<a id="gate-46df741c3b46c2d6"></a> `NewT` 必须排除稀疏元素类型条件。 [cutlass@e8ecfad7 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_sparse.hpp#L150)

## pointer_sparse · `sparse_ptr`

<a id="gate-8fed43ddb635174e"></a> `Sparsity` 必须等于 `iter_value_t<Iterator>::sparsity`。 [cutlass@e8ecfad7 第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_sparse.hpp#L109)

<a id="gate-24ea5166ebd19c53"></a> `value_type` 必须满足稀疏元素类型条件。 [cutlass@e8ecfad7 第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_sparse.hpp#L108)

## pointer_traits.pass · `::tests`

<a id="gate-d237ddc5879907d1"></a> `typename PointerTraits::difference_type`、`typename BasePointerTraits::difference_type` 必须满足“类型相同”。 [cccl@87686768 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/bounded_iter/pointer_traits.pass.cpp#L32)

<a id="gate-6db17f8bf723b74d"></a> `typename PointerTraits::element_type`、`typename BasePointerTraits::element_type` 必须满足“类型相同”。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/bounded_iter/pointer_traits.pass.cpp#L30)

<a id="gate-45136e2c50adacaa"></a> `typename PointerTraits::pointer`、`BoundedIter` 必须满足“类型相同”。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/bounded_iter/pointer_traits.pass.cpp#L29)

## pow2.pass · `::test`

<a id="gate-97e802b61933f21c"></a> `R`、`decltype(cuda::next_power_of_two(R(0)))` 必须满足“类型相同”。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/pow2.pass.cpp#L21)

<a id="gate-3b99b424149d6059"></a> `R`、`decltype(cuda::prev_power_of_two(R(0)))` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/pow2.pass.cpp#L22)

<a id="gate-46ed038eb82bd87e"></a> `bool`、`decltype(cuda::is_power_of_two(R(0)))` 必须满足“类型相同”。 [cccl@87686768 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/pow2.pass.cpp#L23)

## predicated_tile_iterator · `PredicatedTileIterator`

<a id="gate-1d931fc8e3703fd8"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L159)

<a id="gate-ef92cc3085537feb"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 419 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L419)

<a id="gate-6df11b1bb945c93b"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1512 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1512)

<a id="gate-d72cae8b41a337ee"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1705 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1705)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, false>`

<a id="gate-16673a5eaca46071"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1098 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1098)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2RowMajor, AdvanceRank, ThreadMap_, AccessSize, false>`

<a id="gate-543a0c7165c81638"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1306 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1306)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`

<a id="gate-d0d5609af555df19"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 846 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L846)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`

<a id="gate-a037f72b2f379341"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 637 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L637)

## predicated_tile_iterator_2dthreadtile · `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Transpose_>`

<a id="gate-583ff51ff65bf296"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 406 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L406)

## predicated_tile_iterator_2dthreadtile · `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Transpose_>`

<a id="gate-5fc6ac62bd67bcce"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L153)

## predicated_tile_iterator_2dthreadtile · `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Transpose_>`

<a id="gate-c04d269daf0b1a94"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 603 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L603)

## predicated_tile_iterator_triangular_matrix · `PredicatedTileIteratorTriangularMatrix`

<a id="gate-a2a439227b054dfa"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L160)

<a id="gate-761a89b5ca3fcaf2"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L410)

<a id="gate-a66ccb84ec2a19ec"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 623 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L623)

## prefetch · `::cooperative_prefetch`

<a id="gate-92fd814311abc322"></a> `GEngine` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 51 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/prefetch.hpp#L51)

## prefetch · `::prefetch`

<a id="gate-7d22d4abc4b6cd0f"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`SrcEngine` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/prefetch.hpp#L121)

<a id="gate-3647dfc40650c569"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`vec_bits` 最小为 `128`。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/prefetch.hpp#L126)

## prefill · `::check_large_d_compiling_states`

<a id="gate-9325a7985e0569f3"></a> `(kMmaAtomM * kMmaTileSeqLenQ * kValTileSeqLenQ)` 最小为 `(kMmaAtomN * kMmaTileSeqLenK * kValTileSeqLenK)`。 [ffpa-attn@3f960c61 第 44 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L44)

<a id="gate-d706cdfd2a77413e"></a> `(kPersistQg2s & kPersistQs2r)` 必须等于 `0`。 [ffpa-attn@3f960c61 第 56 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L56)

<a id="gate-7e37025c2a6aacea"></a> `(kPersistQg2s & kShareSmemQKV)` 必须等于 `0`。 [ffpa-attn@3f960c61 第 58 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L58)

<a id="gate-2660477dbfe1a2e7"></a> 以下任选一项：（`kMmaAccFloat32PV` 必须等于 `0`）；（`kMmaAccFloat32PV` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 41 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L41)

<a id="gate-fab33d681f903cf6"></a> 以下任选一项：（`kMmaAccFloat32QK` 必须等于 `0`）；（`kMmaAccFloat32QK` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 40 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L40)

<a id="gate-f1c47f2e6dae21e6"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [ffpa-attn@3f960c61 第 32 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L32)

<a id="gate-047355c54a2aa787"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 35 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L35)

<a id="gate-fee09dc6f360cb50"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 34 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L34)

<a id="gate-60d61b3b559cf39c"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 42 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L42)

<a id="gate-db36d592171a09e0"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [ffpa-attn@3f960c61 第 66 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L66)

<a id="gate-39105857b8c1187b"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [ffpa-attn@3f960c61 第 65 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L65)

<a id="gate-46b7e7b9cff85ad8"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [ffpa-attn@3f960c61 第 67 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L67)

<a id="gate-08459f9feca34d1d"></a> 以下任选一项：（`kPersistQg2s` 必须等于 `0`）；（`kPersistQg2s` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 54 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L54)

<a id="gate-8e4aa67b40d84e68"></a> 以下任选一项：（`kPersistQs2r` 必须等于 `0`）；（`kPersistQs2r` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 51 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L51)

<a id="gate-aa8ae22a417cda54"></a> 以下任选一项：（`kPrefetchPV` 必须等于 `0`）；（`kPrefetchPV` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 47 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L47)

<a id="gate-9a3812f57b9a93a5"></a> 以下任选一项：（`kPrefetchQK` 必须等于 `0`）；（`kPrefetchQK` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 46 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L46)

<a id="gate-e6f6a559ab658df0"></a> 以下任选一项：（`kRegPipeKV` 必须等于 `0`）；（`kRegPipeKV` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 61 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L61)

<a id="gate-86367ef5a7b88f4e"></a> 以下任选一项：（`kShareSmemQKV` 必须等于 `0`）；（`kShareSmemQKV` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 48 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L48)

<a id="gate-95c94a4e16a5c4be"></a> 同时满足：（`kStagePV` 必须小于 `5`）；（`kStagePV` 必须大于 `0`）。 [ffpa-attn@3f960c61 第 64 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L64)

<a id="gate-47038446625f47a3"></a> 同时满足：（`kStageQK` 必须小于 `5`）；（`kStageQK` 必须大于 `0`）。 [ffpa-attn@3f960c61 第 63 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L63)

<a id="gate-3adab54dc20666a9"></a> 同时满足：（`kValTileSeqLenP` 必须等于 `1`）；（`kValTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [ffpa-attn@3f960c61 第 37 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L37)

<a id="gate-57af84dda77eefa5"></a> 同时满足：（`kValTileSeqLenQ` 必须等于 `1`）；（`kValTileSeqLenK` 最大为 `16`）。 [ffpa-attn@3f960c61 第 36 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L36)

## prefill · `::check_small_d_compiling_states`

<a id="gate-76ab736f8e6f9150"></a> `(kMmaAtomM * kMmaTileSeqLenQ * kValTileSeqLenQ)` 最小为 `(kMmaAtomN * kMmaTileSeqLenK * kValTileSeqLenK)`。 [ffpa-attn@3f960c61 第 101 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L101)

<a id="gate-3087049d2d32f1a7"></a> `(kRegPipeKV & kPersistVs2r)` 必须等于 `0`。 [ffpa-attn@3f960c61 第 118 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L118)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
