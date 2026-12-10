# cute.size · 调用时的参数与作用域（14）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-41dfce280b984d"></a> `compute_sm100_fmha_grid`：`o_shape[2][1]`。 [tile_scheduler.py 第 1389 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1389)

<a id="args-d1a0f83d263880"></a> `compute_sm100_fmha_grid_clc`：`o_shape[0]`。 [tile_scheduler.py 第 1632 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1632)

<a id="args-cb22c412d34143"></a> `compute_sm100_fmha_grid_clc`：`o_shape[2][0]`。 [tile_scheduler.py 第 1633 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1633)

<a id="args-58970e90f1f264"></a> `compute_sm100_fmha_grid_clc`：`o_shape[2][1]`。 [tile_scheduler.py 第 1634 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1634)

<a id="args-02f635bd3e2927"></a> `concat_to_interleave`：`a`，`mode=[dim]`。 [layout_utils.py 第 28 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L28)

<a id="args-97d4c4c1cc0330"></a> `cpasync_bulk_get_copy_fn.copy_bulk`：`src.shape[:-1]`。 [copy_utils.py 第 308 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L308)

<a id="args-41068314b8e88d"></a> `cpasync_bulk_get_copy_fn.copy_bulk_s2g`：`src.shape[:-1]`。 [copy_utils.py 第 930 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L930)

<a id="args-4bae629c5721b1"></a> `cpasync_bulk_get_copy_fn.copy_bulk_s2g_single_stage`：`src.shape`。 [copy_utils.py 第 943 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L943)

<a id="args-d78ef00a212072"></a> `cpasync_bulk_get_copy_fn.copy_bulk_single_stage`：`src.shape`。 [copy_utils.py 第 318 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L318)

<a id="args-27dba34ed51934"></a> `cute_packed_mask_aux`：`n_idx.shape`。 [mask_mod_definitions.py 第 624 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L624)

<a id="args-0c9d7565a9ead0"></a> `cvt_f16`：`dst.shape`。 [utils.py 第 667 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L667)

<a id="args-4fa902c1d76659"></a> `cvt_f16`：`dst_i32`。 [utils.py 第 675 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L675)

<a id="args-30c40f7a01f9d5"></a> `cvt_f16`：`src.shape`。 [utils.py 第 668 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L668)

<a id="args-a60068dba7c7a6"></a> `cvt_sf_M32x4xrm_K4xrk_L_to_MKL`：`sf_unswizzled_tensor`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3657 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3657)

<a id="args-c0c77e9b5b7b94"></a> `cvt_sf_MKL_to_M32x4xrm_K4xrk_L`：`sf_ref_tensor`。 [grouped_gemm_masked_blackwell.py 第 2814 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2814)

<a id="args-e96f232a6b7055"></a> `dKGemmKernel.__call__`：`dS_mkl.shape[2]`。 [flash_bwd_mla_dk_sm100.py 第 343 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L343)

<a id="args-d2016936342ecf"></a> `dKGemmKernel.__call__`：`self.cluster_layout_vmnk.shape[1]`。 [flash_bwd_mla_dk_sm100.py 第 199 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L199)

<a id="args-6236fa293f04ca"></a> `dKGemmKernel.__call__`：`self.cluster_layout_vmnk.shape[2]`。 [flash_bwd_mla_dk_sm100.py 第 198 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L198)

<a id="args-f322a053ac89d7"></a> `dKGemmKernel.__call__`：`self.epi_tile_dK[1].shape`。 [flash_bwd_mla_dk_sm100.py 第 211 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L211)

<a id="args-720f8d19af5075"></a> `dKGemmKernel.__call__`：`self.tiled_mma_dK.shape_mnk`，`mode=[2]`。 [flash_bwd_mla_dk_sm100.py 第 178 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L178)

<a id="args-5e66fc4917c20c"></a> `dKGemmKernel.epilogue_scatter_reduce`：`tCrC`，`mode=[0]`。 [flash_bwd_mla_dk_sm100.py 第 1121 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1121)

