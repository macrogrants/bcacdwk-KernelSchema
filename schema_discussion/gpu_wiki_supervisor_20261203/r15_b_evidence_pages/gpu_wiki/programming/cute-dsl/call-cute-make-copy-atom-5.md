# cute.make_copy_atom · 调用时的参数与作用域（5）

把拷贝操作与元素表示绑定成 copy atom。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0e8cf24ddfba25"></a> `MLAPageTableLoaderRole.run`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.ALWAYS)`，`cutlass.Int32`，`num_bits_per_copy=cutlass.Int32.width`。 [mla_pt_loader.py 第 70 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_pt_loader.py#L70)

<a id="args-1a8f8b04a8b2c7"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=2)`，`dtype`。 [inv.py 第 359 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L359)

<a id="args-5503089f90fdf4"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=2)`，`dtype`。 [inv.py 第 363 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L363)

<a id="args-dd5ec320c93068"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`cute.nvgpu.warp.StMatrix8x8x16bOp(transpose=False, num_matrices=2)`，`dtype`。 [inv.py 第 367 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L367)

<a id="args-41d6d462215b63"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`dtype`。 [inv.py 第 481 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L481)

<a id="args-500c4a0b7de70f"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`dtype`。 [inv.py 第 485 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L485)

<a id="args-f1cd1505e2ab55"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`cute.nvgpu.warp.StMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`dtype`。 [inv.py 第 489 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L489)

<a id="args-05a0611adfecee"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`copy_op_r2s`，`mat.element_type`。 [inv.py 第 230 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L230)

<a id="args-93e2b94cd8f5a3"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`copy_op_s2r`，`mat.element_type`。 [inv.py 第 228 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L228)

<a id="args-10eac3201c8518"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`copy_op_s2r_t`，`mat.element_type`。 [inv.py 第 229 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L229)

<a id="args-f0fbd013e325f1"></a> `MatrixInverse64x64.load_row_mat8x8`：`cute.nvgpu.CopyUniversalOp()`，`mat.element_type`，`num_bits_per_copy=mat.element_type.width * 8`。 [inv.py 第 175 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L175)

<a id="args-c5f9b5aecbe0cc"></a> `MatrixInverse64x64.store_row_mat8x8`：`cute.nvgpu.CopyUniversalOp()`，`mat.element_type`，`num_bits_per_copy=mat.element_type.width * 8`。 [inv.py 第 195 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L195)

<a id="args-5febe0eb4f31c7"></a> `MoEDynamicKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`cutlass.BFloat16`。 [moe_dynamic_kernel.py 第 1843 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1843)

<a id="args-954eabff206468"></a> `MoEDynamicKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.sf_dtype`。 [moe_dynamic_kernel.py 第 1697 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1697)

<a id="args-d4e02283b506cb"></a> `MoEDynamicKernel.kernel`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(self.a_layout.is_m_major_a(), 4)`，`self.a_dtype`。 [moe_dynamic_kernel.py 第 1687 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1687)

<a id="args-0744c79cd884b9"></a> `MoEDynamicKernel.kernel`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(self.b_layout.is_n_major_b(), 4)`，`self.b_dtype`。 [moe_dynamic_kernel.py 第 1691 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1691)

<a id="args-5d0a272eeb1e8f"></a> `MoEDynamicKernel.kernel`：`cute.nvgpu.warp.StMatrix8x8x16bOp(_is_m_major, 2)`，`cutlass.BFloat16`。 [moe_dynamic_kernel.py 第 1847 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1847)

<a id="args-cdfc9e4c2ae3b3"></a> `MoEMicroKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`cutlass.BFloat16`。 [moe_micro_kernel.py 第 1525 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1525)

<a id="args-29d6ebd0ccf7e1"></a> `MoEMicroKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.sf_dtype`。 [moe_micro_kernel.py 第 1347 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1347)

<a id="args-e05dc73f0ff42d"></a> `MoEMicroKernel.kernel`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(self.a_layout.is_m_major_a(), 4)`，`self.a_dtype`。 [moe_micro_kernel.py 第 1337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1337)

<a id="args-4c3989cf0ed2a2"></a> `MoEMicroKernel.kernel`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(self.b_layout.is_n_major_b(), 4)`，`self.b_dtype`。 [moe_micro_kernel.py 第 1341 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1341)

<a id="args-0955bf81ea620d"></a> `MoEMicroKernel.kernel`：`cute.nvgpu.warp.StMatrix8x8x16bOp(_is_m_major, 2)`，`cutlass.BFloat16`。 [moe_micro_kernel.py 第 1529 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1529)

<a id="args-76e0d379f918d7"></a> `MoEStaticKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`cutlass.BFloat16`。 [moe_static_kernel.py 第 1452 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1452)

