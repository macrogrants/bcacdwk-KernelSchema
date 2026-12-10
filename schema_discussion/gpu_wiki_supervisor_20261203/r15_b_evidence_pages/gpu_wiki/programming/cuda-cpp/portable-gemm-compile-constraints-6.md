# PORTABLE gemm · 编译时的形状与类型条件（6）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## default_gemv_core · `DefaultGemvCore`

<a id="gate-34ee180df941a2a7"></a> 以下任选一项：（`ThreadShape::kK` 必须等于 `1`）；（`ThreadShape::kK` 必须等于 `2`）；（`ThreadShape::kK` 必须等于 `4`）；（`ThreadShape::kK` 必须等于 `8`）；（`ThreadShape::kK` 必须等于 `16`）；（`ThreadShape::kK` 必须等于 `32`）。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_gemv_core.h#L137)

<a id="gate-7edd2af31c53ef5e"></a> 以下任选一项：（`ThreadShape::kK` 必须等于 `1`）；（`ThreadShape::kK` 必须等于 `2`）；（`ThreadShape::kK` 必须等于 `4`）；（`ThreadShape::kK` 必须等于 `8`）；（`ThreadShape::kK` 必须等于 `16`）；（`ThreadShape::kK` 必须等于 `32`）。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_gemv_core.h#L137)

<a id="gate-b0073e9f77bf2e0f"></a> `Shape::kM` 必须等于 `1`。 [cute-gemm@37f3a01e 第 131 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_gemv_core.h#L131)

<a id="gate-0e6c1c1d875d9fd0"></a> `Shape::kM` 必须等于 `1`。 [cutlass@e8ecfad7 第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_gemv_core.h#L131)

<a id="gate-36844b0f2a4a88b6"></a> `Shape::kM` 必须等于 `1`。 [cutlass@f3fde583 第 131 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_gemv_core.h#L131)

<a id="gate-74e526f5b4d004db"></a> `ThreadShape::kM` 必须等于 `1`。 [cute-gemm@37f3a01e 第 133 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_gemv_core.h#L133)

<a id="gate-e8bac83dd8ae1f7a"></a> `ThreadShape::kM` 必须等于 `1`。 [cutlass@e8ecfad7 第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_gemv_core.h#L133)

<a id="gate-9291a995f37c9eaa"></a> `ThreadShape::kM` 必须等于 `1`。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_gemv_core.h#L133)

<a id="gate-3cd9f64f7db91510"></a> `Shape::kK` 可被 `ThreadShape::kK` 整除。 [cute-gemm@37f3a01e 第 135 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_gemv_core.h#L135)

<a id="gate-9396e99dc491cc6d"></a> `Shape::kK` 可被 `ThreadShape::kK` 整除。 [cutlass@e8ecfad7 第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_gemv_core.h#L135)

<a id="gate-998505b1ce0506ed"></a> `Shape::kK` 可被 `ThreadShape::kK` 整除。 [cutlass@f3fde583 第 135 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_gemv_core.h#L135)

## default_mma · `DefaultMma`

<a id="gate-15a0b0bade527932"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cute-gemm@37f3a01e 第 366 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma.h#L366)

<a id="gate-f4325b489c2f3e37"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@e8ecfad7 第 366 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma.h#L366)

<a id="gate-61e0f8e850ff882b"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@f3fde583 第 366 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma.h#L366)

<a id="gate-2d29f13f8e549a6b"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@df18f5e4 第 366 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma.h#L366)

<a id="gate-b8aa41b9103dd05f"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cute-gemm@37f3a01e 第 369 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma.h#L369)

<a id="gate-3b11940ba214293e"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@e8ecfad7 第 369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma.h#L369)

<a id="gate-b75fe28a25237666"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@f3fde583 第 369 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma.h#L369)

<a id="gate-f8eb46d095a07fac"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@df18f5e4 第 369 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma.h#L369)

<a id="gate-079e9a458d07de47"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 157 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma.h#L157)

<a id="gate-a7c53b62435c5fbe"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 437 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma.h#L437)

<a id="gate-68395446495d40d9"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 520 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma.h#L520)

<a id="gate-cdae66c48113a53d"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma.h#L157)

<a id="gate-ec8672b457239cbd"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 437 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma.h#L437)

<a id="gate-a748e16757ffcb15"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 520 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma.h#L520)

<a id="gate-17ed611a2e065486"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@f3fde583 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma.h#L157)

<a id="gate-31bb093b566abc35"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@f3fde583 第 437 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma.h#L437)

<a id="gate-e39c4438d4dbba8f"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@f3fde583 第 520 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma.h#L520)

<a id="gate-0e2651ef87fa3127"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 157 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma.h#L157)

<a id="gate-edefc41e89890c1a"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 437 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma.h#L437)

<a id="gate-e61e40006c285467"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 520 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma.h#L520)

## default_mma_core_simt · `DefaultMmaCore`

<a id="gate-59ae2241e2456801"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 134 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L134)

<a id="gate-d7496bc988791ad3"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 290 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L290)

<a id="gate-0571e0ee33d1e7fc"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 459 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L459)

<a id="gate-c870a5c78c682cc7"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 624 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L624)

<a id="gate-da27d4b4e34b8f70"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1134 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1134)

<a id="gate-0e6c4fe932e8885c"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1288 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1288)

<a id="gate-5fe916c09c0c7a94"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1451 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1451)

<a id="gate-6a6ecea9f52017d4"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1610 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1610)

