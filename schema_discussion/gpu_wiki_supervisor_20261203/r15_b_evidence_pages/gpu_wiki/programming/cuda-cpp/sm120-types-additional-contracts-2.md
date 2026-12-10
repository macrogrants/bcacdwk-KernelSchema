# SM120 · 被选中的实际类型（2）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-6ba0405aa077f42"></a> `SMTypeAdapter`。模板 `GemmStreamK` 选择 `GemmUniversalAdapter`；实例参数依此版声明顺序为 `GemmKernelStreamK`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L278)

<a id="contract-1839c5e103b3f21"></a> `gemm`。类型 `ScaleConfig` 由 `ScaleMajorK` 选择。条件为真用 `cutlass::detail::Sm120BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, UMMA::Major::K, UMMA::Major::K>`，为假用 `cutlass::detail::Sm120BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, UMMA::Major::MN, UMMA::Major::MN>`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L78)

<a id="contract-420842d50f38939"></a> `group_gemm`。类型 `ScaleConfig` 由 `ScaleMajorK` 选择。条件为真用 `cutlass::detail::Sm120BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, UMMA::Major::K, UMMA::Major::K>`，为假用 `cutlass::detail::Sm120BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, UMMA::Major::MN, UMMA::Major::MN>`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm120.cuh#L129)

<a id="contract-59e696b7e65abdd"></a> `index_t`。`index_t` 绑定 `int64_t`。整数下标的可表示范围取决于该位宽与有无符号。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/params.h#L26)

[返回SM120 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
