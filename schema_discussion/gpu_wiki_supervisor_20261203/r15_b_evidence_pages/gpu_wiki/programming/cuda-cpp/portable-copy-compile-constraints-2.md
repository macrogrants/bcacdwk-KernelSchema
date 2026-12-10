# PORTABLE copy · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## copy_atom · `::call`

<a id="gate-3de7394128223aa2"></a> `DLayout::rank` 必须等于 `1`。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L98)

<a id="gate-ce09f0d98f6079ab"></a> `DLayout::rank` 必须等于 `1`。 [cutlass@e8ecfad7 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L139)

<a id="gate-c10cf46d28374970"></a> `DLayout::rank` 必须等于 `1`。 [cutlass@71275920 第 98 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L98)

<a id="gate-165145e79f1a00db"></a> `DLayout::rank` 必须等于 `1`。 [cutlass@71275920 第 139 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L139)

<a id="gate-cf08c68eca8fbe13"></a> `PLayout::rank` 必须等于 `1`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L137)

<a id="gate-a63fbf29226d6078"></a> `PLayout::rank` 必须等于 `1`。 [cutlass@71275920 第 137 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L137)

<a id="gate-1264a470e4ea8800"></a> `SLayout::rank` 必须等于 `1`。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L97)

<a id="gate-b56f0577287057ec"></a> `SLayout::rank` 必须等于 `1`。 [cutlass@e8ecfad7 第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L138)

<a id="gate-9ade5581283debbd"></a> `SLayout::rank` 必须等于 `1`。 [cutlass@71275920 第 97 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L97)

<a id="gate-6930564106a56c5b"></a> `SLayout::rank` 必须等于 `1`。 [cutlass@71275920 第 138 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L138)

<a id="gate-06b6ab46b270baf0"></a> 当 `条件分支 (is_constant<NumValSrc, decltype(size(src))>::value &#124;&#124; is_constant<NumValDst, decltype(size(dst))>::value)，前项的 else 分支，条件分支 (is_tuple<decltype(shape(src))>::value && is_tuple<decltype(shape(dst))>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L111)

<a id="gate-acd72ffa63134cea"></a> 当 `条件分支 (is_constant<NumValSrc, decltype(size(src))>::value &#124;&#124; is_constant<NumValDst, decltype(size(dst))>::value)，前项的 else 分支，条件分支 (is_tuple<decltype(shape(prd))>::value && is_tuple<decltype(shape(src))>::value && is_tuple<decltype(shape(dst))>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L159)

<a id="gate-8a8af6fb259c9f95"></a> 当 `条件分支 (is_constant<NumValSrc, decltype(size(src))>::value &#124;&#124; is_constant<NumValDst, decltype(size(dst))>::value)，前项的 else 分支，条件分支 (is_tuple<decltype(shape(src))>::value && is_tuple<decltype(shape(dst))>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 111 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L111)

<a id="gate-99bc80fff6f84fe7"></a> 当 `条件分支 (is_constant<NumValSrc, decltype(size(src))>::value &#124;&#124; is_constant<NumValDst, decltype(size(dst))>::value)，前项的 else 分支，条件分支 (is_tuple<decltype(shape(prd))>::value && is_tuple<decltype(shape(src))>::value && is_tuple<decltype(shape(dst))>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 159 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L159)

## copy_atom · `::make_cotiled_copy`

<a id="gate-2e5b6d75c6c8deab"></a> `coalesce(composition(make_layout(data_layout, Layout<_1,_0>{}), layout<1>(layout_tv_data)))` 必须等于 `coalesce(layout<1>(atom_tv_layout))`。 [cutlass@e8ecfad7 第 543 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L543)

<a id="gate-b416c7551fe37955"></a> `coalesce(composition(make_layout(data_layout, Layout<_1,_0>{}), layout<1>(layout_tv_data)))` 必须等于 `coalesce(layout<1>(atom_tv_layout))`。 [cutlass@71275920 第 543 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L543)

<a id="gate-7300cb198619615d"></a> `AtomTVLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 532 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L532)

<a id="gate-4ffdc713e3f02965"></a> `AtomTVLayout` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 532 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L532)

<a id="gate-1cdb5c267808f7ed"></a> `DataLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L533)

<a id="gate-812290720a18ec2f"></a> `DataLayout` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 533 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L533)

