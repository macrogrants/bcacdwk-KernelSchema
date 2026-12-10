# cute.make_layout · 调用时的参数与作用域（11）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7cb8e77f1801c9"></a> `MoEMicroKernel.kernel`：`cute.slice_(cta_layout_mnk, (0, None, 0)).shape`。 [moe_micro_kernel.py 第 1180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1180)

<a id="args-7b1c40379c914f"></a> `MoEMicroKernel.kernel`：`cute.slice_(cta_layout_mnk, (None, 0, 0)).shape`。 [moe_micro_kernel.py 第 1182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1182)

<a id="args-e54ce9fe57b18c"></a> `MoEMicroKernel.kernel`：`rD_shape[:3]`。 [moe_micro_kernel.py 第 1544 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1544)

<a id="args-bac9c9e99ab7c0"></a> `MoEStaticKernel._setup_attributes`：`(2, 2, 1)`。 [moe_static_kernel.py 第 496 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L496)

<a id="args-0d8d6b22d8b11f"></a> `MoEStaticKernel._setup_attributes`：`self.cluster_shape_mnk`。 [moe_static_kernel.py 第 508 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L508)

<a id="args-713d9d6a5231e7"></a> `MoEStaticKernel.kernel`：`(1, *cta_layout_mnk.shape)`。 [moe_static_kernel.py 第 902 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L902)

<a id="args-c848dbeb585077"></a> `MoEStaticKernel.kernel`：`cute.slice_(cta_layout_mnk, (0, None, 0)).shape`。 [moe_static_kernel.py 第 1129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1129)

<a id="args-6db98ca2098d80"></a> `MoEStaticKernel.kernel`：`cute.slice_(cta_layout_mnk, (None, 0, 0)).shape`。 [moe_static_kernel.py 第 1131 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1131)

<a id="args-d6cf79e4343986"></a> `MoEStaticKernel.kernel`：`rD_shape[:3]`。 [moe_static_kernel.py 第 1471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1471)

<a id="args-337dd6c744a264"></a> `NVFP4QuantizePerTokenKernel.kernel`：`(1, _PER_TOKEN_WARPS)`。 [nvfp4_quantize.py 第 720 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L720)

<a id="args-aa65fca909a6f9"></a> `NVFP4QuantizeTMAKernel.__call__`：`(_TMA_ROW_TILE, _TMA_NUM_CONSUMER_WARPS, _TMA_COL_TILE)`，`stride=(_TMA_COL_TILE, _TMA_ROW_TILE * _TMA_COL_TILE, 1)`。 [nvfp4_quantize.py 第 995 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L995)

<a id="args-2f426a688b6f23"></a> `NVFP4QuantizeTMAKernel.__call__`：`(_TMA_ROW_TILE, _TMA_NUM_CONSUMER_WARPS, _TMA_COL_TILE, self.num_stages)`，`stride=(_TMA_COL_TILE, _TMA_ROW_TILE * _TMA_COL_TILE, 1, self.elems_per_stage)`。 [nvfp4_quantize.py 第 1013 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1013)

<a id="args-cab8fc8c420497"></a> `NVFP4QuantizeTMAKernel.__call__`：`(padded_M, self.K // _TMA_COL_TILE, _TMA_COL_TILE)`，`stride=(self.K, _TMA_COL_TILE, 1)`。 [nvfp4_quantize.py 第 984 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L984)

<a id="args-a5cf77a8720ff4"></a> `NVFP4QuantizeTMAKernel.__call__`：`(total_smem_elems,)`。 [nvfp4_quantize.py 第 1023 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1023)

<a id="args-4908453c621f90"></a> `NVFP4QuantizeTMAKernel.kernel`：`(*self.cluster_shape_mn, 1)`。 [nvfp4_quantize.py 第 1121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1121)

<a id="args-9c62d7235029d6"></a> `NVFP4QuantizeTMAKernel.kernel`：`1`。 [nvfp4_quantize.py 第 1138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1138)

<a id="args-c69a5e95508851"></a> `PagedKVManager._flatten_smem_sm100`：`(sX.shape[0][0], (sX.shape[0][1], sX.shape[2]))`，`stride=(sX.stride[0][0], (sX.stride[0][1], sX.stride[2]))`。 [paged_kv.py 第 178 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L178)

<a id="args-1f136f9c9f861a"></a> `PagedKVManager.create`：`(1, async_copy_elems)`。 [paged_kv.py 第 86 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L86)

<a id="args-51602696d7b5c7"></a> `PagedKVManager.load_KV`：`(head_dim,)`。 [paged_kv.py 第 245 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L245)

