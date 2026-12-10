# SM60 gemm · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-76be988f5a4d41"></a> **`depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`**。

<a id="type-76be988f5a4d41-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L142)

<a id="type-76be988f5a4d41-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L143)

<a id="type-76be988f5a4d41-ac2730"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L146)

<a id="type-76be988f5a4d41-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L148)

<a id="type-76be988f5a4d41-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L149)

<a id="type-76be988f5a4d41-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L150)

<a id="type-76be988f5a4d41-9bf842"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassSimt`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L154)

<a id="type-d541ad7aaf0bcd"></a> **`depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`**。

<a id="type-d541ad7aaf0bcd-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L125)

<a id="type-d541ad7aaf0bcd-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L126)

<a id="type-d541ad7aaf0bcd-ac2730"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L129)

<a id="type-d541ad7aaf0bcd-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L131)

<a id="type-d541ad7aaf0bcd-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L132)

<a id="type-d541ad7aaf0bcd-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L133)

<a id="type-d541ad7aaf0bcd-9bf842"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassSimt`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L137)

<a id="type-d541ad7aaf0bcd-74e18f"></a> 坐标步长 `StrideShape` 在此特化采用 `MatrixShape<1, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L175)

<a id="type-d541ad7aaf0bcd-872656"></a> 坐标步长 `StrideShape` 在此特化采用 `MatrixShape<2, 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L276)

<a id="type-5293c64b74f7ce"></a> **`depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`**。条件 `编译分支 0`。

<a id="type-5293c64b74f7ce-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L337)

<a id="type-5293c64b74f7ce-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L338)

<a id="type-5293c64b74f7ce-ac2730"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L341)

<a id="type-5293c64b74f7ce-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L343)

<a id="type-5293c64b74f7ce-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L344)

<a id="type-5293c64b74f7ce-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L345)

<a id="type-5293c64b74f7ce-9bf842"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassSimt`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L349)

<a id="type-817efab9dd5026"></a> **`Mma_HFMA2 < Shape_, layout::ColumnMajor, layout::ColumnMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-817efab9dd5026-22be8d"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L124)

<a id="type-569c7c01dd475a"></a> **`Mma_HFMA2 < Shape_, layout::ColumnMajor, layout::ColumnMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-569c7c01dd475a-22be8d"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L124)

<a id="type-cd5ba410352bfd"></a> **`Mma_HFMA2 < Shape_, layout::ColumnMajor, layout::ColumnMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-cd5ba410352bfd-22be8d"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L124)

<a id="type-f0955b4d93e58c"></a> **`Mma_HFMA2 < Shape_, layout::ColumnMajor, layout::RowMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-f0955b4d93e58c-705b34"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::ColumnMajor, half_t, layout::RowMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L312)

<a id="type-2d4220f8822736"></a> **`Mma_HFMA2 < Shape_, layout::ColumnMajor, layout::RowMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-2d4220f8822736-705b34"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::ColumnMajor, half_t, layout::RowMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L308)

<a id="type-0569fde06d2f22"></a> **`Mma_HFMA2 < Shape_, layout::ColumnMajor, layout::RowMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-0569fde06d2f22-705b34"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::ColumnMajor, half_t, layout::RowMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L308)

<a id="type-ae19076f5422c9"></a> **`Mma_HFMA2 < Shape_, layout::RowMajor, layout::ColumnMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-ae19076f5422c9-a2a782"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::RowMajor, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L498)

<a id="type-3b5f18e1ffd88e"></a> **`Mma_HFMA2 < Shape_, layout::RowMajor, layout::ColumnMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-3b5f18e1ffd88e-a2a782"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::RowMajor, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L489)

<a id="type-7f2b4aa5235c20"></a> **`Mma_HFMA2 < Shape_, layout::RowMajor, layout::ColumnMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-7f2b4aa5235c20-a2a782"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::RowMajor, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L489)

<a id="type-0a5304c9330260"></a> **`Mma_HFMA2 < Shape_, layout::RowMajor, layout::ColumnMajor, layout::RowMajor, true >::operator()`**。

<a id="type-0a5304c9330260-3af9a4"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::RowMajor, half_t, layout::ColumnMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L594)

<a id="type-018b96d6f298c3"></a> **`Mma_HFMA2 < Shape_, layout::RowMajor, layout::ColumnMajor, layout::RowMajor, true >::operator()`**。

<a id="type-018b96d6f298c3-3af9a4"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::RowMajor, half_t, layout::ColumnMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L583)

<a id="type-45174ccefdde8e"></a> **`Mma_HFMA2 < Shape_, layout::RowMajor, layout::ColumnMajor, layout::RowMajor, true >::operator()`**。

<a id="type-45174ccefdde8e-3af9a4"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::RowMajor, half_t, layout::ColumnMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L583)

<a id="type-cbc69e3da55669"></a> **`Mma_HFMA2 < Shape_, layout::RowMajor, layout::RowMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-cbc69e3da55669-baf294"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::RowMajor, half_t, layout::RowMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L690)

<a id="type-91c87502d7134c"></a> **`Mma_HFMA2 < Shape_, layout::RowMajor, layout::RowMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-91c87502d7134c-baf294"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::RowMajor, half_t, layout::RowMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L677)

