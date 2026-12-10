# SM100 gemm · 操作数、布局与 tile 的绑定（42）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-1c13c08e84b54161"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f32_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `tfloat32_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f32.cu，73 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L73)

<a id="binding-ab56e9d18ed9572b"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f32_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f32.cu，51 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L51)

<a id="binding-c9983a99e9c9969d"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f32_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f32.cu，51 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L51)

<a id="binding-378167789f52ed8f"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / omma_f4_runtimedtype_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float4_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_omma.cu，73 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L73)

<a id="binding-4400adb4e81147ef"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / omma_f4_runtimedtype_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float4_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_omma.cu，73 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L73)

<a id="binding-273231a39d1df03b"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / omma_f4_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e2m1_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_omma.cu，51 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L51)

<a id="binding-c47db76ed937c6f0"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / omma_f4_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e2m1_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_omma.cu，51 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L51)

<a id="binding-113c9ccc4473a7a5"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e2m1_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_qmma.cu，73 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L73)

<a id="binding-a3bf2478077c43b3"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e2m1_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_qmma.cu，73 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L73)

<a id="binding-47d50abbeb4c36d3"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_runtimedtype_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float4_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_qmma.cu，118 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L118)

<a id="binding-b4cd2a641c2609e3"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_runtimedtype_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float4_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_qmma.cu，118 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L118)

<a id="binding-3fe7fa6167cccc24"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_runtimedtype_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float4_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_qmma.cu，95 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L95)

<a id="binding-5b71058d590779f9"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_runtimedtype_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float4_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_qmma.cu，95 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L95)

<a id="binding-155af85a16737035"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e2m1_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_qmma.cu，51 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L51)

<a id="binding-c462c0739230e659"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e2m1_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f4_qmma.cu，51 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L51)

<a id="binding-77937e752edfce74"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e2m3_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f6.cu，73 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L73)

<a id="binding-1e6b6fe45626c9ca"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e2m3_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f6.cu，73 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L73)

<a id="binding-7bd15bcd874bdc09"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_runtimedtype_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float6_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f6.cu，118 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L118)

<a id="binding-9f90fbedaa500bab"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_runtimedtype_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float6_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f6.cu，118 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L118)

<a id="binding-0220d336a535ea41"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_runtimedtype_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float6_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f6.cu，95 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L95)

<a id="binding-23709b0705c7e5fb"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_runtimedtype_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float6_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f6.cu，95 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L95)

<a id="binding-664b4724536a8aab"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e3m2_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f6.cu，51 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L51)

<a id="binding-3c15e9312030659b"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e3m2_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f6.cu，51 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L51)

<a id="binding-dce35af8b3d782fd"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e5m2_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f8.cu，73 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L73)

<a id="binding-f0aac3c8faf9b122"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e5m2_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f8.cu，73 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L73)

<a id="binding-22bdc79cb6461524"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_runtimedtype_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f8.cu，117 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L117)

<a id="binding-b175d8c439e07bb0"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_runtimedtype_n`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f8.cu，117 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L117)

<a id="binding-1b0db6ef28223f1f"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_runtimedtype_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f8.cu，95 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L95)

<a id="binding-63d2ec31cec9d823"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_runtimedtype_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `type_erased_dynamic_float8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f8.cu，95 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L95)

<a id="binding-1721e3e19ee66b9d"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e4m3_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f8.cu，51 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L51)

<a id="binding-9d818aa7c327dcbf"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_t`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `float_e4m3_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm100_sparse_gemm_compressor_f8.cu，51 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L51)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-175f8a7c1)
