# PORTABLE gemm · 编译时的形状与类型条件（26）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## tile_scheduler · `TileSchedulerSelector`

<a id="gate-4ff1e2653719c19c"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 78 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/tile_scheduler.hpp#L78)

<a id="gate-a70eebec6f7e9b01"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 87 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/tile_scheduler.hpp#L87)

<a id="gate-9f0d02bb20e9901c"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 87 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/tile_scheduler.hpp#L87)

<a id="gate-d8298ede0ba3e8c8"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 81 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/tile_scheduler.hpp#L81)

## trmm · `::compute_trmm`

<a id="gate-d70631a1f2dcbf6e"></a> 以下任选一项：（`FillModeA` 必须等于 `FillMode::kLower`）；（`FillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/trmm.h#L84)

<a id="gate-b0c600864edd3ab9"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 77 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/trmm.h#L77)

<a id="gate-7694a5b419dbe4f1"></a> `SideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@f3fde583 第 81 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/trmm.h#L81)

## trmm · `::operator()`

<a id="gate-757c7977c9486804"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/trmm.h#L201)

## trmm_complex · `::compute_trmm_complex`

<a id="gate-2577de33f6925332"></a> 以下任选一项：（`FillModeA` 必须等于 `FillMode::kLower`）；（`FillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L85)

<a id="gate-83053b6d56578601"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L78)

<a id="gate-fb5a76a9012cf7f4"></a> `SideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L82)

## trmm_complex · `::operator()`

<a id="gate-894eee96d30916a8"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L213)

<a id="gate-9a8045b8ebe352ee"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 245 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L245)

## tuple · `::TEST`

<a id="gate-b9ffd8654d2fdbd7"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_2d_s)` 必须等于 `make_tuple(_1{},_8{})`。 [cutlass@f3fde583 第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L215)

<a id="gate-9d5f64058c3be141"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_2d_s)` 必须等于 `make_tuple(_1{},_8{})`。 [cutlass@df18f5e4 第 215 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L215)

<a id="gate-2bfcf0cdf7e920d2"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_3d_s)` 必须等于 `make_tuple(_1{},_8{},_32{})`。 [cutlass@f3fde583 第 217 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L217)

<a id="gate-1f3915d2c710280f"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_3d_s)` 必须等于 `make_tuple(_1{},_8{},_32{})`。 [cutlass@df18f5e4 第 217 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L217)

<a id="gate-fb56cfe9ddb2dd8d"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_3h_s)` 必须等于 `make_tuple(make_tuple(_0{},_1{}),_2{},_16{})`。 [cutlass@f3fde583 第 219 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L219)

<a id="gate-20f43da336fbe471"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_3h_s)` 必须等于 `make_tuple(make_tuple(_0{},_1{}),_2{},_16{})`。 [cutlass@df18f5e4 第 219 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L219)

<a id="gate-df8ceca797f483dd"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, Empty<0>` 必须满足“类型相同”。 [cutlass@f3fde583 第 597 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L597)

<a id="gate-598ac15c8e1731af"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<0`、`tuple_type>, Empty<0>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 597 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L597)

<a id="gate-2c8f93821d7448f4"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@f3fde583 第 534 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L534)

<a id="gate-5011024431e21d4e"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@f3fde583 第 570 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L570)

<a id="gate-928ba8756c370a52"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@f3fde583 第 622 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L622)

<a id="gate-69046b22514c2bf9"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@f3fde583 第 654 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L654)

<a id="gate-150c02f7a3d0afe0"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@df18f5e4 第 534 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L534)

<a id="gate-1d4504037a579786"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@df18f5e4 第 570 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L570)

<a id="gate-d892f2e522afcc32"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@df18f5e4 第 622 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L622)

<a id="gate-26b886635007cddd"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@df18f5e4 第 654 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L654)

<a id="gate-ff558cd831413d56"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, pt_test::Empty<0>` 必须满足“类型相同”。 [cutlass@f3fde583 第 553 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L553)

<a id="gate-09fd6bf7213e10d6"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<0`、`tuple_type>, pt_test::Empty<0>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 553 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L553)

<a id="gate-eb4a1389206740a7"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, Empty<0>` 必须满足“类型相同”。 [cutlass@f3fde583 第 655 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L655)

<a id="gate-e10be3bf2f2bcce5"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<1`、`tuple_type>, Empty<0>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 655 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L655)

<a id="gate-3b50fc51aec328a9"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@f3fde583 第 571 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L571)

<a id="gate-617e9db5514665bb"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@f3fde583 第 598 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L598)

<a id="gate-13a055f7cf22002e"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@f3fde583 第 623 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L623)

<a id="gate-b91aeee96cac3d06"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@df18f5e4 第 571 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L571)

<a id="gate-f314244e36325ced"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@df18f5e4 第 598 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L598)

<a id="gate-d6ce8255efcc3d41"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@df18f5e4 第 623 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L623)

<a id="gate-5007acf87d8a8180"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<2`、`tuple_type>, Nonempty<float>` 必须满足“类型相同”。 [cutlass@f3fde583 第 624 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L624)

