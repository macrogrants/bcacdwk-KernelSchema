# cute.make_rmem_tensor · 调用时的参数与作用域（5）

按 shape 与元素类型申请寄存器 tensor。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6ec2459a264005"></a> `MoEDynamicKernel.kernel`：`(16,)`，`cutlass.Float32`。 [moe_dynamic_kernel.py 第 1149 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1149)

<a id="args-69f4c91ad0eec8"></a> `MoEDynamicKernel.kernel`：`(8,)`，`Int32`。 [moe_dynamic_kernel.py 第 1125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1125)

<a id="args-7969e541a638cd"></a> `MoEDynamicKernel.kernel`：`acc_shape`，`self.acc_dtype`。 [moe_dynamic_kernel.py 第 1639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1639)

<a id="args-bf84d21638d685"></a> `MoEDynamicKernel.kernel`：`tRS_rD_layout.shape`，`cutlass.BFloat16`。 [moe_dynamic_kernel.py 第 1864 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1864)

<a id="args-899c042728f606"></a> `MoEDynamicKernel.kernel`：`tRS_rD_layout.shape`，`self.acc_dtype`。 [moe_dynamic_kernel.py 第 1863 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1863)

<a id="args-c35236889a84b6"></a> `MoEMicroKernel.kernel`：`(16,)`，`cutlass.Float32`。 [moe_micro_kernel.py 第 1109 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1109)

<a id="args-9da6d50759696a"></a> `MoEMicroKernel.kernel`：`acc_shape`，`self.acc_dtype`。 [moe_micro_kernel.py 第 1284 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1284)

<a id="args-1ef381ae7e12c4"></a> `MoEMicroKernel.kernel`：`tRS_rD_layout.shape`，`cutlass.BFloat16`。 [moe_micro_kernel.py 第 1546 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1546)

<a id="args-8ba1c39cf57ffc"></a> `MoEMicroKernel.kernel`：`tRS_rD_layout.shape`，`self.acc_dtype`。 [moe_micro_kernel.py 第 1545 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1545)

<a id="args-c4171e5557c417"></a> `MoEStaticKernel.kernel`：`(16,)`，`cutlass.Float32`。 [moe_static_kernel.py 第 1059 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1059)

<a id="args-decb4df324a53f"></a> `MoEStaticKernel.kernel`：`acc_shape`，`self.acc_dtype`。 [moe_static_kernel.py 第 1233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1233)

<a id="args-e914f10ace1592"></a> `MoEStaticKernel.kernel`：`tRS_rD_layout.shape`，`cutlass.BFloat16`。 [moe_static_kernel.py 第 1473 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1473)

<a id="args-fb6ce5cd97a85d"></a> `MoEStaticKernel.kernel`：`tRS_rD_layout.shape`，`self.acc_dtype`。 [moe_static_kernel.py 第 1472 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1472)

<a id="args-0368b1f92184b6"></a> `PackGQA.compute_ptr`：`num_ptr_per_thread`，`cutlass.Int64`。 [pack_gqa.py 第 133 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L133)

<a id="args-4727fbe7e71c70"></a> `PagedKVManager.compute_X_ptr`：`(self.page_entry_per_thread,)`，`cutlass.Int64`。 [paged_kv.py 第 159 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L159)

<a id="args-8fbc82c2d21766"></a> `PagedKVManager.create`：`(page_entry_per_thread,)`，`Int32`。 [paged_kv.py 第 91 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L91)