<a id="args-6f298e98e42991"></a> `PagedKVManager.load_KV`：`(sX.shape[0][0], (sX.shape[0][1], sX.shape[2]))`，`stride=(sX.stride[0][0], (sX.stride[0][1], sX.stride[2]))`。 [paged_kv.py 第 187 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L187)

<a id="args-20e53bdf5d7711"></a> `PersistentDenseGemmKernel._setup_attributes`：`(*self.cluster_shape_mn, 1)`。 [dense_gemm_persistent.py 第 348 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L348)

<a id="args-7d3b6f3eacef92"></a> `PersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：`1`。 [gemm_allreduce_two_shot.py 第 1660 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1660)

<a id="args-d09307506ee52c"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`1`。 [dense_gemm_persistent_prefetch.py 第 1135 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1135)

<a id="args-d6ad8c1f63f064"></a> `PersistentDenseGemmKernel.kernel`：`(1, atom_val)`，`stride=(atom_val, 1)`。 [gemm_allreduce_two_shot.py 第 1406 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1406)

<a id="args-c73a462d5f2b62"></a> `PersistentDenseGemmKernel.kernel`：`(atom_thr_m, atom_thr_n)`，`stride=(atom_thr_n, 1)`。 [gemm_allreduce_two_shot.py 第 1403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1403)

<a id="args-761c915a0fbb1f"></a> `PersistentDenseGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [dense_gemm_persistent.py 第 722 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L722)

