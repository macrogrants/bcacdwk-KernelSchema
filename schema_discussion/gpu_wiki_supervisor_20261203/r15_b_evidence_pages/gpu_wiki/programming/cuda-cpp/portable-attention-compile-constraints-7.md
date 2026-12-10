# PORTABLE attention · 编译时的形状与类型条件（7）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## tuple · `::TEST`

<a id="gate-5a6bf13b857cdccf"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@71275920 第 570 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L570)

<a id="gate-3cd33ac43855f25e"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@71275920 第 622 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L622)

<a id="gate-14c06fded511f5f3"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@71275920 第 654 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L654)

<a id="gate-b4f518520bca6f64"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, pt_test::Empty<0>` 必须满足“类型相同”。 [cutlass@71275920 第 553 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L553)

<a id="gate-15414c4011cbeb0a"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, Empty<0>` 必须满足“类型相同”。 [cutlass@71275920 第 655 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L655)

<a id="gate-6eb670c89110ba7b"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@71275920 第 571 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L571)

<a id="gate-1ac19370317339e8"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@71275920 第 598 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L598)

<a id="gate-717d3961f69f0fc6"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<1`、`tuple_type>, double` 必须满足“类型相同”。 [cutlass@71275920 第 623 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L623)

<a id="gate-c2415d3fbcfe1a6b"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<2`、`tuple_type>, Nonempty<float>` 必须满足“类型相同”。 [cutlass@71275920 第 624 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L624)

<a id="gate-4817e79a9a3677f5"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<2`、`tuple_type>, Nonempty<float>` 必须满足“类型相同”。 [cutlass@71275920 第 656 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L656)

<a id="gate-1dab3c2dd3e3ffdf"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<0>(pt))`、`Empty<0>` 必须满足“类型相同”。 [cutlass@71275920 第 608 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L608)

<a id="gate-c152c7675f960aa7"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<0>(pt))`、`int const&` 必须满足“类型相同”。 [cutlass@71275920 第 543 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L543)

<a id="gate-31883a77af53e04f"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<0>(pt))`、`int const&` 必须满足“类型相同”。 [cutlass@71275920 第 583 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L583)