<a id="args-b5aa4a007af65d"></a> `PersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：`tTR_gC[None, None, None, 0, 0, 0, 0, 0].shape`，`self.c_dtype`。 [gemm_allreduce_two_shot.py 第 1671 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1671)

<a id="args-a0a2c151eb88b8"></a> `PersistentDenseGemmKernel.epilog_tmem_copy_and_partition`：`tTR_gC[None, None, None, 0, 0, 0, 0, 0].shape`，`self.acc_dtype`。 [dense_gemm_persistent_prefetch.py 第 1405 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1405)

<a id="args-8cf829a2d3b3d9"></a> `PersistentDenseGemmKernel.epilogue`：`tTR_gC_partitioned[None, None, None, 0, 0, 0, 0, 0].shape`，`self.c_dtype`。 [dense_gemm_persistent_prefetch.py 第 1272 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1272)

<a id="args-38e2ec0ca10b9a"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`tTR_rAcc.shape`，`self.c_dtype`。 [dense_gemm_persistent_prefetch.py 第 1121 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1121)

<a id="args-4f8f4339e0cab6"></a> `PersistentDenseGemmKernel.kernel`：`tTR_rAcc.shape`，`self.c_dtype`。 [gemm_allreduce_two_shot.py 第 1156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1156)

<a id="args-4a0bce42269748"></a> `RMSNormQuantKernel.kernel`：`tXrX.shape`，`Float32`。 [rmsnorm.py 第 955 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L955)

<a id="args-d0ac2881d2742c"></a> `RotaryKernel.kernel`：`tCSrCos.shape`，`Float32`。 [rotary.py 第 241 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L241)

<a id="args-dff4ca4c3ef5d2"></a> `RotaryKernel.kernel`：`tCSrSin.shape`，`Float32`。 [rotary.py 第 243 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L243)

<a id="args-bb47827a10f501"></a> `SSDKernel._warp_epilog`：`tRS_rY.shape`，`self.acc_dtype`。 [ssd_kernel.py 第 1814 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1814)

<a id="args-01afdeb33df997"></a> `SSDKernel._warp_pre_inter`：`tTR_rP.shape`，`self.acc_dtype`。 [ssd_kernel.py 第 1296 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1296)

<a id="args-8c9eb6129334d0"></a> `SSDKernel.epilog_smem_load_and_partition_x`：`cute.slice_(tSR_sX.shape, (None, None, None, 0, 0, 0))`，`dtype`。 [ssd_kernel.py 第 4286 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4286)

<a id="args-96336e9649a469"></a> `SSDKernel.make_tmem_load_and_partition`：`tTR_s.shape`，`dtype`。 [ssd_kernel.py 第 4094 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4094)

<a id="args-4af686d083006c"></a> `SSDKernel.pre_inter_scale_bt_with_delta`：`tBrB_s2r.shape`，`self.acc_dtype`。 [ssd_kernel.py 第 4202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4202)

<a id="args-da4462dff272fc"></a> `SSDKernel.pre_inter_scale_bt_with_delta`：`tBrDeltaA_s2r.shape`，`self.acc_dtype`。 [ssd_kernel.py 第 4205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4205)

<a id="args-a29cf71d6c5f28"></a> `SSDKernel.pre_inter_scale_bt_with_delta`：`tBrDelta_s2r.shape`，`self.acc_dtype`。 [ssd_kernel.py 第 4204 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4204)

<a id="args-c9683b381d7054"></a> `SSDKernel.pre_inter_smem_load_and_partition_b`：`cute.slice_(tBsB_s2r.shape, (None, None, None, 0))`，`dtype`。 [ssd_kernel.py 第 4025 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4025)

<a id="args-d33bfdeaedd330"></a> `SSDKernel.pre_intra_segsum`：`tQrDelta.shape`，`self.acc_dtype`。 [ssd_kernel.py 第 3948 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3948)

<a id="args-2f114a06dd5495"></a> `SSDKernel.pre_intra_segsum`：`tQrDeltaA_Col.shape`，`self.acc_dtype`。 [ssd_kernel.py 第 3947 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3947)

<a id="args-c1c43f4e256f55"></a> `SSDKernel.pre_intra_segsum`：`tQrDeltaA_Row.shape`，`self.acc_dtype`。 [ssd_kernel.py 第 3946 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3946)

<a id="args-4e16395428d0ba"></a> `SSDKernel.pre_intra_segsum`：`tRT_rQ.shape`，`self.acc_dtype`。 [ssd_kernel.py 第 3949 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3949)

<a id="args-869994a10d23ac"></a> `SSDKernel.pre_intra_tmem_store_and_partition_q`：`cute.slice_(thr_r2t_q.partition_S(tCrQ).shape, (None, None, None, None, 0))`，`dtype`。 [ssd_kernel.py 第 3932 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3932)

<a id="args-6b31f4d8a7aba4"></a> `SSDKernel.smem_load_and_partition_delta_d`：`tBsDelta_s2r[smem_tile_coord].shape`，`dtype`。 [ssd_kernel.py 第 4066 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4066)

<a id="args-191033b1edd5cb"></a> `SSDKernel.smem_load_and_partition_istate_state`：`cute.slice_(tS2R_sP_state.shape, (None, None, None, 0))`，`self.state_dtype`。 [ssd_kernel.py 第 4130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4130)

<a id="args-a07a7ed1817444"></a> `SSDKernel.smem_store_and_partition_p_state`：`cute.slice_(tRS_sP_state.shape, (None, None, None, 0))`，`self.state_dtype`。 [ssd_kernel.py 第 4163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4163)

<a id="args-add018c046e13f"></a> `SSDKernel.smem_store_and_partition_p_y`：`cute.slice_(tRS_sP_io.shape, (None, None, None, 0))`，`self.io_dtype`。 [ssd_kernel.py 第 4147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4147)

<a id="args-2a5b5a6b696b0d"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.epilog_tmem_copy_and_partition`：`tTR_gC[None, None, None, 0, 0, 0, 0, 0].shape`，`self.acc_dtype`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2206)

