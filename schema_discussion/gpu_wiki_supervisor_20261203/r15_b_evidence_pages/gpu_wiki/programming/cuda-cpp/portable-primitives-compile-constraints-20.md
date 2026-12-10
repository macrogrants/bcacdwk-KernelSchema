# PORTABLE primitives · 编译时的形状与类型条件（20）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## subbyte_reference · `SubbyteReference`

<a id="gate-bf3e269f6b8186b0"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<StorageVec>::value`。 [cutlass@e8ecfad7 第 686 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L686)

<a id="gate-6f1ac8aa1991ca99"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<StorageVec>::value`。 [hpc-ops@383b07ad 第 683 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L683)

## subscript.pass · `::testType`

<a id="gate-8804114b9cf3f5ae"></a> `noexcept(iter[0])` 必须等于 `!cuda::std::same_as<T, SomeInt>`。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/subscript.pass.cpp#L29)

<a id="gate-09c320a37c437248"></a> `noexcept(iter[0])` 必须等于 `!cuda::std::same_as<T, SomeInt>`。 [cccl@87686768 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/subscript.pass.cpp#L38)

<a id="gate-ad580ad4d4e03cd4"></a> `noexcept(iter[0])` 必须等于 `!cuda::std::same_as<T, SomeInt>`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/subscript.pass.cpp#L48)

<a id="gate-516a5d619722a101"></a> `noexcept(iter[0])` 必须等于 `!cuda::std::same_as<T, SomeInt>`。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/subscript.pass.cpp#L57)

## swizzle · `::composition`

<a id="gate-17974165ddaea0d0"></a> `S0` 必须等于 `S1`。 [cutlass@e8ecfad7 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L125)

## swizzle · `::downcast`

<a id="gate-44ad140fdc275216"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@e8ecfad7 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L397)

## swizzle · `::make_mixed_bits`

<a id="gate-67845d95b2a608f1"></a> `DynamicType` 必须满足整型条件。 [cutlass@e8ecfad7 第 169 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L169)

## swizzle · `::make_swizzle`

<a id="gate-36f1741b3c467312"></a> `(Y &#124; Z)` 必须等于 `Swizzle<BZ,M,S>::swizzle_code`。 [cutlass@e8ecfad7 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L115)

<a id="gate-50a678224e2d0747"></a> `BZ` 必须等于 `BY`。 [cutlass@e8ecfad7 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L110)

## swizzle · `::permuted`

