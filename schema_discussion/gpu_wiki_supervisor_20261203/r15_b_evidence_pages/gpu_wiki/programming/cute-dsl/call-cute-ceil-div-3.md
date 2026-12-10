# cute.ceil_div · 调用时的参数与作用域（3）

向上取整的商计算 tile/block 数，最后一块可能不满。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-76949f6a24e74b"></a> `MLAFP8LoaderKRole._get_k_tile_count`：`K`，`self.mma_qk_tiler[1]`。 [mla_loader_fp8.py 第 61 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L61)

<a id="args-508fc56b37c39a"></a> `MLAFP8LoaderKRole._get_k_tile_count`：`k_tile_total`，`split_kv`。 [mla_loader_fp8.py 第 62 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L62)

<a id="args-93c1db7e68df22"></a> `MLAFP8LoaderVRole._get_k_tile_count`：`K`，`self.mma_qk_tiler[1]`。 [mla_loader_fp8.py 第 339 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L339)

<a id="args-d958d1ebf07734"></a> `MLAFP8LoaderVRole._get_k_tile_count`：`k_tile_total`，`split_kv`。 [mla_loader_fp8.py 第 340 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L340)

<a id="args-40a3a80d129b8c"></a> `MLALoaderRole._get_k_tile_count`：`K`，`self.mma_qk_tiler[1]`。 [mla_loader.py 第 77 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L77)

<a id="args-d07d77efcd2241"></a> `MLALoaderRole._get_k_tile_count`：`k_tile_total`，`split_kv`。 [mla_loader.py 第 78 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L78)

<a id="args-ff2e3af25e1f68"></a> `MLAMmaFP8Role._get_k_tile_count`：`K`，`self.mma_qk_tiler[1]`。 [mla_mma_fp8.py 第 127 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L127)

<a id="args-b0c1746831f921"></a> `MLAMmaFP8Role._get_k_tile_count`：`k_tile_total`，`split_kv`。 [mla_mma_fp8.py 第 128 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L128)

<a id="args-400908e9da3697"></a> `MLAMmaRole._get_k_tile_count`：`K`，`self.mma_qk_tiler[1]`。 [mla_mma.py 第 145 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L145)

<a id="args-3f3c2e5e975b2d"></a> `MLAMmaRole._get_k_tile_count`：`k_tile_total`，`split_kv`。 [mla_mma.py 第 146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L146)

