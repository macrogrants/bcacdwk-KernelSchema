# cute.make_tensor · 调用时的参数与作用域（1）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c730065375ca8a"></a> `AddRMSNormFP4QuantKernel.kernel`：`mW.iterator`，`mW_expanded_layout`。 [add_rmsnorm_fp4quant.py 第 453 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L453)

<a id="args-2874d6f60e29ec"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`cute.recast_ptr(sB_packed.iterator, dtype=self.b_compute_dtype)`，`b_bf16_logical_layout`。 [dense_gemm_bf16_fp4_blackwell.py 第 625 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L625)

<a id="args-9d6ce8126db20c"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`：`mA.iterator`，`layout=cute.make_ordered_layout((m, k, l), order=(1, 0, 2))`。 [dense_gemm_bf16_fp4_blackwell.py 第 1439 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1439)

<a id="args-fffc618627e882"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`：`mB_packed.iterator`，`layout=cute.make_ordered_layout((k_tiles, n_packed, l), order=(1, 0, 2))`。 [dense_gemm_bf16_fp4_blackwell.py 第 1443 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1443)

<a id="args-25a534337e91f8"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`：`mB_sf.iterator`，`layout=cute.make_ordered_layout((k_sf_groups, n, l), order=(1, 0, 2))`。 [dense_gemm_bf16_fp4_blackwell.py 第 1447 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1447)

<a id="args-f231b1465b1492"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`：`mC.iterator`，`layout=cute.make_ordered_layout((m, n, l), order=(1, 0, 2))`。 [dense_gemm_bf16_fp4_blackwell.py 第 1451 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1451)

<a id="args-091cd3578161bd"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`Q.iterator`，`cute.make_layout((Q.shape[1], Q.shape[0], Q.shape[2]), stride=(Q.stride[1], Q.stride[0], Q.stride[2]))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 285 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L285)

<a id="args-cb97e16713662a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`dO.iterator`，`cute.make_layout((dO.shape[1], dO.shape[0], dO.shape[2]), stride=(dO.stride[1], dO.stride[0], dO.stride[2]))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 341 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L341)

<a id="args-46f55f2d13864e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`tP_fake_ptr`，`P_smem_layout_staged.outer`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1003 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1003)

<a id="args-e9fcb2c1a6edd8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`tmem_ptr + self.tmem_S_offset`，`tSTtST.layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1103 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1103)

<a id="args-4ee20f65b8b6ab"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`tmem_ptr + self.tmem_dK_offset`，`tdKtdK.layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1120 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1120)

<a id="args-518623d5d8cecd"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`tmem_ptr + self.tmem_dP_offset`，`tdPTtdPT.layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1115 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1115)

<a id="args-e7dab3c6621b57"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`tmem_ptr + self.tmem_dV_offset`，`tdVtdV.layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1125 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1125)

<a id="args-000a00111859b5"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`cute.recast_ptr(sP.iterator, sdK_epi_layout.inner, dK.element_type)`，`sdK_epi_layout.outer`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2931 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2931)

<a id="args-4ecc9c75a514cd"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`cute.recast_ptr(sdOT.iterator, sdV_epi_layout.inner, dV.element_type)`，`sdV_epi_layout.outer`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2935 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2935)

<a id="args-c811cf9f7aebdf"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`dK.iterator + mdK_offset`，`cute.make_layout((K, self.tile_shape_dQ_K, HB), stride=dK.stride)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2912 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2912)

<a id="args-8eaff15ce86ee9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`dK_tma.iterator`，`cute.make_layout((K, self.cta_tiler[2], HB), stride=dK_tma.stride)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3007 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3007)

<a id="args-c351fbfac89e12"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`dV.iterator`，`cute.make_layout((K, self.cta_tiler[2], HB), stride=dV.stride)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2967 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2967)

<a id="args-3c3245935f14ab"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`dV_tma.iterator`，`cute.make_layout((K, self.cta_tiler[2], HB), stride=dV_tma.stride)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2997 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2997)

<a id="args-b1f2f8625835c1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`mdV_in.iterator + offset_mdV`，`mdV_in.layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2971 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2971)

<a id="args-0293906aad6262"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`dK.iterator + mdK_offset`，`cute.make_layout((K, self.tile_shape_dQ_K, HB), stride=dK.stride)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2811 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2811)

<a id="args-950067843d2a1a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`dV.iterator + mdV_offset`，`cute.make_layout((K, self.tile_shape_dV_dO, HB), stride=dV.stride)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2823 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2823)

<a id="args-120581a79bc550"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.get_workspace_tensor`：`scaled_lse_iter`，`cute.make_layout((S_Q, ((H_r, H_k), B)), stride=(1, ((S_Q, S_Q * H_r), 0 if varlen else S_Q * H)))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3145 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3145)

<a id="args-17a7032834edd2"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.get_workspace_tensor`：`sum_OdO_iter`，`cute.make_layout((S_Q, ((H_r, H_k), B)), stride=(1, ((S_Q, S_Q * H_r), 0 if varlen else S_Q * H)))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3138 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3138)

<a id="args-f886d957d21d1d"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x128_2cta`：`smem_slice_tmp.iterator`，`cute.make_layout(tmp_shape, stride=tmp_stride)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2400 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2400)

<a id="args-730897bea082dc"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`do_tensor.iterator`，`do_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 227 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L227)

<a id="args-e8bab4018047ec"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`dq_tensor.iterator`，`dq_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 287 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L287)

<a id="args-d39aa35e911215"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`k_tensor.iterator`，`k_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 240 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L240)

<a id="args-32f72e279a3828"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`k_tensor.iterator`，`kt_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 253 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L253)

