# cute.local_tile · 调用时的参数与作用域（2）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-2fa98f514f8a2d"></a> `ChunkKdaBwdWyDqkgFused.kernel`：原 tensor为 `rDg`，tile为 `(4,)`，tile 坐标为 `(i,)`。 [chunk_wy_dqkg_sm100.py 第 2066 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2066)

<a id="args-692f110a2a5b99"></a> `ChunkKdaBwdWyDqkgFused.kernel`：原 tensor为 `rKG_bf16`，tile为 `(8,)`，tile 坐标为 `(i,)`。 [chunk_wy_dqkg_sm100.py 第 1914 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1914)

<a id="args-e4f3d7b052ee15"></a> `ChunkKdaBwdWyDqkgFused.kernel`：原 tensor为 `rKdk`，tile为 `(4,)`，tile 坐标为 `(i,)`。 [chunk_wy_dqkg_sm100.py 第 2010 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2010)

<a id="args-5eec36bececffd"></a> `ColVecLoad.begin`：原 tensor为 `mVec`，tile为 `(tile_dim,)`，tile 坐标为 `(coord_idx,)`。 [epi_ops.py 第 431 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L431)

<a id="args-e79bb10c616d31"></a> `ColVecReduce.end_loop`：原 tensor为 `mColVec`，tile为 `(tile_M,)`，tile 坐标为 `(tile_coord_mnkl[0],)`。 [epi_ops.py 第 972 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L972)

<a id="args-7d7d69157ea452"></a> `CrossEntropy.kernel`：原 tensor为 `mT`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [cross_entropy.py 第 136 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L136)

<a id="args-88353cf2dfe6a8"></a> `CrossEntropy.kernel`：原 tensor为 `mdX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [cross_entropy.py 第 251 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L251)

<a id="args-00d32b73592ebd"></a> `CrossEntropyBackward.kernel`：原 tensor为 `mT`，tile为 `tiler_mn`，tile 坐标为 `(bidx, bidy)`。 [cross_entropy.py 第 487 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L487)

<a id="args-3cb5cdf961d08f"></a> `DenseGemmKernel.kernel`：原 tensor为 `cA_mkl`，tile为 `cute.slice_(self.tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1054 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1054)

<a id="args-4179ae19860dfe"></a> `DenseGemmKernel.kernel`：原 tensor为 `cB_nkl`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1060 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1060)

<a id="args-948568e9415d5d"></a> `DenseGemmKernel.kernel`：原 tensor为 `cSFA_mkl`，tile为 `self.sfa_tile_shape_mk`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1066 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1066)

<a id="args-3a2362f66a20ad"></a> `DenseGemmKernel.kernel`：原 tensor为 `cSFB_nkl`，tile为 `self.sfb_tile_shape_nk`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1072 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1072)

<a id="args-4f346a7ea238f6"></a> `DenseGemmKernel.kernel`：原 tensor为 `directA_mkl`，tile为 `cute.slice_(self.tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 966 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L966)

<a id="args-c57f801c37e6c5"></a> `DenseGemmKernel.kernel`：原 tensor为 `directB_nkl`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 971 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L971)

<a id="args-d1361fab2a509c"></a> `DenseGemmKernel.kernel`：原 tensor为 `directSFA_mkl`，tile为 `self.sfa_tile_shape_mk`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 976 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L976)

<a id="args-ae291364e75f67"></a> `DenseGemmKernel.kernel`：原 tensor为 `directSFB_nkl`，tile为 `self.sfb_tile_shape_nk`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 981 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L981)

<a id="args-8c324e9308c5fd"></a> `DenseGemmKernel.kernel`：原 tensor为 `mA_mkl`，tile为 `cute.slice_(self.mma_tiler, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [dense_gemm.py 第 623 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L623)

<a id="args-c6897f8c22a5cd"></a> `DenseGemmKernel.kernel`：原 tensor为 `mA_mkl`，tile为 `cute.slice_(self.tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 944 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L944)

<a id="args-52ff11b93173f1"></a> `DenseGemmKernel.kernel`：原 tensor为 `mB_nkl`，tile为 `cute.slice_(self.mma_tiler, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [dense_gemm.py 第 627 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L627)

<a id="args-fd56c4bad1f757"></a> `DenseGemmKernel.kernel`：原 tensor为 `mB_nkl`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 949 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L949)

<a id="args-8a48ad7c5693cf"></a> `DenseGemmKernel.kernel`：原 tensor为 `mC_mnl`，tile为 `cute.slice_(self.mma_tiler, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [dense_gemm.py 第 631 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L631)

<a id="args-37756042859296"></a> `DenseGemmKernel.kernel`：原 tensor为 `mC_mnl`，tile为 `cute.slice_(self.tile_shape_mnk, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 986 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L986)

<a id="args-2072379a98ad7a"></a> `DenseGemmKernel.kernel`：原 tensor为 `mSFA_mkl`，tile为 `self.sfa_tile_shape_mk`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 955 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L955)

