# cute.group_modes · 调用时的参数与作用域（6）

合并指定半开区间内的 mode 并保留嵌套逻辑。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-18cb78067d726a"></a> `cvt_sf_MKL_to_M32x4xrm_K4xrk_L`：`sf_mma_tensor`，`1`，`3`。 [grouped_gemm_masked_blackwell.py 第 2813 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2813)

<a id="args-e7f1da0365df59"></a> `cvt_sf_MKL_to_M32x4xrm_K4xrk_L_mma_spec`：`sf_mma_tensor`，`0`，`3`。 [grouped_gemm_masked_blackwell.py 第 2826 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2826)

<a id="args-1ffb461824e851"></a> `cvt_sf_MKL_to_M32x4xrm_K4xrk_L_mma_spec`：`sf_mma_tensor`，`1`，`3`。 [grouped_gemm_masked_blackwell.py 第 2827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2827)

<a id="args-5a5475f0c21acf"></a> `dKGemmKernel.__call__`：`I`，`0`，`2`。 [flash_bwd_mla_dk_sm100.py 第 154 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L154)

<a id="args-ea3cc908c68744"></a> `dKGemmKernel.__call__`：`Q`，`0`，`2`。 [flash_bwd_mla_dk_sm100.py 第 155 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L155)

<a id="args-f0fa5f5cbca642"></a> `dKGemmKernel.__call__`：`dKaccum`，`0`，`2`。 [flash_bwd_mla_dk_sm100.py 第 156 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L156)

<a id="args-3c1311e7cabba7"></a> `dKGemmKernel.__call__`：`dS`，`0`，`2`。 [flash_bwd_mla_dk_sm100.py 第 153 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L153)

<a id="args-8a6f6bdd7473c4"></a> `dKGemmKernel.epilogue_scatter_reduce`：`tTR_tAcc`，`3`，`cute.rank(tTR_tAcc)`。 [flash_bwd_mla_dk_sm100.py 第 1074 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1074)

<a id="args-830fbac7034495"></a> `dKGemmKernel.kernel`：`sQ`，`0`，`3`。 [flash_bwd_mla_dk_sm100.py 第 647 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L647)

<a id="args-5fd0d2df62d850"></a> `dKGemmKernel.kernel`：`sdS`，`0`，`3`。 [flash_bwd_mla_dk_sm100.py 第 637 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L637)

<a id="args-a2296f76b8a29f"></a> `dKGemmKernel.kernel`：`tCgQ`，`0`，`3`。 [flash_bwd_mla_dk_sm100.py 第 648 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L648)

<a id="args-84ec6259da2954"></a> `dKGemmKernel.kernel`：`tCgdS`，`0`，`3`。 [flash_bwd_mla_dk_sm100.py 第 638 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L638)

<a id="args-66a901853c1d24"></a> `dQdQvGemmKernel.__call__.group_batch_seqlen`：`t`，`0`，`2`。 [flash_bwd_mla_dq_dqv_sm100.py 第 168 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L168)

<a id="args-d851d92899a12f"></a> `dQdQvGemmKernel.epilogue_gmem_copy_and_partition`：`gC_epi`，`0`，`2`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1255 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1255)

<a id="args-7322f672e5f2ff"></a> `dQdQvGemmKernel.epilogue_gmem_copy_and_partition`：`sC`，`0`，`2`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1253 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1253)

<a id="args-e93ed0aad0628c"></a> `dQdQvGemmKernel.kernel`：`bSG_gdQ`，`1`，`cute.rank(bSG_gdQ)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1079 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1079)

<a id="args-1eb31433eab72d"></a> `dQdQvGemmKernel.kernel`：`bSG_gdQv`，`1`，`cute.rank(bSG_gdQv)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1068 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1068)

<a id="args-a2b15965eac78f"></a> `dQdQvGemmKernel.kernel`：`sdS`，`0`，`3`。 [flash_bwd_mla_dq_dqv_sm100.py 第 652 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L652)

<a id="args-cdce90df2c4324"></a> `dQdQvGemmKernel.kernel`：`tTR_dQtAcc`，`3`，`cute.rank(tTR_dQtAcc)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1078 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1078)

<a id="args-b971660ae09f43"></a> `dQdQvGemmKernel.kernel`：`tTR_dQvtAcc`，`3`，`cute.rank(tTR_dQvtAcc)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1067 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1067)

<a id="args-dc2f05f97c9195"></a> `dQdQvGemmKernel.kernel`：`tdQvgdS`，`0`，`3`。 [flash_bwd_mla_dq_dqv_sm100.py 第 653 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L653)