## copy_atom · `::make_tiled_copy_C_atom`

<a id="gate-0707029a7da91f48"></a> `copy_V` 最大为 `layoutC_TV 的 mode 1 长度`。 [cutlass@e8ecfad7 第 459 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L459)

<a id="gate-9139f93dea954eae"></a> `copy_V` 最大为 `layoutC_TV 的 mode 1 长度`。 [cutlass@71275920 第 459 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L459)

## copy_atom · `::tidfrg_D`

<a id="gate-5519d86b6107f425"></a> `dtensor 的秩` 最小为 `rank(Tiler_MN{})`。 [cutlass@e8ecfad7 第 244 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L244)

<a id="gate-57996c80373ae9c5"></a> `dtensor 的秩` 最小为 `rank(Tiler_MN{})`。 [cutlass@71275920 第 244 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L244)

## copy_atom · `::tidfrg_S`

<a id="gate-5804a0dce832ca77"></a> `stensor 的秩` 最小为 `rank(Tiler_MN{})`。 [cutlass@e8ecfad7 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L223)

<a id="gate-57f0402000b56904"></a> `stensor 的秩` 最小为 `rank(Tiler_MN{})`。 [cutlass@71275920 第 223 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L223)

## copy_atom · `Copy_Atom`

<a id="gate-c469bc6320e306e5"></a> `size<0>(ValLayoutDst{})` 必须等于 `size(ThrID{})`。 [cutlass@e8ecfad7 第 70 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L70)

<a id="gate-ee0794abccf4d5fc"></a> `size<0>(ValLayoutDst{})` 必须等于 `size(ThrID{})`。 [cutlass@71275920 第 70 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L70)

<a id="gate-18a9bb1c55fdd61a"></a> `size<0>(ValLayoutRef{})` 必须等于 `size(ThrID{})`。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L71)

<a id="gate-dea494a86bb5cee4"></a> `size<0>(ValLayoutRef{})` 必须等于 `size(ThrID{})`。 [cutlass@71275920 第 71 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L71)

<a id="gate-d2b3fd466b7dd070"></a> `size<0>(ValLayoutSrc{})` 必须等于 `size(ThrID{})`。 [cutlass@e8ecfad7 第 69 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L69)

<a id="gate-1d69dfa618a83c26"></a> `size<0>(ValLayoutSrc{})` 必须等于 `size(ThrID{})`。 [cutlass@71275920 第 69 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L69)

## copy_atom · `TiledCopy`

<a id="gate-1058019a267974e7"></a> `TiledNumVal{} % AtomNumVal{}` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L206)

<a id="gate-f7231561e4e6c343"></a> `TiledNumVal{} % AtomNumVal{}` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 206 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L206)

## copy_atom · `TiledCopy::TiledNumThr`

<a id="gate-f59c809c101ac625"></a> `TiledNumThr{} % AtomNumThr{}` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L205)

<a id="gate-4e5c1a8bfafff9a3"></a> `TiledNumThr{} % AtomNumThr{}` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 205 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L205)

## copy_traits · `::copy_unpack`

<a id="gate-e24dc496427f416d"></a> `size(rD)` 必须等于 `Int<RegNumDst>{}`。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits.hpp#L130)

