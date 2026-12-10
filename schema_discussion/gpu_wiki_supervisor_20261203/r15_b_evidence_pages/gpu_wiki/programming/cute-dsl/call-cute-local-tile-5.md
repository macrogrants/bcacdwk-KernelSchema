# cute.local_tile · 调用时的参数与作用域（5）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1cf668fc833237"></a> `FlashAttentionForwardSm90.load`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.tile_hdim)`，tile 坐标为 `(None, 0)`。 [flash_fwd_sm90.py 第 711 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L711)

<a id="args-cb4acd6ec21ff8"></a> `FlashAttentionForwardSm90.load`：原 tensor为 `mQ_cur`，tile为 `(self.tile_m, self.tile_hdim)`，tile 坐标为 `(m_block, 0)`。 [flash_fwd_sm90.py 第 687 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L687)

<a id="args-0ca288708e6729"></a> `FlashAttentionForwardSm90.load`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.tile_hdimv)`，tile 坐标为 `(0, 0, None)`。 [flash_fwd_sm90.py 第 702 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L702)

<a id="args-e734a12642a02c"></a> `FlashAttentionForwardSm90.load`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.tile_hdimv)`，tile 坐标为 `(None, 0)`。 [flash_fwd_sm90.py 第 712 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L712)

<a id="args-5b7df021c094f3"></a> `FlashAttentionMLAForwardSm100.correction_loop`：原 tensor为 `mLSE_cur`，tile为 `(self.cta_tile_m,)`，tile 坐标为 `(cta_m_block,)`。 [flash_fwd_mla_sm100.py 第 3069 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3069)

<a id="args-4dcff0a4d7f9d1"></a> `FlashAttentionMLAForwardSm100.correction_loop`：原 tensor为 `mO_cur`，tile为 `(self.cta_tile_m, self.hdimv // self.num_hdimv_splits)`，tile 坐标为 `(cta_m_block, None)`。 [flash_fwd_mla_sm100.py 第 3010 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3010)

<a id="args-2b5667856bc473"></a> `FlashAttentionMLAForwardSm100.load`：原 tensor为 `mK_cur`，tile为 `(self.mma_tiler_QK[1], self.mma_tiler_QK[2])`，tile 坐标为 `(0, 0, None)`。 [flash_fwd_mla_sm100.py 第 1986 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1986)

<a id="args-e8d6e23fa95be8"></a> `FlashAttentionMLAForwardSm100.load`：原 tensor为 `mK_cur`，tile为 `(self.mma_tiler_QK[1], self.mma_tiler_QK[2])`，tile 坐标为 `(None, 0)`。 [flash_fwd_mla_sm100.py 第 1950 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1950)

<a id="args-f5e773695f586a"></a> `FlashAttentionMLAForwardSm100.load`：原 tensor为 `mQ_cur`，tile为 `(self.mma_tiler_QK[0], self.mma_tiler_QK[2])`，tile 坐标为 `(cluster_m_block, 0)`。 [flash_fwd_mla_sm100.py 第 1912 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1912)

<a id="args-6852bc3a8d8c08"></a> `FlashAttentionMLAForwardSm100.load`：原 tensor为 `mQv_cur`，tile为 `(self.mma_tiler_QvV[0], self.mma_tiler_QvV[2])`，tile 坐标为 `(cluster_m_block, None)`。 [flash_fwd_mla_sm100.py 第 1926 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1926)

<a id="args-7a6465f880ebaa"></a> `FlashAttentionMLAForwardSm100.load`：原 tensor为 `mV_cur`，tile为 `(self.mma_tiler_QvV[1], self.mma_tiler_QvV[2])`，tile 坐标为 `(0, None, None)`。 [flash_fwd_mla_sm100.py 第 1996 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1996)

<a id="args-9c3c6dbb3e1825"></a> `FlashAttentionMLAForwardSm100.load`：原 tensor为 `mV_cur`，tile为 `(self.mma_tiler_QvV[1], self.mma_tiler_QvV[2])`，tile 坐标为 `(None, None)`。 [flash_fwd_mla_sm100.py 第 1965 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1965)

