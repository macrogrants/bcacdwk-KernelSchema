# cute.make_layout · 调用时的参数与作用域（1）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-33d51fb29d3fd7"></a> `AddRMSNormFP4QuantKernel.__call__`：`tv_shape`，`stride=tv_stride`。 [add_rmsnorm_fp4quant.py 第 312 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L312)

<a id="args-ddee9c2c59934f"></a> `AddRMSNormFP4QuantKernel.kernel`：`(rows_per_block, (warps_per_row, cluster_n))`。 [add_rmsnorm_fp4quant.py 第 429 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L429)

<a id="args-1119d8066acc9f"></a> `AddRMSNormFP4QuantKernel.kernel`：`(rows_per_block, warps_per_row)`。 [add_rmsnorm_fp4quant.py 第 422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L422)

<a id="args-10360f093f94dc"></a> `AddRMSNormFP4QuantKernel.kernel`：`(tiler_mn[0],)`，`stride=(0,)`。 [add_rmsnorm_fp4quant.py 第 451 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L451)

<a id="args-360a0b88936c59"></a> `BlackwellDenseGemmBf16Fp4Kernel._setup_attributes`：`self.atom_layout`。 [dense_gemm_bf16_fp4_blackwell.py 第 257 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L257)

<a id="args-24058a7ada830d"></a> `BlackwellDenseGemmBf16Fp4Kernel._setup_attributes`：`self.cluster_shape_mnk`。 [dense_gemm_bf16_fp4_blackwell.py 第 270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L270)

<a id="args-b0c3fbe7912ab9"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`(1, *cta_layout_mnk.shape)`。 [dense_gemm_bf16_fp4_blackwell.py 第 534 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L534)

<a id="args-d467474ecdff36"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`1`。 [dense_gemm_bf16_fp4_blackwell.py 第 938 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L938)

<a id="args-a91ce6b1d8ca39"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`cute.slice_(cta_layout_mnk, (0, None, 0)).shape`。 [dense_gemm_bf16_fp4_blackwell.py 第 589 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L589)

<a id="args-46b42154922d68"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`cute.slice_(cta_layout_mnk, (None, 0, 0)).shape`。 [dense_gemm_bf16_fp4_blackwell.py 第 600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L600)

<a id="args-b95892caa8ef71"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`rD_shape[:3]`。 [dense_gemm_bf16_fp4_blackwell.py 第 929 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L929)

<a id="args-aa3a57da71968c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`(K.shape[1], K.shape[4], hb)`，`stride=(cute.assume(K.stride[1], divby=64), K.stride[4], ((0, K.stride[2]), 0 if cumulative_s_k is not None else cute.assume(K.stride[0], divby=64)))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 257 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L257)

<a id="args-0d21047d1712e8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`(Q.shape[1], Q.shape[0], Q.shape[2])`，`stride=(Q.stride[1], Q.stride[0], Q.stride[2])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 287 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L287)

<a id="args-ace1effd09cee4"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`(Q.shape[1], Q.shape[4], hb)`，`stride=(cute.assume(Q.stride[1], divby=64), Q.stride[4], ((Q.stride[3], Q.stride[2]), 0 if cumulative_s_q is not None else cute.assume(Q.stride[0], divby=64)))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 242 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L242)

<a id="args-d68a9d40436ae8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`(V.shape[1], V.shape[4], hb)`，`stride=(cute.assume(V.stride[1], divby=64), V.stride[4], ((0, V.stride[2]), 0 if cumulative_s_k is not None else cute.assume(V.stride[0], divby=64)))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 272 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L272)

<a id="args-bec9301c55d33d"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`(dK.shape[1], dK.shape[4], hb)`，`stride=(cute.assume(dK.stride[1], divby=64), dK.stride[4], ((0, dK.stride[2]), 0 if cumulative_s_k is not None else cute.assume(dK.stride[0], divby=64)))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 298 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L298)

<a id="args-3543a28a56c471"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`(dO.shape[1], dO.shape[0], dO.shape[2])`，`stride=(dO.stride[1], dO.stride[0], dO.stride[2])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 343 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L343)

