# BLACKWELL · 输入与测试条件（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ee0994f32d952"></a> `BlackwellDenseGemmBf16Fp4Kernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.c_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L353)

<a id="rule-f63a9e6ffea9d"></a> `BlackwellDenseGemmBf16Fp4Kernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype.width != 16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L351)

<a id="rule-8d44d8704ef59"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。抛出 `ValueError` 的分支条件为 `self.atom_layout` 不属于 `((2, 2, 1), (1, 2, 1))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L217)

<a id="rule-9ec2cbdcab704"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。抛出 `ValueError` 的分支条件为 `self.epi_stage_target` 小于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L185)

<a id="rule-35e7d139be1ce"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。抛出 `ValueError` 的分支条件为 `self.tile_shape_mnk[1] % _PACK_TILE_N` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L203)

<a id="rule-3e411fd8fd94f"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。抛出 `ValueError` 的分支条件为 `self.tile_shape_mnk[2] % _PACK_TILE_K` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L208)

<a id="rule-04a77d2ad2489"></a> `BlackwellDenseGemmBf16Fp4Kernel._setup_attributes`。抛出 `RuntimeError` 的分支条件为 `self.ab_stage` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L299)

<a id="rule-54f9f7683222c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L817)

<a id="rule-adc722c8182bf"></a> `MoEDirectMicroKernel.__init__`。抛出 `ValueError` 的分支条件为 `activation` 不属于 `{'silu', 'relu2'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L383)

<a id="rule-94424651fa400"></a> `MoEDirectMicroKernel.is_supported`。返回 `False` 的分支条件为 `i_chunk % _BLOCK_SIZE` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L484)

<a id="rule-eab794b353d6a"></a> `MoEDirectMicroKernel.is_supported`。返回 `False` 的分支条件为 `k // _BLOCK_SIZE` 大于 `32 * _MAX_DIRECT_K_SEGMENTS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L476)

<a id="rule-ae00b84c176c3"></a> `MoEDirectMicroKernel.is_supported`。返回 `False` 的分支条件为 `m` 不属于 `(1, 2, 4, 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L472)

<a id="rule-961d75e5ee326"></a> `MoEDirectMicroKernel.is_supported`。返回 `False` 的分支条件为 `n % fc1_chunks` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L481)

<a id="rule-20ff66bfe1f76"></a> `MoEDirectMicroKernel.is_supported`。返回 `False` 的分支条件为 （`k` 不超过 `0`） 或 （`k % (32 * _BLOCK_SIZE)` 不等于 `0`） 或 （`k % 128` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L474)

<a id="rule-a147f125322e9"></a> `MoEDirectMicroKernel.is_supported`。返回 `False` 的分支条件为 （`n` 不超过 `0`） 或 （`n % _BLOCK_SIZE` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L478)

<a id="rule-c71d758a23449"></a> `MoEDynamicKernel.__init__`。抛出 `ValueError` 的分支条件为 `activation` 不属于 `{'silu', 'relu2'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L282)

<a id="rule-93067882f6c93"></a> `MoEMicroKernel.__init__`。抛出 `ValueError` 的分支条件为 `activation` 不属于 `{'silu', 'relu2'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L374)

<a id="rule-4a0c5f5d1dc45"></a> `MoEStaticKernel.__init__`。抛出 `ValueError` 的分支条件为 `activation` 不属于 `{'silu', 'relu2'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L351)

<a id="rule-3f67308447161"></a> `PersistentDenseGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L455)

<a id="rule-031b8b1d3894f"></a> `PersistentDenseGemmKernel.check_epilog_store_option`。抛出 `testing.CantImplementError` 的分支条件为 （以下条件不成立（`self.use_tma_store`）） 且 （以下条件不成立（（`m % cta_tile_shape_mn[0]` 等于 `0`） 且 （`n % cta_tile_shape_mn[1]` 等于 `0`）））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1282)

<a id="rule-f537e4a71c2ef"></a> `PersistentDenseGemmKernel.check_mma_tiler_and_cluster_shape`。抛出 `testing.CantImplementError` 的分支条件为 `self.cluster_shape_mn[0] % (2 if self.use_2cta_instrs else 1)` 不等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1192)

<a id="rule-fa270ee0f78af"></a> `PersistentDenseGemmKernel.check_mma_tiler_and_cluster_shape`。抛出 `testing.CantImplementError` 的分支条件为 `self.mma_tiler_mn[1]` 不属于 `range(32, 257, 32)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1187)