<a id="args-d8abaca80ec771"></a> `FlashAttentionMLAForwardSm100.load`：原 tensor为 `mVt_cur`，tile为 `(self.mma_tiler_PVt[1], self.mma_tiler_PVt[2])`，tile 坐标为 `(None, 0, None)`。 [flash_fwd_mla_sm100.py 第 2002 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2002)

<a id="args-fa341275b8e6e3"></a> `FlashAttentionMLAForwardSm100.load`：原 tensor为 `mVt_cur`，tile为 `(self.mma_tiler_PVt[1], self.mma_tiler_PVt[2])`，tile 坐标为 `(None, None)`。 [flash_fwd_mla_sm100.py 第 1973 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1973)

<a id="args-43d4f42e3e830e"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：原 tensor为 `mP_cur`，tile为 `self.tile_P`，tile 坐标为 `(cta_m_block, None)`。 [flash_fwd_mla_sm100.py 第 2606 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2606)

<a id="args-74659bd70505a6"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：原 tensor为 `mRowMax_cur`，tile为 `(self.cta_tile_m,)`，tile 坐标为 `(cta_m_block, None)`。 [flash_fwd_mla_sm100.py 第 2597 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2597)

<a id="args-e87286ec4e93a9"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：原 tensor为 `mdS_cur`，tile为 `(self.tile_m, self.tile_n)`，tile 坐标为 `(m_block, None)`。 [flash_bwd_mla_sm100.py 第 1839 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1839)

<a id="args-658688d454de4f"></a> `FlashAttentionSparseMLABackwardSm100.load`：原 tensor为 `mP_cur`，tile为 `(self.tile_m, self.tile_n)`，tile 坐标为 `(m_block, None)`。 [flash_bwd_mla_sm100.py 第 1374 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1374)

<a id="args-62f049f97ba464"></a> `FlashAttentionSparseMLABackwardSm100.load`：原 tensor为 `mQvt_cur`，tile为 `(self.mma_tiler_dStQvt[1], self.mma_tiler_dStQvt[2])`，tile 坐标为 `(None, m_block)`。 [flash_bwd_mla_sm100.py 第 1391 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1391)

<a id="args-2210b0005f1797"></a> `FlashAttentionSparseMLABackwardSm100.load`：原 tensor为 `mScaleP_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block, None)`。 [flash_bwd_mla_sm100.py 第 1366 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1366)

<a id="args-b483c2d70d15e1"></a> `FlashAttentionSparseMLABackwardSm100.load`：原 tensor为 `mdO_cur`，tile为 `(self.mma_tiler_VdO[1], self.mma_tiler_VdO[2])`，tile 坐标为 `(m_block, None)`。 [flash_bwd_mla_sm100.py 第 1380 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1380)

<a id="args-65aea5dec2a5f2"></a> `FlashAttentionSparseMLABackwardSm100.load`：原 tensor为 `mdOt_cur`，tile为 `(self.mma_tiler_PtdOt[1], self.mma_tiler_PtdOt[2])`，tile 坐标为 `(None, m_block)`。 [flash_bwd_mla_sm100.py 第 1386 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1386)

<a id="args-355f6e41b93e75"></a> `FlashAttentionSparseMLABackwardSm100.load`：原 tensor为 `mdPsum_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [flash_bwd_mla_sm100.py 第 1371 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1371)

<a id="args-8418d4d5b2eeb4"></a> `FusedAddRMSNormKernel.kernel`：原 tensor为 `idX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [fused_add_rmsnorm.py 第 293 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L293)

<a id="args-79a64867edfdc0"></a> `FusedAddRMSNormKernel.kernel`：原 tensor为 `mR`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [fused_add_rmsnorm.py 第 292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L292)

<a id="args-067a84a795dc19"></a> `FusedAddRMSNormKernel.kernel`：原 tensor为 `mW_2d`，tile为 `tiler_mn`，tile 坐标为 `(0, cluster_y)`。 [fused_add_rmsnorm.py 第 299 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L299)

