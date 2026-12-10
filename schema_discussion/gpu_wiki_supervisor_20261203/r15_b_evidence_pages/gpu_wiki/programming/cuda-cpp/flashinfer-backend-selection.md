# FlashInfer · 已知 CC 怎样选下一组 benchmark 后端

这份列表来自 0cb2bc9b 的 benchmark 文档。某栏为空时不能从这里认定 kernel 无法编译。列入备选后还需过 wrapper 的实际类型/对齐门禁，查 JIT 目标、当前 tactic 和此次执行的 kernel。

<a id="api-batchdecodewithpagedkvcachewrapper"></a>

## `BatchDecodeWithPagedKVCacheWrapper`

CC 7.5 列出 `fa2`；CC 8.0, 8.6, 8.9, 9.0, 12.0 列出 `fa2,fa2_tc,cudnn`；CC 10.0, 10.3 列出 `fa2,fa2_tc,cudnn,trtllm-gen,trtllm-native`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L503)

<a id="api-batchprefillwithpagedkvcachewrapper"></a>

## `BatchPrefillWithPagedKVCacheWrapper`

CC 7.5 在该程序的这版表中没有条目；CC 8.0, 8.6, 8.9, 12.0 列出 `fa2,cudnn,cudnn-native`；CC 9.0 列出 `fa2,fa3,cudnn,cudnn-native`；CC 10.0, 10.3 列出 `fa2,cudnn,cudnn-native,trtllm-gen,trtllm-native`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L504)

<a id="api-batchprefillwithraggedkvcachewrapper"></a>

## `BatchPrefillWithRaggedKVCacheWrapper`

CC 7.5 在该程序的这版表中没有条目；CC 8.0, 8.6, 8.9, 12.0 列出 `fa2,cudnn,cudnn-native`；CC 9.0 列出 `fa2,fa3,cudnn,cudnn-native`；CC 10.0, 10.3 列出 `fa2,cudnn,cudnn-native,cutlass,trtllm-native`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L505)

<a id="api-batchmlapagedattentionwrapper"></a>

## `BatchMLAPagedAttentionWrapper`

CC 7.5 在该程序的这版表中没有条目；CC 8.0, 8.6, 8.9, 12.0 列出 `fa2`；CC 9.0 列出 `fa2,fa3`；CC 10.0 列出 `fa2,cutlass,trtllm-native,cute-dsl`；CC 10.3 列出 `fa2,cutlass,trtllm-native`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L506)

<a id="api-gemm-fp8-nt-groupwise"></a>

## `gemm_fp8_nt_groupwise`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cutlass`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L507)

<a id="api-group-gemm-fp8-nt-groupwise"></a>

## `group_gemm_fp8_nt_groupwise`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cutlass`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L508)

<a id="api-bmm-fp8"></a>

## `bmm_fp8`

CC 7.5, 8.0, 8.6 在该程序的这版表中没有条目；CC 8.9, 9.0, 12.0 列出 `cudnn,cublas`；CC 10.0, 10.3 列出 `cudnn,cublas,cutlass`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L509)

<a id="api-mm-fp4"></a>

## `mm_fp4`

CC 7.5, 8.0, 8.6, 8.9, 9.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cudnn,trtllm,cutlass`；CC 12.0 列出 `cudnn`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L510)

<a id="api-mm-bf16"></a>

## `mm_bf16`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cudnn,cutlass,tgv`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L511)

<a id="api-bmm-bf16"></a>

## `bmm_bf16`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cudnn,cutlass`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L512)

<a id="api-trtllm-fp4-block-scale-moe"></a>

## `trtllm_fp4_block_scale_moe`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `trtllm`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L513)

<a id="api-trtllm-fp8-block-scale-moe"></a>

## `trtllm_fp8_block_scale_moe`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `trtllm`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L514)

<a id="api-trtllm-fp8-per-tensor-scale-moe"></a>

## `trtllm_fp8_per_tensor_scale_moe`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `trtllm`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L515)

<a id="api-cutlass-fused-moe"></a>

## `cutlass_fused_moe`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cutlass`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L516)

<a id="api-moe-a2a-dispatch-combine"></a>

## `moe_a2a_dispatch_combine`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `moe_a2a`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L517)

<a id="api-allreduce-fusion"></a>

## `allreduce_fusion`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `allreduce`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L518)

<a id="api-rmsnorm"></a>

## `rmsnorm`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cute-dsl`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L519)

<a id="api-fused-add-rmsnorm"></a>

## `fused_add_rmsnorm`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cute-dsl`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L520)

<a id="api-gemma-rmsnorm"></a>

## `gemma_rmsnorm`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cute-dsl`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L521)

<a id="api-gemma-fused-add-rmsnorm"></a>

## `gemma_fused_add_rmsnorm`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cute-dsl`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L522)

<a id="api-rmsnorm-quant"></a>