<a id="gate-d109e157cca96362"></a> `kColStride` 可被 `kStep` 整除。 [ffpa-attn@3f960c61 第 82 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/swizzle.cuh#L82)

<a id="gate-a784ff96c57bc68e"></a> 当 `条件分支 (kStep == 4)` 生效时，`kColStride` 最大为 `16`。 [ffpa-attn@3f960c61 第 85 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/swizzle.cuh#L85)

<a id="gate-583cdebcf1a2ca53"></a> 以下任选一项：（`kColStride` 必须等于 `16`）；（`kColStride` 必须等于 `32`）；（`kColStride` 必须等于 `64`）；（`kColStride` 必须等于 `8`）。 [ffpa-attn@3f960c61 第 76 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/swizzle.cuh#L76)

<a id="gate-0462fad0404c6569"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [ffpa-attn@3f960c61 第 81 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/swizzle.cuh#L81)

## swizzle · `::safe_div`

<a id="gate-b25c0d12799631cc"></a> 输入的置位数必须为一，传入 `uint32_t(S1)`。 [cutlass@e8ecfad7 第 369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L369)

## swizzle · `::to_mixed_bits`

<a id="gate-d37a718dce56e8ef"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value && is_integral<Stride>::value && is_integral<Coord>::value)` 生效时，以下任选一项：（`decltype(shape*stride)::value` 必须等于 `0`）；（输入的置位数必须为一，传入 `decltype(shape*stride)::value`）。 [cutlass@e8ecfad7 第 442 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L442)

<a id="gate-e9ef784087ca47fc"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value && is_integral<Stride>::value && is_integral<Coord>::value)，前项的 else 分支` 生效时，同时满足：（`Shape` 必须满足整型条件）；（`Stride` 必须满足整型条件）；（`Coord` 必须满足整型条件）。 [cutlass@e8ecfad7 第 445 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L445)

<a id="gate-442a72f380760716"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Coord >::value`。 [cutlass@e8ecfad7 第 438 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L438)

<a id="gate-c4671331ea894484"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@e8ecfad7 第 437 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L437)

## swizzle · `::upcast`

<a id="gate-a33b1b9a8f7447ae"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@e8ecfad7 第 380 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L380)

## swizzle · `MixedBits`

<a id="gate-4bf4f25f1f3fdfd1"></a> `(StaticInt & StaticFlags)` 必须等于 `0`。 [cutlass@e8ecfad7 第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L154)

<a id="gate-7b549104355038c7"></a> `StaticFlags` 必须不同于 `0`。 [cutlass@e8ecfad7 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L153)

## swizzle · `Swizzle`

<a id="gate-00689ca3bb387611"></a> `abs(num_shft)` 最小为 `num_bits`。 [cutlass@e8ecfad7 第 63 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L63)

<a id="gate-f51846e11793134c"></a> `num_base` 最小为 `0`。 [cutlass@e8ecfad7 第 61 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L61)

<a id="gate-4be78a6d06576850"></a> `num_bits` 最小为 `0`。 [cutlass@e8ecfad7 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle.hpp#L62)

## swizzle_layout · `::downcast`

<a id="gate-0a41d25443ef6923"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@e8ecfad7 第 433 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle_layout.hpp#L433)

## swizzle_layout · `::logical_product`

<a id="gate-ffc86b481fcf86c0"></a> `tiler.offset()` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 556 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle_layout.hpp#L556)

## swizzle_layout · `::test_swizzle_2d`

<a id="gate-c68bbaf1570b3870"></a> 以下任选一项：（`decltype(layout(sliced_tensor))` 必须满足编译期静态形状或布局条件）；（`decltype(layout(sw_tensor_2))` 必须排除编译期静态形状或布局条件）。 [cutlass@e8ecfad7 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/swizzle_layout.cpp#L64)

<a id="gate-55bfb0c521435b83"></a> 以下任选一项：（`decltype(layout(sliced_tensor))` 必须满足编译期静态形状或布局条件）；（`decltype(layout(sw_tensor_2))` 必须排除编译期静态形状或布局条件）。 [cutlass@e8ecfad7 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/swizzle_layout.cpp#L85)

## swizzle_layout · `::upcast`

<a id="gate-92838758f262dcc7"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@e8ecfad7 第 416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle_layout.hpp#L416)

## symm · `::compute_symm`

<a id="gate-7f59ea6c4a51174d"></a> 以下任选一项：（`FillModeA` 必须等于 `FillMode::kLower`）；（`FillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/symm.h#L90)

<a id="gate-ab05f72de1dbe98a"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/symm.h#L81)

<a id="gate-7049789e0b50cd82"></a> `SideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@e8ecfad7 第 87 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/symm.h#L87)

## symm · `::operator()`

<a id="gate-7476f6587f3883a6"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 255 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/symm.h#L255)

<a id="gate-efa0472fb819d405"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 270 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/symm.h#L270)

## symm_complex · `::compute_symm_complex`

<a id="gate-8c09add22203a33b"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/symm_complex.h#L93)

<a id="gate-4df7d8bb9b78890c"></a> 以下任选一项：（`kFillModeA` 必须等于 `FillMode::kLower`）；（`kFillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/symm_complex.h#L101)

<a id="gate-3ed3264336213549"></a> `kSideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/symm_complex.h#L98)

## symm_complex · `::operator()`

<a id="gate-c8b95ced8df06968"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 267 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/symm_complex.h#L267)

<a id="gate-1e588819da95a641"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/symm_complex.h#L302)

## sync_wait · `::const`

<a id="gate-91d291d52d4702ca"></a> 当 `编译分支 __CUDAX_EXECUTION_SYNC_WAIT，条件分支 (!__valid_completion_signatures<__completions_t>)，前项的 else 分支，条件分支 (__completions.count(set_value) != 1)` 生效时，`__completions.count(set_value)` 必须等于 `1`。 [cccl@87686768 第 315 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/sync_wait.cuh#L315)

## task_dep · `task_dep<T, void, false>::task_dep`

<a id="gate-7938e59e28f968d0"></a> `task_dep<T> 的字节数` 必须等于 `task_dep_untyped 的字节数`。 [cccl@87686768 第 219 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/task_dep.cuh#L219)

## task_dep · `task_dep_vector::task_dep_vector`

<a id="gate-ea43b528d5ab6f00"></a> `T`、`Data...` 必须满足“类型相同”。 [cccl@87686768 第 283 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/task_dep.cuh#L283)

<a id="gate-3635cfc9a25680b9"></a> `task_dep_vector 的字节数` 必须等于 `task_dep_vector_untyped 的字节数`。 [cccl@87686768 第 281 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/task_dep.cuh#L281)

<a id="gate-3340c68d493fc53f"></a> `sizeof...(Data)` 必须等于 `1`。 [cccl@87686768 第 282 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/task_dep.cuh#L282)

## tensor_fill · `TensorClearPartialFunc`

<a id="gate-e6f3623779c82e84"></a> `Layout::kRank` 必须等于 `2`。 [cutlass@e8ecfad7 第 1369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1369)

<a id="gate-37ec565fc6a54f6c"></a> `Layout::kRank` 必须等于 `2`。 [cutlass@73c59c05 第 1251 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1251)

## tensor_impl · `::local_partition`

<a id="gate-8fd7e996c9984294"></a> `Index` 必须满足整型条件。 [cutlass@e8ecfad7 第 1083 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L1083)

## tensor_impl · `ArrayEngine<sparse_elem<S,T>, N>`

<a id="gate-d5dfd3393c659ed6"></a> `N` 可被 `S` 整除。 [cutlass@e8ecfad7 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L92)

## tensor_zip · `ZipIterator::ZipIterator operator+`

<a id="gate-c8b17b949672f8f2"></a> `sizeof...(Index)` 必须等于 `sizeof...(Iters)`。 [hpc-ops@383b07ad 第 76 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_zip.hpp#L76)

## tensor_zip · `ZipIterator::operator+`

<a id="gate-0a0820a0e92c49f7"></a> `sizeof...(Index)` 必须等于 `sizeof...(Iters)`。 [cutlass@e8ecfad7 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_zip.hpp#L76)

## test_comparisons · `::AssertComparisonsAreNoexcept`

<a id="gate-f0570abe3c0ea506"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`noexcept(cuda::std::declval<const T&>()` 必须不同于 `cuda::std::declval<const U&>())`。 [cccl@87686768 第 276 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L276)

<a id="gate-214ade366b5e3a4a"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`noexcept(cuda::std::declval<const T&>()` 必须小于 `cuda::std::declval<const U&>())`。 [cccl@87686768 第 277 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L277)

<a id="gate-49985cf01a08f7ca"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`noexcept(cuda::std::declval<const T&>()` 最大为 `cuda::std::declval<const U&>())`。 [cccl@87686768 第 278 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L278)

<a id="gate-28b9e63b2d5fab41"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`noexcept(cuda::std::declval<const T&>()` 必须等于 `cuda::std::declval<const U&>())`。 [cccl@87686768 第 275 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L275)

<a id="gate-51d73d7dcec5723b"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`noexcept(cuda::std::declval<const T&>()` 必须大于 `cuda::std::declval<const U&>())`。 [cccl@87686768 第 279 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L279)

<a id="gate-0f288f440e2a93af"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`noexcept(cuda::std::declval<const T&>()` 最小为 `cuda::std::declval<const U&>())`。 [cccl@87686768 第 280 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L280)

## test_comparisons · `::AssertComparisonsConvertibleToBool`

<a id="gate-2140c2e1639db3d2"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() != cuda::std::declval<const U&>())`、`bool` 必须满足“可转换到后者”。 [cccl@87686768 第 300 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L300)

<a id="gate-f261bb1cbfd47814"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() < cuda::std::declval<const U&>())`、`bool` 必须满足“可转换到后者”。 [cccl@87686768 第 303 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L303)

<a id="gate-a74a7b43706003bd"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() <= cuda::std::declval<const U&>())`、`bool` 必须满足“可转换到后者”。 [cccl@87686768 第 306 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L306)

<a id="gate-87fc301b984031bc"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() == cuda::std::declval<const U&>())`、`bool` 必须满足“可转换到后者”。 [cccl@87686768 第 297 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L297)

<a id="gate-24241628f303c7e5"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() > cuda::std::declval<const U&>())`、`bool` 必须满足“可转换到后者”。 [cccl@87686768 第 309 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L309)

<a id="gate-b41407196ef204a1"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() >= cuda::std::declval<const U&>())`、`bool` 必须满足“可转换到后者”。 [cccl@87686768 第 312 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L312)

## test_comparisons · `::AssertComparisonsReturnBool`

<a id="gate-5cd21d90635ac87f"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() != cuda::std::declval<const U&>())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 287 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L287)

<a id="gate-25a8dc27bab7b9b1"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() < cuda::std::declval<const U&>())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 288 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L288)

<a id="gate-545b5bbe1cf7b532"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() <= cuda::std::declval<const U&>())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 289 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L289)

<a id="gate-6b130cd7581c9761"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() == cuda::std::declval<const U&>())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 286 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L286)

<a id="gate-28263ed4239e815f"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() > cuda::std::declval<const U&>())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 290 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L290)

<a id="gate-312a2eaa87eada15"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() >= cuda::std::declval<const U&>())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 291 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L291)

## test_comparisons · `::AssertEqualityAreNoexcept`

<a id="gate-9599ba1511fdb7bb"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`noexcept(cuda::std::declval<const T&>()` 必须不同于 `cuda::std::declval<const U&>())`。 [cccl@87686768 第 410 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L410)

<a id="gate-314436d9b7cfc464"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`noexcept(cuda::std::declval<const T&>()` 必须等于 `cuda::std::declval<const U&>())`。 [cccl@87686768 第 409 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L409)

## test_comparisons · `::AssertEqualityConvertibleToBool`

<a id="gate-30ba4bac2f735caf"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() != cuda::std::declval<const U&>())`、`bool` 必须满足“可转换到后者”。 [cccl@87686768 第 426 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L426)

