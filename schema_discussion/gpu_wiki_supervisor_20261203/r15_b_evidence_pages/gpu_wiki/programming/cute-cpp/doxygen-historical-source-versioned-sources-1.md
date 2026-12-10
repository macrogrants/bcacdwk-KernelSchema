# 归档 Doxygen 中的历史类型与约束（1）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-9c6c5cd23438e2"></a> `Shape = gemm::GemmShape<1, 1, 1>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [arch_2mma_8h_source.html，l00115](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/arch_2mma_8h_source.html#l00115)

<a id="source-b2699c20ab538a"></a> `Shape = gemm::GemmShape<1, 1, 1>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [arch_2mma__sm50_8h_source.html，l00055](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/arch_2mma__sm50_8h_source.html#l00055)

<a id="source-6c8102a8a682db"></a> `Shape = gemm::GemmShape<2, 1, 1>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [arch_2mma__sm60_8h_source.html，l00057](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/arch_2mma__sm60_8h_source.html#l00057)

<a id="source-11c20aaf154b84"></a> `Shape = gemm::GemmShape<1, 2, 1>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [arch_2mma__sm60_8h_source.html，l00101](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/arch_2mma__sm60_8h_source.html#l00101)

<a id="source-66aa43279870a9"></a> `Shape = gemm::GemmShape<2, 2, 1>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [arch_2mma__sm60_8h_source.html，l00145](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/arch_2mma__sm60_8h_source.html#l00145)

<a id="source-97a0788760de03"></a> `Shape = gemm::GemmShape<1, 1, 4>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [arch_2mma__sm61_8h_source.html，l00053](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/arch_2mma__sm61_8h_source.html#l00053)

<a id="source-f6edc71b8179da"></a> `Shape = gemm::GemmShape<1, 1, 2>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [arch_2mma__sm61_8h_source.html，l00100](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/arch_2mma__sm61_8h_source.html#l00100)

<a id="source-d9ea8c4ffa92e9"></a> `cudaGetLastError`。launch 返回与随后异步执行错误需分开检查；取错状态和格式化错误文字也是两种调用。 [batched__reduction_8h_source.html，l00164](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction_8h_source.html#l00164)

<a id="source-eb42bf413bf467"></a> `ElementAccumulator = int32_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm_8h_source.html，l00246](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm_8h_source.html#l00246)

<a id="source-cbe1d3fb06a80e"></a> `InstructionShape = GemmShape<1, 1, 4>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm_8h_source.html，l00480](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm_8h_source.html#l00480)

<a id="source-e0d994aa646591"></a> `ElementA = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm_8h_source.html，l00481](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm_8h_source.html#l00481)

<a id="source-6a547bbf7b3240"></a> `ElementB = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm_8h_source.html，l00482](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm_8h_source.html#l00482)

<a id="source-dc7f29ecd62e77"></a> `ThreadblockShape = GemmShape<128, 128, 8>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00077](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00077)

<a id="source-0c6421178888e1"></a> `WarpShape = GemmShape<32, 64, 8>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00078](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00078)

<a id="source-2e4b49eda52e28"></a> `InstructionShape = GemmShape<1, 1, 1>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00079](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00079)

<a id="source-4925d6ea77bfff"></a> `ThreadblockShape = GemmShape<128, 128, 32>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00101](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00101)

<a id="source-6fa848974d974b"></a> `WarpShape = GemmShape<32, 64, 32>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00102](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00102)

<a id="source-b804bc4b85215c"></a> `InstructionShape = GemmShape<1, 1, 4>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00103](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00103)

<a id="source-5d6cb1788bd370"></a> `ThreadblockShape = GemmShape<128, 256, 32>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00165](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00165)

<a id="source-254f5abb3161ec"></a> `WarpShape = GemmShape<64, 64, 32>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00166](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00166)

<a id="source-62ae9a08b1c5fe"></a> `InstructionShape = GemmShape<16, 16, 4>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00167](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00167)

<a id="source-307d67e5b50206"></a> `InstructionShape = GemmShape<16, 8, 8>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00199](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00199)

<a id="source-489f57dad7fc06"></a> `ThreadblockShape = GemmShape<128, 256, 64>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00232](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00232)

<a id="source-150bc8c01c27fd"></a> `WarpShape = GemmShape<64, 64, 64>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00233](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00233)

<a id="source-7a660fe6d17445"></a> `InstructionShape = GemmShape<8, 8, 16>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00234](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00234)

<a id="source-2c9e8c799f9cac"></a> `ThreadblockShape = GemmShape<128, 256, 128>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00336](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00336)