<a id="rule-26de430477aaf"></a> `PersistentDenseGemmKernel.check_mma_tiler_and_cluster_shape`。抛出 `testing.CantImplementError` 的分支条件为 以下条件不成立（（（以下条件不成立（`self.use_2cta_instrs`）） 且 （`self.mma_tiler_mn[0]` 属于 `[64, 128]`）） 或 （（`self.use_2cta_instrs`） 且 （`self.mma_tiler_mn[0]` 属于 `[128, 256]`）））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1183)

<a id="rule-5926df07da5e4"></a> `PersistentDenseGemmKernel.check_supported_dtypes`。抛出 `testing.CantImplementError` 的分支条件为 `c_dtype` 不属于 `acc_c_compatibility[self.acc_dtype]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1169)

<a id="rule-e3ed6c56be582"></a> `PersistentDenseGemmKernel.check_supported_dtypes`。抛出 `testing.CantImplementError` 的分支条件为 `self.acc_dtype` 不属于 `{cutlass.Float32, cutlass.Float16, cutlass.Int32}`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1113)

<a id="rule-bccbdf24fc112"></a> `PersistentDenseGemmKernel.check_supported_dtypes`。抛出 `testing.CantImplementError` 的分支条件为 （`a_dtype` 不属于 `acc_ab_compatibility[self.acc_dtype]`） 或 （`b_dtype` 不属于 `acc_ab_compatibility[self.acc_dtype]`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1138)

<a id="rule-03289b259a16b"></a> `PersistentDenseGemmKernel.check_supported_dtypes`。抛出 `testing.CantImplementError` 的分支条件为 （`a_dtype` 不属于 `valid_ab_dtypes`） 或 （`b_dtype` 不属于 `valid_ab_dtypes`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1108)

<a id="rule-0b0d42d30a7c4"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(self.use_tma_store)`。断言要求 （`tma_atom_c` 对象不同于 `None`） 且 （`sC` 对象不同于 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L949)

<a id="rule-a83f977f27397"></a> `PipelineCpAsyncUmma.create`。抛出 `ValueError` 的分支条件为 以下条件不成立（`isinstance(barrier_storage, cute.Pointer)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L494)

<a id="rule-4af09ba27db28"></a> `PipelineTmaUmma._compute_mcast_arrival_mask`。断言要求 `mcast_mode_mn[0]` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L135)

<a id="rule-72b1be5d99f6f"></a> `PipelineTmaUmma._compute_mcast_arrival_mask`。断言要求 以下条件不成立（（`mcast_mode_mn[0]` 等于 `0`） 且 （`mcast_mode_mn[1]` 等于 `0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L125)

<a id="rule-18e410f095bf1"></a> `PipelineTmaUmma.create`。抛出 `ValueError` 的分支条件为 以下条件不成立（`isinstance(barrier_storage, cute.Pointer)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L186)

<a id="rule-9b068b92383e6"></a> `PipelineUmmaAsync.create`。抛出 `ValueError` 的分支条件为 以下条件不成立（`isinstance(barrier_storage, cute.Pointer)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L335)

<a id="rule-05b9a1b7589b0"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L690)

<a id="rule-6b200d832ad21"></a> `W4A16ActivationKernel.__init__`。抛出 `ValueError` 的分支条件为 `element_dtype` 不属于 `{'bf16', 'fp16'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2964)

<a id="rule-6e6269416e68e"></a> `W4A16ActivationKernel.__init__`。抛出 `ValueError` 的分支条件为 （`rows` 不超过 `0`） 或 （`intermediate_size` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2966)

<a id="rule-35f0fb442973a"></a> `W4A16FusedMoeKernel.__init__`。抛出 `ValueError` 的分支条件为 `self.fc1.cta_threads` 不等于 `self.fc2.cta_threads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2709)

<a id="rule-04dac7ecfceb5"></a> `W4A16GemmKernel.__init__`。抛出 `ValueError` 的分支条件为 `cta_threads` 不属于 `(128, 256)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L365)

<a id="rule-dc21fffbb5ac5"></a> `W4A16GemmKernel.__init__`。抛出 `ValueError` 的分支条件为 `element_dtype` 不属于 `{'bf16', 'fp16'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L348)

