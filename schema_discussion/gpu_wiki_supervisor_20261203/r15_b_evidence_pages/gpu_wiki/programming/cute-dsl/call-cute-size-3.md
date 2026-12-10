# cute.size · 调用时的参数与作用域（3）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-bd7625018823ae"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`v_tma_layout_ds`。 [delta_rule_cp_sm90.py 第 1232 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1232)

<a id="args-5b74442f2682a9"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`：`tYrY`。 [delta_rule_cp_sm90.py 第 916 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L916)

<a id="args-e6aafd7793d306"></a> `CPDeltaRuleMNPrecomputeSm90.run_math_role`：`tTransferT`。 [delta_rule_cp_sm90.py 第 1080 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1080)

<a id="args-df4b297c4fbc77"></a> `CPDeltaRuleMNPrecomputeSm90.scale_acc_by_scalar`：`tCrC`。 [delta_rule_cp_sm90.py 第 756 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L756)

<a id="args-b36c4ba6c931be"></a> `CPDeltaRuleMNPrecomputeSm90.store_acc_to_smem`：`tCrC`。 [delta_rule_cp_sm90.py 第 656 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L656)

<a id="args-a9a84b06ac0444"></a> `CPDeltaRulePrefillSm90.__call__`：`k_smem_layout`。 [delta_rule_cp_sm90.py 第 3114 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3114)

<a id="args-39b234c7249a00"></a> `CPDeltaRulePrefillSm90.__call__`：`q_smem_layout`。 [delta_rule_cp_sm90.py 第 3113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3113)

<a id="args-998e3e7062763a"></a> `CPDeltaRulePrefillSm90.__call__`：`t_smem_layout`。 [delta_rule_cp_sm90.py 第 3116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3116)

<a id="args-390dadf2567f04"></a> `CPDeltaRulePrefillSm90.__call__`：`v_smem_layout`。 [delta_rule_cp_sm90.py 第 3115 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3115)

<a id="args-53718d12b57911"></a> `CPDeltaRulePrefillSm90.cp_qk_and_t_epi`：`tKKrT`。 [delta_rule_cp_sm90.py 第 2519 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2519)

<a id="args-89d2abe775b069"></a> `CPDeltaRulePrefillSm90.cp_qk_and_t_epi`：`tQKrQK`。 [delta_rule_cp_sm90.py 第 2499 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2499)

<a id="args-b36202c05e3d5b"></a> `CPDeltaRuleTPrecomputeSm90.__call__`：`k_storage_layout_ds`。 [delta_rule_cp_sm90.py 第 237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L237)

<a id="args-47c60de421caf3"></a> `CPDeltaRuleTPrecomputeSm90.kk_epi`：`tKKrKK`。 [delta_rule_cp_sm90.py 第 151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L151)

<a id="args-7ce8957d01253e"></a> `CPDeltaRuleTPrecomputeSm90.store_ikk_to_smem`：`tKKrKK_cv`。 [delta_rule_cp_sm90.py 第 136 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L136)

<a id="args-80c55d6dba2380"></a> `CPDeltaRuleTPrecomputeSm90.store_t_to_gmem`：`tTrT_store`。 [delta_rule_cp_sm90.py 第 193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L193)

<a id="args-f977507156863b"></a> `ChunkDeltaRuleFwdH.kernel`：`tCrKt`，`mode=[2]`。 [chunk_delta_h_sm100.py 第 1140 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1140)

<a id="args-fe0098d688ed58"></a> `ChunkDeltaRuleFwdH.kernel`：`tCrW`，`mode=[2]`。 [chunk_delta_h_sm100.py 第 1122 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1122)

<a id="args-9be14805318e4c"></a> `ChunkDeltaRuleFwdH.kernel`：`tOrVnew.shape[2]`。 [chunk_delta_h_sm100.py 第 1627 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1627)

<a id="args-feda91a8aa8656"></a> `ChunkDeltaRuleFwdH.kernel`：`tTR_cM`。 [chunk_delta_h_sm100.py 第 1361 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1361)

<a id="args-679bd341aad558"></a> `ChunkDeltaRuleFwdH.kernel`：`tTR_rKV`。 [chunk_delta_h_sm100.py 第 1312 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1312)

<a id="args-144a5d8082769a"></a> `ChunkDeltaRuleFwdH.kernel`：`tTR_rWH`。 [chunk_delta_h_sm100.py 第 1376 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1376)

<a id="args-b4e4aa3d95b6f4"></a> `ChunkDeltaRulePreScanFused.kernel`：`tCrKt`，`mode=[2]`。 [pre_scan.py 第 764 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L764)

<a id="args-44545dd0d4ce94"></a> `ChunkDeltaRulePreScanFused.kernel`：`tCrW`，`mode=[2]`。 [pre_scan.py 第 747 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L747)

<a id="args-5a28340301028b"></a> `ChunkDeltaRulePreScanFused.kernel`：`tTR_cM`。 [pre_scan.py 第 879 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L879)

<a id="args-683d2c90720ee2"></a> `ChunkDeltaRulePreScanFused.kernel`：`tTR_rKV`。 [pre_scan.py 第 847 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L847)

<a id="args-4c41f81360e8fa"></a> `ChunkDeltaRulePreScanFused.kernel`：`tTR_rWH`。 [pre_scan.py 第 895 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L895)

<a id="args-1853f0e8b94958"></a> `ChunkGlaFwdO.kernel`：`tCrH_B`，`mode=[2]`。 [fwd_o_sm100.py 第 1094 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1094)

<a id="args-67df0d689e2f2d"></a> `ChunkGlaFwdO.kernel`：`tCrV_B`，`mode=[2]`。 [fwd_o_sm100.py 第 1117 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1117)

<a id="args-f1a3c63bde89e7"></a> `ChunkGlaFwdO.kernel`：`tOsO.shape[1]`。 [fwd_o_sm100.py 第 1028 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1028)

<a id="args-faa765d1cc4a70"></a> `ChunkGlaFwdO.kernel`：`tRT_rAM`。 [fwd_o_sm100.py 第 1267 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1267)

<a id="args-8bee5cd362cf5e"></a> `ChunkGlaFwdO.kernel`：`tTR_rQG_fp32`。 [fwd_o_sm100.py 第 1240 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1240)

<a id="args-5f2a7b46cbd2a5"></a> `ColVecLoad.begin`：`tVsV.shape[1]`。 [epi_ops.py 第 440 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L440)

<a id="args-4e52948f02f899"></a> `ColVecReduce.end_loop`：`lane_layout_MN`，`mode=[1]`。 [epi_ops.py 第 909 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L909)

<a id="args-d5482b2f109bfa"></a> `ColVecReduce.end_loop`：`tDcD_m`，`mode=[0]`。 [epi_ops.py 第 951 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L951)

<a id="args-a0afee5ec41154"></a> `ColVecReduce.end_loop`：`tDrReduce_flt`。 [epi_ops.py 第 922 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L922)

<a id="args-db1f2a15617e82"></a> `ColVecReduce.end_loop`：`warp_N`。 [epi_ops.py 第 928 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L928)

<a id="args-c800d9c95476a5"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`tDCrDC`。 [collective_inverse_hmma.py 第 239 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L239)

<a id="args-96d4da7a5422ad"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`tDCrDC`。 [collective_inverse_hmma.py 第 339 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L339)

<a id="args-7343b46abdcc6f"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`tOrO_f16`。 [collective_inverse_hmma.py 第 367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L367)

<a id="args-5fd4f5590cc923"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`sDinv`，`mode=[1]`。 [collective_inverse_hmma.py 第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L99)

<a id="args-a56d649543119e"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`sO`，`mode=[1]`。 [collective_inverse_hmma.py 第 106 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L106)

<a id="args-bcfdeba1083e91"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`tDCrDC`。 [collective_inverse_hmma.py 第 159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L159)

<a id="args-ae7ebab9ccb002"></a> `CorrectionRole.epilog`：`tTMrO`。 [correction.py 第 242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L242)

<a id="args-29c7e1b2058e29"></a> `CorrectionRole.rescale`：`tTMrO_i`。 [correction.py 第 152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L152)

<a id="args-b5d23b1b535a63"></a> `CpasyncGatherKVManager.compute_bitmask`：`self.rTopk_NonInterleaved`。 [topk_gather_kv.py 第 172 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L172)

<a id="args-aec2486de92b40"></a> `CpasyncGatherKVManager.load_X`：`tXsX`，`mode=[1]`。 [topk_gather_kv.py 第 248 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L248)

<a id="args-fee5d368f31c2c"></a> `CpasyncGatherKVManager.load_X`：`tXsX`，`mode=[2]`。 [topk_gather_kv.py 第 268 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L268)

<a id="args-825f4acaf7400b"></a> `CrossEntropy.kernel`：`tXrX`。 [cross_entropy.py 第 259 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L259)

<a id="args-03623c6ada8f4c"></a> `CrossEntropy.kernel`：`tiled_copy`。 [cross_entropy.py 第 157 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L157)

<a id="args-70b92579f1ddc2"></a> `CrossEntropyBackward.kernel`：`tXcFull`。 [cross_entropy.py 第 539 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L539)

<a id="args-178cb6d5a9841f"></a> `DenseGemmKernel.__call__`：`tiled_mma.thr_id.shape`。 [dense_gemm.py 第 377 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L377)

<a id="args-ef67ab733f8ca5"></a> `DenseGemmKernel._compute_stages`：`a_shape`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2191)

<a id="args-bd3bc924c5d8c1"></a> `DenseGemmKernel._compute_stages`：`b_shape`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2192)

<a id="args-2c9111a8b417d4"></a> `DenseGemmKernel._compute_stages`：`cute.filter_zeros(sfa_smem_layout).shape`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2195)

<a id="args-3e6b11bb1f5a71"></a> `DenseGemmKernel._compute_stages`：`cute.filter_zeros(sfb_smem_layout).shape`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2196)

<a id="args-b7b18f4f35e7cd"></a> `DenseGemmKernel._compute_stages`：`epi_tile`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2185)

<a id="args-28350207945f07"></a> `DenseGemmKernel._cpasync_copy_2d`：`tS.shape[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 775 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L775)

