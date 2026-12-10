# cute.cosize · 调用时的参数与作用域（2）

按布局映射求所需存储跨度，分配时要计入 stride 的空位。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8b03090a6c14a4"></a> `ChunkDeltaRulePreScanFused.__call__.SharedStorage`：`w_smem_staged`。 [pre_scan.py 第 402 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L402)

<a id="args-c61f6ef3d7260d"></a> `ChunkGlaFwdO.__call__.SharedStorage`：`a_epi_staged`。 [fwd_o_sm100.py 第 541 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L541)

<a id="args-fa28fdc7d3dc7e"></a> `ChunkGlaFwdO.__call__.SharedStorage`：`g_epi_staged`。 [fwd_o_sm100.py 第 537 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L537)

<a id="args-307fc976a0ea51"></a> `ChunkGlaFwdO.__call__.SharedStorage`：`h_smem_staged`。 [fwd_o_sm100.py 第 545 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L545)

<a id="args-ab738bac02d9dd"></a> `ChunkGlaFwdO.__call__.SharedStorage`：`o_epi_staged`。 [fwd_o_sm100.py 第 553 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L553)

<a id="args-2fae6c7a42728b"></a> `ChunkGlaFwdO.__call__.SharedStorage`：`q_epi_staged`。 [fwd_o_sm100.py 第 533 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L533)

<a id="args-9a2a9a19844b5b"></a> `ChunkGlaFwdO.__call__.SharedStorage`：`v_smem_staged`。 [fwd_o_sm100.py 第 549 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L549)

<a id="args-09e07bf70f635d"></a> `ChunkKdaBwdWyDqkgFused.__call__.SharedStorage`：`A_mn_opA_smem`。 [chunk_wy_dqkg_sm100.py 第 961 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L961)

<a id="args-32964a76b64a3c"></a> `ChunkKdaBwdWyDqkgFused.__call__.SharedStorage`：`dw_k_opA_smem`。 [chunk_wy_dqkg_sm100.py 第 1009 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1009)

<a id="args-ef1511a39a7abb"></a> `ChunkKdaBwdWyDqkgFused.__call__.SharedStorage`：`g_epi_smem_layout`。 [chunk_wy_dqkg_sm100.py 第 971 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L971)

<a id="args-83066a69798499"></a> `ChunkKdaBwdWyDqkgFused.__call__.SharedStorage`：`k_epi_smem_layout`。 [chunk_wy_dqkg_sm100.py 第 966 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L966)

<a id="args-23c7e4c123fe26"></a> `ChunkKdaBwdWyDqkgFused.__call__.SharedStorage`：`q_epi_smem_layout`。 [chunk_wy_dqkg_sm100.py 第 976 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L976)

<a id="args-5a124ebb3be4ad"></a> `ChunkKdaBwdWyDqkgFused.__call__.SharedStorage`：`v_opB_smem`。 [chunk_wy_dqkg_sm100.py 第 1003 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1003)

<a id="args-80b690d639ff0c"></a> `ChunkKdaBwdWyDqkgFused.__call__.SharedStorage`：`vloop_opA_smem`。 [chunk_wy_dqkg_sm100.py 第 991 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L991)

<a id="args-611f1e5c271c6c"></a> `ChunkKdaBwdWyDqkgFused.__call__.SharedStorage`：`vloop_opB_smem`。 [chunk_wy_dqkg_sm100.py 第 982 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L982)

<a id="args-a3c4b8aaa255a5"></a> `DenseGemmKernel.__call__.SharedStorage`：`self.a_smem_layout_staged`。 [dense_blockscaled_gemm_sm120_b12x.py 第 471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L471)

<a id="args-5910621bd1b376"></a> `DenseGemmKernel.__call__.SharedStorage`：`self.b_smem_layout_staged`。 [dense_blockscaled_gemm_sm120_b12x.py 第 477 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L477)

<a id="args-c263dd03d90700"></a> `DenseGemmKernel.__call__.SharedStorage`：`self.epi_smem_layout_staged`。 [dense_blockscaled_gemm_sm120_b12x.py 第 495 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L495)

<a id="args-ae3ee92380e74c"></a> `DenseGemmKernel.__call__.SharedStorage`：`self.sfa_smem_layout_staged`。 [dense_blockscaled_gemm_sm120_b12x.py 第 483 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L483)

<a id="args-5b64ccb0db7eb6"></a> `DenseGemmKernel.__call__.SharedStorage`：`self.sfb_smem_layout_staged`。 [dense_blockscaled_gemm_sm120_b12x.py 第 489 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L489)

<a id="args-ea2f5cfd9efeb2"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._get_shared_storage_cls.SharedStorage`：`self.sK_layout`。 [_dkdv_generic_sm80.py 第 153 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L153)

<a id="args-fc853bd28d0633"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._get_shared_storage_cls.SharedStorage`：`self.sQ_layout`。 [_dkdv_generic_sm80.py 第 147 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L147)

