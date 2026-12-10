# PORTABLE gemm · 编译时的形状与类型条件（14）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## kernel_backward · `SharedStorageNoPrologue::zfillGradKV`

<a id="gate-ace0ff657bce26a7"></a> `kBlockSizeJ` 可被 `kParallelKeys` 整除。 [cutlass@f3fde583 第 1410 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L1410)

## kernel_forward · `::iterative_softmax`

<a id="gate-bf6603db546b4610"></a> `kQueriesPerBlock` 可被 `kNumWarpsPerBlock` 整除。 [cutlass@f3fde583 第 1188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L1188)

## kernel_forward · `AttentionKernel`

<a id="gate-09e397349126d3cf"></a> `kKeysPerBlock` 可被 `32` 整除。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L160)

<a id="gate-e73c1613ee2739c7"></a> `kQueriesPerBlock` 可被 `32` 整除。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L159)

## kernel_forward · `MM0`

<a id="gate-3cf98395a6233124"></a> `MmaCore::WarpCount::kM * MmaCore::WarpCount::kN * MmaCore::WarpCount::kK` 必须等于 `kNumWarpsPerBlock`。 [cutlass@f3fde583 第 445 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L445)

## kernel_forward · `MM1`

<a id="gate-cddded0e7e58d03c"></a> `WarpCount::kM * WarpCount::kN * WarpCount::kK` 必须等于 `kNumWarpsPerBlock`。 [cutlass@f3fde583 第 534 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L534)

## kernel_forward · `SharedStorageAfterMM0`

<a id="gate-037a2e437696ccee"></a> `kQueriesPerBlock` 必须小于 `kNumWarpsPerBlock * kWarpSize`。 [cutlass@f3fde583 第 665 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L665)

<a id="gate-df0fa20aeeabf663"></a> `kQueriesPerBlock` 必须小于 `kNumWarpsPerBlock * kWarpSize`。 [cutlass@f3fde583 第 1138 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L1138)

## layout · `::alignment_for_swizzle`

<a id="gate-ffc3441f348ad661"></a> 同时满足：（`B` 最小为 `0`）；（`M` 最小为 `0`）。 [cute-gemm@37f3a01e 第 284 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/layout.hpp#L284)

<a id="gate-663290f3af8fbab5"></a> 同时满足：（`B` 最小为 `0`）；（`M` 最小为 `0`）。 [cutlass@f3fde583 第 421 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/layout.hpp#L421)

<a id="gate-6778876d02bb521a"></a> 同时满足：（`B` 最小为 `0`）；（`M` 最小为 `0`）。 [cutlass@df18f5e4 第 421 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/layout.hpp#L421)

## layout · `::coalesce`

<a id="gate-f4119f72d6f5b3a9"></a> 以下任选一项：（`Shape` 必须满足整型条件）；（`Shape` 必须满足元组类型条件）。 [cutlass@f3fde583 第 900 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L900)

<a id="gate-9ba522199bb00ce8"></a> 以下任选一项：（`Shape` 必须满足整型条件）；（`Shape` 必须满足元组类型条件）。 [cutlass@df18f5e4 第 888 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L888)

<a id="gate-a1c50b4b268430ce"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cute-gemm@37f3a01e 第 791 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L791)

<a id="gate-150db0e917097268"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@f3fde583 第 883 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L883)

<a id="gate-64dbad2fbf33a93e"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@df18f5e4 第 871 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L871)

## layout · `::coalesce_x`

<a id="gate-ccf9ab85d7d91c54"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@f3fde583 第 848 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L848)

<a id="gate-421f5922872a11ce"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@df18f5e4 第 836 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L836)

## layout · `::complement`

<a id="gate-e5e412a5141d2b47"></a> 当 `条件分支 (is_constant<0, Stride>::value)，前项的 else 分支` 生效时，以下任选一项：（`R` 必须等于 `1`）；（`Stride` 必须满足编译期静态形状或布局条件）。 [cute-gemm@37f3a01e 第 1036 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1036)

<a id="gate-31b53b8f33009f88"></a> 当 `条件分支 (is_constant<0, Stride>::value)，前项的 else 分支` 生效时，以下任选一项：（`R` 必须等于 `1`）；（`Stride` 必须满足编译期静态形状或布局条件）。 [cutlass@f3fde583 第 1188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1188)

