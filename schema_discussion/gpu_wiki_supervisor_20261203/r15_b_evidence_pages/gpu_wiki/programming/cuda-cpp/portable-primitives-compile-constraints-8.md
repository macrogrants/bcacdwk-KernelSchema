# PORTABLE primitives · 编译时的形状与类型条件（8）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## determine_arg_t.compile.pass · `::test_arg_of_v`

<a id="gate-510ad2385c36108d"></a> `__fmt_determine_arg_t<Context, cuda::std::basic_string_view<CharT>>()` 必须等于 `__fmt_arg_t::__string_view`。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L84)

<a id="gate-fcfe8b39d2874c16"></a> `__fmt_determine_arg_t<Context, cuda::std::nullptr_t>()` 必须等于 `__fmt_arg_t::__ptr`。 [cccl@87686768 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L95)

<a id="gate-023c9814a42d18da"></a> `__fmt_determine_arg_t<Context, double>()` 必须等于 `__fmt_arg_t::__double`。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L73)

<a id="gate-dde0ab61c3eb88a5"></a> `__fmt_determine_arg_t<Context, float>()` 必须等于 `__fmt_arg_t::__float`。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L72)

<a id="gate-6425e4d69af3cd8a"></a> `__fmt_determine_arg_t<Context, int[10]>()` 必须等于 `__fmt_arg_t::__none`。 [cccl@87686768 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L107)

<a id="gate-0e73d95150be554a"></a> 当 `编译分支 _CCCL_HAS_LONG_DOUBLE()` 生效时，`__fmt_determine_arg_t<Context, long double>()` 必须等于 `__fmt_arg_t::__long_double`。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L75)

<a id="gate-cbbba87be1a2b99e"></a> `__fmt_determine_arg_t<Context, signed char>()` 必须等于 `__fmt_arg_t::__int`。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L55)

<a id="gate-cdea842ae45539c3"></a> `__fmt_determine_arg_t<Context, signed int>()` 必须等于 `__fmt_arg_t::__int`。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L57)

<a id="gate-ca936244829326ab"></a> `__fmt_determine_arg_t<Context, signed long long>()` 必须等于 `__fmt_arg_t::__long_long`。 [cccl@87686768 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L60)

<a id="gate-065338afd2b585aa"></a> `__fmt_determine_arg_t<Context, signed short>()` 必须等于 `__fmt_arg_t::__int`。 [cccl@87686768 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L56)

<a id="gate-dc99f59491ed181b"></a> `__fmt_determine_arg_t<Context, unsigned char>()` 必须等于 `__fmt_arg_t::__unsigned`。 [cccl@87686768 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L63)

<a id="gate-350d85cf3f9512ca"></a> `__fmt_determine_arg_t<Context, unsigned int>()` 必须等于 `__fmt_arg_t::__unsigned`。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L65)

<a id="gate-dd2cfe79a7c1a6c7"></a> `__fmt_determine_arg_t<Context, unsigned long long>()` 必须等于 `__fmt_arg_t::__unsigned_long_long`。 [cccl@87686768 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L69)

<a id="gate-65ee07fab6b92fb5"></a> `__fmt_determine_arg_t<Context, unsigned short>()` 必须等于 `__fmt_arg_t::__unsigned`。 [cccl@87686768 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L64)

<a id="gate-4152928a5b0b4646"></a> `__fmt_determine_arg_t<Context, void*>()` 必须等于 `__fmt_arg_t::__ptr`。 [cccl@87686768 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L93)

<a id="gate-907230e5ced11879"></a> `__fmt_determine_arg_t<Context, void>()` 必须等于 `__fmt_arg_t::__none`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L105)

## determinism.pass · `::test`