<a id="args-224df7518f38bd"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`lse_tensor.iterator`，`lse_tensor.layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 268 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L268)

<a id="args-5bbc1d6f431cd2"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`q_tensor.iterator`，`q_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 214 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L214)

<a id="args-7a67ae293180ea"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`sum_odo_tensor.iterator`，`sum_odo_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 274 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L274)

<a id="args-b5556f79a6e980"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`v_tensor.iterator`，`v_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 266 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L266)

<a id="args-0f37b789332769"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`cute.recast_ptr(tTMEM_STORErdP.iterator, dtype=self.acc_dtype)`，`tTMEM_STOREcdP.shape`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2186 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2186)

<a id="args-37bc6f7bf3550b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tdPcdP_slice.iterator`，`tdPcdP_dS_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2180 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2180)

<a id="args-15356dcc171282"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tdPtdP_slice.iterator`，`tdPtdP_dS_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2176 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2176)

<a id="args-b58a3cb6d18fda"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.recast_ptr(sdO.iterator, sdQ_epi_layout.inner, self.dq_dtype)`，`sdQ_epi_layout.outer`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 857 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L857)

<a id="args-12ae2890e3abf1"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.recast_ptr(tdStdS_slice.iterator, dtype=self.q_dtype)`，`tdQrdS.layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1396 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1396)

<a id="args-72b30bcaab4b43"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tStS.iterator + self.tmem_s_offset`，`tStS.layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 886 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L886)

<a id="args-af09c82ca78bea"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tdPtdP.iterator + self.tmem_dp_offset`，`tdPtdP.layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 887 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L887)

<a id="args-dec29e36eb9595"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tdQtdQ.iterator + self.tmem_dq_offset`，`tdQtdQ_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 888 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L888)

<a id="args-9770e6a9b70cfc"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tdStdS_slice.iterator`，`ds_tmem_layout_staged.outer`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1392 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1392)

<a id="args-30681cdac1a1a4"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`k_in.iterator`，`k_layout`。 [prefill.py 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L126)

<a id="args-16338f12c6f1a5"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`k_tensor.iterator`，`k_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 334 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L334)

<a id="args-1a112345fa4e85"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`k_tensor.iterator`，`k_paged_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 317 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L317)

<a id="args-c24e05694db7bb"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`lse_tensor.iterator`，`lse_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 355 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L355)

<a id="args-bb61522e3a92fc"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`mPageTable.iterator`，`page_table_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 327 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L327)

<a id="args-9dd1b94b8f33d3"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`o_in.iterator + o_offset`，`o_layout`。 [prefill.py 第 138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L138)

<a id="args-ae2e51a44601cf"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`o_tensor.iterator`，`o_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 348 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L348)

<a id="args-a482aba1de6b82"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`params_in.iterator`，`cute.make_layout(self.fusion.params_shape, stride=self.fusion.params_strides)`。 [prefill.py 第 141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L141)

<a id="args-724694a65ed4bf"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`q_in.iterator`，`q_layout`。 [prefill.py 第 120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L120)

<a id="args-7ad1d22260f580"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`q_tensor.iterator`，`q_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 306 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L306)

<a id="args-786ffcda0f7f17"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`v_in.iterator`，`v_layout`。 [prefill.py 第 132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L132)

<a id="args-8da9e61dd20a97"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`v_tensor.iterator`，`v_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 340 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L340)

<a id="args-688f3c0c972c59"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`v_tensor.iterator`，`v_paged_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 322 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L322)

<a id="args-f6969b5f2cbcc1"></a> `BlackwellFusedMultiHeadAttentionForward._create_mma_fragments`：`tOrP.iterator + p_scale * self.tmem.p0_offset`，`tOrP.layout`。 [prefill.py 第 333 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L333)

<a id="args-8cc03815ccf903"></a> `BlackwellFusedMultiHeadAttentionForward._create_mma_fragments`：`tOrP.iterator + p_scale * self.tmem.p1_offset`，`tOrP.layout`。 [prefill.py 第 336 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L336)

<a id="args-b0759cd73bcb75"></a> `BlackwellFusedMultiHeadAttentionForward._create_mma_fragments`：`tOtO.iterator + self.tmem.o0_offset`，`tOtO.layout`。 [prefill.py 第 327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L327)

<a id="args-846b9942d4abd8"></a> `BlackwellFusedMultiHeadAttentionForward._create_mma_fragments`：`tOtO.iterator + self.tmem.o1_offset`，`tOtO.layout`。 [prefill.py 第 328 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L328)

<a id="args-e9b4e5f8addc8c"></a> `BlackwellFusedMultiHeadAttentionForward._create_mma_fragments`：`tStS.iterator`，`p_tmem_layout_staged.outer`。 [prefill.py 第 330 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L330)

<a id="args-8ced659541e2d7"></a> `BlackwellFusedMultiHeadAttentionForward._create_mma_fragments`：`tStS.iterator + self.tmem.s0_offset`，`tStS.layout`。 [prefill.py 第 325 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L325)

<a id="args-8880cb60838e18"></a> `BlackwellFusedMultiHeadAttentionForward._create_mma_fragments`：`tStS.iterator + self.tmem.s1_offset`，`tStS.layout`。 [prefill.py 第 326 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L326)

<a id="args-efbf4d3fb04a94"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tScS_slice.iterator`，`stats_c_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 1718 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1718)

<a id="args-4e988204df4233"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tStS_slice.iterator + self.tilePlikeFP32`，`stats_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 1717 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1717)

<a id="args-f47cf7ec7278fb"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cute.recast_ptr(sK.iterator, v_smem_layout_staged.inner)`，`v_smem_layout_staged.outer`。 [prefill.py 第 434 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L434)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
