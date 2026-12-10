# PORTABLE primitives · 编译时的形状与类型条件（22）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## trtllm_fused_moe_routing_custom · `::routingIndicesDynBlockKernel`

<a id="gate-245ce1b37b284694"></a> `MaxNumExperts` 可被 `NumThreadsExperts` 整除。 [flashinfer@0cb2bc9b 第 386 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L386)

<a id="gate-2b9e3e66894aeed6"></a> `MaxNumExperts` 可被 `WarpSize` 整除。 [flashinfer@0cb2bc9b 第 385 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L385)

## trtllm_fused_moe_routing_custom · `::warpExclusiveScan`

<a id="gate-fbb149dc7fc79e6e"></a> `NumExpertWarps` 最大为 `WarpSize`。 [flashinfer@0cb2bc9b 第 318 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L318)

## trtllm_fused_moe_routing_llama4 · `::routingIndicesHistogramScoresKernel`

<a id="gate-c7bdad1d592c9525"></a> `VecSize` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L411)

## trtllm_fused_moe_routing_llama4 · `::routingIndicesWarpKernel`

<a id="gate-71b6216ec93cac46"></a> `KernelParams::MaxNumExperts / int32_t 的字节数` 最大为 `WarpSize`。 [flashinfer@0cb2bc9b 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L89)

<a id="gate-052755250e480c92"></a> `WarpKernelMaxNumTokens` 最大为 `127`。 [flashinfer@0cb2bc9b 第 82 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L82)

<a id="gate-786fb522cc90acff"></a> 当 `条件分支 (params.mPtrScores != nullptr && params.mPtrTopKIds == nullptr)，前项的 else 分支` 生效时，`WarpKernelMaxNumTokens` 最大为 `WarpSize`。 [flashinfer@0cb2bc9b 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L142)

<a id="gate-36ae44763132c839"></a> `WarpKernelSmemStride` 必须等于 `WarpSize + 1`。 [flashinfer@0cb2bc9b 第 88 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L88)

## tune.pass · `::test`

<a id="gate-2c3ce8210daa4786"></a> `reduce_policy_t::max_policy::reduce_policy::block_threads` 必须等于 `block_threads`。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/tune.pass.cpp#L75)

<a id="gate-000edd1bf8238e93"></a> `scan_policy_t::max_policy::reduce_policy::block_threads` 必须等于 `1`。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/execution/tune.pass.cpp#L76)

## tuple · `::TEST`

<a id="gate-b4ba517dc3db7fb8"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_2d_s)` 必须等于 `make_tuple(_1{},_8{})`。 [cutlass@e8ecfad7 第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L215)

<a id="gate-276b7cd184fa297f"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_3d_s)` 必须等于 `make_tuple(_1{},_8{},_32{})`。 [cutlass@e8ecfad7 第 217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L217)

<a id="gate-c1984e240e542d68"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_3h_s)` 必须等于 `make_tuple(make_tuple(_0{},_1{}),_2{},_16{})`。 [cutlass@e8ecfad7 第 219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L219)

<a id="gate-c27210ddbaa7385f"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, Empty<0>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 597 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L597)

<a id="gate-50e774c056ca213b"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 534 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L534)

<a id="gate-06e2f10c342cfd33"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 570 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L570)

<a id="gate-ff693bad19b9ad31"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 622 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L622)

<a id="gate-77f742e660c5d2a1"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 654 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L654)

<a id="gate-c0154be2d3e49287"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, pt_test::Empty<0>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 553 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L553)

<a id="gate-5fb84f12dbc378c7"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, Empty<0>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 655 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L655)

<a id="gate-85e37e4466f5609b"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 571 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L571)

<a id="gate-3a0ba4e3660a341a"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 598 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L598)

<a id="gate-82abca7be91e8b1a"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 623 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L623)

<a id="gate-4ee08c01fad4d0cc"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<2`、`tuple_type>, Nonempty<float>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 624 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L624)

<a id="gate-9ef61df147c255ed"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<2`、`tuple_type>, Nonempty<float>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 656 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L656)

<a id="gate-a311bbc3dd4e8a09"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<0>(pt))`、`Empty<0>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 608 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L608)

<a id="gate-b866e092602c1ad2"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<0>(pt))`、`int const&` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 543 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L543)

