# SM60 gemm · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-37905ebeebd2d8f"></a> `Mma_HFMA2`。旧版生成头的源码视图 生效时，`Shape::kK` 可被 `2` 整除。 [原特化第 l00789 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00789)

<a id="pred-e8b457c17e056e6"></a> `Mma_HFMA2`。旧版生成头的源码视图 生效时，`Shape::kK` 可被 `2` 整除。 [原特化第 l00868 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00868)

<a id="pred-d0bf9c36e4eda15"></a> `Mma_HFMA2`。旧版生成头的源码视图 生效时，`Shape::kM` 可被 `2` 整除。 [原特化第 l00082 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00082)

<a id="pred-65187af657b5073"></a> `Mma_HFMA2`。旧版生成头的源码视图 生效时，`Shape::kM` 可被 `2` 整除。 [原特化第 l00259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00259)

<a id="pred-dd746221806572b"></a> `Mma_HFMA2`。旧版生成头的源码视图 生效时，`Shape::kM` 可被 `2` 整除。 [原特化第 l00432 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00432)

<a id="pred-156ad8399463526"></a> `Mma_HFMA2`。旧版生成头的源码视图 生效时，`Shape::kM` 可被 `2` 整除。 [原特化第 l00612 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00612)

<a id="pred-91d806c568abc89"></a> `Mma_HFMA2`。旧版生成头的源码视图 生效时，`Shape::kN` 可被 `2` 整除。 [原特化第 l00168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00168)

<a id="pred-015be076cf54e5c"></a> `Mma_HFMA2`。旧版生成头的源码视图 生效时，`Shape::kN` 可被 `2` 整除。 [原特化第 l00345 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00345)

<a id="pred-5c65fd4ef6363b7"></a> `Mma_HFMA2`。旧版生成头的源码视图 生效时，`Shape::kN` 可被 `2` 整除。 [原特化第 l00522 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00522)

<a id="pred-7b931756f7f020a"></a> `Mma_HFMA2`。旧版生成头的源码视图 生效时，`Shape::kN` 可被 `2` 整除。 [原特化第 l00703 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00703)

[返回SM60 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-56bdf4d41)