<a id="args-ea7e7e45c29d8d"></a> `MoEStaticKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.sf_dtype`。 [moe_static_kernel.py 第 1296 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1296)

<a id="args-3f9cdb8c1ef58c"></a> `MoEStaticKernel.kernel`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(self.a_layout.is_m_major_a(), 4)`，`self.a_dtype`。 [moe_static_kernel.py 第 1286 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1286)

<a id="args-7982d87774d842"></a> `MoEStaticKernel.kernel`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(self.b_layout.is_n_major_b(), 4)`，`self.b_dtype`。 [moe_static_kernel.py 第 1290 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1290)

<a id="args-84694130451cbe"></a> `MoEStaticKernel.kernel`：`cute.nvgpu.warp.StMatrix8x8x16bOp(_is_m_major, 2)`，`cutlass.BFloat16`。 [moe_static_kernel.py 第 1456 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1456)

<a id="args-834aa198f7490d"></a> `PagedKVManager.create`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`dtype`，`num_bits_per_copy=universal_copy_bits`。 [paged_kv.py 第 77 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L77)

<a id="args-3227851d53aa66"></a> `PersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：`cute.nvgpu.CopyUniversalOp()`，`self.c_dtype`。 [gemm_allreduce_two_shot.py 第 1674 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1674)

<a id="args-6bbdb6233c63bc"></a> `PersistentDenseGemmKernel.epilogue`：`cute.nvgpu.CopyUniversalOp()`，`self.c_dtype`。 [dense_gemm_persistent_prefetch.py 第 1275 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1275)

<a id="args-7aba267a6a186f"></a> `PersistentDenseGemmKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`c_mc.element_type`。 [gemm_allreduce_two_shot.py 第 1408 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1408)

<a id="args-8d2af24e59be0b"></a> `QKRMSNormKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`mX.element_type`，`num_bits_per_copy=copy_bits`。 [rmsnorm.py 第 579 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L579)

<a id="args-f92caf380a16eb"></a> `QKRMSNormKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`mY.element_type`，`num_bits_per_copy=copy_bits`。 [rmsnorm.py 第 584 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L584)

<a id="args-fddfeb5e581155"></a> `QKRMSNormKernel.kernel`：`cute.nvgpu.cpasync.CopyG2SOp()`，`mX.element_type`，`num_bits_per_copy=copy_bits`。 [rmsnorm.py 第 591 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L591)

<a id="args-99191533b28e39"></a> `RMSNormFP4QuantKernel.kernel`：`cute.nvgpu.cpasync.CopyG2SOp()`，`mX.element_type`，`num_bits_per_copy=COPY_BITS`。 [rmsnorm_fp4quant.py 第 415 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L415)

<a id="args-5020427c7ca5be"></a> `RMSNormKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`mX.element_type`，`num_bits_per_copy=copy_bits`。 [rmsnorm.py 第 313 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L313)

<a id="args-085d755e54fb7b"></a> `RMSNormKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`mY.element_type`，`num_bits_per_copy=copy_bits`。 [rmsnorm.py 第 318 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L318)

<a id="args-ad60dd585c501d"></a> `RMSNormKernel.kernel`：`cute.nvgpu.cpasync.CopyG2SOp()`，`mX.element_type`，`num_bits_per_copy=copy_bits`。 [rmsnorm.py 第 325 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L325)