<a id="args-5ee3b763eb0864"></a> `MLAPageTableLoaderRole._get_k_tile_count`：`K`，`self.mma_qk_tiler[1]`。 [mla_pt_loader.py 第 43 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_pt_loader.py#L43)

<a id="args-0dd579dee08399"></a> `MLAPageTableLoaderRole._get_k_tile_count`：`k_tile_total`，`split_kv`。 [mla_pt_loader.py 第 44 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_pt_loader.py#L44)

<a id="args-42683e74cce0f6"></a> `MaskedScheduler._get_current_work_for_linear_idx`：`self.params.masked_m[batch_idx]`，`self.params.c_tiler[1 if cutlass.const_expr(is_swap_ab) else 0]`。 [grouped_gemm_masked_blackwell.py 第 320 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L320)

<a id="args-3bc5000f411e63"></a> `MaskedScheduler._get_current_work_for_linear_idx`：`self.params.masked_m[self._current_batch_idx]`，`self.params.c_tiler[1 if cutlass.const_expr(is_swap_ab) else 0]`。 [grouped_gemm_masked_blackwell.py 第 352 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L352)

<a id="args-07274e0b387f50"></a> `MaskedSchedulerParams.__init__`：`self.problem_shape_ntile_mnl`，`cluster_shape_mnk[:2]`，`loc=loc`，`ip=ip`。 [grouped_gemm_masked_blackwell.py 第 135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L135)

<a id="args-54d631064877f9"></a> `NVFP4QuantizeTMAKernel.kernel`：`padded_M`，`_TMA_ROW_TILE`。 [nvfp4_quantize.py 第 1143 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1143)

<a id="args-3686a3b3b59294"></a> `PackGQA.compute_ptr`：`cute.size(cRows)`，`threads_per_row`。 [pack_gqa.py 第 132 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L132)

<a id="args-49972c905efe03"></a> `QKRMSNormKernel.__call__`：`M`，`self.rows_per_block`。 [rmsnorm.py 第 502 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L502)

<a id="args-f675c05c70dccd"></a> `RMSNorm.__call__`：`mX.shape[0]`，`tiler_mn[0]`。 [rmsnorm.py 第 138 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L138)

<a id="args-36bc11efe53ecf"></a> `RMSNormBackward.kernel`：`M`，`tiler_mn[0]`。 [rmsnorm.py 第 875 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L875)

<a id="args-b9b4bf50f79154"></a> `RMSNormFP4QuantKernel.__call__`：`M`，`self.rows_per_block`。 [rmsnorm_fp4quant.py 第 297 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L297)

<a id="args-5081caeda33b42"></a> `RMSNormKernel.__call__`：`M`，`self.rows_per_block`。 [rmsnorm.py 第 226 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L226)

<a id="args-61065a9cb8723f"></a> `RMSNormQuantKernel.__call__`：`M`，`self.rows_per_block`。 [rmsnorm.py 第 779 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L779)

<a id="args-96069852a95e7b"></a> `ReductionBase._get_tiled_copy`：`self.N // vecsize`，`threads_per_row * self.cluster_n`。 [reduction_base.py 第 47 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L47)

<a id="args-8535a75370b354"></a> `RmsFinalReduce.__call__`：`mX.shape[0]`，`tiler_mn[0]`。 [rms_final_reduce.py 第 61 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L61)

<a id="args-ee4bab25630aee"></a> `RotaryKernel.__call__`：`nheads`，`self.tile_h`。 [rotary.py 第 123 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L123)

<a id="args-a6c70bbb4896a6"></a> `RotaryKernel.__call__`：`seqlen`，`tiler_mn[0]`。 [rotary.py 第 124 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L124)

<a id="args-5c5142367204b4"></a> `SingleTileLPTBwdScheduler.Params.create`：`args.num_block`，`args.cluster_shape_mn[0]`。 [tile_scheduler.py 第 685 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L685)

<a id="args-da0eae4aa25af9"></a> `SingleTileVarlenScheduler._get_num_m_blocks`：`cute.ceil_div(seqlen, params.tile_shape_mn[0])`，`params.cluster_shape_m`。 [tile_scheduler.py 第 943 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L943)

<a id="args-f3b95becfc7b37"></a> `SingleTileVarlenScheduler._get_num_m_blocks`：`seqlen`，`params.tile_shape_mn[0]`。 [tile_scheduler.py 第 624 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L624)

<a id="args-0a944f74dc2691"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`tma_tensor_sfb.shape[0][1]`，`4`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 788 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L788)

<a id="args-f6992921bf9b19"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_grid`：`m`，`cta_tile_shape_mnk[0]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2379 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2379)

<a id="args-5975207452f443"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_grid`：`n`，`cta_tile_shape_mnk[1]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2380 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2380)

<a id="args-a945f4fec7eb3f"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`tma_tensor_sfb.shape[0][1]`，`4`。 [dense_blockscaled_gemm_sm100.py 第 462 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L462)

<a id="args-6dd62f523e2c24"></a> `Sm100FmhaClcDynamicTileSchedulerParams.__init__`：`self.problem_shape_ntile_mnl`，`cluster_shape_mnk[:2]`。 [tile_scheduler.py 第 1437 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1437)

<a id="args-65d9ca3c0405ef"></a> `Sm100FusedMask.get_leading_mask_id`：`min_idx_k`，`tile_shape[0]`。 [mask.py 第 1295 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1295)

<a id="args-8f9da72bd1b876"></a> `Sm100FusedMask.get_leading_mask_id`：`min_idx_q`，`tile_shape[1]`。 [mask.py 第 1284 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1284)

<a id="args-371255bbd5bd79"></a> `Sm100FusedMask.get_trailing_mask_id`：`max_idx_k`，`tile_shape[0]`。 [mask.py 第 1379 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1379)

<a id="args-76e56b865d8bc7"></a> `Sm100FusedMask.get_trailing_mask_id`：`min_idx_k`，`tile_shape[0]`。 [mask.py 第 1375 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1375)

<a id="args-c491c52ea9f5d0"></a> `Sm100FusedMask.get_trip_count`：`idx_k`，`tile_shape[0]`。 [mask.py 第 1065 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1065)

<a id="args-b933e5e61c3015"></a> `Sm100FusedMask.get_trip_count`：`idx_k`，`tile_shape[1]`。 [mask.py 第 1053 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1053)

<a id="args-a01ada6f01e0b4"></a> `Sm100FusedMask.get_trip_count`：`seqlen_k`，`tile_shape[1]`。 [mask.py 第 1041 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1041)

