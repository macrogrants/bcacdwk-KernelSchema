# SM90 collective · 复合类型与条件选择（3）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-a1636c18b625865"></a> `sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input`。（（（`IsATransformed` 必须为真）且（`sizeof(ElementB)` 取值等于 `2`））或（（排除以下情形（`IsATransformed` 必须为真））且（`sizeof(ElementA)` 取值等于 `2`）））或（（（（编译期类型判定 `is_k_major` 必须对 `StrideA` 成立）或（`StrideA` 必须满足布局类型条件））或（`InternalStrideA` 必须满足布局类型条件））且（（（编译期类型判定 `is_k_major` 必须对 `StrideB` 成立）或（`StrideB` 必须满足布局类型条件））或（`InternalStrideB` 必须满足布局类型条件）））。 [原特化第 151 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L151)

<a id="pred-2f1f4b64dd27dd6"></a> `sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input`。（（（`IsATransformed` 必须为真）且（`sizeof(ElementB)` 取值等于 `2`））或（（排除以下情形（`IsATransformed` 必须为真））且（`sizeof(ElementA)` 取值等于 `2`）））或（（（（编译期类型判定 `is_k_major` 必须对 `StrideA` 成立）或（`StrideA` 必须满足布局类型条件））或（`InternalStrideA` 必须满足布局类型条件））且（（（编译期类型判定 `is_k_major` 必须对 `StrideB` 成立）或（`StrideB` 必须满足布局类型条件））或（`InternalStrideB` 必须满足布局类型条件）））。 [原特化第 145 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L145)

<a id="pred-ca02f02c8fda786"></a> `sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input`。（（（`IsATransformed` 必须为真）且（`sizeof(ElementB)` 取值等于 `2`））或（（排除以下情形（`IsATransformed` 必须为真））且（`sizeof(ElementA)` 取值等于 `2`）））或（（（（编译期类型判定 `is_k_major` 必须对 `StrideA` 成立）或（`StrideA` 必须满足布局类型条件））或（`InternalStrideA` 必须满足布局类型条件））且（（（编译期类型判定 `is_k_major` 必须对 `StrideB` 成立）或（`StrideB` 必须满足布局类型条件））或（`InternalStrideB` 必须满足布局类型条件）））。 [原特化第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L145)

<a id="pred-e82444a3673433f"></a> `sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_`。（（（`IsATransformed` 必须为真）且（`sizeof(ElementB)` 取值等于 `2`））或（（排除以下情形（`IsATransformed` 必须为真））且（`sizeof(ElementA)` 取值等于 `2`）））或（（（（编译期类型判定 `is_k_major` 必须对 `StrideA` 成立）或（`StrideA` 必须满足布局类型条件））或（`InternalStrideA` 必须满足布局类型条件））且（（（编译期类型判定 `is_k_major` 必须对 `StrideB` 成立）或（`StrideB` 必须满足布局类型条件））或（`InternalStrideB` 必须满足布局类型条件）））。 [原特化第 113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L113)

<a id="pred-88c78abd7561b5c"></a> `sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input`。（（（`IsATransformed` 必须为真）且（`sizeof(ElementB)` 取值等于 `2`））或（（排除以下情形（`IsATransformed` 必须为真））且（`sizeof(ElementA)` 取值等于 `2`）））或（（（（编译期类型判定 `is_k_major` 必须对 `StrideA` 成立）或（`StrideA` 必须满足布局类型条件））或（`InternalStrideA` 必须满足布局类型条件））且（（（编译期类型判定 `is_k_major` 必须对 `StrideB` 成立）或（`StrideB` 必须满足布局类型条件））或（`InternalStrideB` 必须满足布局类型条件）））。 [原特化第 145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L145)

<a id="pred-b198f8e2cfbe68c"></a> `::broadcast_row0_operandA_bf16_layout`。编译期类型判定 `is_tensor` 必须对 `remove_cvref_t<FragA>` 成立。 [原特化第 414 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L414)

<a id="pred-731d8dcdf6e4d11"></a> `::broadcast_row0_operandA_bf16_layout`。编译期类型判定 `is_tensor` 必须对 `remove_cvref_t<FragAFirst>` 成立。 [原特化第 415 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L415)

<a id="pred-67a7ad16cc88ed6"></a> `::broadcast_row0_operandA_to_operandB_bf16_layout`。编译期类型判定 `is_tensor` 必须对 `remove_cvref_t<FragA>` 成立。 [原特化第 365 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L365)

<a id="pred-4a9a5d8e86742c3"></a> `::broadcast_row0_operandA_to_operandB_bf16_layout`。编译期类型判定 `is_tensor` 必须对 `remove_cvref_t<FragB>` 成立。 [原特化第 366 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L366)

<a id="pred-c909099258f0df0"></a> `::convert_bf16_to_tf32_operandA_layout`。编译期类型判定 `is_tensor` 必须对 `remove_cvref_t<FragA>` 成立。 [原特化第 226 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L226)

<a id="pred-06a99d20782c978"></a> `::convert_bf16_to_tf32_operandB_layout`。编译期类型判定 `is_tensor` 必须对 `remove_cvref_t<FragB>` 成立。 [原特化第 304 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L304)

<a id="pred-9d290ae581df445"></a> `::extract_broadcast_operandA_to_operandB_bf16_layout`。编译期类型判定 `is_tensor` 必须对 `remove_cvref_t<FragA>` 成立。 [原特化第 461 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L461)

<a id="pred-d0b382390da54dd"></a> `::extract_broadcast_operandA_to_operandB_bf16_layout`。编译期类型判定 `is_tensor` 必须对 `remove_cvref_t<FragB>` 成立。 [原特化第 462 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L462)

<a id="pred-174363aadf1340c"></a> `UniversalTranspositionOperandB::operator()`。（`NumMathWarpGroup` 取值等于 `1`）或（（排除以下情形（编译期类型判定 `use_universal_transposition` 必须对 `SmemLayoutAtomB, ElementB` 成立））且（`NumMathWarpGroup` 取值等于 `2`））。 [原特化第 172 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L172)

<a id="pred-bc4616518c749c7"></a> `UniversalTranspositionOperandB::operator()`。（`NumMathWarpGroup` 取值等于 `1`）或（（排除以下情形（编译期类型判定 `use_universal_transposition` 必须对 `SmemLayoutAtomB, ElementB` 成立））且（`NumMathWarpGroup` 取值等于 `2`））。 [原特化第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L172)

<a id="pred-f290e7dacc67d83"></a> `UniversalTranspositionOperandB::operator()`。（`NumMathWarpGroup` 取值等于 `1`）或（（排除以下情形（编译期类型判定 `use_universal_transposition` 必须对 `SmemLayoutAtomB, ElementB` 成立））且（`NumMathWarpGroup` 取值等于 `2`））。 [原特化第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L172)

<a id="pred-dd6be15a37b4c81"></a> `UniversalTranspositionOperandB::operator()`。（`NumMathWarpGroup` 取值等于 `1`）或（（排除以下情形（编译期类型判定 `use_universal_transposition` 必须对 `SmemLayoutAtomB, ElementB` 成立））且（`NumMathWarpGroup` 取值等于 `2`））。 [原特化第 172 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L172)

<a id="pred-0c6736aa9e88055"></a> `UniversalTranspositionOperandB::operator()`。（`NumMathWarpGroup` 取值等于 `1`）或（（排除以下情形（编译期类型判定 `use_universal_transposition` 必须对 `SmemLayoutAtomB, ElementB` 成立））且（`NumMathWarpGroup` 取值等于 `2`））。 [原特化第 172 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L172)

[返回SM90 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-767a0c528)