<a id="gate-c34de6dfea0c2cbe"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() == cuda::std::declval<const U&>())`、`bool` 必须满足“可转换到后者”。 [cccl@87686768 第 423 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L423)

## test_comparisons · `::AssertEqualityReturnBool`

<a id="gate-c6a9c35f0f627907"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() != cuda::std::declval<const U&>())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 417 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L417)

<a id="gate-360126ff3f3739ed"></a> 当 `编译分支 TEST_COMPARISONS_H` 生效时，`decltype(cuda::std::declval<const T&>() == cuda::std::declval<const U&>())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 416 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L416)

## test_comparisons · `::AssertOrderAreNoexcept`

<a id="gate-f0c1c0445836930f"></a> 当 `编译分支 TEST_COMPARISONS_H，编译分支 TEST_STD_VER > 2017 && _LIBCUDACXX_HAS_SPACESHIP_OPERATOR()` 生效时，`noexcept(cuda::std::declval<const T&>()` 最大为 `> cuda::std::declval<const U&>())`。 [cccl@87686768 第 322 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L322)

## test_comparisons · `::AssertOrderReturn`

<a id="gate-ae45a2af43f7a1b8"></a> 当 `编译分支 TEST_COMPARISONS_H，编译分支 TEST_STD_VER > 2017 && _LIBCUDACXX_HAS_SPACESHIP_OPERATOR()` 生效时，`decltype(cuda::std::declval<const T&>() <=> cuda::std::declval<const U&>())`、`Order` 必须满足“类型相同”。 [cccl@87686768 第 329 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_comparisons.h#L329)

## test_continues_on · `if _CCCL_HOST_COMPILATION()`

<a id="gate-e23cb647e0fca491"></a> 当 `编译分支 _CCCL_HOST_COMPILATION()` 生效时，`ex::get_completion_behavior<decltype(snd)>()` 必须等于 `ex::completion_behavior::asynchronous`。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_continues_on.cu#L49)

## test_continues_on · `test_continues_on`

<a id="gate-afdb87104eb646e0"></a> `ex::get_completion_behavior<decltype(snd)>()` 必须等于 `ex::completion_behavior::inline_completion`。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_continues_on.cu#L31)

## test_distribution · `::test_eq`

<a id="gate-e6e6274833fda874"></a> 当 `编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H` 生效时，`noexcept(d1` 必须不同于 `d2)`。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L55)