<a id="args-126b269db76e60"></a> `dKGemmKernel.epilogue_scatter_reduce`：`tCrC`，`mode=[1]`。 [flash_bwd_mla_dk_sm100.py 第 1120 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1120)

<a id="args-dd10f7399c5fac"></a> `dKGemmKernel.epilogue_scatter_reduce`：`tTR_tAcc.shape`，`mode=[3]`。 [flash_bwd_mla_dk_sm100.py 第 1084 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1084)

<a id="args-0b0b4e291971c7"></a> `dKGemmKernel.kernel`：`epi_tile_dK[1]`。 [flash_bwd_mla_dk_sm100.py 第 980 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L980)

<a id="args-c463b4b3ae3d51"></a> `dKGemmKernel.kernel`：`gQ_nkl`，`mode=[2]`。 [flash_bwd_mla_dk_sm100.py 第 597 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L597)

<a id="args-eeea75a17a0ebe"></a> `dKGemmKernel.kernel`：`gdS_mkl`，`mode=[2]`。 [flash_bwd_mla_dk_sm100.py 第 605 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L605)

<a id="args-6ac24da24a9454"></a> `dKGemmKernel.kernel`：`gdS_mkl`，`mode=[3]`。 [flash_bwd_mla_dk_sm100.py 第 606 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L606)

<a id="args-f69cdb692d446f"></a> `dKGemmKernel.kernel`：`self.cluster_shape_mn`。 [flash_bwd_mla_dk_sm100.py 第 511 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L511)

<a id="args-1cdf6a8871df4b"></a> `dKGemmKernel.kernel`：`tCrdS`，`mode=[2]`。 [flash_bwd_mla_dk_sm100.py 第 829 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L829)

<a id="args-24b5f4189f7da5"></a> `dQdQvGemmKernel.__call__`：`self.cluster_layout_vmnk.shape[2]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 239 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L239)

<a id="args-2abe6c8ff60e54"></a> `dQdQvGemmKernel.__call__`：`tiled_mma_v.thr_id.shape`。 [flash_bwd_mla_dq_dqv_sm100.py 第 301 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L301)

<a id="args-b65615bc6982b8"></a> `dQdQvGemmKernel._compute_grid`：`c_logical_shape[0]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1288 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1288)

<a id="args-376e038eaa56da"></a> `dQdQvGemmKernel._compute_grid`：`c_logical_shape[1]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1289 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1289)

<a id="args-6df9bffb67c776"></a> `dQdQvGemmKernel._compute_grid`：`c_logical_shape[2]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1290 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1290)

<a id="args-1944374382e6f5"></a> `dQdQvGemmKernel.kernel`：`gdS`，`mode=[3]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 628 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L628)

<a id="args-2f61e350799670"></a> `dQdQvGemmKernel.kernel`：`self.cluster_shape_mn`。 [flash_bwd_mla_dq_dqv_sm100.py 第 506 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L506)

<a id="args-19e090ea0a1e4c"></a> `dQdQvGemmKernel.kernel`：`tTR_dQtAcc.shape`，`mode=[3]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1081 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1081)

<a id="args-6da6e46b4f3c9a"></a> `dQdQvGemmKernel.kernel`：`tTR_dQvtAcc.shape`，`mode=[3]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1070 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1070)

<a id="args-b9f20910e86f99"></a> `dQdQvGemmKernel.kernel`：`tdQvrdS`，`mode=[2]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 910 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L910)

<a id="args-be4635614d6b34"></a> `dQdQvGemmKernel.kernel`：`tiled_mma_k.thr_id.shape`。 [flash_bwd_mla_dq_dqv_sm100.py 第 486 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L486)

<a id="args-c0fc81ee503894"></a> `dQdQvGemmKernel.kernel`：`tiled_mma_v.thr_id.shape`。 [flash_bwd_mla_dq_dqv_sm100.py 第 484 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L484)

<a id="args-eb3c280eaac5d9"></a> `declare_ptx_smem_desc`：`tCrA_layout.shape[2]`。 [blackwell_helpers.py 第 984 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L984)