<a id="args-77e78a52a1e9be"></a> `DenseGemmKernel.kernel`：原 tensor为 `mSFB_nkl`，tile为 `self.sfb_tile_shape_nk`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 960 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L960)

<a id="args-ae8f04fc40f855"></a> `DenseGemmKernel.kernel`：原 tensor为 `sSFA`，tile为 `cute.slice_(self.tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(sfa_tile_offset, 0, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1263 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1263)

<a id="args-de80e6798ca7e2"></a> `DenseGemmKernel.kernel`：原 tensor为 `sSFB`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(sfb_tile_offset, 0, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1244)

<a id="args-6d58447ff31ac1"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：原 tensor为 `mK[batch_idx, None, kv_head_idx, None]`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(block_n, prefetch_d_qk)`。 [_dkdv_generic_sm80.py 第 491 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L491)

<a id="args-b29c04014c3164"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：原 tensor为 `mK[batch_idx, None, kv_head_idx, None]`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(block_n, s)`。 [_dkdv_generic_sm80.py 第 442 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L442)

<a id="args-03a45ec36645ff"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：原 tensor为 `mQ[batch_idx, None, q_head_idx, None]`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(m_block, prefetch_d_q)`。 [_dkdv_generic_sm80.py 第 658 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L658)

<a id="args-760739636dccd6"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：原 tensor为 `mQ[batch_idx, None, q_head_idx, None]`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(m_block, prefetch_d_qk)`。 [_dkdv_generic_sm80.py 第 486 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L486)

<a id="args-a11fee529a5d5b"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：原 tensor为 `mQ[batch_idx, None, q_head_idx, None]`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(m_block, s)`。 [_dkdv_generic_sm80.py 第 437 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L437)

<a id="args-4b430223bce251"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：原 tensor为 `mV[batch_idx, None, kv_head_idx, None]`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(block_n, prefetch_d_dov)`。 [_dkdv_generic_sm80.py 第 532 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L532)

<a id="args-210f701f039a5f"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：原 tensor为 `mV[batch_idx, None, kv_head_idx, None]`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(block_n, s)`。 [_dkdv_generic_sm80.py 第 463 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L463)

<a id="args-a0cd77a5ee75ab"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：原 tensor为 `mdO[batch_idx, None, q_head_idx, None]`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(m_block, prefetch_d_do)`。 [_dkdv_generic_sm80.py 第 629 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L629)

<a id="args-59f0dbdafc61f1"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：原 tensor为 `mdO[batch_idx, None, q_head_idx, None]`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(m_block, prefetch_d_dov)`。 [_dkdv_generic_sm80.py 第 527 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L527)

<a id="args-998b569f44c54c"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：原 tensor为 `mdO[batch_idx, None, q_head_idx, None]`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(m_block, s)`。 [_dkdv_generic_sm80.py 第 458 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L458)

<a id="args-d09823d29dc350"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：原 tensor为 `mdK[batch_idx, None, kv_head_idx, None]`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(n_block, d_block)`。 [_dkdv_generic_sm80.py 第 872 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L872)

<a id="args-9680f620915fa1"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：原 tensor为 `mdV[batch_idx, None, kv_head_idx, None]`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(n_block, d_block)`。 [_dkdv_generic_sm80.py 第 877 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L877)

<a id="args-fa8c382cef3f4d"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dK_slice`：原 tensor为 `mdK_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(n_block, d_pass)`。 [_dkdv_d512_sm90.py 第 1672 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1672)

<a id="args-5ed64a7fdff40c"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dV_slice`：原 tensor为 `mdV_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(n_block, d_pass)`。 [_dkdv_d512_sm90.py 第 1600 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1600)

<a id="args-3e1334e2f3b840"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(None, d_inner)`。 [_dkdv_d512_sm90.py 第 784 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L784)

<a id="args-69cefafc01fc6c"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [_dkdv_d512_sm90.py 第 844 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L844)