<a id="args-04017d5e6187a9"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`(5,)`，`cutlass.Int32`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1491 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1491)

<a id="args-be2bfb1881f700"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tTR_rAcc.shape`，`self.out_dtype`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1969 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1969)

<a id="args-03806eaf11bc44"></a> `Sm100BlockScaledPersistentDenseGemmKernel.epilog_tmem_copy_and_partition`：`tTR_gC[None, None, None, 0, 0, 0, 0, 0].shape`，`self.acc_dtype`。 [dense_blockscaled_gemm_sm100.py 第 1636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1636)

<a id="args-c0423481b335b1"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tTR_rAcc.shape`，`self.acc_dtype`。 [grouped_gemm_masked_blackwell.py 第 1823 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1823)

<a id="args-895b21b2ac630e"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tTR_rAcc.shape`，`self.c_dtype`。 [dense_blockscaled_gemm_sm100.py 第 1346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1346)

<a id="args-5e90b2dc129294"></a> `Softmax.create`：`num_rows`，`Float32`。 [softmax.py 第 108 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L108)

<a id="args-62da2a3e101996"></a> `SoftmaxRole.run`：`tTMEM_STORE_VECcS.shape`，`self.qk_acc_dtype`。 [softmax.py 第 694 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L694)

<a id="args-3d375740f56cce"></a> `SoftmaxRole.softmax_epilog`：`tTMEM_LOADoO[None, 0, 0, i].shape`，`self.pv_acc_dtype`。 [softmax.py 第 433 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L433)

<a id="args-621643587b6ed5"></a> `SoftmaxRole.softmax_epilog`：`tTMrO.shape`，`self.o_dtype`。 [softmax.py 第 442 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L442)

<a id="args-fdbe38c11787bf"></a> `SoftmaxRole.step`：`tTMEM_LOADcS.shape`，`self.qk_acc_dtype`。 [softmax.py 第 195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L195)

<a id="args-fd42143fb8f8f3"></a> `SoftmaxRole.step`：`tTMEM_STORE_VECcS.shape`，`self.qk_acc_dtype`。 [softmax.py 第 246 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L246)

<a id="args-657cf0be8732fb"></a> `SoftmaxRole.step`：`tTMEM_STOREcS.shape`，`self.qk_acc_dtype`。 [softmax.py 第 256 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L256)

<a id="args-0396299c1fdcaa"></a> `SoftmaxSm100.create`：`num_rows`，`Float32`。 [softmax.py 第 257 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L257)

<a id="args-08069af42e99d0"></a> `Tcgen05SmemDescriptor.__add__`：`(2,)`，`dtype=cutlass.Int32`。 [ptx_umma_ext.py 第 231 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/ptx_umma_ext.py#L231)

<a id="args-9fdc56b148be04"></a> `Tcgen05SmemDescriptor.__init__`：`(2,)`，`dtype=cutlass.Int32`。 [ptx_umma_ext.py 第 218 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/ptx_umma_ext.py#L218)

<a id="args-6863e0b2fe8294"></a> `TopK.kernel`：`(vecsize_out, nvec_per_thread)`，`Float32`。 [topk.py 第 142 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L142)

<a id="args-948c5369f984e9"></a> `TopK.kernel`：`topk_vals_i32.shape`，`Int32`。 [topk.py 第 158 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L158)

<a id="args-0246c2eb0c3af2"></a> `TopKBackward.kernel`：`tXrdV.shape`，`mdX.element_type`。 [topk.py 第 422 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L422)

<a id="args-ddab38db179ee8"></a> `VecLoad.begin`：`1`，`Boolean`。 [epi_ops.py 第 361 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L361)

<a id="args-4f50a519c99332"></a> `VecLoad.begin`：`tDsV_sub.layout`，`gemm.acc_dtype`。 [epi_ops.py 第 374 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L374)

<a id="args-085530a0294264"></a> `VecLoad.begin_loop`：`tDsV_cur.layout`，`tDsV_cur.element_type`。 [epi_ops.py 第 389 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L389)

<a id="args-360dd45dbde437"></a> `VecReduce.begin`：`tDrReduce_layout`，`Float32`。 [epi_ops.py 第 858 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L858)

<a id="args-b0e376cfadc09f"></a> `VecReduce.begin`：`vec_mma_layout`，`Float32`。 [epi_ops.py 第 856 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L856)

[返回cute.make_rmem_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