<a id="source-4886437817fa13"></a> `WarpShape = GemmShape<64, 64, 128>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00337](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00337)

<a id="source-9dfaed3dc40d64"></a> `InstructionShape = GemmShape<8, 8, 32>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__gemm__configuration_8h_source.html，l00338](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm__configuration_8h_source.html#l00338)

<a id="source-5ad06d25df8c4e"></a> `InstructionShape = GemmShape<1, 1, 4>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma_8h_source.html，l00296](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma_8h_source.html#l00296)

<a id="source-65640dea31813d"></a> `ElementA = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma_8h_source.html，l00297](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma_8h_source.html#l00297)

<a id="source-b2f3d9094dae1e"></a> `ElementB = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma_8h_source.html，l00298](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma_8h_source.html#l00298)

<a id="source-beddcce90764fa"></a> `InstructionShape = GemmShape<1, 1, 1>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__simt_8h_source.html，l00107](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00107)

<a id="source-148b297a32e2df"></a> `LayoutA = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__simt_8h_source.html，l00109](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00109)

<a id="source-c41ae5f62e68a4"></a> `LayoutB = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__simt_8h_source.html，l00111](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00111)

<a id="source-c515a08c092394"></a> `SmemLayoutA = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__simt_8h_source.html，l00146](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00146)

<a id="source-866af325c12675"></a> `SmemLayoutB = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__simt_8h_source.html，l00147](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00147)

<a id="source-9ad5da6b18b398"></a> `LayoutA = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__simt_8h_source.html，l00265](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00265)

<a id="source-28e3efdc83b4fe"></a> `LayoutB = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__simt_8h_source.html，l00267](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00267)

<a id="source-c6f694c48adb2c"></a> `InstructionShape = GemmShape<1, 1, 4>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__simt_8h_source.html，l00750](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00750)

<a id="source-4f6b021ac44c1c"></a> `ElementA = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__simt_8h_source.html，l00751](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00751)

