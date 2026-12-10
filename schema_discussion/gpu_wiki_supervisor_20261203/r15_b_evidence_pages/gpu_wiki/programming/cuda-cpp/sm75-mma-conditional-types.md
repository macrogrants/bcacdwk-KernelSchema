# SM75 mma · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-ade293715eab9ea"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm75_8h_source.html#l00104)

<a id="pred-ff6b6f1f4c73f78"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00240 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm75_8h_source.html#l00240)

<a id="pred-5ddae88f7b746ed"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00386 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm75_8h_source.html#l00386)

<a id="pred-859a382fcf8447f"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00525 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm75_8h_source.html#l00525)

<a id="pred-379eaea1ad1d096"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00654 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm75_8h_source.html#l00654)

<a id="pred-1cb53658140f5fd"></a> `Wmma`。旧版生成头的源码视图 生效时，`cutlass::gemm::GemmShape<8`、`8, 128>, Shape` 必须满足“类型相同”。 [原特化第 l00148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm75_8h_source.html#l00148)

<a id="pred-c6e829a06ff2bc8"></a> `Wmma`。旧版生成头的源码视图 生效时，`cutlass::gemm::GemmShape<8`、`8, 32>, Shape` 必须满足“类型相同”。 [原特化第 l00070 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm75_8h_source.html#l00070)

<a id="pred-d55aa27e2f56df1"></a> `Wmma`。旧版生成头的源码视图 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [原特化第 l00110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm75_8h_source.html#l00110)

<a id="pred-292a5eee9a02f2e"></a> `Wmma`。旧版生成头的源码视图 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [原特化第 l00190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm75_8h_source.html#l00190)

[返回SM75 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-b89217534)