<a id="args-b2c219208546e6"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`(dO.shape[1], dO.shape[4], hb)`，`stride=(cute.assume(dO.stride[1], divby=64), dO.stride[4], ((dO.stride[3], dO.stride[2]), 0 if cumulative_s_q is not None else cute.assume(dO.stride[0], divby=64)))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 327 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L327)

<a id="args-ba88e98a52490c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`(dV.shape[1], dV.shape[4], hb)`，`stride=(cute.assume(dV.stride[1], divby=64), dV.stride[4], ((0, dV.stride[2]), 0 if cumulative_s_k is not None else cute.assume(dV.stride[0], divby=64)))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 312 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L312)

<a id="args-16bece0872392a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`(self.cta_tiler[0], self.load_compute_LSE_stage)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 517 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L517)

<a id="args-f39e0b092eee67"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`(self.cta_tiler[0], self.load_compute_sum_OdO_stage)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 518 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L518)

<a id="args-e4edc277b1d13f"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`self.cluster_shape_mnk`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 427 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L427)

<a id="args-4ad3f7d910527e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`(K, self.cta_tiler[2], HB)`，`stride=dK_tma.stride`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3009 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3009)

<a id="args-13db6d196431fc"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`(K, self.cta_tiler[2], HB)`，`stride=dV.stride`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2968 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2968)

<a id="args-cf1b0be3cf25da"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`(K, self.cta_tiler[2], HB)`，`stride=dV_tma.stride`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2999 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2999)

<a id="args-e7c1477af476f7"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`(K, self.tile_shape_dQ_K, HB)`，`stride=dK.stride`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2914 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2914)

<a id="args-6310878b84604c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`1`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3052 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3052)

<a id="args-eb40f0a97ff062"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`(K, self.tile_shape_dQ_K, HB)`，`stride=dK.stride`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2813 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2813)

<a id="args-249ef3d0cce75a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`(K, self.tile_shape_dV_dO, HB)`，`stride=dV.stride`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2825 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2825)

<a id="args-617ccbbfdd1991"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.get_workspace_tensor`：`(S_Q, ((H_r, H_k), B))`，`stride=(1, ((S_Q, S_Q * H_r), 0 if varlen else S_Q * H))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3140 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3140)

<a id="args-61077abf7c0223"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cute.size(cta_layout_vmnk, mode=[1])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1872 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1872)

<a id="args-0f7627700cb5ad"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cute.size(cta_layout_vmnk, mode=[2])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1865 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1865)

<a id="args-080fa7591e539b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`self.cluster_shape_mnk`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1858 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1858)

<a id="args-bbe685fde2ffa1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x128_2cta`：`tmp_shape`，`stride=tmp_stride`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2401 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2401)

<a id="args-d083e2a0607351"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x64_2cta`：`tmp_shape`，`stride=tmp_stride`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2440 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2440)

<a id="args-9db9987ac47029"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma64x64`：`tmp_shape`，`stride=tmp_stride`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2344 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2344)

<a id="args-ff8c987e68f69e"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`(s_lse64, ((h_r, h_k), b_lse))`，`stride=(1, ((s_lse64, h_r64 * s_lse64), stride_b_lse))`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 270 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L270)

<a id="args-9ac6f11c6387c3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`(self.cta_tiler[0], self.load_compute_LSE_stage)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 464 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L464)

<a id="args-c782ddc44ffcaa"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`(self.cta_tiler[0], self.load_compute_sum_OdO_stage)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 465 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L465)

<a id="args-8802dabd360aac"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`self.cluster_shape_mnk`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 368 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L368)

<a id="args-cd59cd3b66df01"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`(tdPcdP_slice.shape[0], tilePlikeFP32)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2178 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2178)

<a id="args-e6b8914982c85f"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`(tdPtdP_slice.shape[0], tilePlikeFP32)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2174 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2174)

<a id="args-0f1d1a608eea7c"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`1`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2266 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2266)

<a id="args-5833a6576acb88"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 994 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L994)

<a id="args-18ad65474f2d17"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1007 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1007)

<a id="args-dbbee90de82f1c"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`self.iterations_dsk`，`stride=self.dsk_mma_tiler[1] // self.tmem_warp_shape_mn[1]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 881 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L881)