<a id="gate-f18c4f2539e2a54d"></a> 当 `条件分支 (is_constant<0, Stride>::value)，前项的 else 分支` 生效时，以下任选一项：（`R` 必须等于 `1`）；（`Stride` 必须满足编译期静态形状或布局条件）。 [cutlass@df18f5e4 第 1141 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1141)

<a id="gate-e0cec8dcd8974dfe"></a> `CoSizeHi` 必须满足整型条件。 [cute-gemm@37f3a01e 第 1082 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1082)

## layout · `::composition`

<a id="gate-387f9f2a3a70f627"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cute-gemm@37f3a01e 第 999 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L999)

<a id="gate-850712afea1279cb"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@f3fde583 第 1150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1150)

<a id="gate-439633bdf8e5c5e3"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@df18f5e4 第 1103 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1103)

## layout · `::composition_impl`

<a id="gate-c4eb554dd4409779"></a> 当 `条件分支 (is_tuple<RShape>::value)，前项的 else 分支，条件分支 (is_scaled_basis<RStride>::value)，前项的 else 分支，条件分支 (is_constant<0, RStride>::value)，前项的 else 分支，条件分支 (is_integral<LShape>::value)，前项的 else 分支，条件分支 (is_constant<1, decltype(next_shape)>::value or is_constant<1, decltype(rest_shape)>::value)，前项的 else 分支，条件分支 (is_static<decltype(new_shape)>::value and is_static<decltype(rest_shape)>::value)` 生效时，`(rest_shape % new_shape)` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 1101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1101)

<a id="gate-c7c301cf465b6dd7"></a> 当 `条件分支 (is_tuple<RShape>::value)，前项的 else 分支，条件分支 (is_scaled_basis<RStride>::value)，前项的 else 分支，条件分支 (is_constant<0, RStride>::value)，前项的 else 分支，条件分支 (is_integral<LShape>::value)，前项的 else 分支，条件分支 (is_static<decltype(curr_shape)>::value and is_static<decltype(rest_stride)>::value)` 生效时，以下任选一项：（`(rest_stride % curr_shape)` 必须等于 `Int<0>{}`）；（`rest_stride` 必须小于 `curr_shape`）。 [cutlass@f3fde583 第 1077 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1077)

## layout · `::domain_distribute`

<a id="gate-ca4fa985451ac8e2"></a> `ShapeB` 必须满足整型条件。 [cutlass@f3fde583 第 1453 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1453)

<a id="gate-e13c0161e1a6ddb9"></a> `ShapeB` 必须满足整型条件。 [cutlass@df18f5e4 第 1384 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1384)

<a id="gate-b4c9d2f31b460eee"></a> `ShapeB` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 1454 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1454)

<a id="gate-118f0685afd2ed55"></a> `ShapeB` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 1385 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1385)

<a id="gate-026d40740190e9d0"></a> `decltype(flat_shape_a)` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 1458 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1458)

<a id="gate-8c8005734e4e4d28"></a> `decltype(flat_shape_a)` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 1389 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1389)

## layout · `::filter`

<a id="gate-80f00f8943378a18"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cute-gemm@37f3a01e 第 826 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L826)

<a id="gate-9f9985736a0471e9"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@f3fde583 第 948 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L948)

<a id="gate-a84553b4f3ac973b"></a> 当 `条件分支 (is_tuple<IntTuple>::value)` 生效时，`tuple_size<IntTuple>::value` 最大为 `Layout<Shape,Stride>::rank`。 [cutlass@df18f5e4 第 934 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L934)

## layout · `::left_inverse`

<a id="gate-7080d50ea41e5822"></a> 当 `条件分支 (is_constant<0, decltype(istride)>::value)，前项的 else 分支` 生效时，`(istride % size(result_shape))` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 1350 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1350)

<a id="gate-d0b4245196b94a9f"></a> `decltype(lstride)` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 1335 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1335)

## layout · `::logical_divide`

<a id="gate-b002d7c65174e8fd"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cute-gemm@37f3a01e 第 1368 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1368)