<a id="gate-76de0316f2a84726"></a> `size(rD)` 必须等于 `Int<RegNumDst>{}`。 [cutlass@71275920 第 130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits.hpp#L130)

<a id="gate-5d1644016c6f959f"></a> `size(rS)` 必须等于 `Int<RegNumSrc>{}`。 [cutlass@e8ecfad7 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits.hpp#L128)

<a id="gate-76e036b9dc55cd1c"></a> `size(rS)` 必须等于 `Int<RegNumSrc>{}`。 [cutlass@71275920 第 128 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits.hpp#L128)

## copy_traits · `Copy_Traits`

<a id="gate-4da54fcebba483e1"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits.hpp#L62)

<a id="gate-c3739e498ba568b1"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 62 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits.hpp#L62)

## ctor.copy.pass · `::mixin_accessor`

<a id="gate-17a6815fdf1d4d4d"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.copy.pass.cpp#L87)

<a id="gate-37130ebd5fb3041e"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.copy.pass.cpp#L104)



<a id="gate-9c9641e87e36226a"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.copy.pass.cpp#L87)

<a id="gate-4d3036ea84ba89ee"></a> `noexcept(checked_accessor<T>(acc))` 必须不同于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.copy.pass.cpp#L104)

## ctor.copy.pass · `::test`

<a id="gate-b7bc2f873ebf7157"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L58)

<a id="gate-09686b759f6cbbf3"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L76)

<a id="gate-7f965e37280bb69c"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L90)

<a id="gate-31856e2d35ee4a74"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L147)

<a id="gate-cf61dc7d98308d30"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L69)

<a id="gate-d4971de3be80d560"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L83)

<a id="gate-1171744b1fdcbfeb"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L97)

<a id="gate-7914530dd0485615"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L104)

<a id="gate-3ebfc7480c302d44"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L111)

<a id="gate-f345385e53f7ebac"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L140)

<a id="gate-96c53761e78ebd84"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L118)

<a id="gate-094c572824820ebf"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L125)

<a id="gate-b0f2156efd879f61"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L132)

<a id="gate-ef5f0c3b8665cd21"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L154)

<a id="gate-18210b199d4ca1b7"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L119)

<a id="gate-5eefa82bfb615670"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L126)

<a id="gate-e435fce93ec3ddcb"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L133)

<a id="gate-687b551be75e9866"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__deleted`。 [cccl@87686768 第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L141)

<a id="gate-677659c3dd6236e0"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__deleted`。 [cccl@87686768 第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L148)

<a id="gate-be506934058d25f9"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__deleted`。 [cccl@87686768 第 155 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L155)

<a id="gate-b7131f2bc1bc4c12"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L59)

<a id="gate-6d65941add5cdd09"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L70)

<a id="gate-c85320ae0cf34060"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L77)

<a id="gate-6a7b27e781b80df3"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L84)

<a id="gate-453ed045b1f7e73d"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L91)

<a id="gate-62611a74d01d7595"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L98)

<a id="gate-78d50fce1a5b53bc"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L105)

<a id="gate-e2868e2b9e1584d9"></a> `__compressed_box_copy_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L112)

<a id="gate-d5feb6a678cb9f5f"></a> `cuda::std::is_nothrow_copy_constructible_v<box<T, int, int>>` 必须等于 `is_nothrow`。 [cccl@87686768 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L45)

<a id="gate-0efbf25f5b3640c1"></a> `cuda::std::is_nothrow_copy_constructible_v<box<T, int>>` 必须等于 `is_nothrow`。 [cccl@87686768 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L39)