<a id="args-a178caebc77c04"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`(b, mPageTable.shape[1])`，`stride=(Int64(mPageTable.shape[1]), 1)`。 [sm100_hd256_2cta_fmha_forward.py 第 323 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L323)

<a id="args-1b163b7fe85159"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`(d, page_size, h_k, num_pages)`，`stride=(1, d64 * h_k64, d64, page_size64 * d64 * h_k64)`。 [sm100_hd256_2cta_fmha_forward.py 第 318 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L318)

<a id="args-b5b55571a8a3bf"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`(d, s_k_all, ((h_r, h_k), b_kv))`，`stride=(1, d * h_k, ((0, d), stride_b_kv))`。 [prefill.py 第 128 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L128)

<a id="args-9e86f8ffa60de5"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`(d, s_k_total, ((h_r, h_k), b))`，`stride=(1, d64 * h_k64, ((0, d64), stride_b_kv))`。 [sm100_hd256_2cta_fmha_forward.py 第 336 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L336)

<a id="args-6dc5e2ea9da680"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`(page_size, d, h_k, num_pages)`，`stride=(d64 * h_k64, 1, d64, page_size64 * d64 * h_k64)`。 [sm100_hd256_2cta_fmha_forward.py 第 313 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L313)

<a id="args-9744e529952fe8"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`(s_k_all, d, ((h_r, h_k), b_kv))`，`stride=(d * h_k, 1, ((0, d), stride_b_kv))`。 [prefill.py 第 122 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L122)

<a id="args-2402a1fc4cab61"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`(s_k_total, d, ((h_r, h_k), b))`，`stride=(d64 * h_k64, 1, ((0, d64), stride_b_kv))`。 [sm100_hd256_2cta_fmha_forward.py 第 330 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L330)

<a id="args-fc2a3b72ad87ab"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`(s_lse64, ((h_r, h_k), b_lse))`，`stride=(1, ((s_lse64, h_r64 * s_lse64), stride_b_lse))`。 [sm100_hd256_2cta_fmha_forward.py 第 351 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L351)

<a id="args-6cb20a072e22c4"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`(s_q, d, ((h_r, h_k), b_o))`，`stride=(d * h_r * h_k, 1, ((d, d * h_r), stride_b_o))`。 [prefill.py 第 134 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L134)

<a id="args-f058a2a4d809fb"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`(s_q_all, d, ((h_r, h_k), b_q))`，`stride=(d * h_r * h_k, 1, ((d, d * h_r), stride_b_q))`。 [prefill.py 第 116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L116)

<a id="args-2730e52cbdc278"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`(s_q_total, d, ((h_r, h_k), b))`，`stride=(d64 * h_r64 * h_k64, 1, ((d64, d64 * h_r64), stride_b_qo))`。 [sm100_hd256_2cta_fmha_forward.py 第 302 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L302)

<a id="args-27b282c40f4115"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`self.cluster_shape_mnk`。 [sm100_hd256_2cta_fmha_forward.py 第 422 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L422)

<a id="args-cff9f982835968"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`self.fusion.params_shape`，`stride=self.fusion.params_strides`。 [prefill.py 第 143 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L143)

<a id="args-d95ee94327a579"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`(tScS_slice.shape[0], 2)`。 [sm100_hd256_2cta_fmha_forward.py 第 1715 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1715)

<a id="args-b1a6cafebb5501"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`(tStS_slice.shape[0], 2)`。 [sm100_hd256_2cta_fmha_forward.py 第 1712 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1712)

<a id="args-22bda7d30b5a64"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`2`，`stride=cute.size(tTMEM_LOADcO[None, 0, 0].shape)`。 [sm100_hd256_2cta_fmha_forward.py 第 1757 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1757)

<a id="args-5b133c9afbba4b"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tTMEM_LOADcO[None, 0, 0].shape`。 [sm100_hd256_2cta_fmha_forward.py 第 1756 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1756)

<a id="args-788c7e63feefb5"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [sm100_hd256_2cta_fmha_forward.py 第 851 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L851)

<a id="args-3e66686a5725fc"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [sm100_hd256_2cta_fmha_forward.py 第 864 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L864)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