<a id="gate-84b8e0b30c16014e"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<2`、`tuple_type>, Nonempty<float>` 必须满足“类型相同”。 [cutlass@f3fde583 第 656 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L656)

<a id="gate-743bd5f2c126543d"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<2`、`tuple_type>, Nonempty<float>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 624 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L624)

<a id="gate-a1caa6a606217358"></a> `CuTe_core / PackedTuple2Get`。 `cute::tuple_element_t<2`、`tuple_type>, Nonempty<float>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 656 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L656)

<a id="gate-d3a091034dedbca7"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<0>(pt))`、`Empty<0>` 必须满足“类型相同”。 [cutlass@f3fde583 第 608 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L608)

<a id="gate-f9aed09ebf76145f"></a> `CuTe_core / PackedTuple2Get`。 `decltype(cute::get<0>(pt))`、`Empty<0>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 608 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L608)

<a id="gate-0c696dc711e223bc"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<0>(pt))`、`int const&` 必须满足“类型相同”。 [cutlass@f3fde583 第 543 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L543)

<a id="gate-1d7b2ef89714c84c"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<0>(pt))`、`int const&` 必须满足“类型相同”。 [cutlass@f3fde583 第 583 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L583)

<a id="gate-abb1ad6d1772b242"></a> `CuTe_core / PackedTuple2Get`。 `decltype(cute::get<0>(pt))`、`int const&` 必须满足“类型相同”。 [cutlass@df18f5e4 第 543 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L543)

<a id="gate-e000557fa533251f"></a> `CuTe_core / PackedTuple2Get`。 `decltype(cute::get<0>(pt))`、`int const&` 必须满足“类型相同”。 [cutlass@df18f5e4 第 583 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L583)

<a id="gate-2589c7c74ab07a61"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<1>(pt))`、`double const&` 必须满足“类型相同”。 [cutlass@f3fde583 第 585 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L585)

<a id="gate-b5b35ab92c937b3c"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<1>(pt))`、`double const&` 必须满足“类型相同”。 [cutlass@f3fde583 第 610 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L610)

<a id="gate-d9273490b35f8343"></a> `CuTe_core / PackedTuple2Get`。 `decltype(cute::get<1>(pt))`、`double const&` 必须满足“类型相同”。 [cutlass@df18f5e4 第 585 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L585)

<a id="gate-fa9b78982f792140"></a> `CuTe_core / PackedTuple2Get`。 `decltype(cute::get<1>(pt))`、`double const&` 必须满足“类型相同”。 [cutlass@df18f5e4 第 610 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L610)

<a id="gate-84b3815921430310"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `1u`。 [cutlass@f3fde583 第 533 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L533)

<a id="gate-66a8baddc87916a1"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `1u`。 [cutlass@f3fde583 第 552 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L552)

<a id="gate-82f202431f4e2f24"></a> `CuTe_core / PackedTuple2Get`。 `tuple_size_v<tuple_type>` 必须等于 `1u`。 [cutlass@df18f5e4 第 533 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L533)

<a id="gate-f7b9628875bea935"></a> `CuTe_core / PackedTuple2Get`。 `tuple_size_v<tuple_type>` 必须等于 `1u`。 [cutlass@df18f5e4 第 552 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L552)

<a id="gate-3abad9328bf7ec02"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `2u`。 [cutlass@f3fde583 第 569 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L569)

<a id="gate-774f3b2d50197ec1"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `2u`。 [cutlass@f3fde583 第 596 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L596)

<a id="gate-ebb45b57947aba95"></a> `CuTe_core / PackedTuple2Get`。 `tuple_size_v<tuple_type>` 必须等于 `2u`。 [cutlass@df18f5e4 第 569 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L569)

<a id="gate-f1fa9dcd471144a7"></a> `CuTe_core / PackedTuple2Get`。 `tuple_size_v<tuple_type>` 必须等于 `2u`。 [cutlass@df18f5e4 第 596 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L596)

<a id="gate-6456793e29d42589"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `3u`。 [cutlass@f3fde583 第 621 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L621)

<a id="gate-ec2b2ee47608144b"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `3u`。 [cutlass@f3fde583 第 653 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L653)

<a id="gate-c19ce39bb7a02be7"></a> `CuTe_core / PackedTuple2Get`。 `tuple_size_v<tuple_type>` 必须等于 `3u`。 [cutlass@df18f5e4 第 621 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L621)