<a id="gate-30cedcc9cc6e7d46"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<0>(pt))`、`int const&` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 583 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L583)

<a id="gate-6ad2bb4371b6d373"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<1>(pt))`、`double const&` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 585 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L585)

<a id="gate-c3c697640c101d6e"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<1>(pt))`、`double const&` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 610 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L610)

<a id="gate-310536b1ecc3d67f"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `1u`。 [cutlass@e8ecfad7 第 533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L533)

<a id="gate-bfa8827e3be565ce"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `1u`。 [cutlass@e8ecfad7 第 552 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L552)

<a id="gate-cddfb192bc3eeb29"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `2u`。 [cutlass@e8ecfad7 第 569 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L569)

<a id="gate-2117c67272c3b1ab"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `2u`。 [cutlass@e8ecfad7 第 596 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L596)

<a id="gate-85da63fb56e05c5f"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `3u`。 [cutlass@e8ecfad7 第 621 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L621)

<a id="gate-ef0e2e2014cb65aa"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `3u`。 [cutlass@e8ecfad7 第 653 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L653)

<a id="gate-fcf256423e7cf5b7"></a> `CuTe_core / Tuple`。 `inner_product(tuple_2d_s, tuple_2d_s)` 必须等于 `Int<80>{}`。 [cutlass@e8ecfad7 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L184)

<a id="gate-05c7ae871624bdb2"></a> `CuTe_core / Tuple`。 `inner_product(tuple_3d_s, tuple_3d_s)` 必须等于 `Int<84>{}`。 [cutlass@e8ecfad7 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L195)

<a id="gate-9e629dbdd191fa80"></a> `CuTe_core / Tuple`。 `inner_product(tuple_3h_s, tuple_3h_s)` 必须等于 `Int<73>{}`。 [cutlass@e8ecfad7 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L206)

<a id="gate-1537f95c08609a3b"></a> `CuTe_core / Tuple`。 `max(tuple_2d_s)` 必须等于 `_8{}`。 [cutlass@e8ecfad7 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L161)

<a id="gate-f18de14406b97b9d"></a> `CuTe_core / Tuple`。 `max(tuple_3d_s)` 必须等于 `_8{}`。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L163)

<a id="gate-149130cfc4c430bf"></a> `CuTe_core / Tuple`。 `max(tuple_3h_s)` 必须等于 `_8{}`。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L165)

<a id="gate-dea46a51039f0c85"></a> `CuTe_core / Tuple`。 `product(tuple_2d_s)` 必须等于 `_32{}`。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L140)

<a id="gate-93936bbb1097b96b"></a> `CuTe_core / Tuple`。 `product(tuple_3d_s)` 必须等于 `_64{}`。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L142)

<a id="gate-d45623f9f44af1a2"></a> `CuTe_core / Tuple`。 `product(tuple_3h_s)` 必须等于 `_32{}`。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L144)

<a id="gate-057f4f131d27f263"></a> `CuTe_core_msvc_compilation / TupleGetSingleInteger`。 `decltype(t0_0)`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/msvc_compilation/tuple.cpp#L97)

<a id="gate-2c21f3c6675feb0f"></a> `CuTe_core_msvc_compilation / TupleGetSingleInteger`。 `decltype(t0_1)`、`ConvertibleTo<size_t>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/msvc_compilation/tuple.cpp#L101)

<a id="gate-6fff52317e33ff87"></a> `CuTe_core_msvc_compilation / TupleGetSingleInteger`。 `decltype(t0_2)`、`IC<int, 43>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/msvc_compilation/tuple.cpp#L104)

<a id="gate-fa861c88146a8123"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_0)`、`IC<int, 40>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/msvc_compilation/tuple.cpp#L120)

<a id="gate-0761c5071aa29a9a"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_1)`、`inner_tuple_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/msvc_compilation/tuple.cpp#L123)

<a id="gate-3409d381b02116ec"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_10)`、`int` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/msvc_compilation/tuple.cpp#L131)