<a id="rule-823ec362ecc34"></a> `W4A16GemmKernel.__init__`。抛出 `ValueError` 的分支条件为 `epilogue_activation` 不属于 `(None, 'relu2')`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L350)

<a id="rule-7240722e93bba"></a> `W4A16GemmKernel.__init__`。抛出 `ValueError` 的分支条件为 `moe_block_size` 不属于 `_ALLOWED_ROUTED_SIZES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L360)

<a id="rule-08b2936e0827f"></a> `W4A16GemmKernel.__init__`。抛出 `ValueError` 的分支条件为 `size_k % tile_k` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L356)

<a id="rule-39264fbb88db5"></a> `W4A16GemmKernel.__init__`。抛出 `ValueError` 的分支条件为 `size_n % tile_n` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L354)

<a id="rule-e8ab21c595213"></a> `W4A16GemmKernel.__init__`。抛出 `ValueError` 的分支条件为 （`moe_block_size` 不等于 `8`） 且 （`moe_block_size % 16` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L362)

<a id="rule-3d7d7ff5f87c2"></a> `W4A16GemmKernel.__init__`。抛出 `ValueError` 的分支条件为 （`tile_n % 16` 不等于 `0`） 或 （`tile_k % 16` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L358)

<a id="rule-e7b89b6c13255"></a> `W4A16GemmKernel.__init__`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L385)

<a id="rule-3d624d5fb5376"></a> `W4A16TopKSumKernel.__init__`。抛出 `ValueError` 的分支条件为 `element_dtype` 不属于 `{'bf16', 'fp16'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3030)

<a id="rule-940115da9dff6"></a> `W4A16TopKSumKernel.__init__`。抛出 `ValueError` 的分支条件为 （`m` 不超过 `0`） 或 （`topk` 不超过 `0`） 或 （`hidden_size` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3032)

<a id="rule-77d81918eef52"></a> `_DynamicMoELaunch.__init__`。抛出 `ValueError` 的分支条件为 `activation_precision` 等于 `'bf16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1338)

<a id="rule-0f07738338ca3"></a> `_Pointer.__init__`。断言要求 `int(self._pointer) % self._assumed_align` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/utils.py#L97)

<a id="rule-c9eb2192aaea4"></a> `_Pointer.__new_from_mlir_values__`。断言要求 `len(values)` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/utils.py#L114)

<a id="rule-0623faaf89b28"></a> `_Pointer.verify`。返回 `True` 的分支条件为 （`expected_py_type` 对象是 `Pointer`） 或 （（`isinstance(expected_py_type, ir.Value)`） 且 （`expected_py_type.ty` 对象是 `Pointer`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/utils.py#L139)

<a id="rule-d9bd291cd0512"></a> `_candidate_tile_fits`。返回 `False` 的分支条件为 （`int(problem_k) % int(tile_k)` 不等于 `0`） 或 （`int(problem_n) % int(tile_n)` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L213)

<a id="rule-5598aa2df1cac"></a> `_candidate_tile_fits`。返回 `False` 的分支条件为 （`int(tile_k)` 等于 `-1`） 或 （`int(tile_n)` 等于 `-1`） 或 （`int(cta_threads)` 等于 `-1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L211)

<a id="rule-3fad6e8f79621"></a> `_candidate_tile_fits`。返回 `False` 的分支条件为 （`int(tile_n)` 小于 `64`） 或 （`int(tile_k)` 小于 `64`） 或 （`int(cta_threads)` 小于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L215)

<a id="rule-f2eaf96b39dc3"></a> `_get_c_tmp`。抛出 `RuntimeError` 的分支条件为 `torch.cuda.is_current_stream_capturing()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3622)

<a id="rule-5638f17ca196f"></a> `_get_c_tmp`。抛出 `TypeError` 的分支条件为 （`scratch` 对象不同于 `None`） 且 （`scratch.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3614)

<a id="rule-125488e813f5f"></a> `_get_c_tmp`。抛出 `ValueError` 的分支条件为 （`scratch` 对象不同于 `None`） 且 （`scratch.device` 不等于 `device`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3616)

