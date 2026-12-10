# cute.flat_divide · 调用时的参数与作用域（3）

把 tile 内和 tile 间分解后展平 mode。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e4db3861b96621"></a> `MLALoaderRole._setup_tma_partitions`：`qk_params.mQL`，`mma_qk_tiler_mk`。 [mla_loader.py 第 242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L242)

<a id="args-53050a5c1330fb"></a> `MLALoaderRole._setup_tma_partitions`：`qk_params.mQR`，`mma_qk_tiler_mk_rope`。 [mla_loader.py 第 244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L244)

<a id="args-38bfca993052de"></a> `MLALoaderRole._setup_tma_partitions`：`v_params.mCLT`，`(self.mma_pv_tiler[1], page_tile_size)`。 [mla_loader.py 第 325 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L325)

<a id="args-94333193fd13d8"></a> `MLAPageTableLoaderRole.run`：`mPT_seq`，`(1,)`。 [mla_pt_loader.py 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_pt_loader.py#L83)

<a id="args-91dbc8f386bd76"></a> `MLAPageTableLoaderRole.run`：`sPT`，`(1,)`。 [mla_pt_loader.py 第 84 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_pt_loader.py#L84)

<a id="args-b15ad7db714091"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`mat`，`(16, 16)`。 [inv.py 第 338 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L338)

<a id="args-4ed4b4c38dc2d1"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`mat`，`(32, 32)`。 [inv.py 第 445 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L445)

<a id="args-b52091551d2aa2"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`mat`，`(8, 8)`。 [inv.py 第 212 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L212)

<a id="args-fecb62f08ed441"></a> `MatrixInverse64x64.compute_matrix_inverse_64x64`：`s_mat`，`(16, 16)`。 [inv.py 第 621 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L621)

<a id="args-acda699be50033"></a> `MatrixInverse64x64.compute_matrix_inverse_64x64`：`s_mat`，`(32, 32)`。 [inv.py 第 630 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L630)

<a id="args-b9eaf95624defe"></a> `MatrixInverse64x64.compute_matrix_inverse_64x64`：`s_mat`，`(8, 8)`。 [inv.py 第 604 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L604)

<a id="args-265c6fb66a5e32"></a> `PersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：`gC_mnl[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [gemm_allreduce_two_shot.py 第 1648 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1648)

<a id="args-618129efb008f0"></a> `PersistentDenseGemmKernel.epilog_tmem_copy_and_partition`：`gC_mnl[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [dense_gemm_persistent_prefetch.py 第 1399 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1399)

<a id="args-96ed01c3fba2e7"></a> `PersistentDenseGemmKernel.epilog_tmem_copy_and_partition`：`tAcc[(None, None), 0, 0, None]`，`epi_tile`。 [dense_gemm_persistent_prefetch.py 第 1388 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1388)

<a id="args-5bb396579b6274"></a> `PersistentDenseGemmKernel.epilogue`：`tCgC[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [dense_gemm_persistent_prefetch.py 第 1265 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1265)

<a id="args-68930cccae2f41"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`tCgC[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [dense_gemm_persistent_prefetch.py 第 1127 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1127)

<a id="args-b6254d675b35b7"></a> `SSDKernel._warp_epilog`：`sD`，`epi_tile`。 [ssd_kernel.py 第 1839 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1839)

<a id="args-6ca7c8e603049d"></a> `SSDKernel._warp_epilog`：`sDeltaA`，`epi_tile`。 [ssd_kernel.py 第 1786 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1786)

<a id="args-0353cf6acf4b59"></a> `SSDKernel._warp_epilog`：`tInter2`，`epi_tile`。 [ssd_kernel.py 第 1784 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1784)

<a id="args-7fcb1ddc77da0f"></a> `SSDKernel._warp_epilog`：`tIntra2`，`epi_tile`。 [ssd_kernel.py 第 1783 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1783)

<a id="args-608913073a65cb"></a> `SSDKernel.epilog_smem_load_and_partition_x`：`smem_xt`，`epi_tile`。 [ssd_kernel.py 第 4284 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4284)

<a id="args-e26ea01a7df8e0"></a> `SSDKernel.epilog_tma_partition_y`：`gY`，`epi_tile`。 [ssd_kernel.py 第 4260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4260)

<a id="args-1bfb292ab0a6eb"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.epilog_tmem_copy_and_partition`：`gC_mnl[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2199 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2199)

<a id="args-3954d09d8e0e96"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.epilog_tmem_copy_and_partition`：`tAcc[(None, None), 0, 0, None]`，`epi_tile`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2185)

<a id="args-0fb2259fa55e28"></a> `Sm100BlockScaledPersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：`gC_mnl[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [dense_blockscaled_gemm_sm100.py 第 1701 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1701)

<a id="args-7a3064731001fe"></a> `Sm100BlockScaledPersistentDenseGemmKernel.epilog_tmem_copy_and_partition`：`gC_mnl[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [dense_blockscaled_gemm_sm100.py 第 1630 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1630)

<a id="args-35fcb0bf6aadcd"></a> `Sm100BlockScaledPersistentDenseGemmKernel.epilog_tmem_copy_and_partition`：`tAcc[(None, None), 0, 0, None]`，`epi_tile`。 [dense_blockscaled_gemm_sm100.py 第 1616 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1616)

<a id="args-c53e637f43ce8e"></a> `TF32.load_tf32_kpermuted_b`：`sB_NK`，`(8, 8)`。 [helpers.py 第 91 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L91)

<a id="args-a47954f7c7ad55"></a> `dKGemmKernel.epilogue_scatter_reduce`：`gC_base`，`(epi_tile[1],)`。 [flash_bwd_mla_dk_sm100.py 第 1047 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1047)

<a id="args-b8710b6d36cde6"></a> `dQdQvGemmKernel.epilogue_gmem_copy_and_partition`：`gC[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1251 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1251)

<a id="args-099ea97509da7f"></a> `dQdQvGemmKernel.epilogue_tmem_copy_and_partition`：`gC_mnl[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1214 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1214)

<a id="args-1a74e29a8d9f8e"></a> `dQdQvGemmKernel.epilogue_tmem_copy_and_partition`：`tAcc[(None, None), 0, 0, None]`，`epi_tile`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1204 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1204)

<a id="args-dff92a75ca7e5b"></a> `gather_k_get_copy_fn`：`mA`，`(elems_per_load,)`。 [copy_utils.py 第 1320 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1320)

<a id="args-1fc17e18c34387"></a> `get_cute_packed_mask_aux_vec._mod`：`packed_row`，`(num_words,)`。 [mask_mod_definitions.py 第 676 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L676)

<a id="args-bca6c06d439699"></a> `kernel`：`tCgC[(None, None), 0, 0, None, None]`，`epi_tiler`。 [dense_gemm_7.py 第 379 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L379)

<a id="args-3925b35d1b80f1"></a> `kernel`：`tCgC[(None, None), 0, 0]`，`epi_tiler`。 [dense_gemm_4.py 第 290 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L290)

<a id="args-b6068df1fbff9e"></a> `kernel`：`tCgC[(None, None), None, None, None, None]`，`epi_tiler`。 [dense_gemm_1.py 第 283 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L283)

<a id="args-fedbec51d8482a"></a> `kernel`：`tCtAcc[(None, None), 0, 0]`，`epi_tiler`。 [dense_gemm_4.py 第 287 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L287)

<a id="args-8d48c447ba55f7"></a> `kernel`：`tCtAcc[(None, None), None, None]`，`epi_tiler`。 [dense_gemm_1.py 第 282 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L282)

<a id="args-f1dd5dea6a7797"></a> `make_paged_tiled_tma_atom`：`g_tile`，`(cta_mn,)`。 [collective_builder.py 第 266 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L266)

<a id="args-a56f6577ec3b2d"></a> `partition_for_epilogue`：`cT`，`epi_tile`。 [sm90_utils.py 第 89 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L89)

<a id="args-cb6bc7c2e8e4f8"></a> `sm100_4x4x1_kernel_builder.kernel`：`accumulators_sliced`，`epi_tile`。 [dense_gemm_2sm.py 第 444 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L444)

<a id="args-86ba0bbe2140bb"></a> `sm100_4x4x1_kernel_builder.kernel`：`tDgD`，`epi_tile`。 [dense_gemm_2sm.py 第 271 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L271)

[返回cute.flat_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
