# SM75 mma · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-30dc5c228900a3"></a> **`::operator()`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_ENABLED)，编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-30dc5c228900a3-d31687"></a> 每线程片段类型 `WmmaFragmentA` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::matrix_a, Shape::kM, Shape::kN, Shape::kK, nvcuda::wmma::experimental::precision::b1, nvcuda::wmma::row_major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/mma_sm75.h#L740)

<a id="type-30dc5c228900a3-11ab71"></a> 每线程片段类型 `WmmaFragmentB` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::matrix_b, Shape::kM, Shape::kN, Shape::kK, nvcuda::wmma::experimental::precision::b1, nvcuda::wmma::col_major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/mma_sm75.h#L748)

<a id="type-30dc5c228900a3-20ab6c"></a> 每线程片段类型 `WmmaFragmentC` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::accumulator, Shape::kM, Shape::kN, Shape::kK, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/mma_sm75.h#L756)

<a id="type-9a84e7f88238b5"></a> **`::operator()`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_ENABLED)，编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-9a84e7f88238b5-d31687"></a> 每线程片段类型 `WmmaFragmentA` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::matrix_a, Shape::kM, Shape::kN, Shape::kK, nvcuda::wmma::experimental::precision::b1, nvcuda::wmma::row_major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm75.h#L742)

<a id="type-9a84e7f88238b5-11ab71"></a> 每线程片段类型 `WmmaFragmentB` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::matrix_b, Shape::kM, Shape::kN, Shape::kK, nvcuda::wmma::experimental::precision::b1, nvcuda::wmma::col_major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm75.h#L750)

<a id="type-9a84e7f88238b5-20ab6c"></a> 每线程片段类型 `WmmaFragmentC` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::accumulator, Shape::kM, Shape::kN, Shape::kK, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm75.h#L758)

[返回SM75 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-a39db17c2)