<a id="gate-9c7bb26e1c672094"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_2)`、`size_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/msvc_compilation/tuple.cpp#L126)

## tuple · `::test_packed_type_alias`

<a id="gate-992b4d34fbe05ca9"></a> `std::tuple_element_t<index`、`tuple<Args...>>, std::tuple_element_t<index, std::tuple<Args...>>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 349 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L349)

<a id="gate-23b8661d71085aba"></a> `tuple_size_v<tuple<Args...>>` 必须等于 `sizeof...(Args)`。 [cutlass@e8ecfad7 第 346 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L346)

## tuple · `::test_sizes_and_not_storing_empty_types`

<a id="gate-5dddc12afbf0ee1f"></a> `cute::tuple_element_t<0`、`decltype(pt3)>, tuple<int, pt_test::Empty<0>>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 495 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L495)

<a id="gate-f9787ca3ba73879c"></a> `cute::tuple_element_t<1`、`decltype(pt3)>, pt_test::Empty<1>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 498 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L498)

<a id="gate-420ccbdd7037eb39"></a> `decltype(pt3_0_1)`、`pt_test::Empty<0>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 505 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L505)

<a id="gate-e8582accad0fe398"></a> `tuple_size_v<tuple_element_t<0, decltype(pt3)>>` 必须等于 `2u`。 [cutlass@e8ecfad7 第 501 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L501)

<a id="gate-b9517a5ef6b5a7e4"></a> `pt 的字节数` 必须等于 `IntDouble 的字节数`。 [cutlass@e8ecfad7 第 458 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L458)

<a id="gate-37deafd3fd798042"></a> `pt_empty 的字节数` 必须等于 `1`。 [cutlass@e8ecfad7 第 474 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L474)

## tuple · `::test_tuple_find`

<a id="gate-a09f7ba7ac4da94b"></a> `decltype(index)::value` 必须等于 `ExpectedIndex`。 [cutlass@e8ecfad7 第 848 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L848)

## tuple_algorithms · `::append`

<a id="gate-eb8986297f85dac3"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [cutlass@e8ecfad7 第 807 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L807)

<a id="gate-a376677393f0ff62"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [hpc-ops@383b07ad 第 787 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L787)

## tuple_algorithms · `::for_each`

<a id="gate-a05a4c1719b1ea9c"></a> 当 `条件分支 (is_tuple<remove_cvref_t<T0>>::value)` 生效时，`tuple_size<remove_cvref_t<T0>>::value` 必须等于 `tuple_size<remove_cvref_t<T1>>::value`。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L191)

## tuple_algorithms · `::group`

<a id="gate-c7bda52c1ed67253"></a> 当 `条件分支 (not is_tuple<T>::value)，前项的 else 分支，条件分支 (E == -1)，前项的 else 分支，条件分支 (B <= E)，前项的 else 分支` 生效时，`B` 最大为 `E`。 [cutlass@e8ecfad7 第 788 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L788)

<a id="gate-6a9eaa67471a7504"></a> 当 `条件分支 (not is_tuple<T>::value)，前项的 else 分支，条件分支 (E == -1)，前项的 else 分支，条件分支 (B <= E)，前项的 else 分支` 生效时，`B` 最大为 `E`。 [hpc-ops@383b07ad 第 768 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L768)

## tuple_algorithms · `::prepend`

<a id="gate-170092bfa5dbc0f1"></a> 当 `条件分支 (is_tuple<T>::value)，前项的 else 分支，条件分支 (N == 1)，前项的 else 分支` 生效时，`N` 必须大于 `1`。 [cutlass@e8ecfad7 第 851 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L851)

<a id="gate-bb7215ddddb48c9a"></a> 当 `条件分支 (is_tuple<T>::value)，前项的 else 分支，条件分支 (N == 1)，前项的 else 分支` 生效时，`N` 必须大于 `1`。 [hpc-ops@383b07ad 第 831 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L831)

<a id="gate-45466569293632b1"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [cutlass@e8ecfad7 第 844 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L844)