<a id="gate-d516d4162a7d4d5c"></a> `CuTe_core / PackedTuple2Get`。 `tuple_size_v<tuple_type>` 必须等于 `3u`。 [cutlass@df18f5e4 第 653 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L653)

<a id="gate-1422cf5048ef8175"></a> `CuTe_core / Tuple`。 `inner_product(tuple_2d_s, tuple_2d_s)` 必须等于 `Int<80>{}`。 [cutlass@f3fde583 第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L184)

<a id="gate-38aa3a03989f4a22"></a> `CuTe_core / Tuple`。 `inner_product(tuple_2d_s, tuple_2d_s)` 必须等于 `Int<80>{}`。 [cutlass@df18f5e4 第 184 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L184)

<a id="gate-f152b324f2fd414f"></a> `CuTe_core / Tuple`。 `inner_product(tuple_3d_s, tuple_3d_s)` 必须等于 `Int<84>{}`。 [cutlass@f3fde583 第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L195)

<a id="gate-1d80e577e86a7bb0"></a> `CuTe_core / Tuple`。 `inner_product(tuple_3d_s, tuple_3d_s)` 必须等于 `Int<84>{}`。 [cutlass@df18f5e4 第 195 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L195)

<a id="gate-bbb9581da721aadb"></a> `CuTe_core / Tuple`。 `inner_product(tuple_3h_s, tuple_3h_s)` 必须等于 `Int<73>{}`。 [cutlass@f3fde583 第 206 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L206)

<a id="gate-ccd7725e28d0779b"></a> `CuTe_core / Tuple`。 `inner_product(tuple_3h_s, tuple_3h_s)` 必须等于 `Int<73>{}`。 [cutlass@df18f5e4 第 206 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L206)

<a id="gate-a2df8a3d796d3fa3"></a> `CuTe_core / Tuple`。 `max(tuple_2d_s)` 必须等于 `_8{}`。 [cutlass@f3fde583 第 161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L161)

<a id="gate-3d4063c704a66250"></a> `CuTe_core / Tuple`。 `max(tuple_2d_s)` 必须等于 `_8{}`。 [cutlass@df18f5e4 第 161 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L161)

<a id="gate-4b55dfccab6d0070"></a> `CuTe_core / Tuple`。 `max(tuple_3d_s)` 必须等于 `_8{}`。 [cutlass@f3fde583 第 163 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L163)

<a id="gate-b0c14ddda9b3c424"></a> `CuTe_core / Tuple`。 `max(tuple_3d_s)` 必须等于 `_8{}`。 [cutlass@df18f5e4 第 163 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L163)

<a id="gate-314208f031cba997"></a> `CuTe_core / Tuple`。 `max(tuple_3h_s)` 必须等于 `_8{}`。 [cutlass@f3fde583 第 165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L165)

<a id="gate-5696dac154783c23"></a> `CuTe_core / Tuple`。 `max(tuple_3h_s)` 必须等于 `_8{}`。 [cutlass@df18f5e4 第 165 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L165)

<a id="gate-9f2787c8bda64c72"></a> `CuTe_core / Tuple`。 `product(tuple_2d_s)` 必须等于 `_32{}`。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L140)

<a id="gate-66349e086b8a9db1"></a> `CuTe_core / Tuple`。 `product(tuple_2d_s)` 必须等于 `_32{}`。 [cutlass@df18f5e4 第 140 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L140)

<a id="gate-3d015aaea5dc55b0"></a> `CuTe_core / Tuple`。 `product(tuple_3d_s)` 必须等于 `_64{}`。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L142)

<a id="gate-2fe598d7fae8cf36"></a> `CuTe_core / Tuple`。 `product(tuple_3d_s)` 必须等于 `_64{}`。 [cutlass@df18f5e4 第 142 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L142)

<a id="gate-2c57e4f92d503a5a"></a> `CuTe_core / Tuple`。 `product(tuple_3h_s)` 必须等于 `_32{}`。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L144)

<a id="gate-80c16ef2091f29b2"></a> `CuTe_core / Tuple`。 `product(tuple_3h_s)` 必须等于 `_32{}`。 [cutlass@df18f5e4 第 144 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L144)

<a id="gate-b4a15e3c2dcb96ca"></a> `CuTe_core_msvc_compilation / TupleGetSingleInteger`。 `decltype(t0_0)`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/msvc_compilation/tuple.cpp#L97)

<a id="gate-080494a98def22be"></a> `CuTe_core_msvc_compilation / TupleGetSingleInteger`。 `decltype(t0_1)`、`ConvertibleTo<size_t>` 必须满足“类型相同”。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/msvc_compilation/tuple.cpp#L101)

