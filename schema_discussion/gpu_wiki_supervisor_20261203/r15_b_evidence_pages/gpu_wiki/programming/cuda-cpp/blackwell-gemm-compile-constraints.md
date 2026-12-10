# BLACKWELL gemm · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## 81_blackwell_grouped_gemm_blockwise · `if defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`

<a id="gate-76f95a85ed4961ea"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFA`、`LayoutSFA` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L143)

<a id="gate-5815a2fb179e2df0"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFA`、`LayoutSFA` 必须满足“类型相同”。 [cutlass@f3fde583 第 143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L143)

<a id="gate-752194767273cd0b"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFB`、`LayoutSFB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L144)

<a id="gate-eec85cab14648641"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFB`、`LayoutSFB` 必须满足“类型相同”。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L144)

## 81_blackwell_grouped_gemm_groupwise · `if defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`

<a id="gate-1cc6c0a7204d1956"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFA`、`LayoutSFA` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L150)

<a id="gate-c1cc53bc6cd78de3"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFA`、`LayoutSFA` 必须满足“类型相同”。 [cutlass@f3fde583 第 150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L150)

<a id="gate-2afff771c38613c8"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFB`、`LayoutSFB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L151)

<a id="gate-d078ba4ebf9e004f"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFB`、`LayoutSFB` 必须满足“类型相同”。 [cutlass@f3fde583 第 151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L151)

## 87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise · `if defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`

<a id="gate-5cf1812a0fd30fe1"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFA`、`LayoutSFA` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L165)

<a id="gate-0a67ae47018916b7"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFA`、`LayoutSFA` 必须满足“类型相同”。 [cutlass@f3fde583 第 165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L165)

<a id="gate-59eabda78d08fe71"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFB`、`LayoutSFB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L166)

<a id="gate-f44d8a02be7b702b"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)` 生效时，`typename Gemm::GemmKernel::CollectiveMainloop::InternalLayoutSFB`、`LayoutSFB` 必须满足“类型相同”。 [cutlass@f3fde583 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L166)

## pipeline_mla · `PipelineTmaAsyncMla`

<a id="gate-1da3dba8fc6f68c5"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/common/pipeline_mla.hpp#L141)

<a id="gate-0914979337c238e2"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/common/pipeline_mla.hpp#L159)

<a id="gate-780977d0676bfebe"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 146 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/common/pipeline_mla.hpp#L146)

<a id="gate-61e61fcc28fcacb4"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 164 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/common/pipeline_mla.hpp#L164)

[返回BLACKWELL gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-077de0d4e)