<a id="gate-2d65a0111d162a5d"></a> 当 `编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H` 生效时，`noexcept(d1` 必须等于 `d2)`。 [cccl@87686768 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L54)

## test_distribution · `::test_param`

<a id="gate-f90068a8c596bf3c"></a> 当 `编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H` 生效时，`typename D::param_type`、`Param` 必须满足“类型相同”。 [cccl@87686768 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L117)

<a id="gate-d7be68fa2a6a6a97"></a> 当 `编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H` 生效时，`typename Param::distribution_type`、`D` 必须满足“类型相同”。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L118)

<a id="gate-71e72c1dcf005ef3"></a> 当 `编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H` 生效时，`noexcept(p2` 必须不同于 `p3)`。 [cccl@87686768 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L127)

<a id="gate-d82dd299e88d5b64"></a> 当 `编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H` 生效时，`noexcept(p2` 必须等于 `p3)`。 [cccl@87686768 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L126)

## test_distribution · `::test_types`

<a id="gate-42a84d515c82b9c5"></a> 当 `编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H` 生效时，`result_type`、`decltype(d1(g))` 必须满足“类型相同”。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L109)

<a id="gate-1ebdab2c522dbe3f"></a> 当 `编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H` 生效时，`result_type`、`decltype(d1(g, param))` 必须满足“类型相同”。 [cccl@87686768 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L110)