<a id="rule-f5ea05cf092bf"></a> `_get_c_tmp`。抛出 `ValueError` 的分支条件为 （`scratch` 对象不同于 `None`） 且 （以下条件不成立（`scratch.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3618)

<a id="rule-550942751f54c"></a> `_get_cached_workspace`。抛出 `RuntimeError` 的分支条件为 （`quant_mode` 等于 `'w4a16'`） 且 （`_is_cuda_graph_capturing()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2357)

<a id="rule-97ef868c92f6c"></a> `_get_dynamic_kernel`。抛出 `ValueError` 的分支条件为 `activation_precision` 等于 `'bf16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1514)

<a id="rule-10b3f4289bae9"></a> `_get_static_kernel`。抛出 `ValueError` 的分支条件为 `activation_precision` 等于 `'bf16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L504)

<a id="rule-429468b08f0ed"></a> `_get_w4a16_packed_weights`。抛出 `RuntimeError` 的分支条件为 `_is_cuda_graph_capturing()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2071)

<a id="rule-51738fbb1e7bb"></a> `_get_weight_views`。抛出 `ValueError` 的分支条件为 `n % tile_n` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L408)

<a id="rule-2bcc998fbded7"></a> `_launch_sm120_w4a16_moe`。抛出 `TypeError` 的分支条件为 以下条件不成立（`isinstance(workspace, Sm120W4A16MoEWorkspace)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2191)

<a id="rule-7b110ca0b768f"></a> `_launch_sm120_w4a16_moe`。抛出 `ValueError` 的分支条件为 `int(prepared.num_experts)` 不等于 `int(num_local_experts)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2169)

<a id="rule-c2f0b5f43bea9"></a> `_level_tile_m`。抛出 `ValueError` 的分支条件为 `_is_w4a16(activation_precision)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L183)

<a id="rule-8ff3992e4a84b"></a> `_level_tile_n`。抛出 `ValueError` 的分支条件为 `_is_w4a16(activation_precision)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L191)

<a id="rule-38eaba6f3063b"></a> `_make_w4a16_expert_map`。抛出 `ValueError` 的分支条件为 `int(state_E)` 大于 `int(weight_E)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1941)

<a id="rule-8d66bc47ff6e1"></a> `_normalize_source_format_for_quant_mode`。抛出 `ValueError` 的分支条件为 （`quant_mode` 等于 `'nvfp4'`） 且 （`normalized` 等于 `'compressed_tensors'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L171)

<a id="rule-eeafc9ee8f3fd"></a> `_select_tile_config`。抛出 `ValueError` 的分支条件为 `best_tile_config` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L278)

<a id="rule-3257c89e31084"></a> `_validate_expert_map`。抛出 `TypeError` 的分支条件为 `expert_map.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3652)

<a id="rule-e791eddbe3db2"></a> `_validate_expert_map`。抛出 `ValueError` 的分支条件为 `(非（device is None）) and (expert_map.device != device)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3657)

<a id="rule-8015b43ce2094"></a> `_validate_expert_map`。抛出 `ValueError` 的分支条件为 以下条件不成立（`expert_map.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3663)

<a id="rule-59885f0eac061"></a> `_validate_expert_map`。抛出 `ValueError` 的分支条件为 （`device` 对象是 `None`） 且 （以下条件不成立（`expert_map.is_cuda`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3655)

<a id="rule-b444b9ce11e77"></a> `_validate_expert_map`。抛出 `ValueError` 的分支条件为 （`exact_num_experts` 对象是 `None`） 且 （（`expert_map.ndim` 不等于 `1`） 或 （以下条件不成立（`expert_map.is_contiguous()`）））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3660)

<a id="rule-f7d6b11e88d78"></a> `_validate_expert_map`。抛出 `ValueError` 的分支条件为 （`expert_map.ndim` 不等于 `1`） 或 （`int(expert_map.numel())` 不等于 `int(exact_num_experts)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3665)

<a id="rule-c693c8af56530"></a> `_validate_topk_ids`。抛出 `TypeError` 的分支条件为 `topk_ids.dtype` 不属于 `(torch.int32, torch.int64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3636)