<a id="gate-dda1f71a89c76236"></a> `exec::__requirement`、`exec::determinism::gpu_to_gpu_t` 必须满足“为后者的基类”。 [cccl@87686768 第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/determinism.pass.cpp#L18)

<a id="gate-926315881b441699"></a> `exec::__requirement`、`exec::determinism::not_guaranteed_t` 必须满足“为后者的基类”。 [cccl@87686768 第 17 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/determinism.pass.cpp#L17)

<a id="gate-62f3d426c9fbd17c"></a> `exec::__requirement`、`exec::determinism::run_to_run_t` 必须满足“为后者的基类”。 [cccl@87686768 第 16 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/determinism.pass.cpp#L16)

<a id="gate-29cff01f639374fe"></a> `decltype(exec::determinism::__get_determinism(exec::determinism::gpu_to_gpu))`、`exec::determinism::gpu_to_gpu_t` 必须满足“类型相同”。 [cccl@87686768 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/determinism.pass.cpp#L24)

<a id="gate-fc1987e8c844852c"></a> `decltype(exec::determinism::__get_determinism(exec::determinism::not_guaranteed))`、`exec::determinism::not_guaranteed_t` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/determinism.pass.cpp#L22)

<a id="gate-0a2ae68fa02704de"></a> `decltype(exec::determinism::__get_determinism(exec::determinism::run_to_run))`、`exec::determinism::run_to_run_t` 必须满足“类型相同”。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/determinism.pass.cpp#L20)

## device_memory_resource · `device_memory_resource`

<a id="gate-e724e1c59d9209f0"></a> `decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 231 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L231)

<a id="gate-488007877b9a26c5"></a> `decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 239 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L239)

<a id="gate-8a430cab8034631b"></a> `decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 249 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L249)

<a id="gate-7d2e81875bca433a"></a> `decltype(ptr)`、`void*` 必须满足“类型相同”。 [cccl@87686768 第 261 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L261)

## dimensions · `box::box`

<a id="gate-f07d73b5e4819149"></a> `sizeof...(E)` 必须等于 `dimensions`。 [cccl@87686768 第 293 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/dimensions.cuh#L293)

<a id="gate-ec008921a748260b"></a> `sizeof...(Int)` 必须等于 `dimensions`。 [cccl@87686768 第 271 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/dimensions.cuh#L271)

## dimensions · `iterator`

<a id="gate-a1eb443ad2d8dd23"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(shape)`、`box<1>` 必须满足“类型相同”。 [cccl@87686768 第 556 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/dimensions.cuh#L556)

<a id="gate-86cec105cae6e5ee"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(shape)`、`box<3>` 必须满足“类型相同”。 [cccl@87686768 第 527 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/dimensions.cuh#L527)

<a id="gate-348aeb53314f4ad2"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(shape)`、`box<3>` 必须满足“类型相同”。 [cccl@87686768 第 543 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/dimensions.cuh#L543)

<a id="gate-65dd95f050b7b8a4"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(shape)`、`box<3>` 必须满足“类型相同”。 [cccl@87686768 第 578 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/dimensions.cuh#L578)

## div_overflow.pass · `::test_type`

<a id="gate-e433855da46928cc"></a> `decltype(cuda::div_overflow<Result>(Lhs{}`、`Rhs{})), cuda::overflow_result<Result>` 必须满足“类型相同”。 [cccl@87686768 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/div_overflow.pass.cpp#L85)

<a id="gate-26d22ab516883226"></a> `decltype(cuda::div_overflow<Result>(cuda::std::declval<Result&>()`、`Lhs{}, Rhs{})), bool` 必须满足“类型相同”。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/div_overflow.pass.cpp#L84)

## driver · `cufile_driver_attribute_range`

<a id="gate-2196ef62e860f845"></a> 当 `编译分支 _CCCL_CTK_AT_LEAST(13, 0)` 生效时，`_Attr::__has_queryable_range` 必须为真。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cufile/driver.cuh#L42)

## driver · `cufile_driver_t::cufile_driver_attribute_range<_Attr> attribute_range`

<a id="gate-a008815b4df6a9bb"></a> 当 `编译分支 _CCCL_CTK_AT_LEAST(13, 0)` 生效时，`_Attr::__has_queryable_range` 必须为真。 [cccl@87686768 第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cufile/driver.cuh#L171)

## driver · `cufile_driver_t::set_attribute`

<a id="gate-7d38fd2b300bc0bd"></a> 以下任选一项：（`_Attr::__can_be_set_when_closed` 必须为真）；（`_Attr::__can_be_set_when_opened` 必须为真）。 [cccl@87686768 第 221 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cufile/driver.cuh#L221)

## dynamic_shared_memory · `::test_opt_and_launch`

<a id="gate-afe017c8279a9082"></a> `T`、`typename Opt::value_type` 必须满足“类型相同”。 [cccl@87686768 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/dynamic_shared_memory.cu#L54)

<a id="gate-53d6cad7026a7bba"></a> `View`、`typename Opt::view_type` 必须满足“类型相同”。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/dynamic_shared_memory.cu#L55)

## dynamic_shared_memory · `TestKernel::operator()`

<a id="gate-717bd844adc02ddb"></a> `View`、`decltype(cuda::dynamic_shared_memory(config))` 必须满足“类型相同”。 [cccl@87686768 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/dynamic_shared_memory.cu#L28)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator`

<a id="gate-75e2bf2890aff276"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 934 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L934)

<a id="gate-fe91c1ec12cc5926"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1136)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize>`

<a id="gate-55487d7417b34de9"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 480 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L480)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize>`

<a id="gate-650f47aebfbb8865"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L152)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize>`

<a id="gate-06b67cccae07291e"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 708 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L708)

## event_types · `stream_and_event::factorize`

<a id="gate-bae05c0d2f53a454"></a> `reserved::event_vector 的字节数` 必须等于 `reserved::stream_and_event_vector 的字节数`。 [cccl@87686768 第 165 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/internal/event_types.cuh#L165)

## execution_policy · `S1`

<a id="gate-04da4412de5e939d"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)，编译分支 0` 生效时，`S1 的字节数` 必须等于 `int 的字节数`。 [cccl@87686768 第 671 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L671)

## execution_policy · `S2`

<a id="gate-631444bc9ecb812e"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)` 生效时，`44 * v1` 必须等于 `42UL * 44UL`。 [cccl@87686768 第 684 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L684)

<a id="gate-d6ece2f8a32a771c"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`con()` 必须不同于 `par()`。 [cccl@87686768 第 723 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L723)

<a id="gate-a4078e8f73aaa076"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`con()` 必须不同于 `par()`。 [cccl@87686768 第 764 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L764)

<a id="gate-b4fbb3e3cc773bb6"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`con<128>()` 必须不同于 `con<64>()`。 [cccl@87686768 第 722 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L722)

<a id="gate-e4e3fc0d65966516"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`con<128>()` 必须不同于 `con<64>()`。 [cccl@87686768 第 763 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L763)

<a id="gate-9cc0f4e0dc8ebfc4"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`con<128>()` 必须等于 `con<128>()`。 [cccl@87686768 第 721 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L721)

<a id="gate-76e0a9863a591f73"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`con<128>()` 必须等于 `con<128>()`。 [cccl@87686768 第 762 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L762)

<a id="gate-9c7d948a48d44119"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)，编译分支 0` 生效时，`S1 的字节数` 必须等于 `int 的字节数`。 [cccl@87686768 第 677 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L677)

<a id="gate-08097ef04da4774c"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)` 生效时，`v1 * 44` 必须等于 `42UL * 44UL`。 [cccl@87686768 第 683 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L683)

<a id="gate-bb3fd96abdbe9bca"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)` 生效时，`v1 * v1` 必须等于 `42UL * 42UL`。 [cccl@87686768 第 681 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L681)