<a id="gate-e356aa7f5f767582"></a> 当 `编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H` 生效时，`result_type`、`decltype(d1.max())` 必须满足“类型相同”。 [cccl@87686768 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L108)

<a id="gate-3628527c6cfd0f8c"></a> 当 `编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H` 生效时，`result_type`、`decltype(d1.min())` 必须满足“类型相同”。 [cccl@87686768 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L107)

## test_engine · `::test_discard`

<a id="gate-60e45f2bac1d8fd1"></a> `decltype(e.discard(10))` 必须满足void 类型条件。 [cccl@87686768 第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L103)

## test_engine · `::test_equality`

<a id="gate-1cdc8c9b26575e9d"></a> `noexcept(e` 必须不同于 `e2)`。 [cccl@87686768 第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L125)

<a id="gate-d2af487921d60bbe"></a> `noexcept(e` 必须等于 `e2)`。 [cccl@87686768 第 124 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L124)

## test_engine · `::test_min_max`

<a id="gate-b2911ed2a5ac54f7"></a> `Engine::min()` 最大为 `Engine::max()`。 [cccl@87686768 第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L147)

<a id="gate-9ea336b95c17af48"></a> `decltype(Engine::max())`、`typename Engine::result_type` 必须满足“类型相同”。 [cccl@87686768 第 151 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L151)

<a id="gate-001e0ff0db30789a"></a> `decltype(Engine::min())`、`typename Engine::result_type` 必须满足“类型相同”。 [cccl@87686768 第 150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L150)

## test_engine · `::test_operator`

<a id="gate-2aea71817fb64dd2"></a> `decltype(e1())`、`typename Engine::result_type` 必须满足“类型相同”。 [cccl@87686768 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L78)

## test_engine · `::test_seed`

<a id="gate-8a8a686e4ebda99e"></a> `decltype(e1.seed())` 必须满足void 类型条件。 [cccl@87686768 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L67)

<a id="gate-89673ce1ab209d19"></a> `decltype(e1.seed(23))` 必须满足void 类型条件。 [cccl@87686768 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L68)

<a id="gate-1ad7b6991debbe3e"></a> `decltype(e1.seed(seq))` 必须满足void 类型条件。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L66)

## test_let_value · `let_value_test_domain`

<a id="gate-37f8cdcc8255f2e2"></a> `ex::get_completion_behavior<Sndr>()` 必须等于 `ex::completion_behavior::inline_completion`。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_let_value.cu#L44)

<a id="gate-337f78fa1d880b8e"></a> `ex::get_completion_behavior<Sndr>()` 必须等于 `ex::completion_behavior::inline_completion`。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_let_value.cu#L55)

## test_let_value · `let_value_test_domain2`

<a id="gate-ce290b837fc3b0eb"></a> `decltype(dom)`、`let_value_test_domain` 必须满足“类型相同”。 [cccl@87686768 第 499 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_let_value.cu#L499)

<a id="gate-3f516bd29823469b"></a> 当 `编译分支 !_CCCL_CUDA_COMPILER(NVCC)` 生效时，`decltype(result)`、`let_value_test_domain2` 必须满足“类型相同”。 [cccl@87686768 第 487 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_let_value.cu#L487)

## test_let_value · `my_type`

<a id="gate-83a0e807586ff98f"></a> 当 `编译分支 _CCCL_HOST_COMPILATION()` 生效时，`ex::get_completion_behavior<Sndr>()` 必须等于 `ex::completion_behavior::asynchronous`。 [cccl@87686768 第 323 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_let_value.cu#L323)

## test_platform.pass · `::test`

<a id="gate-f37f7c49affe8b2c"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`NV_TARGET_MINIMUM_SM_INTEGER` 必须等于 `(__CUDA_ARCH__ / 10)`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L105)

<a id="gate-2d12603acd108243"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`NV_TARGET_MINIMUM_SM_INTEGER` 必须等于 `(__CUDA_ARCH__ / 10)`。 [cccl@87686768 第 272 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L272)

<a id="gate-d008283e1e41e156"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)` 生效时，`NV_TARGET_MINIMUM_SM_INTEGER` 必须等于 `(__CUDA_MINIMUM_ARCH__ / 10)`。 [cccl@87686768 第 191 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L191)

<a id="gate-efd82180c0c16a64"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`__CUDA_MINIMUM_ARCH__` 必须等于 `__CUDA_ARCH__`。 [cccl@87686768 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L106)

<a id="gate-ee960fc9b33c3f39"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`__CUDA_MINIMUM_ARCH__` 必须等于 `__CUDA_ARCH__`。 [cccl@87686768 第 274 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L274)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