<a id="gate-b5a26e5b31679a18"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L134)

<a id="gate-87937e4ad7a4da58"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 290 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L290)

<a id="gate-6a9fbc2d2f317a54"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 459 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L459)

<a id="gate-9d73ac408fbb1da5"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 624 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L624)

<a id="gate-3d9a85990a8c15be"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1134)

<a id="gate-fe977a07c5189309"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1288 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1288)

<a id="gate-89702dab06ac358e"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1451)

<a id="gate-79af21b410bd3b75"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1610 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1610)

<a id="gate-aa8a20964814f8be"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 134 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L134)

<a id="gate-d9a6bd5eec5cb2ee"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 290 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L290)

<a id="gate-5c4fad5fb4213623"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 459 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L459)

<a id="gate-3ea4fb5a9c58965c"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 624 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L624)

<a id="gate-e4f8f8b8c6175a8c"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1134 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1134)

<a id="gate-682a6960c6f88989"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1288 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1288)

<a id="gate-851fe51f87840dcc"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1451 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1451)

<a id="gate-7a7ac5b195faa4d3"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 1610 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1610)

<a id="gate-f67b17abd8c150d1"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 200 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L200)

<a id="gate-7c7b4a668cb62fea"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 362 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L362)

<a id="gate-069fbdebae3b43ba"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 528 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L528)

<a id="gate-6f92204647527c49"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 693 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L693)

<a id="gate-c9cfab36cea52d7a"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 1199 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1199)

<a id="gate-33c298228819770d"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 1359 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1359)

<a id="gate-2a9fbf9d3597b0fc"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 1518 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1518)

<a id="gate-56d51346187fe91d"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 1678 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1678)

<a id="gate-3b88830207abca06"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L200)

<a id="gate-c06fc8751f7f380e"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 362 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L362)

<a id="gate-8bb74758b7d9edc1"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 528 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L528)

<a id="gate-8c4e2c5e97846e94"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 693 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L693)

<a id="gate-ac2a5c54fb10e342"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 1199 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1199)

<a id="gate-260420952ed77b54"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 1359 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1359)

<a id="gate-4899ba062be866b4"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 1518 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1518)

<a id="gate-d4d5617b42af8bef"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 1678 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1678)

<a id="gate-28b294404e3cde82"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L200)

<a id="gate-a6c6a9af1488aef8"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 362 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L362)

<a id="gate-60478dbb268d85cf"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 528 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L528)

<a id="gate-e8e50dc75bdf20d2"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 693 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L693)

<a id="gate-d91405a7735b9b33"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 1199 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1199)

<a id="gate-576071421ef12e17"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 1359 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1359)

<a id="gate-4d21a89b2ebf3342"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 1518 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1518)

<a id="gate-07fb64e6da483ab8"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 1678 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1678)

<a id="gate-3e5ad71c7a93e8ce"></a> `kPaddingM` 可被 `LaneM` 整除。 [cute-gemm@37f3a01e 第 538 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L538)