<a id="gate-11ab19ee4db6722e"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [hpc-ops@383b07ad 第 824 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L824)

## tuple_algorithms · `::replace`

<a id="gate-5885e036da6facde"></a> 当 `条件分支 (is_tuple<T>::value)，前项的 else 分支` 生效时，`N` 必须等于 `0`。 [cutlass@e8ecfad7 第 682 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L682)

<a id="gate-088237b994d8a422"></a> 当 `条件分支 (is_tuple<T>::value)，前项的 else 分支` 生效时，`N` 必须等于 `0`。 [hpc-ops@383b07ad 第 662 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L662)

## tuple_algorithms · `::take`

<a id="gate-5a777e431298ab40"></a> 当 `条件分支 (E == -1)，前项的 else 分支，条件分支 (B <= E)，前项的 else 分支` 生效时，`B` 最大为 `E`。 [cutlass@e8ecfad7 第 502 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L502)

<a id="gate-54c1d896f0b64d07"></a> 当 `条件分支 (E == -1)，前项的 else 分支，条件分支 (B <= E)，前项的 else 分支` 生效时，`B` 最大为 `E`。 [hpc-ops@383b07ad 第 482 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L482)

## tuple_algorithms · `::transform`

<a id="gate-37ef69d17602be9d"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [cutlass@e8ecfad7 第 244 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L244)

<a id="gate-052a4c9e072829b6"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [cutlass@e8ecfad7 第 259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L259)

<a id="gate-76f2ba0fa4f208d9"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [hpc-ops@383b07ad 第 224 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L224)

<a id="gate-a134877410d19a46"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [hpc-ops@383b07ad 第 239 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L239)

<a id="gate-63820142bc7c0327"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T2>::value`。 [cutlass@e8ecfad7 第 260 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L260)

<a id="gate-f69348af57ff62f0"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T2>::value`。 [hpc-ops@383b07ad 第 240 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L240)

## tuple_algorithms · `::unflatten`

<a id="gate-4fd54a16a1386c12"></a> `flat_remainder 的秩` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 634 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L634)

<a id="gate-aa6d1a5c98cb3cba"></a> `flat_remainder 的秩` 必须等于 `Int<0>{}`。 [hpc-ops@383b07ad 第 614 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L614)

## tuple_algorithms · `::zip`

<a id="gate-0070de6fd0817b6f"></a> `conjunction<bool_constant<tuple_size<tuple_element_t<0,T>>::value` 必须等于 `tuple_size<tuple_element_t<Is,T>>::value>...>::value`。 [cutlass@e8ecfad7 第 983 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L983)

<a id="gate-c4e3d39e4b1196ac"></a> `conjunction<bool_constant<tuple_size<tuple_element_t<0,T>>::value` 必须等于 `tuple_size<tuple_element_t<Is,T>>::value>...>::value`。 [hpc-ops@383b07ad 第 963 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L963)

## tuple_algorithms · `::zip2_by`

<a id="gate-8d6c1ce175bfcd80"></a> 当 `条件分支 (is_tuple<TG>::value)` 生效时，`TR` 最小为 `GR`。 [cutlass@e8ecfad7 第 1048 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L1048)

<a id="gate-ddc896417a4e1c59"></a> 当 `条件分支 (is_tuple<TG>::value)` 生效时，`TR` 最小为 `GR`。 [hpc-ops@383b07ad 第 1028 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L1028)

<a id="gate-ee3190e31ecf592b"></a> 当 `条件分支 (is_tuple<TG>::value)，前项的 else 分支` 生效时，`tuple_size<T>::value` 必须等于 `2`。 [cutlass@e8ecfad7 第 1053 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tuple_algorithms.hpp#L1053)

<a id="gate-1b4f7b2a78208217"></a> 当 `条件分支 (is_tuple<TG>::value)，前项的 else 分支` 生效时，`tuple_size<T>::value` 必须等于 `2`。 [hpc-ops@383b07ad 第 1033 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L1033)

## type_list.pass · `AddPointer`



## type_list.pass · `BiggerThanFour`




## type_list.pass · `ForwardFn`








## type_list.pass · `Pair`











[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