<a id="gate-93509dde14e97528"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<1>(pt))`、`double const&` 必须满足“类型相同”。 [cutlass@71275920 第 585 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L585)

<a id="gate-a80ea2e33d324882"></a> `CuTe_core / PackedTupleGet`。 `decltype(cute::get<1>(pt))`、`double const&` 必须满足“类型相同”。 [cutlass@71275920 第 610 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L610)

<a id="gate-c3926f9328d12937"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `1u`。 [cutlass@71275920 第 533 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L533)

<a id="gate-10c6fbdc3746a7ae"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `1u`。 [cutlass@71275920 第 552 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L552)

<a id="gate-6340df6b7d963f3c"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `2u`。 [cutlass@71275920 第 569 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L569)

<a id="gate-3d51bf1e4203080b"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `2u`。 [cutlass@71275920 第 596 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L596)

<a id="gate-a3888b7dd9a63638"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `3u`。 [cutlass@71275920 第 621 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L621)

<a id="gate-ae714cdb5d9177a6"></a> `CuTe_core / PackedTupleGet`。 `tuple_size_v<tuple_type>` 必须等于 `3u`。 [cutlass@71275920 第 653 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L653)

<a id="gate-ddb5cfdbbb5c84fa"></a> `CuTe_core / Tuple`。 `inner_product(tuple_2d_s, tuple_2d_s)` 必须等于 `Int<80>{}`。 [cutlass@71275920 第 184 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L184)

<a id="gate-0316158a786dce46"></a> `CuTe_core / Tuple`。 `inner_product(tuple_3d_s, tuple_3d_s)` 必须等于 `Int<84>{}`。 [cutlass@71275920 第 195 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L195)

<a id="gate-dde4bc3b0d3a55ed"></a> `CuTe_core / Tuple`。 `inner_product(tuple_3h_s, tuple_3h_s)` 必须等于 `Int<73>{}`。 [cutlass@71275920 第 206 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L206)

<a id="gate-a32e6880ed8a0059"></a> `CuTe_core / Tuple`。 `max(tuple_2d_s)` 必须等于 `_8{}`。 [cutlass@71275920 第 161 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L161)

<a id="gate-4fac98696191ba4e"></a> `CuTe_core / Tuple`。 `max(tuple_3d_s)` 必须等于 `_8{}`。 [cutlass@71275920 第 163 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L163)

<a id="gate-29cc55dac46e9392"></a> `CuTe_core / Tuple`。 `max(tuple_3h_s)` 必须等于 `_8{}`。 [cutlass@71275920 第 165 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L165)

<a id="gate-df9c48bc59b63efe"></a> `CuTe_core / Tuple`。 `product(tuple_2d_s)` 必须等于 `_32{}`。 [cutlass@71275920 第 140 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L140)

<a id="gate-d9237ca1bd6ae5dd"></a> `CuTe_core / Tuple`。 `product(tuple_3d_s)` 必须等于 `_64{}`。 [cutlass@71275920 第 142 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L142)

<a id="gate-e6bcec4e03c6394e"></a> `CuTe_core / Tuple`。 `product(tuple_3h_s)` 必须等于 `_32{}`。 [cutlass@71275920 第 144 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L144)

<a id="gate-6de309923a8c1958"></a> `CuTe_core_msvc_compilation / TupleGetSingleInteger`。 `decltype(t0_0)`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 97 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/msvc_compilation/tuple.cpp#L97)

<a id="gate-86e930dd5b9e38cb"></a> `CuTe_core_msvc_compilation / TupleGetSingleInteger`。 `decltype(t0_1)`、`ConvertibleTo<size_t>` 必须满足“类型相同”。 [cutlass@71275920 第 101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/msvc_compilation/tuple.cpp#L101)

<a id="gate-1022c36b19cb4ea8"></a> `CuTe_core_msvc_compilation / TupleGetSingleInteger`。 `decltype(t0_2)`、`IC<int, 43>` 必须满足“类型相同”。 [cutlass@71275920 第 104 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/msvc_compilation/tuple.cpp#L104)

<a id="gate-3bc88049273ebd1e"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_0)`、`IC<int, 40>` 必须满足“类型相同”。 [cutlass@71275920 第 120 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/msvc_compilation/tuple.cpp#L120)

<a id="gate-493150e6ec0679ec"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_1)`、`inner_tuple_type` 必须满足“类型相同”。 [cutlass@71275920 第 123 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/msvc_compilation/tuple.cpp#L123)

<a id="gate-a8ac49ba3489738d"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_10)`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 131 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/msvc_compilation/tuple.cpp#L131)

