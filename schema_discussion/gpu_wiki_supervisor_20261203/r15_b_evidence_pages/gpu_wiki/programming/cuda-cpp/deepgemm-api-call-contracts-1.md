# deepgemm · 按真实参数检查库调用（1）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-07e4517461b0e"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulAlgoGetHeuristic(handle, desc, layout_a, layout_b, layout_d, layout_d, pref, 1, &heuristic, &num_heuristic_results)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L75)

<a id="api-76fc3def52439"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulDescCreate(&desc, compute_type, scale_type)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L43)

<a id="api-0a6b74127ad67"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulDescDestroy(desc)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L98)

<a id="api-711f607437522"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulDescSetAttribute(desc, CUBLASLT_MATMUL_DESC_FAST_ACCUM, &fp8_fast_accumulate, sizeof(fp8_fast_accumulate))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L56)

<a id="api-e2cc232b492ae"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulDescSetAttribute(desc, CUBLASLT_MATMUL_DESC_SCALE_TYPE, &scale_type, sizeof(scale_type))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L46)

<a id="api-c07604258a2f7"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulDescSetAttribute(desc, CUBLASLT_MATMUL_DESC_SM_COUNT_TARGET, &math_sms, sizeof(math_sms))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L50)

<a id="api-97af41f7a92c9"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulDescSetAttribute(desc, CUBLASLT_MATMUL_DESC_TRANSA, &trans_a, sizeof(trans_a))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L44)

<a id="api-47d85c0c30994"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulDescSetAttribute(desc, CUBLASLT_MATMUL_DESC_TRANSB, &trans_b, sizeof(trans_b))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L45)

<a id="api-9abf3bada54f1"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulPreferenceCreate(&pref)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L70)

<a id="api-4ae6eb20ead24"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulPreferenceDestroy(pref)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L94)

<a id="api-e030b5f44c040"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulPreferenceSetAttribute(pref, CUBLASLT_MATMUL_PREF_MAX_WORKSPACE_BYTES, &workspace_bytes, sizeof(workspace_bytes))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L71)

<a id="api-942502ed06b5d"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatmulPreferenceSetAttribute(pref, CUBLASLT_MATMUL_PREF_REDUCTION_SCHEME_MASK, &reduction_scheme_mask, sizeof(reduction_scheme_mask))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L73)

<a id="api-48410aeb026ef"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatrixLayoutDestroy(layout_a)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L95)

<a id="api-e594d21ec38c7"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatrixLayoutDestroy(layout_b)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L96)

<a id="api-a6cefebdca7e0"></a> **`DG_CUBLASLT_CHECK`**（`::call_cublaslt_api`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatrixLayoutDestroy(layout_d)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L97)

<a id="api-53464019e4602"></a> **`DG_CUBLASLT_CHECK`**（`::get_cublaslt_layout`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatrixLayoutCreate(&layout, type, rows, cols, ld)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L18)

<a id="api-5fd4ab97e5309"></a> **`DG_CUBLASLT_CHECK`**（`::get_cublaslt_layout`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatrixLayoutSetAttribute(layout, CUBLASLT_MATRIX_LAYOUT_BATCH_COUNT, &batch_count.value(), sizeof(batch_count.value()))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L23)

<a id="api-0d86e168a60a3"></a> **`DG_CUBLASLT_CHECK`**（`::get_cublaslt_layout`）。核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时。实参 `cublasLtMatrixLayoutSetAttribute(layout, CUBLASLT_MATRIX_LAYOUT_STRIDED_BATCH_OFFSET, &batch_offset_int64, sizeof(batch_offset_int64))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L24)

<a id="api-f9d468a633f74"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `activation == "swiglu"`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L272)

<a id="api-c6f2dcf40af35"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `activation_clamp >= 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L277)

<a id="api-a8dbded6b97d1"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `cumulative_local_expert_recv_stats->is_contiguous()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L297)

<a id="api-6692e165055ef"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `cumulative_local_expert_recv_stats->numel() == num_experts_per_rank`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L296)

<a id="api-d89f61cba80d5"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `cumulative_local_expert_recv_stats->scalar_type() == torch::kInt`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L295)

<a id="api-507d83bc18375"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `get_major_type_ab(l1_weights) == cute::UMMA::Major::K`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L280)

<a id="api-9b614d13cece7"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `get_major_type_ab(l2_weights) == cute::UMMA::Major::K`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L281)

<a id="api-703e344cdbc24"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `hidden == hidden_`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L289)

<a id="api-4d76c1053c646"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `intermediate_hidden_2 == 2 * intermediate_hidden`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L290)

<a id="api-b6e7a8bd36bb7"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `l1_weights.is_contiguous() and l2_weights.is_contiguous()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L291)