<a id="args-dce530639dd100"></a> `gather_k_get_copy_fn`：`tAsA`，`0`，`3`。 [copy_utils.py 第 1294 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1294)

<a id="args-6265dd63c6f24f"></a> `gather_m_get_copy_fn`：`cute.slice_(tAsA, (None, None, 0, None))`，`0`，`2`。 [copy_utils.py 第 1220 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1220)

<a id="args-9db653af870838"></a> `kernel`：`bSG_gC`，`1`，`cute.rank(bSG_gC)`。 [dense_gemm_5.py 第 360 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L360)

<a id="args-c9f17f73585031"></a> `kernel`：`bSG_gC_tile`，`1`，`cute.rank(bSG_gC_tile)`。 [dense_gemm_7.py 第 577 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L577)

<a id="args-481c2af42a3fc4"></a> `kernel`：`cute.local_tile(tma_tensor, (TILE,), (None,))`，`0`，`1`。 [racecheck_repro_1d_tensor.py 第 40 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L40)

<a id="args-fdb54b84df9073"></a> `kernel`：`gA`，`0`，`2`。 [dense_gemm_1.py 第 245 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L245)

<a id="args-8efb83cdc65b70"></a> `kernel`：`s`，`0`，`1`。 [racecheck_repro_1d_tensor.py 第 39 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L39)

<a id="args-d87914e392cc46"></a> `kernel`：`sA`，`0`，`3`。 [dense_gemm_2.py 第 196 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L196)

<a id="args-d269e557df9abd"></a> `kernel`：`sB`，`0`，`3`。 [dense_gemm_2.py 第 203 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L203)

<a id="args-a58b8eb4d71496"></a> `kernel`：`sB[(None, None), None, None, None]`，`0`，`4`。 [dense_gemm_1.py 第 255 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L255)

<a id="args-a8d3d28597b8bb"></a> `kernel`：`sC`，`0`，`2`。 [dense_gemm_5.py 第 356 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L356)

<a id="args-bcf95b49858f73"></a> `kernel`：`tCgA`，`0`，`3`。 [dense_gemm_2.py 第 197 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L197)

<a id="args-6a35af8bec9aa9"></a> `kernel`：`tCgB`，`0`，`3`。 [dense_gemm_2.py 第 204 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L204)

<a id="args-a21c2c3b877098"></a> `kernel`：`tCgB[(None, None), None, None, None, None]`，`0`，`4`。 [dense_gemm_1.py 第 258 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L258)

<a id="args-972bcbbc68ba66"></a> `kernel`：`tCgC_epi`，`0`，`2`。 [dense_gemm_5.py 第 357 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L357)

<a id="args-eedd767f64c600"></a> `kernel`：`tDgC`，`3`，`cute.rank(tDgC)`。 [dense_gemm_4.py 第 397 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L397)

<a id="args-6dfb82ce662a9b"></a> `kernel`：`tDtC`，`3`，`cute.rank(tDtC)`。 [dense_gemm_4.py 第 396 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L396)

<a id="args-67e1772500dfa9"></a> `kernel`：`tEPIgC`，`0`，`2`。 [dense_gemm_7min.py 第 366 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L366)

<a id="args-68e08061e8d3bd"></a> `kernel`：`tTR_tAcc`，`3`，`cute.rank(tTR_tAcc)`。 [dense_gemm_5.py 第 326 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L326)

<a id="args-dfad5df501ed82"></a> `kernel`：`tTRgC_tile`，`3`，`cute.rank(tTRgC_tile)`。 [dense_gemm_1.py 第 409 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L409)

<a id="args-3795fdae8f2814"></a> `kernel`：`tTRtC`，`3`，`cute.rank(tTRtC)`。 [dense_gemm_1.py 第 305 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L305)

<a id="args-c1f2fc4b5d325f"></a> `make_packgqa_tiled_tma_atom`：`gmem_tensor`，`0`，`2`。 [pack_gqa.py 第 59 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L59)

<a id="args-95f2abc9647b5a"></a> `tma_get_copy_fn`：`gmem_tensor`，`0`，`group_rank_gmem`。 [copy_utils.py 第 1006 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1006)

<a id="args-2e38e52df5eac2"></a> `tma_get_copy_fn`：`smem_tensor`，`0`，`group_rank_smem`。 [copy_utils.py 第 1005 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1005)

[返回cute.group_modes 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