<a id="args-369c00db3e99d8"></a> `PersistentDenseGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [dense_gemm_persistent.py 第 735 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L735)

<a id="args-17fdfe517f3fab"></a> `PipeBench.kernel`：`self.smem_int32`。 [gpu_pipe_microbench.py 第 322 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L322)

<a id="args-86cb996fda2679"></a> `QKRMSNormKernel.__call__`：`tv_shape`，`stride=tv_stride`。 [rmsnorm.py 第 496 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L496)

<a id="args-8cad948572c4c1"></a> `QKRMSNormKernel.kernel`：`(rows_per_block, warps_per_row)`。 [rmsnorm.py 第 559 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L559)

<a id="args-d297eaa1ed1da7"></a> `RMSNormBackward.kernel`：`(1, 1, 1, 1)`。 [rmsnorm.py 第 846 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L846)

<a id="args-8f70218395ec00"></a> `RMSNormBackward.kernel`：`1`。 [rmsnorm.py 第 853 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L853)

<a id="args-622ac116bd1367"></a> `RMSNormFP4QuantKernel.__call__`：`tv_shape`，`stride=tv_stride`。 [rmsnorm_fp4quant.py 第 290 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L290)

<a id="args-8c94a9ddb93aa9"></a> `RMSNormFP4QuantKernel.kernel`：`(rows_per_block, (warps_per_row, cluster_n))`。 [rmsnorm_fp4quant.py 第 379 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L379)

<a id="args-9597dc2d57d179"></a> `RMSNormFP4QuantKernel.kernel`：`(rows_per_block, warps_per_row)`。 [rmsnorm_fp4quant.py 第 372 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L372)

<a id="args-57695c09bf62a0"></a> `RMSNormFP4QuantKernel.kernel`：`(tiler_mn[0],)`，`stride=(0,)`。 [rmsnorm_fp4quant.py 第 405 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L405)

<a id="args-6ec32acd34d910"></a> `RMSNormKernel.__call__`：`tv_shape`，`stride=tv_stride`。 [rmsnorm.py 第 220 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L220)

<a id="args-849e93cbbb59de"></a> `RMSNormKernel.kernel`：`(rows_per_block, (warps_per_row, cluster_n))`。 [rmsnorm.py 第 286 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L286)

<a id="args-f11a310629c4e9"></a> `RMSNormKernel.kernel`：`(rows_per_block, warps_per_row)`。 [rmsnorm.py 第 279 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L279)

<a id="args-006466d58f403e"></a> `RMSNormKernel.kernel`：`(tiler_mn[0],)`，`stride=(0,)`。 [rmsnorm.py 第 307 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L307)

<a id="args-a92d56e5bfef6a"></a> `RMSNormQuantKernel.__call__`：`tv_shape`，`stride=tv_stride`。 [rmsnorm.py 第 773 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L773)

<a id="args-aa48630680a5b9"></a> `RMSNormQuantKernel.kernel`：`(rows_per_block, (warps_per_row, cluster_n))`。 [rmsnorm.py 第 845 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L845)

<a id="args-2a077199f03fb4"></a> `RMSNormQuantKernel.kernel`：`(rows_per_block, warps_per_row)`。 [rmsnorm.py 第 838 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L838)

<a id="args-36cf1b027db1f3"></a> `RMSNormQuantKernel.kernel`：`(tiler_mn[0],)`，`stride=(0,)`。 [rmsnorm.py 第 865 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L865)

<a id="args-2ee93672683518"></a> `RowVecReduce.end_loop`：`gemm.cta_tile_shape_mnk[:2]`。 [epi_ops.py 第 1012 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1012)

<a id="args-fa7df8279000fb"></a> `SM80.convert_c_layout_to_a_layout`：`(divided.shape[0], divided.shape[2][0])`，`stride=(divided.stride[0], divided.stride[2][0])`。 [helpers.py 第 224 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L224)

<a id="args-ea0acac910eab6"></a> `SM80.convert_c_layout_to_a_layout`：`(frag_layout.shape, divided.shape[1], divided.shape[2][1])`，`stride=(frag_layout.stride, divided.stride[1], divided.stride[2][1])`。 [helpers.py 第 229 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L229)

<a id="args-fa64bb85ce882c"></a> `SM90.convert_c_layout_to_a_layout`：`(operand_layout, c_layout.shape[1], (c_layout.shape[2], cute.size(c_layout, mode=[0]) // cute.size(operand_layout)))`，`stride=(c_layout.stride[0], c_layout.stride[1], (c_layout.stride[2], cute.size(operand_layout, mode=[2]) * c_layout.stride[0][2]))`。 [helpers.py 第 328 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L328)

<a id="args-1dccaad422f141"></a> `SSDKernel._setup_attributes`：`(self.tile_shape_mnk_inter1[2], self.input_stages)`。 [ssd_kernel.py 第 334 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L334)

<a id="args-582bf5770b1173"></a> `SSDKernel._setup_attributes`：`(self.tile_shape_mnk_inter2[1], self.input_stages)`。 [ssd_kernel.py 第 352 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L352)

<a id="args-f87e72aee9b833"></a> `SSDKernel._setup_attributes`：`self.cluster_shape_mnk`。 [ssd_kernel.py 第 172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L172)

<a id="args-972fad9da90ef8"></a> `SSDKernel.epilog_make_d`：`(*self.tile_shape_mnk_inter2[:2], self.input_stages)`，`stride=(0, 1, smem_d.layout.shape[0])`。 [ssd_kernel.py 第 4244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4244)

<a id="args-3f27edf66e129c"></a> `SSDKernel.epilog_make_delta`：`(*self.tile_shape_mnk_inter2[:2], self.input_stages)`，`stride=(1, 0, smem_cumsum_delta.layout.shape[0])`。 [ssd_kernel.py 第 4233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4233)

<a id="args-cf29818e9adb68"></a> `SSDKernel.epilog_tma_partition_y`：`1`。 [ssd_kernel.py 第 4266 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4266)

<a id="args-9ce67be6a7acf6"></a> `SSDKernel.pre_inter_make_delta`：`shape`，`stride=(self._make_zero_stride(shape[0]), self._make_contiguous_stride(shape[1]), smem_delta.layout.stride[1])`。 [ssd_kernel.py 第 4188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4188)

<a id="args-984196e996a38b"></a> `SSDKernel.pre_inter_smem_load_and_partition_b`：`(num_elements_per_thread, 1)`。 [ssd_kernel.py 第 4012 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4012)

<a id="args-ee4530f80e903e"></a> `SSDKernel.pre_inter_smem_load_and_partition_b`：`(num_threads_per_col, num_threads_per_row)`，`stride=(1, num_threads_per_col)`。 [ssd_kernel.py 第 4008 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4008)

<a id="args-7f33aee95504b8"></a> `SSDKernel.pre_intra_make_delta`：`delta_linear_smem_layout.shape[0]`，`stride=0`。 [ssd_kernel.py 第 3896 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3896)

<a id="args-4523339e92dec8"></a> `SSDKernel.tma_partition_for_mma_a_operand`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [ssd_kernel.py 第 3690 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3690)

<a id="args-cf65fe523d6fa4"></a> `SSDKernel.tma_partition_for_mma_b_operand`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [ssd_kernel.py 第 3651 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3651)

<a id="args-d4150e9af84314"></a> `SSDKernel.tma_partition_with_shape`：`1`。 [ssd_kernel.py 第 3720 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3720)

<a id="args-4669abb91c3928"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`new_shape`，`stride=new_stride`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 802 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L802)

<a id="args-6990d995c016d1"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`shape=(self.ttr_racc_size // 2, 2)`，`stride=(2, 1)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 843 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L843)

<a id="args-3f3e96a9cf796a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`shape=(self.ttr_racc_size // 8, 4, 2)`，`stride=(8, 2, 1)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 835 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L835)

<a id="args-7f7f0c1a04929d"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`shape=(self.ttr_racc_size,)`，`stride=(1,)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 850 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L850)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