<a id="args-0ac564ba94ee8f"></a> `RMSNormQuantKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`mX.element_type`，`num_bits_per_copy=copy_bits`。 [rmsnorm.py 第 871 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L871)

<a id="args-5bb7a052d21eda"></a> `RMSNormQuantKernel.kernel`：`cute.nvgpu.cpasync.CopyG2SOp()`，`mX.element_type`，`num_bits_per_copy=copy_bits`。 [rmsnorm.py 第 878 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L878)

<a id="args-ad6eff3b3aba50"></a> `SSDKernel.epilog_smem_load_and_partition_x`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`dtype`。 [ssd_kernel.py 第 4276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4276)

<a id="args-496b04625fcc4b"></a> `SSDKernel.epilog_tmem_load_and_partition_acc`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(4), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [ssd_kernel.py 第 4292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4292)

<a id="args-84804b0830b136"></a> `SSDKernel.pre_inter_smem_load_and_partition_b`：`cute.nvgpu.CopyUniversalOp()`，`dtype`，`num_bits_per_copy=128`。 [ssd_kernel.py 第 3999 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3999)

<a id="args-4873d4d4d16f31"></a> `SSDKernel.pre_inter_smem_store_and_partition_b`：`cute.nvgpu.CopyUniversalOp()`，`dtype`。 [ssd_kernel.py 第 4038 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4038)

<a id="args-1551c5304dd149"></a> `SSDKernel.pre_inter_tmem_load_and_partition_p`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(8), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [ssd_kernel.py 第 4070 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4070)

<a id="args-f7fb0e423406f1"></a> `SSDKernel.pre_intra_tmem_load_and_partition_q`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(16), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [ssd_kernel.py 第 3879 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3879)

<a id="args-8689942e8d262e"></a> `SSDKernel.pre_intra_tmem_store_and_partition_q`：`tcgen05.St16x128bOp(tcgen05.Repetition(16), tcgen05.Unpack.NONE)`，`dtype`。 [ssd_kernel.py 第 3923 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3923)

<a id="args-cccfacc77c1b42"></a> `SSDKernel.smem_load_and_partition_delta_d`：`cute.nvgpu.CopyUniversalOp()`，`dtype`。 [ssd_kernel.py 第 4058 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4058)

<a id="args-2eb3caca533bf2"></a> `SSDKernel.smem_load_and_partition_istate`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`smem_pt.element_type`。 [ssd_kernel.py 第 4101 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4101)

<a id="args-35c6519583942c"></a> `SSDKernel.smem_load_and_partition_istate_state`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.state_dtype`。 [ssd_kernel.py 第 4121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4121)

<a id="args-91052411cbab0e"></a> `SSDKernel.smem_store_and_partition_p_state`：`cute.nvgpu.warp.StMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.state_dtype`。 [ssd_kernel.py 第 4154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4154)

<a id="args-00888a89e75ba4"></a> `SSDKernel.smem_store_and_partition_p_y`：`cute.nvgpu.warp.StMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`dtype`。 [ssd_kernel.py 第 4137 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4137)

<a id="args-6e7239f13ee72b"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.epilog_smem_copy_and_partition`：`cute.nvgpu.CopyUniversalOp()`，`self.out_dtype`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2222 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2222)

<a id="args-b5dcca39689ec6"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.mainloop_s2t_copy_and_partition`：`tcgen05.Cp4x32x128bOp(self.cta_group)`，`self.sf_dtype`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 991 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L991)

<a id="args-0fb2845e1159ea"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.acc_dtype`。 [grouped_gemm_masked_blackwell.py 第 1818 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1818)

<a id="args-86122294f387f0"></a> `Sm100BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`：`tcgen05.Cp4x32x128bOp(self.cta_group)`，`self.sf_dtype`。 [dense_blockscaled_gemm_sm100.py 第 1564 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1564)

<a id="args-c32cbd7a6e80cb"></a> `Sm103BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`：`tcgen05.Cp4x32x128bOp(self.cta_group)`，`self.sf_dtype`。 [dense_blockscaled_gemm_sm103.py 第 1995 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1995)

<a id="args-325f1049282a24"></a> `SoftmaxRole.run`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.qk_acc_dtype`。 [softmax.py 第 506 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L506)

<a id="args-a776c674bb9f0f"></a> `SoftmaxRole.run`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(2))`，`self.qk_acc_dtype`。 [softmax.py 第 521 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L521)

<a id="args-ffbbb9ce5adb52"></a> `SoftmaxRole.run`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(32))`，`self.qk_acc_dtype`。 [softmax.py 第 529 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L529)

<a id="args-adfa45d957b054"></a> `_FullyFusedDeltaRuleSm120._kk_store_and_inv`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.inverse_dtype`。 [delta_rule_sm120.py 第 240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L240)

<a id="args-05ad4c9df54f6d"></a> `_FullyFusedDeltaRuleSm120._kk_store_and_inv`：`warp.StMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.inverse_dtype`。 [delta_rule_sm120.py 第 223 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L223)

<a id="args-4a6d398281f069"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.dtype`。 [delta_rule_sm120.py 第 783 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L783)

<a id="args-29b181378b04fc"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.dtype`。 [delta_rule_sm120.py 第 786 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L786)

<a id="args-b4cf2d3a1e21b5"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`warp.StMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.dtype`。 [delta_rule_sm120.py 第 870 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L870)

[返回cute.make_copy_atom 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