<a id="gate-8b3d3e478ae071d4"></a> `CuTe_core_msvc_compilation / TupleGetSingleInteger`。 `decltype(t0_2)`、`IC<int, 43>` 必须满足“类型相同”。 [cutlass@f3fde583 第 104 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/msvc_compilation/tuple.cpp#L104)

<a id="gate-f06295c511e4a015"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_0)`、`IC<int, 40>` 必须满足“类型相同”。 [cutlass@f3fde583 第 120 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/msvc_compilation/tuple.cpp#L120)

<a id="gate-01c61a762bc824fe"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_1)`、`inner_tuple_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 123 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/msvc_compilation/tuple.cpp#L123)

<a id="gate-b91015c1d1443b9b"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_10)`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 131 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/msvc_compilation/tuple.cpp#L131)

<a id="gate-8dc580fc9e5c857a"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_2)`、`size_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/msvc_compilation/tuple.cpp#L126)

## tuple · `::test_packed_type_alias`

<a id="gate-803cc183d96d0f1d"></a> `std::tuple_element_t<index`、`tuple<Args...>>, std::tuple_element_t<index, std::tuple<Args...>>` 必须满足“类型相同”。 [cutlass@f3fde583 第 349 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L349)

<a id="gate-1cd3fd6c3a2b77a6"></a> `std::tuple_element_t<index`、`tuple<Args...>>, std::tuple_element_t<index, std::tuple<Args...>>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 349 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L349)

<a id="gate-883559199e4efc4a"></a> `tuple_size_v<tuple<Args...>>` 必须等于 `sizeof...(Args)`。 [cutlass@f3fde583 第 346 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L346)

<a id="gate-fd124241d7531908"></a> `tuple_size_v<tuple<Args...>>` 必须等于 `sizeof...(Args)`。 [cutlass@df18f5e4 第 346 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L346)

## tuple · `::test_sizes_and_not_storing_empty_types`

<a id="gate-57d66e1ddbb49dca"></a> `cute::tuple_element_t<0`、`decltype(pt3)>, tuple<int, pt_test::Empty<0>>` 必须满足“类型相同”。 [cutlass@f3fde583 第 495 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L495)

<a id="gate-450016fcae089f9e"></a> `cute::tuple_element_t<0`、`decltype(pt3)>, tuple<int, pt_test::Empty<0>>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 495 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L495)

<a id="gate-1e581ecbc609c35f"></a> `cute::tuple_element_t<1`、`decltype(pt3)>, pt_test::Empty<1>` 必须满足“类型相同”。 [cutlass@f3fde583 第 498 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L498)

<a id="gate-b5240ea0d1e01798"></a> `cute::tuple_element_t<1`、`decltype(pt3)>, pt_test::Empty<1>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 498 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L498)

<a id="gate-31e9c20729f4572d"></a> `decltype(pt3_0_1)`、`pt_test::Empty<0>` 必须满足“类型相同”。 [cutlass@f3fde583 第 505 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L505)

<a id="gate-28105c65a3d43487"></a> `decltype(pt3_0_1)`、`pt_test::Empty<0>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 505 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L505)

<a id="gate-f3a699a173cd3618"></a> `tuple_size_v<tuple_element_t<0, decltype(pt3)>>` 必须等于 `2u`。 [cutlass@f3fde583 第 501 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L501)

<a id="gate-7e68464b0b03b786"></a> `tuple_size_v<tuple_element_t<0, decltype(pt3)>>` 必须等于 `2u`。 [cutlass@df18f5e4 第 501 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L501)

<a id="gate-d18aef20f4df64ce"></a> `pt 的字节数` 必须等于 `IntDouble 的字节数`。 [cutlass@f3fde583 第 458 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L458)

<a id="gate-6698a5cdc5f25f28"></a> `pt 的字节数` 必须等于 `IntDouble 的字节数`。 [cutlass@df18f5e4 第 458 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L458)

<a id="gate-883daa184a074fdb"></a> `pt_empty 的字节数` 必须等于 `1`。 [cutlass@f3fde583 第 474 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L474)

<a id="gate-35df8cc0196cc9a5"></a> `pt_empty 的字节数` 必须等于 `1`。 [cutlass@df18f5e4 第 474 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L474)

## tuple · `::test_tuple_find`

<a id="gate-570f496c2e3d1d11"></a> `decltype(index)::value` 必须等于 `ExpectedIndex`。 [cutlass@f3fde583 第 848 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L848)

<a id="gate-1540db75a1358a7b"></a> `decltype(index)::value` 必须等于 `ExpectedIndex`。 [cutlass@df18f5e4 第 812 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L812)

## tuple_algorithms · `::append`

<a id="gate-a7b9d9bf69a546a3"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [cute-gemm@37f3a01e 第 855 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L855)

<a id="gate-e3d5899ffeca3813"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [cutlass@f3fde583 第 787 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L787)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