<a id="args-fa48d6472df5a5"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：原 tensor为 `mQ_cur`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(None, d_inner)`。 [_dkdv_d512_sm90.py 第 854 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L854)

<a id="args-18260a4b2a58d2"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：原 tensor为 `mQ_cur`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(None, d_pass)`。 [_dkdv_d512_sm90.py 第 944 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L944)

<a id="args-68de37e7151828"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(None, d_inner)`。 [_dkdv_d512_sm90.py 第 806 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L806)

<a id="args-658a52eca2291d"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：原 tensor为 `mdO_cur`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(None, d_inner)`。 [_dkdv_d512_sm90.py 第 889 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L889)

<a id="args-28a312c63fb9e1"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：原 tensor为 `mdO_cur`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(None, d_pass)`。 [_dkdv_d512_sm90.py 第 923 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L923)

<a id="args-1cf100be9f4b67"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：原 tensor为 `mdPsum_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [_dkdv_d512_sm90.py 第 845 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L845)

<a id="args-592b6c0bee2652"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_slice`：原 tensor为 `mdK_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(n_block, d_pass)`。 [_dkdv_d384_sm90.py 第 2197 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2197)

<a id="args-5a3e72a6c682c1"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_tail_slice`：原 tensor为 `mdK_cur`，tile为 `(self.tile_n, self.d_chunk_tail)`，tile 坐标为 `(n_block, 2)`。 [_dkdv_d384_sm90.py 第 2320 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2320)

<a id="args-ee211c388b20b4"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_slice`：原 tensor为 `mdV_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(n_block, d_pass)`。 [_dkdv_d384_sm90.py 第 2134 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2134)

<a id="args-d636cce95cf07c"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_tail_slice`：原 tensor为 `mdV_cur`，tile为 `(self.tile_n, self.d_chunk_tail)`，tile 坐标为 `(n_block, 2)`。 [_dkdv_d384_sm90.py 第 2258 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2258)

<a id="args-ec97de9045f2cc"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(None, 0)`。 [_dkdv_d384_sm90.py 第 1026 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1026)

<a id="args-746f876c61acd2"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：原 tensor为 `mK_tail_cur`，tile为 `(self.tile_n, self.d_chunk_tail)`，tile 坐标为 `(None, 2)`。 [_dkdv_d384_sm90.py 第 1049 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1049)

<a id="args-6745f7e25bb62c"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [_dkdv_d384_sm90.py 第 1135 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1135)

<a id="args-aa2c98333075ad"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：原 tensor为 `mQ_cur`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(None, 0)`。 [_dkdv_d384_sm90.py 第 1144 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1144)

<a id="args-159ef75c06b488"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：原 tensor为 `mQ_tail_cur`，tile为 `(self.tile_m, self.d_chunk_tail)`，tile 坐标为 `(None, 2)`。 [_dkdv_d384_sm90.py 第 1167 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1167)

<a id="args-df510089b7f644"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(None, 0)`。 [_dkdv_d384_sm90.py 第 1070 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1070)

<a id="args-325f2b22a5fa05"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：原 tensor为 `mV_tail_cur`，tile为 `(self.tile_n, self.d_chunk_tail)`，tile 坐标为 `(None, 2)`。 [_dkdv_d384_sm90.py 第 1093 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1093)

<a id="args-98f5fcb22aa3d1"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：原 tensor为 `mdO_cur`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(None, 0)`。 [_dkdv_d384_sm90.py 第 1195 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1195)

<a id="args-40ca1eefdc55eb"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：原 tensor为 `mdO_tail_cur`，tile为 `(self.tile_m, self.d_chunk_tail)`，tile 坐标为 `(None, 2)`。 [_dkdv_d384_sm90.py 第 1218 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1218)

<a id="args-9e548e29a18a98"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：原 tensor为 `mdPsum_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [_dkdv_d384_sm90.py 第 1136 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1136)

<a id="args-188c57bd2723d3"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：原 tensor为 `mK[batch_idx, None, kv_head_idx, None]`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(n_block, prefetch_d)`。 [_dq_generic_sm80.py 第 555 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L555)

<a id="args-0cb418288d88f7"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：原 tensor为 `mK[batch_idx, None, kv_head_idx, None]`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(n_block, prefetch_d_qk)`。 [_dq_generic_sm80.py 第 412 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L412)

<a id="args-d136272422e527"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：原 tensor为 `mK[batch_idx, None, kv_head_idx, None]`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(n_block, s)`。 [_dq_generic_sm80.py 第 387 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L387)

[返回cute.local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