<a id="gate-0feba5a76e3615de"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@f3fde583 第 1572 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1572)

<a id="gate-37b59a443b9188d6"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@df18f5e4 第 1519 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1519)

## layout · `::logical_product`

<a id="gate-48e8fc3510635034"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cute-gemm@37f3a01e 第 1446 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1446)

<a id="gate-524debb398e087df"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@f3fde583 第 1666 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1666)

<a id="gate-662b098b41203b6a"></a> 当 `条件分支 (is_tuple<Tiler>::value)` 生效时，`tuple_size<Tiler>::value` 最大为 `Layout<LShape,LStride>::rank`。 [cutlass@df18f5e4 第 1613 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1613)

## layout · `::make_layout`

<a id="gate-a95931780d705047"></a> 以下任选一项：（`Shape` 必须满足元组类型条件）；（`Shape` 必须满足整型条件）。 [cutlass@f3fde583 第 337 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L337)

<a id="gate-f68b35dbba5de6e7"></a> 以下任选一项：（`Shape` 必须满足元组类型条件）；（`Shape` 必须满足整型条件）。 [cutlass@f3fde583 第 347 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L347)

<a id="gate-2ae25f45e49f80db"></a> 以下任选一项：（`Shape` 必须满足元组类型条件）；（`Shape` 必须满足整型条件）。 [cutlass@df18f5e4 第 337 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L337)

<a id="gate-eb57f8f93294163e"></a> 以下任选一项：（`Shape` 必须满足元组类型条件）；（`Shape` 必须满足整型条件）。 [cutlass@df18f5e4 第 347 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L347)

<a id="gate-cae9bbc5b0b8a234"></a> 以下任选一项：（`Stride` 必须满足元组类型条件）；（`Stride` 必须满足整型条件）。 [cutlass@f3fde583 第 338 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L338)

<a id="gate-60582de839f46bce"></a> 以下任选一项：（`Stride` 必须满足元组类型条件）；（`Stride` 必须满足整型条件）。 [cutlass@df18f5e4 第 338 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L338)

## layout · `::make_ordered_layout`

<a id="gate-a1d17178e7ff0237"></a> `Order` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 375 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L375)

## layout · `::print_latex`

<a id="gate-1e774936f5a37c99"></a> `layout 的秩` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 1811 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1811)

<a id="gate-a882c02b53e29e60"></a> `layout 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 2018 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L2018)

<a id="gate-9184ae197590a2a4"></a> `layout_a 的秩` 最大为 `Int<2>{}`。 [cute-gemm@37f3a01e 第 1756 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1756)

<a id="gate-dad602d843bba232"></a> `layout_a 的秩` 最大为 `Int<2>{}`。 [cutlass@df18f5e4 第 1975 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1975)

## layout · `::print_layout`

<a id="gate-c0d2969dad6d8814"></a> `layout 的秩` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 1696 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1696)

<a id="gate-98845967f5d6aca7"></a> `layout 的秩` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 1731 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1731)

<a id="gate-c9b47277fae9a208"></a> `layout 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 1883 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1883)

<a id="gate-33f93eeeb2a1348b"></a> `layout 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 1918 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1918)

## layout · `::recast_layout`

<a id="gate-bc74b278b5f27b3d"></a> 当 `条件分支 (scale::num == 1 && scale::den == 1)，前项的 else 分支，条件分支 (scale::num == 1)，前项的 else 分支，条件分支 (scale::den == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 1666 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1666)

## layout · `::take`

<a id="gate-2495e8d0ef8e7aee"></a> 同时满足：（`0` 最大为 `B`）；（`E` 最大为 `Layout<Shape,Stride>::rank`）。 [cute-gemm@37f3a01e 第 472 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L472)

<a id="gate-91befb13e1672506"></a> 同时满足：（`0` 最大为 `B`）；（`E` 最大为 `Layout<Shape,Stride>::rank`）。 [cutlass@f3fde583 第 512 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L512)

<a id="gate-e9080351e7ecf2d5"></a> 同时满足：（`0` 最大为 `B`）；（`E` 最大为 `Layout<Shape,Stride>::rank`）。 [cutlass@df18f5e4 第 512 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L512)