<a id="gate-384b0acbd858f269"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)` 生效时，`v1 * v2` 必须等于 `42UL * 43UL`。 [cccl@87686768 第 682 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L682)

<a id="gate-728059ed054127fa"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)` 生效时，`v4 * v5` 必须等于 `(optionally_static<18, 18>(18))`。 [cccl@87686768 第 691 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L691)

<a id="gate-701a01527605a718"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)` 生效时，`v4 * v5` 必须等于 `18UL`。 [cccl@87686768 第 690 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L690)

## execution_policy · `deduce_execution_policy<b, s, thread_hierarchy_spec<P...>, Ts...>`

<a id="gate-27a842765af179e0"></a> `typename deduce_execution_policy<b`、`s, Ts...>::type, thread_hierarchy_spec<b, s>` 必须满足“类型相同”。 [cccl@87686768 第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L145)

## execution_policy · `thread_hierarchy_spec`

<a id="gate-7bd2b375534e465c"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<false, size_t(0), false, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 523 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L523)

<a id="gate-1aa97bb4da97ef43"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<false, size_t(0), false, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 540 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L540)

<a id="gate-a863e376c37f73ce"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<false, size_t(0), false, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 548 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L548)

<a id="gate-e272335b8d3b1603"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<false, size_t(0), false, size_t(256)>` 必须满足“类型相同”。 [cccl@87686768 第 562 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L562)

<a id="gate-060be0e22a903266"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<false, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 499 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L499)

<a id="gate-87d196812ca0f717"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<false, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 515 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L515)

<a id="gate-db3a50e42b430c28"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<false, size_t(1024), false, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 532 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L532)

<a id="gate-bd2a8876728838f3"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<false, size_t(1024)>` 必须满足“类型相同”。 [cccl@87686768 第 508 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L508)

<a id="gate-b8dd3f08e8cf87fe"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<false, size_t(256), false, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 555 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L555)

<a id="gate-a0ffa9cd4f55bc76"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<true, size_t(0), true, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 597 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L597)

<a id="gate-4f5385e6a04069ce"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<true, size_t(0), true, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 612 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L612)

<a id="gate-a3d4dc9c0e50d1eb"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<true, size_t(0), true, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 620 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L620)

<a id="gate-8085a4ae053a414d"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<true, size_t(0), true, size_t(256)>` 必须满足“类型相同”。 [cccl@87686768 第 634 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L634)

<a id="gate-480c405b84b3b6fd"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<true, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 574 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L574)

<a id="gate-e5e8104648174887"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<true, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 589 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L589)

<a id="gate-0270d72e760dadda"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<true, size_t(1024), true, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 604 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L604)

