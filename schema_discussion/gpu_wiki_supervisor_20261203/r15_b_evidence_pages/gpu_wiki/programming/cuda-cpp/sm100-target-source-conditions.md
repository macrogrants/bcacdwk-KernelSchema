# SM100 · 目标分支

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f63a7d6b576c5"></a> `::KernelTemplate<D_QK>::sparse_attn_fwd_kernel_devfunc`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。此处的编译或版本选择条件为 `1000, 1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L69)

<a id="rule-e41149ada9bf2"></a> `::compute_sm100_cutlass_group_gemm_args`。分支 `编译分支 FLASHINFER_GROUP_GEMM_FP8_GROUPWISE_SM100_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm100.cuh#L48)

<a id="rule-2508cab593757"></a> `::compute_sm100_cutlass_group_gemm_args`。分支 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM100_CUH_，编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L59)

<a id="rule-80008c6b95e9c"></a> `::sm100_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L40)

<a id="rule-f1a958bfc7622"></a> `::sm100_bf16_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L59)

<a id="rule-bdfafaf1e9633"></a> `::sm100_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L25)

<a id="rule-5da6eea655a81"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L41)

<a id="rule-955435feff5c3"></a> `::sm100_fp8_fp4_mega_moe_impl`。分支 `编译分支 defined(__CLION_IDE__)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L65)

<a id="rule-61236d5356304"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。此处的编译或版本选择条件为 `1000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L48)

<a id="rule-19d5e0f0d0068"></a> `::sparse_attn_fwd_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。此处的编译或版本选择条件为 `1000, 1200`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L62)

<a id="rule-bb8681ed5d539"></a> `KdaChunkFwdRecompWUKernelSm100`。分支 `编译分支 CUDA_VERSION_CHECK >= 13000`。此处的编译或版本选择条件为 `13000`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L96)

<a id="rule-493a058b52a95"></a> `Sm100FmhaFwdKernelTmaWarpspecialized::operator()`。分支 `编译分支 (__CUDACC_VER_MAJOR__ >= 12 && defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。此处的编译或版本选择条件为 `12, 900`。该条件决定源分支可见性，实际链接和设备执行需分别检查。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L180)

[返回SM100 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-d9935fe34)