<a id="source-925d7bc789542a"></a> `ElementB = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__simt_8h_source.html，l00753](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__simt_8h_source.html#l00753)

<a id="source-80bf5337bfe667"></a> `LayoutA = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__sm50_8h_source.html，l00087](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm50_8h_source.html#l00087)

<a id="source-ff83ae2f986f9c"></a> `LayoutB = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__sm50_8h_source.html，l00089](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm50_8h_source.html#l00089)

<a id="source-862dda5c909cf3"></a> `SmemLayoutA = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__sm50_8h_source.html，l00119](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm50_8h_source.html#l00119)

<a id="source-3075aca77cff2a"></a> `SmemLayoutB = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__sm50_8h_source.html，l00122](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm50_8h_source.html#l00122)

<a id="source-25322a7707ead2"></a> `LayoutA = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__sm75_8h_source.html，l00089](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm75_8h_source.html#l00089)

<a id="source-7bac1e635c4255"></a> `LayoutB = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__sm75_8h_source.html，l00091](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm75_8h_source.html#l00091)

<a id="source-01e897795cd730"></a> `LayoutA = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__sm75_8h_source.html，l00225](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm75_8h_source.html#l00225)

<a id="source-d329450de28aea"></a> `LayoutB = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__mma__core__sm75_8h_source.html，l00227](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm75_8h_source.html#l00227)

<a id="source-b9c6511f6bda57"></a> `ElementAccumulator = half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__thread__map__volta__tensor__op_8h_source.html，l00077](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__thread__map__volta__tensor__op_8h_source.html#l00077)

<a id="source-d3990d86f67e80"></a> `ElementAccumulator = float`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [default__thread__map__volta__tensor__op_8h_source.html，l00158](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__thread__map__volta__tensor__op_8h_source.html#l00158)

<a id="source-8384ef361afc7f"></a> `cudaFuncSetAttribute`。功能属性挂在具体 kernel 符号上；对动态共享内存或资源限额须核 attribute 枚举。 [device_2gemm__batched_8h_source.html，l00418](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__batched_8h_source.html#l00418)

<a id="source-ddaca0607cd1fb"></a> `cudaGetLastError`。launch 返回与随后异步执行错误需分开检查；取错状态和格式化错误文字也是两种调用。 [device_2gemm__batched_8h_source.html，l00437](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__batched_8h_source.html#l00437)

<a id="source-681dbebeb19db3"></a> `LayoutC = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [device_2gemm__batched_8h_source.html，l00530](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__batched_8h_source.html#l00530)

<a id="source-d6676cfbe6860b"></a> `cudaFuncSetAttribute`。功能属性挂在具体 kernel 符号上；对动态共享内存或资源限额须核 attribute 枚举。 [device_2gemm__splitk__parallel_8h_source.html，l00345](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__splitk__parallel_8h_source.html#l00345)

<a id="source-1b2ebbe4e756c9"></a> `cudaGetLastError`。launch 返回与随后异步执行错误需分开检查；取错状态和格式化错误文字也是两种调用。 [device_2gemm__splitk__parallel_8h_source.html，l00365](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__splitk__parallel_8h_source.html#l00365)

<a id="source-e4a2d51647b59e"></a> `LayoutC = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [device_2gemm__splitk__parallel_8h_source.html，l00461](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__splitk__parallel_8h_source.html#l00461)

<a id="source-b2fbb17bba337a"></a> `cudaMalloc`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。 [device_2tensor__compare_8h_source.html，l00106](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__compare_8h_source.html#l00106)

<a id="source-5cad635c164d7c"></a> `cudaMemcpy`。该 CUDA runtime 调用提交数据拷贝；direction、bytes/pitch 和 stream 由调用实参决定。 [device_2tensor__compare_8h_source.html，l00110](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__compare_8h_source.html#l00110)

<a id="source-7c7d38c07f2c38"></a> `cudaOccupancyMaxPotentialBlockSize`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。 [device_2tensor__compare_8h_source.html，l00122](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__compare_8h_source.html#l00122)

<a id="source-6360fd85e48516"></a> `cudaFree`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。 [device_2tensor__compare_8h_source.html，l00147](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__compare_8h_source.html#l00147)

<a id="source-38da171c197f03"></a> `cudaOccupancyMaxPotentialBlockSize`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。 [device_2tensor__foreach_8h_source.html，l00047](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__foreach_8h_source.html#l00047)

<a id="source-44b38954eeee7b"></a> `__syncthreads`。参与 CTA 的线程在此会合并建立块内可见性；分支必须满足一致参与。 [device__dump_8h_source.html，l00061](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device__dump_8h_source.html#l00061)

<a id="source-8e4647941118b5"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [direct__epilogue__tensor__op_8h_source.html，l00078](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/direct__epilogue__tensor__op_8h_source.html#l00078)

<a id="source-79218d43d9c41d"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [epilogue_2threadblock_2predicated__tile__iterator_8h_source.html，l00072](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_2threadblock_2predicated__tile__iterator_8h_source.html#l00072)

<a id="source-7e70a8316e7c00"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [epilogue_8h_source.html，l00104](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_8h_source.html#l00104)

<a id="source-dea4a72f4325a5"></a> `__syncthreads`。参与 CTA 的线程在此会合并建立块内可见性；分支必须满足一致参与。 [epilogue_8h_source.html，l00209](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_8h_source.html#l00209)

<a id="source-62aff1398821cb"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [epilogue__base_8h_source.html，l00078](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue__base_8h_source.html#l00078)

<a id="source-60ef6f8a31bb6c"></a> `__syncthreads`。参与 CTA 的线程在此会合并建立块内可见性；分支必须满足一致参与。 [epilogue__base_8h_source.html，l00163](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue__base_8h_source.html#l00163)

<a id="source-5e57ba66aa814f"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [fragment__iterator__tensor__op_8h_source.html，l00079](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/fragment__iterator__tensor__op_8h_source.html#l00079)

<a id="source-2e8aad10030be4"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [fragment__iterator__wmma__tensor__op_8h_source.html，l00081](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/fragment__iterator__wmma__tensor__op_8h_source.html#l00081)

<a id="source-d9c7487a610ee6"></a> `GemmShape = gemm::GemmShape<1,1,2>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm60_8h_source.html，l00819](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00819)

<a id="source-ffe64d02a73a2d"></a> `ElementA = half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm60_8h_source.html，l00960](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00960)

<a id="source-a1947eba36bd09"></a> `ElementB = half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm60_8h_source.html，l00963](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00963)

<a id="source-b0864f92679757"></a> `ElementC = half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm60_8h_source.html，l00966](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l00966)

<a id="source-ec47e11010fd1c"></a> `LayoutC = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm60_8h_source.html，l01071](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm60_8h_source.html#l01071)

<a id="source-df44727be58897"></a> `ElementA = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm61_8h_source.html，l00067](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm61_8h_source.html#l00067)

<a id="source-1c3066475ba927"></a> `LayoutA = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm61_8h_source.html，l00070](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm61_8h_source.html#l00070)

<a id="source-1a5c411f9f3c7f"></a> `ElementB = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm61_8h_source.html，l00073](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm61_8h_source.html#l00073)

<a id="source-64757b33f60f4e"></a> `LayoutB = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm61_8h_source.html，l00076](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm61_8h_source.html#l00076)

<a id="source-c48656945293f9"></a> `ElementC = int32_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm61_8h_source.html，l00079](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm61_8h_source.html#l00079)

<a id="source-8ed6ae213c2ec6"></a> `LayoutA = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm61_8h_source.html，l00183](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm61_8h_source.html#l00183)

<a id="source-43d21609cb9d4a"></a> `LayoutB = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [gemm_2thread_2mma__sm61_8h_source.html，l00189](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm_2thread_2mma__sm61_8h_source.html#l00189)

<a id="source-c2b93a00797a7e"></a> `__shfl_sync`。warp shuffle 的 src、delta 或 XOR mask 决定取值 lane，参与掩码约束本次交换。 [gemm__pipelined_8h_source.html，l00106](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/gemm__pipelined_8h_source.html#l00106)

<a id="source-324963aa972aa6"></a> `__float2half_rn`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。 [half_8h_source.html，l00156](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/half_8h_source.html#l00156)

[返回归档 Doxygen 中的历史类型与约束（1）专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