<a id="gate-9579b0258d316ee1"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<true, size_t(1024)>` 必须满足“类型相同”。 [cccl@87686768 第 582 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L582)

<a id="gate-4bc892eee6edad2c"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(x)`、`thread_hierarchy_spec<true, size_t(256), true, size_t(0)>` 必须满足“类型相同”。 [cccl@87686768 第 627 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L627)

<a id="gate-8201e3796e9db0a4"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)` 生效时，`v1` 必须等于 `42UL`。 [cccl@87686768 第 652 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L652)

<a id="gate-e88cd87908e00077"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)` 生效时，`v1` 必须等于 `v1`。 [cccl@87686768 第 651 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L651)

<a id="gate-562758f0b200ef61"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)` 生效时，`v1.get()` 必须等于 `42`。 [cccl@87686768 第 650 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L650)

<a id="gate-75b221e3da3b4173"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILER(NVCC, <, 12, 9)` 生效时，`v2.get()` 必须等于 `43UL`。 [cccl@87686768 第 655 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L655)

<a id="gate-e1f8991c83631796"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `1`。 [cccl@87686768 第 500 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L500)

<a id="gate-05343f0a68d605e9"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `1`。 [cccl@87686768 第 509 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L509)

<a id="gate-3427ef72bed12983"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `1`。 [cccl@87686768 第 516 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L516)

<a id="gate-507e00819fbb2eed"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `1`。 [cccl@87686768 第 575 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L575)

<a id="gate-e49e8137cb72b348"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `1`。 [cccl@87686768 第 583 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L583)

<a id="gate-37629093aa921094"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `1`。 [cccl@87686768 第 590 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L590)

<a id="gate-58bc3e9192e2c92a"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 524 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L524)

<a id="gate-f62cb24ed6c1e9e8"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 533 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L533)

<a id="gate-0b9e726e1673ddbd"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 541 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L541)

<a id="gate-ebcc85b8d6d9b690"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 549 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L549)

<a id="gate-ab4eb38c383d446b"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 556 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L556)

<a id="gate-cb77b1aab5aa02f5"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 563 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L563)

<a id="gate-64466b40d419e8b6"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 598 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L598)

<a id="gate-5f4f0d76815f1269"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 605 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L605)

<a id="gate-e7b670e0b35884c2"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 613 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L613)

<a id="gate-93fc9f9e425058f4"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 621 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L621)

<a id="gate-e4cc2de284e15148"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 628 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L628)

<a id="gate-b0aa1ea7273c72d3"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.depth()` 必须等于 `2`。 [cccl@87686768 第 635 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L635)

<a id="gate-6c3f2102624a7a0d"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`x.static_width(0)` 必须等于 `0`。 [cccl@87686768 第 502 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L502)

## execution_policy · `thread_hierarchy_spec<can_sync, width, lower_levels...>`

<a id="gate-f6e27ad4ff88c422"></a> `sizeof...(lower_levels)` 可被 `2` 整除。 [cccl@87686768 第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/execution_policy.cuh#L167)

## exp_mant_mask.pass · `::test_fp_exp_mant_mask`

<a id="gate-59573a1c8c8f13cb"></a> `cuda::std::remove_cv_t<decltype(cuda::std::__fp_exp_mant_mask_of_v<T>)>`、`cuda::std::__fp_storage_t<Fmt>` 必须满足“类型相同”。 [cccl@87686768 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L24)

<a id="gate-1907dd87b3a3a14c"></a> `cuda::std::remove_cv_t<decltype(cuda::std::__fp_exp_mant_mask_v<Fmt>)>`、`cuda::std::__fp_storage_t<Fmt>` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L22)

## exp_mask.pass · `::test_fp_exp_mask`

<a id="gate-ca0030d9066c7050"></a> `cuda::std::remove_cv_t<decltype(cuda::std::__fp_exp_mask_of_v<T>)>`、`cuda::std::__fp_storage_t<Fmt>` 必须满足“类型相同”。 [cccl@87686768 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L24)

<a id="gate-a437f9151b2026a3"></a> `cuda::std::remove_cv_t<decltype(cuda::std::__fp_exp_mask_v<Fmt>)>`、`cuda::std::__fp_storage_t<Fmt>` 必须满足“类型相同”。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L22)

## extended_lambda.pass · `::test_extended_lambda`

<a id="gate-3e6cf6fd88eb213a"></a> `cuda::block.count(cuda::grid, config)` 必须等于 `1`。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/extended_lambda.pass.cpp#L34)

<a id="gate-b0e474b95aa30610"></a> `cuda::gpu_thread.count(cuda::block, config)` 必须等于 `32`。 [cccl@87686768 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/extended_lambda.pass.cpp#L33)

## fast_math · `::Coord<Rank> CoordinateDecomposition`

<a id="gate-c74b01880ab5b168"></a> `Rank` 必须大于 `0`。 [cutlass@e8ecfad7 第 628 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/fast_math.h#L628)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
