# BLACKWELL · 配置、输入和返回的关系

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-72b54eef288290"></a> 该输入/中间配置 `_DEVICE_MAX_REG_BYTES` 从 `255 * 1024` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L77)

<a id="body-0634faaddd6e33"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。该输入/中间配置 `self.ab_stage` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L232)

<a id="body-9de927a65704e2"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。该输入/中间配置 `self.epi_stage` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L233)

<a id="body-35068b7d655f8e"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_stages`。该输入/中间配置 `a_bytes_per_stage` 从 `cute.size(a_shape) * a_dtype.width // 8` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1109)

<a id="body-2a2c0857516ce2"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_stages`。该输入/中间配置 `ab_bytes_per_stage` 从 `a_bytes_per_stage + b_packed_bytes_per_stage + b_sf_bytes_per_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1120)

<a id="body-f38e1aba4464d2"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_stages`。该输入/中间配置 `ab_stage` 从 `((smem_capacity - occupancy * 1024) // occupancy - mbar_helpers_bytes - epi_bytes) // ab_bytes_per_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1125)

<a id="body-dba44126709907"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_stages`。该输入/中间配置 `b_packed_bytes_per_stage` 从 `packed_blocks_per_tile * _PACK_INTS_PER_TILE * 4` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1115)

<a id="body-bc21f172c14198"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_stages`。该输入/中间配置 `c_bytes_per_stage` 从 `cute.size(epi_tile) * c_dtype.width // 8` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1105)

<a id="body-cd63711b5b67f2"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。该输入/中间配置 `acc_stage_index` 从 `acc_producer_state.phase ^ 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2210)

<a id="body-7f76625fcf1f4b"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。该输入/中间配置 `s2t_stage_coord` 从 `(None, None, None, None, b_consumer_state.index)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2279)

<a id="body-6ecb9d9af09b19"></a> `MoEDynamicKernel._setup_attributes`。该输入/中间配置 `self.epi_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L389)

<a id="body-43a5ba418db3b1"></a> `MoEMicroKernel._setup_attributes`。该输入/中间配置 `self.epi_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L575)

<a id="body-6f4ee3069e46f7"></a> `MoEStaticKernel._setup_attributes`。该输入/中间配置 `self.epi_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L545)

<a id="body-edd9c0c88a3ef4"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。该输入/中间配置 `acc_stage_index` 从 `acc_producer_state.phase ^ 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1718)

<a id="body-1cf611d28801ed"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。该输入/中间配置 `s2t_stage_coord` 从 `(None, None, None, None, ab_consumer_state.index)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1773)

<a id="body-f355e9c0d7cf22"></a> `W4A16GemmKernel.__init__`。该输入/中间配置 `self.a_sh_stage` 从 `self.a_sh_stride * (16 * self.cta_m_blocks)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L408)

<a id="body-37d64f6302387e"></a> `W4A16GemmKernel.__init__`。该输入/中间配置 `self.b_sh_stage` 从 `self.b_sh_stride * self.cta_k_blocks` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L419)

<a id="body-2a4c3b93443bd7"></a> `W4A16GemmKernel.__init__`。该输入/中间配置 `self.s_sh_stage` 从 `self.s_tb_groups * self.s_sh_stride` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L424)

<a id="body-6691a569faf085"></a> `_compute_stages`。该输入/中间配置 `ab_bytes_per_stage` 从 `cute.size_in_bytes(a_dtype, a_smem_layout_stage_one) + cute.size_in_bytes(b_dtype, b_smem_layout_staged_one)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L167)

<a id="body-c51a88c5faec72"></a> `compile_w4a16_fused_moe`。该输入/中间配置 `device` 从 `int(torch.cuda.current_device()) if torch.cuda.is_available() else None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3267)

<a id="body-4c9925596356e5"></a> `compile_w4a16_gemm`。该输入/中间配置 `device` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3122)

[返回BLACKWELL 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)