<a id="args-2fa0b124beb598"></a> `Sm100FusedMask.get_trip_count`：`seqlen_q`，`tile_shape[0]`。 [mask.py 第 1043 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1043)

<a id="args-33274a451dcf5a"></a> `Sm100FusedMask.get_trip_mask_bounds_via_block_info`：`seqlen_k`，`tile_shape[1]`。 [mask.py 第 1152 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1152)

<a id="args-93bc29c796f22a"></a> `Sm100FusedMask.get_trip_start_count_via_block_info`：`seqlen_k`，`tile_shape[1]`。 [mask.py 第 1109 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1109)

<a id="args-536d485fbb6604"></a> `Softmax.__call__`：`mX.shape[0]`，`tiler_mn[0]`。 [softmax.py 第 81 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L81)

<a id="args-39681b95d7d44e"></a> `SoftmaxBackward.__call__`：`mdY.shape[0]`，`tiler_mn[0]`。 [softmax.py 第 269 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L269)

<a id="args-8aeea5614aaab6"></a> `StaticPersistentTileScheduler.Params.create`：`args.num_block`，`cute.size(args.cluster_shape_mn)`。 [tile_scheduler.py 第 299 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L299)

<a id="args-aeec4f95c53f08"></a> `TileScheduler.Params.create`：`problem_shape_ntile_mn[0]`，`args.cluster_shape_mnk[0]`。 [tile_scheduler.py 第 95 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L95)

<a id="args-d0ccc3b7255609"></a> `TileScheduler.Params.create`：`problem_shape_ntile_mn[1]`，`args.cluster_shape_mnk[1]`。 [tile_scheduler.py 第 96 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L96)

<a id="args-8389ae1f360e04"></a> `TopK.__call__`：`mX.shape[0]`，`tiler_mn[0]`。 [topk.py 第 72 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L72)

<a id="args-532c56b7bedeb5"></a> `TopK._get_tiled_copy`：`min(N, 16384) // vecsize`，`threads_per_row`。 [topk.py 第 51 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L51)

<a id="args-8bb30bbb11f1a2"></a> `TopK.kernel`：`self.k`，`vecsize_out`。 [topk.py 第 143 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L143)

<a id="args-d586a167c248a0"></a> `TopK.kernel`：`self.k`，`vecsize_out * threads_per_row`。 [topk.py 第 138 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L138)

<a id="args-e04866cb8bb412"></a> `TopKBackward.__call__`：`mdX.shape[0]`，`tiler_mn[0]`。 [topk.py 第 333 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L333)

<a id="args-e81c60fcc98007"></a> `TopKBackward._get_tiled_copy`：`N // vecsize`，`threads_per_row`。 [topk.py 第 295 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L295)

<a id="args-8470ac55cf7ae3"></a> `TriangularTileScheduler.Params.create`：`problem_shape_ntile_mn[0]`，`args.cluster_shape_mnk[0]`。 [tile_scheduler.py 第 620 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L620)

<a id="args-107e55f7f99d18"></a> `TriangularTileScheduler.Params.create`：`problem_shape_ntile_mn[1]`，`args.cluster_shape_mnk[1]`。 [tile_scheduler.py 第 621 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L621)

<a id="args-3cea463bce3ba9"></a> `VarlenMTileScheduler.Params.create`：`problem_shape_ntile_mn[1]`，`args.cluster_shape_mnk[1]`。 [tile_scheduler.py 第 855 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L855)

<a id="args-ba54a8737f8857"></a> `VarlenMTileScheduler._get_num_m_blocks`：`seqlen`，`block_size`。 [tile_scheduler.py 第 1070 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1070)

<a id="args-e977f1a08b19b3"></a> `_ScaleByComplex.__call__`：`n`，`threads`。 [test_complex.py 第 52 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L52)

<a id="args-3f9e3b7479979a"></a> `_create_jit_functions.run_large_batch`：`V`，`TILE_V`。 [kda_decode.py 第 1416 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1416)

<a id="args-2a65fe56e0bdd6"></a> `_create_jit_functions.run_large_batch_varlen`：`V`，`TILE_V`。 [kda_decode.py 第 1485 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1485)

<a id="args-bc9a5d610fec2f"></a> `_create_jit_functions.run_small_batch`：`V`，`TILE_V_SMALL`。 [kda_decode.py 第 1273 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1273)

<a id="args-f415d1118aea5f"></a> `_create_jit_functions.run_small_batch_varlen`：`V`，`TILE_V_SMALL`。 [kda_decode.py 第 1345 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1345)

[返回cute.ceil_div 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
