# SM61 gemm · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-f392a52fe15e7e"></a> **`sm61_gemm_s8_s8_s32_simt`**。

<a id="type-f392a52fe15e7e-9e258a"></a> `SM61_Device_Gemm_s8n_s8n_s32n_simt_s32 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm61_gemm_s8_s8_s32_simt.cu#L64)

<a id="type-0128edaf0fa375"></a> **`sm61_gemm_s8_s8_s32_simt`**。

<a id="type-0128edaf0fa375-9e258a"></a> `SM61_Device_Gemm_s8n_s8n_s32n_simt_s32 / 128x128x64_64x64x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `Config::CollectiveMainloop` 和 epilogue `Config::CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm61_gemm_s8_s8_s32_simt.cu#L64)

<a id="type-3ed1acc2cfe398"></a> **`simt_int8_igemm_sm61`**。

<a id="type-3ed1acc2cfe398-b85852"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L86)

<a id="type-3ed1acc2cfe398-f0c261"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L92)

<a id="type-3ed1acc2cfe398-008374"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 256×256×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L98)

<a id="type-812ee91c571535"></a> **`simt_int8_igemm_sm61`**。

<a id="type-812ee91c571535-b85852"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L86)

<a id="type-812ee91c571535-f0c261"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L92)

<a id="type-812ee91c571535-008374"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 256×256×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L98)

<a id="type-da494df2b14fe9"></a> **`Mma< Shape_, int8_t, layout::ColumnMajor, int8_t, layout::RowMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, int8_t>`**。

<a id="type-da494df2b14fe9-96d3e6"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,4>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm61.h#L219)

<a id="type-e5eab1afa0631e"></a> **`Mma< Shape_, int8_t, layout::ColumnMajor, int8_t, layout::RowMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, int8_t>`**。

<a id="type-e5eab1afa0631e-96d3e6"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,4>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm61.h#L219)

<a id="type-7b2bb5177a3060"></a> **`Mma< Shape_, int8_t, layout::ColumnMajor, int8_t, layout::RowMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, int8_t>`**。

<a id="type-7b2bb5177a3060-96d3e6"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,4>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm61.h#L219)

<a id="type-500b56d5597461"></a> **`Mma< Shape_, int8_t, layout::RowMajor, int8_t, layout::ColumnMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, bool>`**。

<a id="type-500b56d5597461-96d3e6"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,4>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm61.h#L104)

<a id="type-1627741ccac4dd"></a> **`Mma< Shape_, int8_t, layout::RowMajor, int8_t, layout::ColumnMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, bool>`**。

<a id="type-1627741ccac4dd-96d3e6"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,4>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm61.h#L104)

<a id="type-2ac36a0e4e09fc"></a> **`Mma< Shape_, int8_t, layout::RowMajor, int8_t, layout::ColumnMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, bool>`**。

<a id="type-2ac36a0e4e09fc-96d3e6"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `arch::Mma< gemm::GemmShape<1,1,4>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, arch::OpMultiplyAdd>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm61.h#L104)

[返回SM61 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-bca1cfd58)