<a id="gate-28520900c65bc4e5"></a> `kPaddingM` 可被 `LaneM` 整除。 [cutlass@e8ecfad7 第 538 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L538)

<a id="gate-bfc3c6d69d33c227"></a> `kPaddingM` 可被 `LaneM` 整除。 [cutlass@f3fde583 第 538 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L538)

<a id="gate-115925eec00c247c"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cute-gemm@37f3a01e 第 373 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L373)

<a id="gate-35c076a4b672c927"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cutlass@e8ecfad7 第 373 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L373)

<a id="gate-d8936a4b4353e704"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cutlass@f3fde583 第 373 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L373)

<a id="gate-adc9ebba7222823e"></a> `kPaddingN` 可被 `LaneN` 整除。 [cute-gemm@37f3a01e 第 703 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L703)

<a id="gate-0c1840708bdf589d"></a> `kPaddingN` 可被 `LaneN` 整除。 [cutlass@e8ecfad7 第 703 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L703)

<a id="gate-5fa71e03a41c8a07"></a> `kPaddingN` 可被 `LaneN` 整除。 [cutlass@f3fde583 第 703 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L703)

## default_mma_core_with_access_size · `DefaultMmaCoreWithAccessSize`

<a id="gate-b06286dfe38db0f0"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 216 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L216)

<a id="gate-80321fd1f837e7a7"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L216)

<a id="gate-ab34348cb4fb0714"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L216)

<a id="gate-fb19bcc97d7f87a0"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 287 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L287)

<a id="gate-94c4b66e1f0d6ef0"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 287 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L287)

<a id="gate-868ca41b339699dc"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 287 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L287)

<a id="gate-80ae8a3a6c043935"></a> 以下任选一项：（`kAccessSizeInBits_` 必须等于 `-1`）；（`sizeof_bits<ElementA>::value` 必须等于 `sizeof_bits<ElementB>::value`）；（`kAccessSizeInBits_ / sizeof_bits<ElementA>::value` 必须等于 `kElementsPerAccessDefault`）。 [cute-gemm@37f3a01e 第 229 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L229)

<a id="gate-f576864aa591c2b3"></a> 以下任选一项：（`kAccessSizeInBits_` 必须等于 `-1`）；（`sizeof_bits<ElementA>::value` 必须等于 `sizeof_bits<ElementB>::value`）；（`kAccessSizeInBits_ / sizeof_bits<ElementA>::value` 必须等于 `kElementsPerAccessDefault`）。 [cutlass@e8ecfad7 第 229 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L229)

<a id="gate-0694cc7198686ff6"></a> 以下任选一项：（`kAccessSizeInBits_` 必须等于 `-1`）；（`sizeof_bits<ElementA>::value` 必须等于 `sizeof_bits<ElementB>::value`）；（`kAccessSizeInBits_ / sizeof_bits<ElementA>::value` 必须等于 `kElementsPerAccessDefault`）。 [cutlass@f3fde583 第 229 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L229)

## default_mma_core_wmma · `DefaultMmaCore`

<a id="gate-64d2ea32af3316a7"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 115 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L115)

<a id="gate-5fe42d33aa51e871"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 272 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L272)

<a id="gate-39d3dd90e1526a3d"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 442 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L442)

<a id="gate-fd88d1e30bb66f10"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 605 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L605)

<a id="gate-4de195c1e51d278b"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L115)

<a id="gate-2b5a5620b392a132"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 272 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L272)

<a id="gate-bae7bea724cc1206"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 442 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L442)

<a id="gate-9ea7593eebc92d9d"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 605 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L605)

<a id="gate-d7b07ff381931b93"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 115 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L115)

<a id="gate-b57773995e5b8c5f"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 272 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L272)

<a id="gate-1e1042852d70eea0"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 442 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L442)

<a id="gate-e75088d19e6f626b"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 605 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L605)

## default_mma_multistage_blockwise · `DefaultMmaBlockwise`

<a id="gate-a10a9ffa388c87ab"></a> 以下任选一项：（`LayoutC`、`layout::RowMajor` 必须满足“类型相同”）；（`LayoutC`、`layout::AffineRankN<2>` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_multistage_blockwise.h#L161)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