<a id="api-b1bcef8c7d06d"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `l1_weights.scalar_type() == torch::kBFloat16`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L285)

<a id="api-ba48ee527118b"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `l2_weights.scalar_type() == torch::kBFloat16`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L286)

<a id="api-98d8b71706b5b"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_experts == num_experts_`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L309)

<a id="api-dfe988f5131ca"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_experts_per_rank == num_experts_per_rank_`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L288)

<a id="api-058e786d485ad"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_tokens <= num_max_tokens_per_rank`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L287)

<a id="api-1f93606af147b"></a> **`DG_HOST_ASSERT`**（`::bf16_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sym_buffer.nbytes() >= static_cast<size_t>(num_required_bytes)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L308)

<a id="api-ec33561962ee7"></a> **`DG_HOST_ASSERT`**（`::call_cublaslt_api`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_heuristic_results == 1 and "Unable to find any algorithm for the GEMM"`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L77)

<a id="api-3c94367604335"></a> **`DG_HOST_ASSERT`**（`::check_ab_fp8_fp4`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `ab.scalar_type() == kPackedFP4 and arch_major == 10`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L48)

<a id="api-66e371bafaa42"></a> **`DG_HOST_ASSERT`**（`::check_grouped_ab_fp8_fp4`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `ab.scalar_type() == kPackedFP4 and arch_major == 10`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L57)

<a id="api-05f0bc7ce602f"></a> **`DG_HOST_ASSERT`**（`::check_major_type_cd`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `t.stride(-1) == 1`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L29)

<a id="api-2753a2bd1eea4"></a> **`DG_HOST_ASSERT`**（`::check_sf_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `(sf.stride(-1) == 1 and sf.stride(-2) == sf.size(-1)) or (sf.stride(-1) == sf.size(-2) and sf.stride(-2) == 1)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L113)

<a id="api-280fb736a8347"></a> **`DG_HOST_ASSERT`**（`::check_sf_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sf.dim() == static_cast<int>(num_groups.has_value()) + 2`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L94)

<a id="api-4d34a96d8197d"></a> **`DG_HOST_ASSERT`**（`::check_sf_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sf.scalar_type() == type_check.value()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L89)

<a id="api-71e1131b51aaf"></a> **`DG_HOST_ASSERT`**（`::check_sf_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sf.size(-1) == ceil_div(k, gran_k * (sf_dtype == torch::kFloat ? 1 : 4))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L98)

<a id="api-5d4c2c5d32fbb"></a> **`DG_HOST_ASSERT`**（`::check_sf_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sf.size(-2) == ceil_div(mn, gran_mn)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L97)

<a id="api-a26381106e842"></a> **`DG_HOST_ASSERT`**（`::check_sf_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sf.size(-3) == num_groups.value()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L96)

<a id="api-88761fc747401"></a> **`DG_HOST_ASSERT`**（`::check_sf_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sf.stride(-1) == get_tma_aligned_size(mn, sf.element_size())`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L106)

<a id="api-0262daf38a15c"></a> **`DG_HOST_ASSERT`**（`::check_sf_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sf.stride(-2) == 1 or mn == 1`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L105)

<a id="api-e1d357578fd3a"></a> **`DG_HOST_ASSERT`**（`::check_sf_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sf.stride(-3) == sf.size(-2) * sf.size(-1)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L112)

<a id="api-34fe79e157a2f"></a> **`DG_HOST_ASSERT`**（`::check_sf_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sf.stride(-3) == sf.stride(-1) * sf.size(-1)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L103)

<a id="api-c033b1334f42d"></a> **`DG_HOST_ASSERT`**（`::check_sf_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sf_dtype == torch::kFloat or sf_dtype == torch::kInt`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L93)

<a id="api-ce2dc9ec5a55a"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `activation == "swiglu"`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L183)

<a id="api-cb02a0a1efea7"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `activation_clamp >= 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L188)

<a id="api-f76ecfb5c9753"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `cumulative_local_expert_recv_stats->is_contiguous()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L215)

<a id="api-e40ba53555652"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `cumulative_local_expert_recv_stats->numel() == num_experts_per_rank`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L214)

<a id="api-82467ed6544d7"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `cumulative_local_expert_recv_stats->scalar_type() == torch::kInt`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L213)

<a id="api-4ad89e7fc962f"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `get_major_type_ab(l1_weights) == cute::UMMA::Major::K`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L191)

<a id="api-14d7e001e0f0b"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `get_major_type_ab(l2_weights) == cute::UMMA::Major::K`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L192)

<a id="api-ab67d496a0e8c"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `hidden == hidden_`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L200)

<a id="api-6f5498545a07a"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `intermediate_hidden_2 == 2 * intermediate_hidden`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L201)

<a id="api-1272083e03fbd"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `l1_weights.is_contiguous() and l2_weights.is_contiguous()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L202)