## `rmsnorm_quant`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cute-dsl`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L523)

<a id="api-fused-add-rmsnorm-quant"></a>

## `fused_add_rmsnorm_quant`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cute-dsl`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L524)

<a id="api-rmsnorm-fp4quant"></a>

## `rmsnorm_fp4quant`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cute-dsl`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L525)

<a id="api-add-rmsnorm-fp4quant"></a>

## `add_rmsnorm_fp4quant`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cute-dsl`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L526)

<a id="api-mxfp8-quantize"></a>

## `mxfp8_quantize`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L527)

<a id="api-mxfp4-quantize"></a>

## `mxfp4_quantize`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L528)

<a id="api-nvfp4-quantize"></a>

## `nvfp4_quantize`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L529)

<a id="api-nvfp4-batched-quantize"></a>

## `nvfp4_batched_quantize`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 在该程序的这版表中没有条目；CC 10.0, 10.3 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L530)

<a id="api-softmax"></a>

## `softmax`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L531)

<a id="api-sampling-from-probs"></a>

## `sampling_from_probs`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L532)

<a id="api-sampling-from-logits"></a>

## `sampling_from_logits`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L533)

<a id="api-top-k-sampling-from-probs"></a>

## `top_k_sampling_from_probs`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L534)

<a id="api-top-p-sampling-from-probs"></a>

## `top_p_sampling_from_probs`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L535)

<a id="api-top-k-top-p-sampling-from-probs"></a>

## `top_k_top_p_sampling_from_probs`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L536)

<a id="api-top-k-top-p-sampling-from-logits"></a>

## `top_k_top_p_sampling_from_logits`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L537)

<a id="api-min-p-sampling-from-probs"></a>

## `min_p_sampling_from_probs`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L538)

<a id="api-top-k-renorm-probs"></a>

## `top_k_renorm_probs`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L539)

<a id="api-top-p-renorm-probs"></a>

## `top_p_renorm_probs`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L540)

<a id="api-top-k-mask-logits"></a>

## `top_k_mask_logits`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L541)

<a id="api-chain-speculative-sampling"></a>

## `chain_speculative_sampling`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L542)

<a id="api-top-k"></a>

## `top_k`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L543)

<a id="api-top-k-page-table-transform"></a>

## `top_k_page_table_transform`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L544)

<a id="api-top-k-ragged-transform"></a>

## `top_k_ragged_transform`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L545)

<a id="api-apply-rope"></a>

## `apply_rope`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L546)

<a id="api-apply-rope-pos-ids"></a>

## `apply_rope_pos_ids`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L547)

<a id="api-apply-llama31-rope"></a>

## `apply_llama31_rope`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L548)

<a id="api-apply-llama31-rope-pos-ids"></a>

## `apply_llama31_rope_pos_ids`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L549)

<a id="api-apply-rope-with-cos-sin-cache"></a>

## `apply_rope_with_cos_sin_cache`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L550)

<a id="api-mla-rope-quantize-fp8"></a>

## `mla_rope_quantize_fp8`

CC 7.5, 8.0, 8.6 在该程序的这版表中没有条目；CC 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L551)

<a id="api-rope-quantize-fp8"></a>

## `rope_quantize_fp8`

CC 7.5, 8.0, 8.6 在该程序的这版表中没有条目；CC 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L552)

<a id="api-rope-quantize-fp8-append-paged-kv-cache"></a>

## `rope_quantize_fp8_append_paged_kv_cache`

CC 7.5, 8.0, 8.6 在该程序的这版表中没有条目；CC 8.9, 9.0, 10.0, 10.3, 12.0 列出 `cuda`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L553)

<a id="api-selective-state-update"></a>

## `selective_state_update`

CC 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 列出 `flashinfer,triton`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L554)

<a id="api-gated-delta-rule-decode"></a>

## `gated_delta_rule_decode`

CC 7.5, 8.0, 8.6, 8.9 在该程序的这版表中没有条目；CC 9.0, 10.0, 10.3 列出 `flashinfer,triton`；CC 12.0 列出 `triton`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L555)

<a id="api-gated-delta-rule-mtp"></a>

## `gated_delta_rule_mtp`

CC 7.5, 8.0, 8.6, 8.9 在该程序的这版表中没有条目；CC 9.0, 10.0, 10.3 列出 `flashinfer,triton`；CC 12.0 列出 `triton`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L556)

<a id="api-chunk-gated-delta-rule"></a>

## `chunk_gated_delta_rule`

CC 7.5, 8.0, 8.6, 8.9, 12.0 在该程序的这版表中没有条目；CC 9.0, 10.0, 10.3 列出 `flashinfer,fla`。 [作者的 routine 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L557)

[返回FlashInfer 专题](target-selection.md#flashinfer-dispatch) · [GPU Wiki 目录](../../README.md)