<a id="gate-2f49e515c1c22de7"></a> `cuda::std::is_nothrow_copy_constructible_v<box<T>>` 必须等于 `is_nothrow`。 [cccl@87686768 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.copy.pass.cpp#L33)

## ctor.copy.pass · `::test_mdspan_types`

<a id="gate-0ab9769b9a278c33"></a> `cuda::std::is_trivially_copyable<MDS>::value` 必须等于 `(cuda::std::is_trivially_copyable<H>::value && cuda::std::is_trivially_copyable<M>::value && cuda::std::is_trivially_copyable<A>::value)`。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.copy.pass.cpp#L36)


<a id="gate-a72fadb3fe69c058"></a> `cuda::std::is_trivially_copyable<MDS>::value` 必须等于 `(cuda::std::is_trivially_copyable<H>::value && cuda::std::is_trivially_copyable<M>::value && cuda::std::is_trivially_copyable<A>::value)`。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.copy.pass.cpp#L36)

<a id="gate-74a33d30fc3604c9"></a> `cuda::std::is_trivially_copyable<MDS>::value` 必须等于 `(cuda::std::is_trivially_copyable<H>::value && cuda::std::is_trivially_copyable<M>::value && cuda::std::is_trivially_copyable<A>::value)`。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.copy.pass.cpp#L35)

<a id="gate-546d729e52e2fef4"></a> `cuda::std::is_trivially_copyable_v<MDS>` 必须等于 `(cuda::std::is_trivially_copyable_v<H> && cuda::std::is_trivially_copyable_v<M> && cuda::std::is_trivially_copyable_v<A>)`。 [cccl@87686768 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.copy.pass.cpp#L37)

<a id="gate-0e49f38c3e9ffa02"></a> `noexcept(MDS(m_org))` 必须等于 `(noexcept(H(handle)) && noexcept(M(map)) && noexcept(A(acc)))`。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.copy.pass.cpp#L35)


<a id="gate-4829d3f1554c5e87"></a> `noexcept(MDS(m_org))` 必须等于 `(noexcept(H(handle)) && noexcept(M(map)) && noexcept(A(acc)))`。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.copy.pass.cpp#L35)

<a id="gate-55d0c1c82b12f0af"></a> `noexcept(MDS(m_org))` 必须等于 `(noexcept(H(handle)) && noexcept(M(map)) && noexcept(A(acc)))`。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.copy.pass.cpp#L34)

<a id="gate-8bf934ee812458f2"></a> `noexcept(MDS(m_org))` 必须等于 `(noexcept(H(handle)) && noexcept(M(map)) && noexcept(A(acc)))`。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.copy.pass.cpp#L36)

## reduce_copy__funcs · `::ncclLocalCopy`

<a id="gate-95623dbf2925bbec"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 995 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L995)

<a id="gate-754d38b786a71416"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1003 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1003)

## reduce_copy__funcs · `::ncclLocalReduceSum`

<a id="gate-f8060ac7f6ceda6a"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 913 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L913)

<a id="gate-bd38a76508be8786"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 921 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L921)

## reduce_copy__funcs · `::ncclLocalReduceSumCopy`

<a id="gate-c864e0e302c76c3f"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1109 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1109)

## reduce_copy__funcs · `::ncclLsaCopy`

<a id="gate-3c0930104e60e4a9"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 931 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L931)

<a id="gate-0d964c37102e1ef2"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 939 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L939)

<a id="gate-7b7009edf59eed7a"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 947 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L947)

<a id="gate-1440d9710f0baca1"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 955 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L955)

<a id="gate-31b985dc9aa44ee3"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 963 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L963)

## reduce_copy__funcs · `::ncclLsaReduceLsaCopy`

<a id="gate-c3ed7aaf47dab9c5"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 806 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L806)

## reduce_copy__funcs · `::ncclLsaReduceMultimemCopy`

<a id="gate-fa187664d4b7cbe2"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 814 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L814)

## reduce_copy__funcs · `::ncclLsaReduceSum`

<a id="gate-b318b4f68ed92e7f"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 855 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L855)

<a id="gate-9f517056f06efdd0"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 862 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L862)

<a id="gate-179af0154b085e33"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 869 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L869)

<a id="gate-1326b73ebbf695fb"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 876 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L876)

<a id="gate-b5682200286e0f66"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 883 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L883)

## reduce_copy__funcs · `::ncclLsaReduceSumCopy`

<a id="gate-f4cf60e047e4ca78"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1013 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1013)

<a id="gate-8cc40165fb72164b"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1021 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1021)

<a id="gate-6d4a722703dfb639"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1029 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1029)

<a id="gate-18615541ba0dd62f"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1037 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1037)

[返回PORTABLE copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