<a id="api-98d3fd6586f5c"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_experts == num_experts_`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L227)

<a id="api-6bd5ebe497e56"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_experts_per_rank == num_experts_per_rank_`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L199)

<a id="api-63afbe74cb839"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_tokens <= num_max_tokens_per_rank`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L198)

<a id="api-93c41d9f80460"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `rm == 1 and rn == 1 and rk == 32`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L182)

<a id="api-b243c3d309238"></a> **`DG_HOST_ASSERT`**（`::fp8_fp4_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sym_buffer.nbytes() >= static_cast<size_t>(num_required_bytes)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L226)

<a id="api-2fcb0caae1d3a"></a> **`DG_HOST_ASSERT`**（`::get_cublaslt_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `batch_offset.has_value()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L20)

<a id="api-0c3d24e9cf3f5"></a> **`DG_HOST_ASSERT`**（`::get_default_recipe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sfa_dtype == torch::kFloat and sfb_dtype == torch::kFloat`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L68)

<a id="api-ba5eecbdaa481"></a> **`DG_HOST_ASSERT`**（`::get_default_recipe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sfb_dtype == torch::kFloat or sfb_dtype == torch::kInt`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L71)

<a id="api-451ddd789fd44"></a> **`DG_HOST_ASSERT`**（`::get_shape`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `t.dim() == N`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L39)

<a id="api-fbc17e130c963"></a> **`DG_HOST_ASSERT`**（`::get_symm_buffer_size_for_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `activation == "swiglu"`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L38)

<a id="api-4e7cb939165dc"></a> **`DG_HOST_ASSERT`**（`::get_symm_buffer_size_for_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `hidden % 128 == 0 and intermediate_hidden % 128 == 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L115)

<a id="api-228a5581b8266"></a> **`DG_HOST_ASSERT`**（`::get_symm_buffer_size_for_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_experts % num_ranks == 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L37)

<a id="api-c86edd1cf7d91"></a> **`DG_HOST_ASSERT`**（`::get_symm_buffer_size_for_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_min_ring_tokens <= num_ring_tokens and num_ring_tokens <= num_max_ring_tokens`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L45)

<a id="api-1eaaf293560f1"></a> **`DG_HOST_ASSERT`**（`::get_symm_buffer_size_for_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_ring_tokens % layout::kLCMCandidateBlockM == 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L44)

<a id="api-8428cadb487f5"></a> **`DG_HOST_ASSERT`**（`::get_symm_buffer_size_for_mega_moe`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_sf_ring_tokens % 4 == 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L116)

<a id="api-d0cdbe363f8e4"></a> **`DG_HOST_ASSERT`**（`::major_check`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `dim == 2 or dim == 3`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L15)

<a id="api-d4758e0fd9919"></a> **`DG_HOST_ASSERT`**（`::major_check`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `t.stride(-2) == 1 or t.stride(-1) == 1`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L18)

<a id="api-74aed4770b456"></a> **`DG_HOST_ASSERT`**（`::major_check`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `t.stride(0) == t.size(-2) * t.size(-1)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/utils/layout.hpp#L17)

<a id="api-1bccf8be5c913"></a> **`DG_HOST_ASSERT`**（`::sm100_bf16_k_grouped_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `major_a == cute::UMMA::Major::MN and major_b == cute::UMMA::Major::MN`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L266)

<a id="api-178b4db30f1b8"></a> **`DG_HOST_ASSERT`**（`::sm100_m_grouped_bf16_gemm_contiguous`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `use_psum_layout`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L148)

<a id="api-1d91eea8bb23d"></a> **`DG_HOST_ASSERT`**（`::sm90_fp8_gemm_1d1d`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `c.has_value() and d.scalar_type() == torch::kFloat`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L85)

<a id="api-77f513736b067"></a> **`DG_HOST_ASSERT`**（`::sm90_fp8_gemm_1d1d`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `config.storage_config.swizzle_a_mode == config.layout.block_k`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L102)

<a id="api-545446a374b99"></a> **`DG_HOST_ASSERT`**（`::sm90_fp8_gemm_1d1d`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `config.storage_config.swizzle_b_mode == config.layout.block_k`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L103)

<a id="api-89914017f69c5"></a> **`DG_HOST_ASSERT`**（`::sm90_fp8_gemm_1d1d`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `major_a == cute::UMMA::Major::K and major_b == cute::UMMA::Major::K`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L86)

<a id="api-e31ca2021e33f"></a> **`DG_HOST_ASSERT`**（`::sm90_k_grouped_fp8_gemm_1d1d`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `c.has_value() and d.scalar_type() == torch::kFloat`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L155)

<a id="api-5a37f7ca615db"></a> **`DG_HOST_ASSERT`**（`::sm90_k_grouped_fp8_gemm_1d1d`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `config.storage_config.swizzle_a_mode == config.layout.block_k`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L185)

<a id="api-0e873472a298b"></a> **`DG_HOST_ASSERT`**（`::sm90_k_grouped_fp8_gemm_1d1d`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `config.storage_config.swizzle_b_mode == config.layout.block_k`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L186)

<a id="api-f5fc5588a859b"></a> **`DG_HOST_ASSERT`**（`::sm90_k_grouped_fp8_gemm_1d1d`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `ks_cpu[i] % 128 == 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L166)