<a id="rule-dc80d1ef50254"></a> `_validate_topk_ids`。抛出 `ValueError` 的分支条件为 （`require_contiguous`） 且 （以下条件不成立（`topk_ids.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3640)

<a id="rule-497c97feae799"></a> `_validate_topk_ids`。抛出 `ValueError` 的分支条件为 （`require_cuda`） 且 （以下条件不成立（`topk_ids.is_cuda`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3638)

<a id="rule-b4a84cd1378a1"></a> `_validate_w4a16_workspace`。抛出 `ValueError` 的分支条件为 `_canonical_cuda_device(workspace.device)` 不等于 `_canonical_cuda_device(device)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2122)

<a id="rule-6d4ed8fb04724"></a> `_validate_w4a16_workspace`。抛出 `ValueError` 的分支条件为 `getattr(workspace, 'activation', None)` 不等于 `activation`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2120)

<a id="rule-e5d2dac2cf28a"></a> `_validate_w4a16_workspace`。抛出 `ValueError` 的分支条件为 `workspace.num_topk` 不等于 `int(num_topk)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2118)

<a id="rule-8725302464d39"></a> `_validate_w4a16_workspace`。抛出 `ValueError` 的分支条件为 `workspace.routed_rows_capacity` 小于 `max(1, int(routed_rows))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2126)

<a id="rule-1eb37f45bad1a"></a> `_validate_w4a16_workspace`。抛出 `ValueError` 的分支条件为 （`workspace.k` 不等于 `int(k)`） 或 （`workspace.n` 不等于 `int(n)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2116)

<a id="rule-1c309b20b0c22"></a> `_validate_w4a16_workspace`。抛出 `ValueError` 的分支条件为 （`workspace.state_E` 不等于 `int(state_E)`） 或 （`workspace.weight_E` 不等于 `int(weight_E)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2114)

<a id="rule-8f5482676d5a5"></a> `allocate_sm120_dynamic_workspace`。抛出 `ValueError` 的分支条件为 `activation_precision` 等于 `'bf16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1258)

<a id="rule-256b358e33f2f"></a> `allocate_sm120_moe_workspace`。抛出 `ValueError` 的分支条件为 `capacity_rows` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2259)

<a id="rule-bc11ce14ff3ec"></a> `allocate_sm120_moe_workspace`。抛出 `ValueError` 的分支条件为 （`mode` 等于 `'w4a16'`） 且 （`backend` 不属于 `(None, 'w4a16')`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2265)

<a id="rule-2fcc03dae9f40"></a> `allocate_sm120_static_workspace`。抛出 `ValueError` 的分支条件为 `activation_precision` 等于 `'bf16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L301)

<a id="rule-59ee7338ca08c"></a> `compile_bmm`。抛出 `testing.CantImplementError` 的分支条件为 以下条件不成立（`can_implement`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1478)

<a id="rule-d11eadffc33e7"></a> `compile_w4a16_fused_moe`。抛出 `ValueError` 的分支条件为 （`fc1_cta_threads` 不等于 `fc2_cta_threads`） 且 （`fc1_cta_threads` 不等于 `fc2_cta_threads`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3312)

<a id="rule-5713c3686611c"></a> `compile_w4a16_gemm`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3116)

<a id="rule-7584d275c9995"></a> `gemm_ptx`。分支 `const_expr(not is_ts)`。断言要求 `sA` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L127)

<a id="rule-fcf843528f895"></a> `gemm_ptx`。分支 `const_expr(not is_ts)`。断言要求 `sA` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L107)

<a id="rule-2bccb006a9440"></a> `gemm_ptx_loop`。分支 `const_expr(not is_ts)`。断言要求 `sA` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L243)

<a id="rule-2370fcd88200e"></a> `gemm_ptx_loop`。分支 `const_expr(not is_ts)`。断言要求 `sA` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L222)

<a id="rule-b0f41fde37d4e"></a> `gemm_ptx_partial`。分支 `const_expr(not is_ts)`。断言要求 `mbar_ptr` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L473)

<a id="rule-56e740c6d0020"></a> `gemm_ptx_partial`。分支 `const_expr(not is_ts)`。断言要求 `mbar_ptr` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L450)

<a id="rule-d39dd3fc4d117"></a> `gemm_ptx_partial`。分支 `const_expr(not is_ts)`。断言要求 `sA` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L415)

[返回BLACKWELL 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-2797aa103)
