# SM50 gemm · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-4169328ab331ca"></a> **`sm50_gemm_f32_f32_f32_simt`**。

<a id="type-4169328ab331ca-9e258a"></a> `SM50_Device_Gemm_f32n_f32n_f32n_simt_f32 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm50_gemm_f32_f32_f32_simt.cu#L62)

<a id="type-a8f6677b804763"></a> **`sm50_gemm_f32_f32_f32_simt`**。

<a id="type-a8f6677b804763-9e258a"></a> `SM50_Device_Gemm_f32n_f32n_f32n_simt_f32 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm50_gemm_f32_f32_f32_simt.cu#L62)

<a id="type-98b19a5058986c"></a> **`sm50_gemm_f64_f64_f64_simt`**。

<a id="type-98b19a5058986c-9e258a"></a> `SM50_Device_Gemm_f64n_f64n_f64n_simt_f64 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm50_gemm_f64_f64_f64_simt.cu#L62)

<a id="type-a610eb90a13502"></a> **`sm50_gemm_f64_f64_f64_simt`**。

<a id="type-a610eb90a13502-9e258a"></a> `SM50_Device_Gemm_f64n_f64n_f64n_simt_f64 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm50_gemm_f64_f64_f64_simt.cu#L62)

<a id="type-b61b76c59de208"></a> **`Mma< Shape_, ElementA_, LayoutA_, ElementB_, LayoutB_, ElementC_, LayoutC_, arch::OpMultiplyAdd, bool>`**。

<a id="type-b61b76c59de208-efa0d2"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `typename MmaGeneric< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>::MmaOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm50.h#L499)

<a id="type-972fe890af12ba"></a> **`Mma< Shape_, ElementA_, LayoutA_, ElementB_, LayoutB_, ElementC_, LayoutC_, arch::OpMultiplyAdd, bool>`**。

<a id="type-972fe890af12ba-efa0d2"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `typename MmaGeneric< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>::MmaOp`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm50.h#L497)

<a id="type-b5e9b12c65c198"></a> **`Mma< Shape_, ElementA_, LayoutA_, ElementB_, LayoutB_, ElementC_, LayoutC_, arch::OpMultiplyAdd, bool>`**。

<a id="type-b5e9b12c65c198-efa0d2"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `typename MmaGeneric< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>::MmaOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm50.h#L499)

<a id="type-b7d0903df64eeb"></a> **`MmaGeneric`**。

<a id="type-b7d0903df64eeb-584ad5"></a> 矩阵乘加路径 `MmaOp` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,1>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm50.h#L107)

<a id="type-fc33433fa0be82"></a> **`MmaGeneric`**。

<a id="type-fc33433fa0be82-584ad5"></a> 矩阵乘加路径 `MmaOp` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,1>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm50.h#L107)

<a id="type-a8fffe2a545d9b"></a> **`MmaGeneric`**。

<a id="type-a8fffe2a545d9b-584ad5"></a> 矩阵乘加路径 `MmaOp` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,1>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm50.h#L107)

<a id="type-d61050f353367b"></a> **`MmaGeneric< Shape_, complex<float>, LayoutA_, complex<float>, LayoutB_, complex<float>, LayoutC_, arch::OpMultiplyAdd>`**。

<a id="type-d61050f353367b-584ad5"></a> 矩阵乘加路径 `MmaOp` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,1>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm50.h#L360)

<a id="type-feb8aedfee88e8"></a> **`MmaGeneric< Shape_, complex<float>, LayoutA_, complex<float>, LayoutB_, complex<float>, LayoutC_, arch::OpMultiplyAdd>`**。

<a id="type-feb8aedfee88e8-584ad5"></a> 矩阵乘加路径 `MmaOp` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,1>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm50.h#L360)

<a id="type-6237a5b5ac0f1e"></a> **`MmaGeneric< Shape_, complex<float>, LayoutA_, complex<float>, LayoutB_, complex<float>, LayoutC_, arch::OpMultiplyAdd>`**。

<a id="type-6237a5b5ac0f1e-584ad5"></a> 矩阵乘加路径 `MmaOp` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,1>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm50.h#L360)

[返回SM50 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-c3daed976)