<a id="args-500689d7b7a52c"></a> `DenseGemmKernel._get_layoutSFA_TV`：`perm_k`。 [dense_blockscaled_gemm_sm120_b12x.py 第 639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L639)

<a id="args-8e97c8f57a9217"></a> `DenseGemmKernel._get_layoutSFA_TV`：`perm_m`。 [dense_blockscaled_gemm_sm120_b12x.py 第 638 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L638)

<a id="args-0d55462693d1b8"></a> `DenseGemmKernel._get_layoutSFA_TV`：`thr_layout_vmnk[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 653 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L653)

<a id="args-92c1438a4cc72f"></a> `DenseGemmKernel._get_layoutSFA_TV`：`thr_layout_vmnk[2]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 654 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L654)

<a id="args-8fd156e63a5c20"></a> `DenseGemmKernel._get_layoutSFA_TV`：`tile_shape_mnk[0]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 642 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L642)

<a id="args-3b9f78eb4b2f75"></a> `DenseGemmKernel._get_layoutSFA_TV`：`tile_shape_mnk[2]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 643 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L643)

<a id="args-cd9b9937bca595"></a> `DenseGemmKernel._get_layoutSFB_TV`：`perm_k`。 [dense_blockscaled_gemm_sm120_b12x.py 第 673 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L673)

<a id="args-97a743bc240abb"></a> `DenseGemmKernel._get_layoutSFB_TV`：`perm_n_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L672)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