<a id="api-a8f3e5695982a"></a> **`DG_HOST_ASSERT`**（`::sm90_k_grouped_fp8_gemm_1d1d`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `major_a == cute::UMMA::Major::K and major_b == cute::UMMA::Major::K`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L156)

<a id="api-bb6f08abedeed"></a> **`DG_HOST_ASSERT`**（`::tf32_hc_prenorm_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `a.scalar_type() == torch::kBFloat16`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/hyperconnection.hpp#L40)

<a id="api-e67b2c52c2dd9"></a> **`DG_HOST_ASSERT`**（`::tf32_hc_prenorm_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `b.scalar_type() == torch::kFloat`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/hyperconnection.hpp#L41)

<a id="api-fc99b8b3965c1"></a> **`DG_HOST_ASSERT`**（`::tf32_hc_prenorm_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `d.scalar_type() == torch::kFloat`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/hyperconnection.hpp#L42)

<a id="api-b09603e4a27df"></a> **`DG_HOST_ASSERT`**（`::tf32_hc_prenorm_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `get_major_type_ab(a) == cute::UMMA::Major::K`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/hyperconnection.hpp#L19)

<a id="api-06f08ce409c28"></a> **`DG_HOST_ASSERT`**（`::tf32_hc_prenorm_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `get_major_type_ab(b) == cute::UMMA::Major::K`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/hyperconnection.hpp#L20)

<a id="api-6c1369352b443"></a> **`DG_HOST_ASSERT`**（`::tf32_hc_prenorm_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `m == m_ and m == m__ and n == n_ and k == k_`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/hyperconnection.hpp#L33)

<a id="api-0e6c255df580c"></a> **`DG_HOST_ASSERT`**（`::tf32_hc_prenorm_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `m == m_ and m == m__ and n == n_ and k == k_`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/hyperconnection.hpp#L37)

<a id="api-ef6aa56db0bec"></a> **`DG_HOST_ASSERT`**（`::tf32_hc_prenorm_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `n > 0 and k > 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/hyperconnection.hpp#L39)

<a id="api-1c30e6a44012e"></a> **`DG_HOST_ASSERT`**（`::tf32_hc_prenorm_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_splits.value() == num_splits_ and num_splits.value() == num_splits__ and num_splits.value() >= 1`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/hyperconnection.hpp#L32)

<a id="api-8302f386ea762"></a> **`DG_HOST_ASSERT`**（`::tf32_hc_prenorm_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sqr_sum.is_contiguous()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/hyperconnection.hpp#L24)

<a id="api-18f097cd15700"></a> **`DG_HOST_ASSERT`**（`::tf32_hc_prenorm_gemm`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sqr_sum.scalar_type() == torch::kFloat`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/hyperconnection.hpp#L43)

<a id="api-69ba56f6bd9e8"></a> **`DG_HOST_ASSERT`**（`::transform_k_grouped_sf_into_required_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `gran_k == 32 or gran_k == 128`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/layout.hpp#L102)

<a id="api-6ac2c82fa5218"></a> **`DG_HOST_ASSERT`**（`::transform_k_grouped_sf_into_required_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `k_alignment % 32 == 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/layout.hpp#L103)

<a id="api-8efdfe3fff71d"></a> **`DG_HOST_ASSERT`**（`::transform_k_grouped_sf_into_required_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `sf.dim() == 2`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/layout.hpp#L98)

<a id="api-fdedf862d7c1c"></a> **`DG_HOST_ASSERT`**（`::transform_k_grouped_sf_into_required_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `std::get<0>(recipe) == 1 and std::get<1>(recipe) == 1`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/layout.hpp#L99)

<a id="api-1fa981a6c6cb8"></a> **`DG_HOST_ASSERT`**（`::transform_sf_into_required_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `is_sfa.has_value()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/layout.hpp#L27)

<a id="api-911926f02fb75"></a> **`DG_HOST_ASSERT`**（`::transform_sf_into_required_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `not disable_ue8m0_cast`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/layout.hpp#L50)

[返回deepgemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