<a id="gate-2b38bbd8a8f9a06a"></a> `CuTe_core_msvc_compilation / TupleGetRecursive`。 `decltype(t0_outer_2)`、`size_t` 必须满足“类型相同”。 [cutlass@71275920 第 126 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/msvc_compilation/tuple.cpp#L126)

## tuple · `::test_packed_type_alias`

<a id="gate-af55a0b8e1351613"></a> `std::tuple_element_t<index`、`tuple<Args...>>, std::tuple_element_t<index, std::tuple<Args...>>` 必须满足“类型相同”。 [cutlass@71275920 第 349 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L349)

<a id="gate-9a0c3140ccd0aa7a"></a> `tuple_size_v<tuple<Args...>>` 必须等于 `sizeof...(Args)`。 [cutlass@71275920 第 346 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L346)

## tuple · `::test_sizes_and_not_storing_empty_types`

<a id="gate-57d5538fc6767545"></a> `cute::tuple_element_t<0`、`decltype(pt3)>, tuple<int, pt_test::Empty<0>>` 必须满足“类型相同”。 [cutlass@71275920 第 495 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L495)

<a id="gate-e0b8ee43679f9420"></a> `cute::tuple_element_t<1`、`decltype(pt3)>, pt_test::Empty<1>` 必须满足“类型相同”。 [cutlass@71275920 第 498 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L498)

<a id="gate-95d50b5f31ecca8d"></a> `decltype(pt3_0_1)`、`pt_test::Empty<0>` 必须满足“类型相同”。 [cutlass@71275920 第 505 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L505)

<a id="gate-d1a0b9dc3a6f2ea1"></a> `tuple_size_v<tuple_element_t<0, decltype(pt3)>>` 必须等于 `2u`。 [cutlass@71275920 第 501 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L501)

<a id="gate-e63792f158c0338b"></a> `pt 的字节数` 必须等于 `IntDouble 的字节数`。 [cutlass@71275920 第 458 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L458)

<a id="gate-3f4c2e9231df3a10"></a> `pt_empty 的字节数` 必须等于 `1`。 [cutlass@71275920 第 474 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L474)

## tuple · `::test_tuple_find`

<a id="gate-fe7be51668070fa8"></a> `decltype(index)::value` 必须等于 `ExpectedIndex`。 [cutlass@71275920 第 848 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L848)

## tuple_algorithms · `::append`

<a id="gate-fbbb74ba27eca558"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [cutlass@71275920 第 787 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L787)

## tuple_algorithms · `::group`

<a id="gate-4199561bf5893629"></a> 当 `条件分支 (not is_tuple<T>::value)，前项的 else 分支，条件分支 (E == -1)，前项的 else 分支，条件分支 (B <= E)，前项的 else 分支` 生效时，`B` 最大为 `E`。 [cutlass@71275920 第 768 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L768)

## tuple_algorithms · `::prepend`

<a id="gate-be0681724a27e055"></a> 当 `条件分支 (is_tuple<T>::value)，前项的 else 分支，条件分支 (N == 1)，前项的 else 分支` 生效时，`N` 必须大于 `1`。 [cutlass@71275920 第 831 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L831)

<a id="gate-ced9102ddc3de5be"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [cutlass@71275920 第 824 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L824)

## tuple_algorithms · `::replace`

<a id="gate-ef2e2cfb2dac6fb1"></a> 当 `条件分支 (is_tuple<T>::value)，前项的 else 分支` 生效时，`N` 必须等于 `0`。 [cutlass@71275920 第 662 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L662)

## tuple_algorithms · `::take`

<a id="gate-32e30e93278fb12a"></a> 当 `条件分支 (E == -1)，前项的 else 分支，条件分支 (B <= E)，前项的 else 分支` 生效时，`B` 最大为 `E`。 [cutlass@71275920 第 482 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L482)

## tuple_algorithms · `::transform`

<a id="gate-b4793aecc75bcd12"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [cutlass@71275920 第 224 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L224)

<a id="gate-1e2ea232456383c9"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [cutlass@71275920 第 239 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L239)

<a id="gate-8178a4b56882f30d"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T2>::value`。 [cutlass@71275920 第 240 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L240)

## tuple_algorithms · `::unflatten`

<a id="gate-cc869e4702a0a7b3"></a> `flat_remainder 的秩` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 614 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L614)

## tuple_algorithms · `::zip`

<a id="gate-afc9a39ab28fca8f"></a> `conjunction<bool_constant<tuple_size<tuple_element_t<0,T>>::value` 必须等于 `tuple_size<tuple_element_t<Is,T>>::value>...>::value`。 [cutlass@71275920 第 963 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L963)

## tuple_algorithms · `::zip2_by`

<a id="gate-d9e48a28acecd15c"></a> 当 `条件分支 (is_tuple<TG>::value)` 生效时，`TR` 最小为 `GR`。 [cutlass@71275920 第 1028 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L1028)

<a id="gate-a335364a40df060e"></a> 当 `条件分支 (is_tuple<TG>::value)，前项的 else 分支` 生效时，`tuple_size<T>::value` 必须等于 `2`。 [cutlass@71275920 第 1033 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tuple_algorithms.hpp#L1033)

## underscore · `::dice`

<a id="gate-e5d67e1998faabd6"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@71275920 第 169 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/underscore.hpp#L169)

## underscore · `::lift_dice`

<a id="gate-e8d0ceac7dc3316e"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@71275920 第 149 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/underscore.hpp#L149)

## underscore · `::lift_slice`

<a id="gate-ec05d50b4c6e0dbe"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@71275920 第 106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/underscore.hpp#L106)

## underscore · `::slice`

<a id="gate-d273eee3cc51c976"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@71275920 第 126 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/underscore.hpp#L126)

## utils · `::convert_layout_acc_Aregs`

<a id="gate-aaa8a98072e4cbeb"></a> `decltype(acc_layout 的秩)::value` 必须等于 `3`。 [flash-attention@6f644f9e 第 203 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L203)

<a id="gate-b3d6d5abbe867f85"></a> `decltype(acc_layout 的 mode 0 长度)::value` 必须等于 `4`。 [flash-attention@6f644f9e 第 202 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L202)

<a id="gate-7c32edd5d9ecfdcb"></a> 以下任选一项：（`mma_shape_K` 必须等于 `8`）；（`mma_shape_K` 必须等于 `16`）。 [flash-attention@6f644f9e 第 205 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L205)

## utils · `::convert_layout_acc_dropout`

<a id="gate-d374ae30d6830d09"></a> `decltype(acc_layout 的秩)::value` 必须等于 `3`。 [flash-attention@6f644f9e 第 221 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L221)

<a id="gate-4c31df2cfbd8176c"></a> `decltype(acc_layout 的 mode 0 长度)::value` 必须等于 `4`。 [flash-attention@6f644f9e 第 220 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L220)

## utils · `::convert_layout_acc_rowcol`

<a id="gate-5ee7fd55cc942832"></a> `decltype(acc_layout 的秩)::value` 必须等于 `3`。 [flash-attention@6f644f9e 第 190 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L190)

<a id="gate-2de3ff78094f53bf"></a> `decltype(acc_layout 的 mode 0 长度)::value` 必须等于 `4`。 [flash-attention@6f644f9e 第 189 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L189)

## utils · `::convert_type_relu`

<a id="gate-f318a33b71b7c0f7"></a> `numel` 可被 `2` 整除。 [flash-attention@6f644f9e 第 262 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L262)

<a id="gate-330966aa2ff5a1d0"></a> 以下任选一项：（`To_type`、`cutlass::half_t` 必须满足“类型相同”）；（`To_type`、`cutlass::bfloat16_t` 必须满足“类型相同”）。 [flash-attention@6f644f9e 第 259 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L259)

<a id="gate-2c568941f981bc14"></a> `float`、`From_type` 必须满足“类型相同”。 [flash-attention@6f644f9e 第 260 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L260)

## utils · `::copy`

<a id="gate-097e95642e6e116f"></a> `D 的秩` 必须等于 `Int<3>{}`。 [flash-attention@6f644f9e 第 303 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L303)

<a id="gate-9a99508af25fcfcd"></a> `S 的秩` 必须等于 `Int<3>{}`。 [flash-attention@6f644f9e 第 302 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L302)

<a id="gate-6fc7fe42b27e6833"></a> `S 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`。 [flash-attention@6f644f9e 第 304 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L304)

<a id="gate-c549732a9a5d5b94"></a> `S 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`。 [flash-attention@6f644f9e 第 305 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L305)

<a id="gate-3eabdbe5abff4e3d"></a> `S 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`。 [flash-attention@6f644f9e 第 306 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L306)

## utils · `::copy_w_min_idx`

<a id="gate-18efcf723dea3a18"></a> `D 的秩` 必须等于 `Int<3>{}`。 [flash-attention@6f644f9e 第 373 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L373)

<a id="gate-a9727da72d4b01ce"></a> `S 的秩` 必须等于 `Int<3>{}`。 [flash-attention@6f644f9e 第 372 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L372)

<a id="gate-69423ff52b4b3479"></a> `S 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`。 [flash-attention@6f644f9e 第 374 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L374)

<a id="gate-941ecf1afd729825"></a> `S 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`。 [flash-attention@6f644f9e 第 375 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L375)

<a id="gate-9f41465f014b3149"></a> `S 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`。 [flash-attention@6f644f9e 第 376 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L376)

## utils · `::gemm`

<a id="gate-425655b4bf134a7a"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `acc 的 mode 1 长度`。 [flash-attention@6f644f9e 第 143 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L143)

<a id="gate-08d19ae550e67410"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `acc 的 mode 2 长度`。 [flash-attention@6f644f9e 第 144 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L144)

<a id="gate-efb521e57fd128b3"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [flash-attention@6f644f9e 第 147 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L147)

<a id="gate-2c3768026267a7f4"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [flash-attention@6f644f9e 第 149 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L149)

<a id="gate-e64c3f6060c29306"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [flash-attention@6f644f9e 第 145 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L145)

## utils · `::gemm_rs`

<a id="gate-cccb0bfecefff0ee"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `acc 的 mode 1 长度`。 [flash-attention@6f644f9e 第 169 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L169)

<a id="gate-d3ee5edc78be4e06"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `acc 的 mode 2 长度`。 [flash-attention@6f644f9e 第 170 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L170)

<a id="gate-987305d97547ef8b"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [flash-attention@6f644f9e 第 173 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L173)

<a id="gate-217653cc1bfa9ffa"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [flash-attention@6f644f9e 第 171 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L171)

## utils · `::relu_`

<a id="gate-fdc2415b37c021e4"></a> `numel` 可被 `2` 整除。 [flash-attention@6f644f9e 第 243 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L243)

## utils · `Allreduce`

<a id="gate-0e287e94a5588ee8"></a> 以下任选一项：（`THREADS` 必须等于 `32`）；（`THREADS` 必须等于 `16`）；（`THREADS` 必须等于 `8`）；（`THREADS` 必须等于 `4`）。 [flash-attention@6f644f9e 第 113 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L113)

## warp_iterator_from_smem · `WarpIteratorFromSmem`

<a id="gate-2ab63e12e04e35ad"></a> `InstructionCount::kColumn * kAccessesInner` 必须等于 `4`。 [cutlass@e8ecfad7 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L188)

<a id="gate-be1b031d430a2882"></a> `InstructionCount::kColumn * kAccessesInner` 必须等于 `4`。 [cutlass@71275920 第 188 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L188)

<a id="gate-278fb2620e49b3e6"></a> 以下任选一项：（`InstructionShape::kColumn` 必须等于 `8`）；（`InstructionShape::kColumn` 必须等于 `16`）。 [cutlass@e8ecfad7 第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L86)

<a id="gate-6fad54cb449ad4f0"></a> 以下任选一项：（`InstructionShape::kColumn` 必须等于 `8`）；（`InstructionShape::kColumn` 必须等于 `16`）。 [cutlass@71275920 第 86 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L86)

<a id="gate-72fc04e6606b8462"></a> `InstructionShape::kRow` 必须等于 `16`。 [cutlass@e8ecfad7 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L85)

<a id="gate-d90b0a62150269c5"></a> `InstructionShape::kRow` 必须等于 `16`。 [cutlass@71275920 第 85 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L85)

<a id="gate-e8deff7a22003034"></a> `kOperand` 必须等于 `Operand::kA`。 [cutlass@e8ecfad7 第 67 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L67)

<a id="gate-b8cb7383188cfadb"></a> `kOperand` 必须等于 `Operand::kA`。 [cutlass@71275920 第 67 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L67)

<a id="gate-d08250ff814355ea"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L72)

<a id="gate-de7037931fa5033c"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@71275920 第 72 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L72)

<a id="gate-e3234b075019edf9"></a> `kTilesPerInstruction` 必须等于 `2`。 [cutlass@e8ecfad7 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L145)

<a id="gate-ab92175b17ab170c"></a> `kTilesPerInstruction` 必须等于 `2`。 [cutlass@71275920 第 145 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L145)

<a id="gate-d1e0313459a436af"></a> `sizeof_bits<Element>::value` 必须等于 `16`。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L78)

<a id="gate-3d1409b266e18c60"></a> `sizeof_bits<Element>::value` 必须等于 `16`。 [cutlass@71275920 第 78 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L78)

## warp_iterator_from_smem · `WarpIteratorFromSmem::if`

<a id="gate-31cfe1596a939ff7"></a> `InstructionCount::kRow * kTilesPerInstruction` 必须等于 `4`。 [cutlass@e8ecfad7 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L172)

<a id="gate-0f6e4597d493fa87"></a> `InstructionCount::kRow * kTilesPerInstruction` 必须等于 `4`。 [cutlass@71275920 第 172 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L172)

[返回PORTABLE attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