<a id="gate-31723d51833e4efc"></a> `B` 必须小于 `E`。 [cute-gemm@37f3a01e 第 471 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L471)

<a id="gate-fd8832f6d9bf688d"></a> `B` 必须小于 `E`。 [cutlass@f3fde583 第 511 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L511)

<a id="gate-7d5874b2086d8ef6"></a> `B` 必须小于 `E`。 [cutlass@df18f5e4 第 511 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L511)

## layout · `::tile_to_shape`

<a id="gate-f618fd69fb15cfd1"></a> 当 `条件分支 (is_static<decltype(target_shape)>::value)` 生效时，前一形状须能按后一 tiler 整分，传入 `target_shape, block_shape`。 [cutlass@f3fde583 第 1792 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1792)

<a id="gate-bd05cff7744ce892"></a> 当 `条件分支 (is_static<decltype(target_shape)>::value)` 生效时，前一形状须能按后一 tiler 整分，传入 `target_shape, block_shape`。 [cutlass@df18f5e4 第 1739 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1739)

<a id="gate-0c39b657df4bbc62"></a> `block 的秩` 最大为 `trg_shape 的秩`。 [cute-gemm@37f3a01e 第 1562 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1562)

<a id="gate-19fa2ba1b9677eae"></a> `block 的秩` 最大为 `trg_shape 的秩`。 [cutlass@f3fde583 第 1782 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1782)

<a id="gate-6729bf7639962a9b"></a> `block 的秩` 最大为 `trg_shape 的秩`。 [cutlass@df18f5e4 第 1729 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1729)

## layout · `::upcast`

<a id="gate-dfb5af4989be60b4"></a> 当 `条件分支 (is_tuple<Shape>::value)，前项的 else 分支，条件分支 (is_constant<0, Stride>::value)，前项的 else 分支，条件分支 (is_static<Stride>::value)` 生效时，以下任选一项：（`Stride::value` 可被 `N` 整除）；（`N` 可被 `Stride::value` 整除）。 [cutlass@f3fde583 第 1816 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1816)

## layout_composed · `::composition`

<a id="gate-c6cf6051e22cc587"></a> `b.offset()` 必须等于 `Int<0>{}`。 [cute-gemm@37f3a01e 第 376 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout_composed.hpp#L376)

<a id="gate-131fb7496c1fb81a"></a> `b.offset()` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 386 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout_composed.hpp#L386)

<a id="gate-3db4cf3c62c70150"></a> `b.offset()` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 386 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout_composed.hpp#L386)

## layout_composed · `::recast_layout`

<a id="gate-891db5e1cc95d449"></a> 当 `条件分支 (scale::num == 1 && scale::den == 1)，前项的 else 分支，条件分支 (scale::num == 1)，前项的 else 分支，条件分支 (scale::den == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 607 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout_composed.hpp#L607)

## math · `::TEST`

<a id="gate-93019b286421f420"></a> `CuTe_core / gcd_returns_common_type`。 `decltype(fifteen)::value_type`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 54 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L54)

<a id="gate-fad43d1084c0abab"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(fifteen)::value_type`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L97)

<a id="gate-2c10aa0e07126945"></a> `CuTe_core / gcd_returns_common_type`。 `decltype(forty_two)::value_type`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 58 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L58)

<a id="gate-ec45d00f06dc0ec6"></a> `CuTe_core / gcd_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 67 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L67)

<a id="gate-b50001acc65a9841"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L106)

<a id="gate-e4b02b6a1440da59"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 113 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L113)

<a id="gate-d1301d2df3555b47"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(result)::value_type`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 118 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L118)

<a id="gate-44922b031fe51073"></a> `CuTe_core / lcm_returns_common_type`。 `decltype(six)::value_type`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L93)

<a id="gate-4f2b91f898897f9f"></a> `CuTe_core / max_alignment`。 `max_alignment(swizzle)` 必须等于 `1 << 4`。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L133)

<a id="gate-ef002a1a90615722"></a> `CuTe_core / gcd_returns_common_type`。 `int(fifteen)` 必须等于 `15`。 [cutlass@f3fde583 第 55 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L55)