<a id="args-585d78c42f8484"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._get_shared_storage_cls.SharedStorage`：`self.sV_layout`。 [_dkdv_generic_sm80.py 第 156 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L156)

<a id="args-2e24ce53398130"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._get_shared_storage_cls.SharedStorage`：`self.sdO_layout`。 [_dkdv_generic_sm80.py 第 150 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L150)

<a id="args-230f219be5515b"></a> `FFPAAttnBwdDKDVSm90SplitD._get_shared_storage_cls`：`self.sA_layout`。 [_dkdv_d512_sm90.py 第 253 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L253)

<a id="args-18bb7a6902ce2a"></a> `FFPAAttnBwdDKDVSm90SplitD._get_shared_storage_cls`：`self.sB_epi_layout`。 [_dkdv_d512_sm90.py 第 270 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L270)

<a id="args-a4c506d1e4e8f3"></a> `FFPAAttnBwdDKDVSm90SplitD._get_shared_storage_cls`：`self.sK_persist_layout`。 [_dkdv_d512_sm90.py 第 258 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L258)

<a id="args-f81f767edfb57b"></a> `FFPAAttnBwdDKDVSm90SplitD._get_shared_storage_cls`：`self.sV_persist_layout`。 [_dkdv_d512_sm90.py 第 263 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L263)

<a id="args-46b1e8416e92a1"></a> `FFPAAttnBwdDKDVSm90SplitD._get_shared_storage_cls.SharedStorageDKDV`：`self.sP_fp32_layout`。 [_dkdv_d512_sm90.py 第 302 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L302)

<a id="args-dca799af859b05"></a> `FFPAAttnBwdDKDVSm90SplitD._get_shared_storage_cls.SharedStorageDKDV`：`self.sPdS_layout`。 [_dkdv_d512_sm90.py 第 297 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L297)

<a id="args-222503cdee546e"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_shared_storage_cls`：`self.sA_layout`。 [_dkdv_d384_sm90.py 第 349 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L349)

<a id="args-e755fc28aafabd"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_shared_storage_cls`：`self.sB_epi_layout`。 [_dkdv_d384_sm90.py 第 365 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L365)

<a id="args-142a6f2a637289"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_shared_storage_cls`：`self.sK_persist_layout`。 [_dkdv_d384_sm90.py 第 354 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L354)

<a id="args-8eb239559b7c2f"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_shared_storage_cls`：`self.sV_persist_layout`。 [_dkdv_d384_sm90.py 第 359 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L359)

<a id="args-33cb61b7504fa5"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_shared_storage_cls.SharedStorageDKDV`：`self.sP_fp32_layout`。 [_dkdv_d384_sm90.py 第 397 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L397)

<a id="args-3e93e082764c96"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_shared_storage_cls.SharedStorageDKDV`：`self.sPdS_layout`。 [_dkdv_d384_sm90.py 第 392 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L392)

<a id="args-358cbb27d8adb6"></a> `FFPAAttnBwdDQSm80SplitDGeneric._get_shared_storage_cls.SharedStorage`：`self.sK_layout`。 [_dq_generic_sm80.py 第 134 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L134)

<a id="args-4821fd02e0a56c"></a> `FFPAAttnBwdDQSm80SplitDGeneric._get_shared_storage_cls.SharedStorage`：`self.sQ_layout`。 [_dq_generic_sm80.py 第 128 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L128)

<a id="args-63c410de9f5b2d"></a> `FFPAAttnBwdDQSm80SplitDGeneric._get_shared_storage_cls.SharedStorage`：`self.sV_layout`。 [_dq_generic_sm80.py 第 137 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L137)

<a id="args-ea6f42091c5570"></a> `FFPAAttnBwdDQSm80SplitDGeneric._get_shared_storage_cls.SharedStorage`：`self.sdO_layout`。 [_dq_generic_sm80.py 第 131 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L131)

<a id="args-53bfb711e2d91a"></a> `FFPAAttnBwdDQSm90SplitD._get_shared_storage_cls`：`self.sA_layout`。 [_dq_d512_sm90.py 第 260 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L260)

<a id="args-5aff8faf2379de"></a> `FFPAAttnBwdDQSm90SplitD._get_shared_storage_cls`：`self.sB_layout`。 [_dq_d512_sm90.py 第 264 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L264)

<a id="args-9b2c0d66987662"></a> `FFPAAttnBwdDQSm90SplitD._get_shared_storage_cls`：`self.sEpi_half_layout`。 [_dq_d512_sm90.py 第 276 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L276)