<a id="type-4284cfcde2ba8a"></a> **`Mma_HFMA2 < Shape_, layout::RowMajor, layout::RowMajor, layout::ColumnMajor, true >::operator()`**。

<a id="type-4284cfcde2ba8a-baf294"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<2,1,1>, 1, half_t, layout::RowMajor, half_t, layout::RowMajor, half_t, layout::ColumnMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L677)

<a id="type-e23c81ba55713f"></a> **`Mma_HFMA2< Shape_, LayoutA, LayoutB, layout::ColumnMajor, false >::operator()`**。

<a id="type-e23c81ba55713f-a3ad5c"></a> `GemmShape` 的M/N/K 形状在该实例绑定为 1×1×2。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L964)

<a id="type-4f5ca86b61cc9b"></a> **`Mma_HFMA2< Shape_, LayoutA, LayoutB, layout::ColumnMajor, false >::operator()`**。

<a id="type-4f5ca86b61cc9b-a3ad5c"></a> `GemmShape` 的M/N/K 形状在该实例绑定为 1×1×2。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L947)

<a id="type-65169ac0a866b7"></a> **`Mma_HFMA2< Shape_, LayoutA, LayoutB, layout::ColumnMajor, false >::operator()`**。

<a id="type-65169ac0a866b7-a3ad5c"></a> `GemmShape` 的M/N/K 形状在该实例绑定为 1×1×2。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L947)

<a id="type-f49bd7eb9120ad"></a> **`Mma_HFMA2< Shape_, LayoutA, LayoutB, layout::RowMajor, false >::operator()`**。

<a id="type-f49bd7eb9120ad-a3ad5c"></a> `GemmShape` 的M/N/K 形状在该实例绑定为 1×1×2。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L879)

<a id="type-b2bddded7adbbc"></a> **`Mma_HFMA2< Shape_, LayoutA, LayoutB, layout::RowMajor, false >::operator()`**。

<a id="type-b2bddded7adbbc-a3ad5c"></a> `GemmShape` 的M/N/K 形状在该实例绑定为 1×1×2。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L862)

<a id="type-f8ea605e73315b"></a> **`Mma_HFMA2< Shape_, LayoutA, LayoutB, layout::RowMajor, false >::operator()`**。

<a id="type-f8ea605e73315b-a3ad5c"></a> `GemmShape` 的M/N/K 形状在该实例绑定为 1×1×2。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L862)

<a id="type-285da7f6709dee"></a> **`Mma_HFMA2< Shape_, layout::ColumnMajor, layout::ColumnMajor, layout::RowMajor, true >::operator()`**。

<a id="type-285da7f6709dee-cdf874"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L216)

<a id="type-cf0041eceffc82"></a> **`Mma_HFMA2< Shape_, layout::ColumnMajor, layout::ColumnMajor, layout::RowMajor, true >::operator()`**。

<a id="type-cf0041eceffc82-cdf874"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L214)

<a id="type-372dcb83ef271d"></a> **`Mma_HFMA2< Shape_, layout::ColumnMajor, layout::ColumnMajor, layout::RowMajor, true >::operator()`**。

<a id="type-372dcb83ef271d-cdf874"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::ColumnMajor, half_t, layout::ColumnMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L214)

<a id="type-c65be8da2a9042"></a> **`Mma_HFMA2< Shape_, layout::ColumnMajor, layout::RowMajor, layout::RowMajor, true >::operator()`**。

<a id="type-c65be8da2a9042-16b074"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::ColumnMajor, half_t, layout::RowMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L405)

<a id="type-74401ab8284df2"></a> **`Mma_HFMA2< Shape_, layout::ColumnMajor, layout::RowMajor, layout::RowMajor, true >::operator()`**。

<a id="type-74401ab8284df2-16b074"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::ColumnMajor, half_t, layout::RowMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L398)

<a id="type-0a2c9a5fa6252e"></a> **`Mma_HFMA2< Shape_, layout::ColumnMajor, layout::RowMajor, layout::RowMajor, true >::operator()`**。

<a id="type-0a2c9a5fa6252e-16b074"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::ColumnMajor, half_t, layout::RowMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L398)

<a id="type-3cf65a65badf66"></a> **`Mma_HFMA2< Shape_, layout::RowMajor, layout::RowMajor, layout::RowMajor, true >::operator()`**。

<a id="type-3cf65a65badf66-804c4c"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::RowMajor, half_t, layout::RowMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L787)

<a id="type-94b2ad1d49bbe4"></a> **`Mma_HFMA2< Shape_, layout::RowMajor, layout::RowMajor, layout::RowMajor, true >::operator()`**。

<a id="type-94b2ad1d49bbe4-804c4c"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::RowMajor, half_t, layout::RowMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L772)

<a id="type-b314995aa5e1fc"></a> **`Mma_HFMA2< Shape_, layout::RowMajor, layout::RowMajor, layout::RowMajor, true >::operator()`**。

<a id="type-b314995aa5e1fc-804c4c"></a> 矩阵乘加路径 `Mma` 在此特化采用 `arch::Mma< gemm::GemmShape<1,2,1>, 1, half_t, layout::RowMajor, half_t, layout::RowMajor, half_t, layout::RowMajor, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L772)

[返回SM60 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-d2d6f7312)