<a id="args-4d60fa8ccb8491"></a> `exchange`：`smem`。 [hadamard.py 第 567 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L567)

<a id="args-518efe98c1d46b"></a> `exchange`：`vals`。 [hadamard.py 第 561 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L561)

<a id="args-08030127fcc829"></a> `exp2_scale`：`scores`。 [softmax_math.py 第 18 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax_math.py#L18)

<a id="args-1944e71feb2fe1"></a> `fadd_reduce`：`x.shape`。 [utils.py 第 447 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L447)

<a id="args-c6b4b8ea0edac2"></a> `fmax_reduce`：`x.shape`。 [utils.py 第 383 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L383)

<a id="args-7965f22b2f15d0"></a> `gather_k_get_copy_fn`：`sA`，`mode=[0]`。 [copy_utils.py 第 1290 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1290)

<a id="args-4fa57d0fe08a7f"></a> `gather_k_get_copy_fn`：`tAcA.shape`，`mode=[1]`。 [copy_utils.py 第 1309 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1309)

<a id="args-b2338d1d9e7732"></a> `gather_k_get_copy_fn`：`tAcA.shape`，`mode=[2]`。 [copy_utils.py 第 1310 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1310)

<a id="args-c73e3b8cbdb195"></a> `gather_k_get_copy_fn`：`tAsA.shape[0][0]`。 [copy_utils.py 第 1299 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1299)

<a id="args-a0fb3736e4f8b6"></a> `gather_k_get_tma_copy_fn`：`sAIdx`，`mode=[0]`。 [copy_utils.py 第 1447 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1447)

<a id="args-98f63026ffdc16"></a> `gather_k_get_tma_copy_fn.copy_fn`：`tSR_rAIdx`，`mode=[1]`。 [copy_utils.py 第 1482 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1482)

<a id="args-b43f160ee5b4ad"></a> `gather_k_get_tma_copy_fn.copy_fn`：`tSR_sA_cur`，`mode=[2, 0]`。 [copy_utils.py 第 1481 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1481)

<a id="args-fda3122c20e6bb"></a> `gather_k_get_tma_copy_fn.copy_fn`：`tSR_sA_cur`，`mode=[2, 1]`。 [copy_utils.py 第 1484 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1484)

<a id="args-203b5d099c8ab7"></a> `gather_m_get_copy_fn`：`sA`，`mode=[0]`。 [copy_utils.py 第 1216 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1216)

<a id="args-58d6df63ee9d69"></a> `gather_m_get_copy_fn`：`tAcA.shape`，`mode=[1]`。 [copy_utils.py 第 1235 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1235)

<a id="args-86082a605ead96"></a> `gather_m_get_copy_fn`：`tAcA.shape`，`mode=[2]`。 [copy_utils.py 第 1236 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1236)

<a id="args-4f059fc27c892f"></a> `gather_m_get_copy_fn`：`tAsA.shape[0][0]`。 [copy_utils.py 第 1225 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1225)

<a id="args-bc0910491dbbd8"></a> `gather_m_get_copy_fn.copy_fn`：`tAcA.shape`，`mode=[2]`。 [copy_utils.py 第 1268 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1268)

<a id="args-c620374fa21e62"></a> `gather_m_get_tma_copy_fn`：`sAIdx`，`mode=[0]`。 [copy_utils.py 第 1397 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1397)

<a id="args-934721f0580c79"></a> `gather_m_get_tma_copy_fn`：`sA[None, None, 0]`。 [copy_utils.py 第 1398 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1398)

<a id="args-b98e43f8a0a807"></a> `gather_m_get_tma_copy_fn.copy_fn`：`tSR_rAIdx`，`mode=[1]`。 [copy_utils.py 第 1419 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1419)

<a id="args-948a68dd5fd1b0"></a> `gemm`：`tCrA.shape[2]`。 [sm90_utils.py 第 116 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L116)

<a id="args-937e9d6bff92fb"></a> `gemm`：`tCsA.shape[2]`。 [ampere_helpers.py 第 71 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L71)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