<a id="args-ab3686cafd9433"></a> `FFPAAttnBwdDQSm90SplitD._get_shared_storage_cls`：`self.sKt_half_layout`。 [_dq_d512_sm90.py 第 270 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L270)

<a id="args-943bf0b3378bc3"></a> `FFPAAttnBwdDQSm90SplitD._get_shared_storage_cls.SharedStorageDQ`：`self.sP_fp32_layout`。 [_dq_d512_sm90.py 第 309 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L309)

<a id="args-e6a6bdccf886ea"></a> `FFPAAttnBwdDQSm90SplitD._get_shared_storage_cls.SharedStorageDQ`：`self.sdS_layout`。 [_dq_d512_sm90.py 第 314 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L314)

<a id="args-e4384205f0744d"></a> `FFPAAttnBwdDQSm90SplitDD384._get_shared_storage_cls`：`self.sA_layout`。 [_dq_d384_sm90.py 第 302 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L302)

<a id="args-b2c060eb91aa63"></a> `FFPAAttnBwdDQSm90SplitDD384._get_shared_storage_cls`：`self.sB_layout`。 [_dq_d384_sm90.py 第 306 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L306)

<a id="args-91ffb32aad06f0"></a> `FFPAAttnBwdDQSm90SplitDD384._get_shared_storage_cls`：`self.sEpi_half_layout`。 [_dq_d384_sm90.py 第 318 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L318)

<a id="args-06126da4ae1205"></a> `FFPAAttnBwdDQSm90SplitDD384._get_shared_storage_cls`：`self.sKt_half_layout`。 [_dq_d384_sm90.py 第 312 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L312)

<a id="args-a0c4970aeca87a"></a> `FFPAAttnBwdDQSm90SplitDD384._get_shared_storage_cls.SharedStorageDQ`：`self.sP_fp32_layout`。 [_dq_d384_sm90.py 第 351 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L351)

<a id="args-0a7d87a8024fb2"></a> `FFPAAttnBwdDQSm90SplitDD384._get_shared_storage_cls.SharedStorageDQ`：`self.sdS_layout`。 [_dq_d384_sm90.py 第 356 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L356)

<a id="args-94b1bee3eb0c46"></a> `FFPAAttnFwdSm80SplitD._get_shared_storage_cls`：`layout`。 [_fwd_generic_sm80.py 第 283 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L283)

<a id="args-2b351403faecd1"></a> `FFPAAttnFwdSm80SplitD._get_shared_storage_cls`：`self.sQ_layout`。 [_fwd_generic_sm80.py 第 286 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L286)

<a id="args-ddcffc78269867"></a> `FFPAAttnFwdSm90SplitD._get_shared_storage_cls`：`layout`。 [_fwd_d512_sm90.py 第 233 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L233)

<a id="args-a691f6fd53cf27"></a> `FFPAAttnFwdSm90SplitD._get_shared_storage_cls`：`self.sScale_layout`。 [_fwd_d512_sm90.py 第 245 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L245)

<a id="args-e57cbdfd9df047"></a> `FFPAAttnSm80SplitDPersistQ._get_shared_storage_cls`：`self.sK_layout`。 [_fwd_generic_sm80.py 第 1175 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1175)

<a id="args-62d64406750017"></a> `FFPAAttnSm80SplitDPersistQ._get_shared_storage_cls`：`self.sO_layout`。 [_fwd_generic_sm80.py 第 1179 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1179)

<a id="args-e85c1a12813091"></a> `FFPAAttnSm80SplitDPersistQ._get_shared_storage_cls`：`self.sQ_full_layout`。 [_fwd_generic_sm80.py 第 1173 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1173)

<a id="args-2a718c32993e8a"></a> `FFPAAttnSm80SplitDPersistQ._get_shared_storage_cls`：`self.sV_layout`。 [_fwd_generic_sm80.py 第 1177 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1177)

<a id="args-bc57d390236f62"></a> `FlashAttentionBackwardSm100.__call__`：`self.sQt_layout`。 [flash_bwd_sm100.py 第 761 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L761)

<a id="args-987f6425fcff35"></a> `FlashAttentionBackwardSm100.__call__`：`self.sdOt_layout`。 [flash_bwd_sm100.py 第 762 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L762)

<a id="args-81aea266898022"></a> `FlashAttentionBackwardSm100.__call__`：`self.sdS_xchg_layout`。 [flash_bwd_sm100.py 第 764 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L764)

<a id="args-e78ea0ed7c90de"></a> `FlashAttentionBackwardSm100.__call__.SharedStorage`：`self.sK_layout`。 [flash_bwd_sm100.py 第 800 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L800)

<a id="args-a94f9ae2999e1b"></a> `FlashAttentionBackwardSm100.__call__.SharedStorage`：`self.sKt_layout`。 [flash_bwd_sm100.py 第 824 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L824)

[返回cute.cosize 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