<a id="gate-106ba7d45d08c8ec"></a> `CuTe_core / lcm_returns_common_type`。 `int(fifteen)` 必须等于 `15`。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L98)

<a id="gate-48cafbde56a47d8e"></a> `CuTe_core / gcd_returns_common_type`。 `int(forty_two)` 必须等于 `42`。 [cutlass@f3fde583 第 59 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L59)

<a id="gate-84979b1373c5abe4"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L74)

<a id="gate-012585b49608b2fa"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L78)

<a id="gate-7f571be27b2963f1"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L84)

<a id="gate-89add3680338010d"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `1`。 [cutlass@f3fde583 第 125 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L125)

<a id="gate-c016ea40a51c768c"></a> `CuTe_core / gcd_returns_common_type`。 `int(result)` 必须等于 `3`。 [cutlass@f3fde583 第 68 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L68)

<a id="gate-1d99681c57553c87"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `30`。 [cutlass@f3fde583 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L107)

<a id="gate-ef1eccfefba96559"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `6`。 [cutlass@f3fde583 第 114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L114)

<a id="gate-63ba8989f3b311ad"></a> `CuTe_core / lcm_returns_common_type`。 `int(result)` 必须等于 `6`。 [cutlass@f3fde583 第 119 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L119)

<a id="gate-2e39a3f439457219"></a> `CuTe_core / lcm_returns_common_type`。 `int(six)` 必须等于 `6`。 [cutlass@f3fde583 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/math.cpp#L94)

## mixed_dtype_utils · `::compute_memory_reordering_atom`

<a id="gate-8b379ea0e5543c13"></a> `AtomLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 359 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L359)

<a id="gate-d4a09b80724e0f35"></a> `AtomLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 367 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L367)

<a id="gate-85f8a46f93b6b1e8"></a> `ValLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 358 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L358)

<a id="gate-3f624064dc989df5"></a> `ValLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 366 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L366)

<a id="gate-f5109c278dfd934e"></a> `tv_layout_mma 的 mode 1 长度 % size(val_layout)` 必须等于 `0`。 [cutlass@f3fde583 第 367 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L367)

<a id="gate-1b454e5831743439"></a> `tv_layout_mma 的 mode 1 长度 % size(val_layout)` 必须等于 `0`。 [cutlass@df18f5e4 第 375 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L375)

## mixed_dtype_utils · `::reorder_tensor`

<a id="gate-89cb8f33f98a0e53"></a> `remove_const_t<typename EngineSrc::value_type>`、`T` 必须满足“类型相同”。 [cutlass@f3fde583 第 416 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L416)

<a id="gate-c900dcc6ab922092"></a> `remove_const_t<typename EngineSrc::value_type>`、`T` 必须满足“类型相同”。 [cutlass@df18f5e4 第 424 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L424)

## mixed_dtype_utils · `packed_scale_t`

<a id="gate-a98b91926af0fabb"></a> 以下任选一项：（`T`、`cutlass::int8_t` 必须满足“类型相同”）；（`T`、`cutlass::uint8_t` 必须满足“类型相同”）；（`T`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`T`、`cutlass::float_e5m2_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 180 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L180)

<a id="gate-48d591171c3403f8"></a> 以下任选一项：（`T`、`cutlass::int8_t` 必须满足“类型相同”）；（`T`、`cutlass::uint8_t` 必须满足“类型相同”）；（`T`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`T`、`cutlass::float_e5m2_t` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 188 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L188)

## mma_accum_lambda_iterator · `AccumLambdaIteratorSimt::get_lane_offset`

<a id="gate-8338873ab1adf8c7"></a> `typename Policy::LaneLayout`、`cutlass::layout::RowMajorInterleaved<1>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 291 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L291)

<a id="gate-a53cb9b8318baa5b"></a> `typename Policy::LaneLayout`、`cutlass::layout::RowMajorInterleaved<1>` 必须满足“类型相同”。 [cutlass@f3fde583 第 291 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L291)

## mma_accum_lambda_iterator · `AccumLambdaIteratorSm70::reduceSameRow`

<a id="gate-f6814d2e73ed5b19"></a> `Element`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L168)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