<a id="args-aac06cc821909f"></a> `FusedAddRMSNormKernel.kernel`：原 tensor为 `mX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [fused_add_rmsnorm.py 第 291 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L291)

<a id="args-7b4406e96ec62a"></a> `FusedAddRMSNormQuantKernel.kernel`：原 tensor为 `idX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [fused_add_rmsnorm.py 第 615 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L615)

<a id="args-e5054b69f213ff"></a> `FusedAddRMSNormQuantKernel.kernel`：原 tensor为 `mR`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [fused_add_rmsnorm.py 第 614 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L614)

<a id="args-4fc2e60e6bf1dc"></a> `FusedAddRMSNormQuantKernel.kernel`：原 tensor为 `mW_2d`，tile为 `tiler_mn`，tile 坐标为 `(0, cluster_y)`。 [fused_add_rmsnorm.py 第 621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L621)

<a id="args-8d57027e390917"></a> `FusedAddRMSNormQuantKernel.kernel`：原 tensor为 `mX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [fused_add_rmsnorm.py 第 613 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L613)

<a id="args-a4726fe008c54d"></a> `GemmSm100._make_gather_A_copy`：原 tensor为 `mA_mkl`，tile为 `(self.cta_tile_shape_mnk[0],)`，tile 坐标为 `(tile_coord_mnkl[0], None)`。 [gemm_sm100.py 第 1713 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1713)

<a id="args-abc1115a34c1c1"></a> `GemmSm100.kernel`：原 tensor为 `mAIdx_mk`，tile为 `(tile_M,)`，tile 坐标为 `(tile_coord_mnkl[0],)`。 [gemm_sm100.py 第 1308 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1308)

<a id="args-41ed5582223544"></a> `GemmSm100.kernel`：原 tensor为 `mA_mk`，tile为 `cute.select(self.mma_tiler, [0, 2])`，tile 坐标为 `(mma_tile_coord_mnl[0], None)`。 [gemm_sm100.py 第 1096 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1096)

<a id="args-ca23469ce31cd6"></a> `GemmSm100.kernel`：原 tensor为 `varlen_manager.offset_batch_B(mB_nkl, batch_idx)`，tile为 `cute.select(self.mma_tiler, [1, 2])`，tile 坐标为 `(mma_tile_coord_mnl[1], None)`。 [gemm_sm100.py 第 1102 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1102)

<a id="args-f536b563073e4e"></a> `GemmSm100.kernel`：原 tensor为 `varlen_manager.offset_batch_SFA(mSFA_mkl, batch_idx)`，tile为 `cute.select(self.mma_tiler, [0, 2])`，tile 坐标为 `(mma_tile_coord_mnl[0], None)`。 [gemm_sm100.py 第 1112 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1112)

<a id="args-d8e05dd945112e"></a> `GemmSm100.kernel`：原 tensor为 `varlen_manager.offset_batch_SFB(mSFB_nkl, batch_idx)`，tile为 `cute.select(self.mma_tiler_sfb, [1, 2])`，tile 坐标为 `(mma_tile_coord_mnl[1] // 2 if self.cta_tile_shape_mnk[1] == 64 else mma_tile_coord_mnl[1], None)`。 [gemm_sm100.py 第 1119 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1119)

<a id="args-40903b20452433"></a> `GemmSm120.kernel`：原 tensor为 `mA_mk`，tile为 `cute.select(self.cta_tile_shape_mnk, [0, 2])`，tile 坐标为 `(tile_coord_mnkl[0], None)`。 [gemm_sm120.py 第 290 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L290)

<a id="args-c1d2634f53e7e9"></a> `GemmSm120.kernel`：原 tensor为 `varlen_manager.offset_batch_B(mB_nkl, batch_idx)`，tile为 `cute.select(self.cta_tile_shape_mnk, [1, 2])`，tile 坐标为 `(tile_coord_mnkl[1], None)`。 [gemm_sm120.py 第 311 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L311)

<a id="args-de1f34abf7a20e"></a> `GemmSm90._make_gather_A_copy`：原 tensor为 `mAIdx_mk`，tile为 `(self.cta_tile_shape_mnk[0],)`，tile 坐标为 `(tile_coord_mnkl[0],)`。 [gemm_sm90.py 第 1024 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1024)

<a id="args-feef2198afa1f2"></a> `GemmSm90._make_gather_A_copy`：原 tensor为 `mA_mkl`，tile为 `(self.cta_tile_shape_mnk[0],)`，tile 坐标为 `(tile_coord_mnkl[0], None)`。 [gemm_sm90.py 第 1028 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1028)

<a id="args-cc1ab63a394742"></a> `GemmSm90.kernel`：原 tensor为 `mA_mk`，tile为 `cute.select(self.cta_tile_shape_mnk, [0, 2])`，tile 坐标为 `(tile_coord_mnkl[0], None)`。 [gemm_sm90.py 第 690 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L690)

<a id="args-0d8d75a7545ba2"></a> `GemmSm90.kernel`：原 tensor为 `varlen_manager.offset_batch_B(mB_nkl, batch_idx)`，tile为 `cute.select(self.cta_tile_shape_mnk, [1, 2])`，tile 坐标为 `(tile_coord_mnkl[1], None)`。 [gemm_sm90.py 第 711 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L711)

<a id="args-f6c3f4e3d37373"></a> `GemmTmaBase.epilog_gmem_copy_and_partition`：原 tensor为 `mD_mn`，tile为 `tile_shape_mn`，tile 坐标为 `tile_coord_mnkl[:2]`。 [gemm_base.py 第 629 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L629)

<a id="args-a8db95c96e97af"></a> `GroupedQueryAttentionDecode.decode`：原 tensor为 `mK`，tile为 `tiler=(blk_tile_s, blk_tile_d)`，tile 坐标为 `coord=(None, 0, coord_hb)`。 [gqa_decode.py 第 890 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L890)

<a id="args-ef2d7894755dcf"></a> `GroupedQueryAttentionDecode.decode`：原 tensor为 `mL`，tile为 `(blk_tile_hp,)`，tile 坐标为 `(coord_hp, coord_hb)`。 [gqa_decode.py 第 1575 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1575)

<a id="args-06fcbcf2f5598d"></a> `GroupedQueryAttentionDecode.decode`：原 tensor为 `mO`，tile为 `tiler=(blk_tile_d, blk_tile_hp)`，tile 坐标为 `coord=(0, coord_hp, (coord_hk, coord_b_partial))`。 [gqa_decode.py 第 1017 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1017)

<a id="args-f21ab4ca163aa5"></a> `GroupedQueryAttentionDecode.decode`：原 tensor为 `mQ`，tile为 `tiler=(blk_tile_hp, blk_tile_d)`，tile 坐标为 `coord=(coord_hp, 0, coord_hb)`。 [gqa_decode.py 第 982 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L982)

<a id="args-24451cddf06929"></a> `GroupedQueryAttentionDecode.decode`：原 tensor为 `mV`，tile为 `tiler=(blk_tile_d, blk_tile_s)`，tile 坐标为 `coord=(0, None, coord_hb)`。 [gqa_decode.py 第 893 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L893)

<a id="args-911063ecd86387"></a> `GroupedQueryAttentionDecode.decode`：原 tensor为 `tBsP_nm`，tile为 `tBsP_nk_tile`，tile 坐标为 `(0, 0, None, None)`。 [gqa_decode.py 第 791 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L791)

<a id="args-a714e3df1eb113"></a> `GroupedQueryAttentionDecode.reduction_epilogue`：原 tensor为 `cM`，tile为 `blk_tile_hp`，tile 坐标为 `coord_hp`。 [gqa_decode.py 第 1668 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1668)

<a id="args-c8981a3de444dd"></a> `GroupedQueryAttentionDecode.reduction_epilogue`：原 tensor为 `mL_partial`，tile为 `(blk_tile_hp,)`，tile 坐标为 `coord_h`。 [gqa_decode.py 第 1658 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1658)

<a id="args-0d30a67a847580"></a> `GroupedQueryAttentionDecode.reduction_epilogue`：原 tensor为 `mM`，tile为 `(blk_tile_hp,)`，tile 坐标为 `coord_h[:-1]`。 [gqa_decode.py 第 1656 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1656)

<a id="args-6dfe73e8016f43"></a> `GroupedQueryAttentionDecode.reduction_epilogue`：原 tensor为 `mM_partial`，tile为 `(blk_tile_hp,)`，tile 坐标为 `coord_h`。 [gqa_decode.py 第 1657 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1657)

<a id="args-a93a67edb5dfec"></a> `GroupedQueryAttentionDecode.reduction_kernel`：原 tensor为 `l_partial_hsb`，tile为 `(1,)`，tile 坐标为 `coord_o[1:]`。 [gqa_decode.py 第 1898 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1898)

<a id="args-29d615e6416486"></a> `GroupedQueryAttentionDecode.reduction_kernel`：原 tensor为 `m_hsb`，tile为 `(1,)`，tile 坐标为 `coord_o[1:-1]`。 [gqa_decode.py 第 1896 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1896)

<a id="args-ca215717bddf86"></a> `GroupedQueryAttentionDecode.reduction_kernel`：原 tensor为 `m_partial_hsb`，tile为 `(1,)`，tile 坐标为 `coord_o[1:]`。 [gqa_decode.py 第 1897 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1897)

<a id="args-732aeaff0a0ab3"></a> `GroupedQueryAttentionDecode.reduction_kernel`：原 tensor为 `o_dhsb`，tile为 `(d_per_blk,)`，tile 坐标为 `coord_o[:-1]`。 [gqa_decode.py 第 1893 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1893)

<a id="args-f5921b9dbb9598"></a> `GroupedQueryAttentionDecode.reduction_kernel`：原 tensor为 `o_partial_dhsb`，tile为 `(d_per_blk,)`，tile 坐标为 `coord_o`。 [gqa_decode.py 第 1894 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1894)

<a id="args-f2be47a8d41921"></a> `GroupedQueryAttentionDecodePaged.decode`：原 tensor为 `gQ`，tile为 `(mma_tile_n, mma_tile_k)`，tile 坐标为 `coord=(0, None)`。 [gqa_decode_paged.py 第 981 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L981)

<a id="args-6cc49ef1bac401"></a> `GroupedQueryAttentionDecodePaged.decode`：原 tensor为 `mK`，tile为 `(page_size, mma_tile_k)`，tile 坐标为 `coord=(0, None, (coord_hk, None))`。 [gqa_decode_paged.py 第 997 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L997)

<a id="args-1d9db96a7586c5"></a> `GroupedQueryAttentionDecodePaged.decode`：原 tensor为 `mL`，tile为 `(blk_tile_hp,)`，tile 坐标为 `(coord_hp, coord_hb)`。 [gqa_decode_paged.py 第 1828 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1828)

<a id="args-39679e0305e6a7"></a> `GroupedQueryAttentionDecodePaged.decode`：原 tensor为 `mO`，tile为 `tiler=(blk_tile_d, blk_tile_hp)`，tile 坐标为 `coord=(0, coord_hp, (coord_hk, coord_b_partial))`。 [gqa_decode_paged.py 第 1188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1188)

<a id="args-e5963f5d3a4da6"></a> `GroupedQueryAttentionDecodePaged.decode`：原 tensor为 `mQ`，tile为 `tiler=(blk_tile_hp, blk_tile_d)`，tile 坐标为 `coord=(coord_hp, 0, coord_hb)`。 [gqa_decode_paged.py 第 975 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L975)

<a id="args-14cabe5ac268a7"></a> `GroupedQueryAttentionDecodePaged.decode`：原 tensor为 `mV`，tile为 `(mma_tile_m, page_size)`，tile 坐标为 `coord=(None, 0, (coord_hk, None))`。 [gqa_decode_paged.py 第 1119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1119)

[返回cute.local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
