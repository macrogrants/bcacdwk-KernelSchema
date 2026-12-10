# cute.size_in_bytes · 调用时的参数与作用域（3）

按元素类型和布局计算该缓冲需要的字节。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-63ffda23c409ed"></a> `MoEMicroKernel._shared_storage_size_bytes`：`self.b_dtype`，`b_smem_staged`。 [moe_micro_kernel.py 第 501 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L501)

<a id="args-715a6c1f1247c8"></a> `MoEMicroKernel._shared_storage_size_bytes`：`self.sf_dtype`，`sfa_smem_staged`。 [moe_micro_kernel.py 第 502 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L502)

<a id="args-1990a1c5efd27f"></a> `MoEMicroKernel._shared_storage_size_bytes`：`self.sf_dtype`，`sfb_smem_staged`。 [moe_micro_kernel.py 第 503 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L503)

<a id="args-2599331de33082"></a> `MoEMicroKernel.kernel`：`self.a_dtype`，`a_smem_one`。 [moe_micro_kernel.py 第 838 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L838)

<a id="args-75719fcd04e5be"></a> `MoEMicroKernel.kernel`：`self.b_dtype`，`b_smem_one`。 [moe_micro_kernel.py 第 839 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L839)

<a id="args-64a115ab282619"></a> `MoEMicroKernel.kernel`：`self.sf_dtype`，`sfa_smem_one`。 [moe_micro_kernel.py 第 840 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L840)

<a id="args-5d5634ba15f4f6"></a> `MoEMicroKernel.kernel`：`self.sf_dtype`，`sfb_smem_one`。 [moe_micro_kernel.py 第 841 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L841)

<a id="args-efca868e65af49"></a> `MoEStaticKernel._shared_storage_size_bytes`：`cutlass.BFloat16`，`epi_smem_staged`。 [moe_static_kernel.py 第 474 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L474)

<a id="args-4b0fe27d5b0968"></a> `MoEStaticKernel._shared_storage_size_bytes`：`self.a_dtype`，`a_smem_staged`。 [moe_static_kernel.py 第 470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L470)

<a id="args-02f86376a3dc3f"></a> `MoEStaticKernel._shared_storage_size_bytes`：`self.b_dtype`，`b_smem_staged`。 [moe_static_kernel.py 第 471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L471)

<a id="args-5bdc99f6e2eba6"></a> `MoEStaticKernel._shared_storage_size_bytes`：`self.sf_dtype`，`sfa_smem_staged`。 [moe_static_kernel.py 第 472 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L472)

<a id="args-0fd6c7520a9325"></a> `MoEStaticKernel._shared_storage_size_bytes`：`self.sf_dtype`，`sfb_smem_staged`。 [moe_static_kernel.py 第 473 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L473)

<a id="args-894af775b6d6a7"></a> `MoEStaticKernel.kernel`：`self.a_dtype`，`a_smem_one`。 [moe_static_kernel.py 第 808 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L808)

<a id="args-7164ebb3bb5c2f"></a> `MoEStaticKernel.kernel`：`self.b_dtype`，`b_smem_one`。 [moe_static_kernel.py 第 809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L809)

<a id="args-3496559194f160"></a> `MoEStaticKernel.kernel`：`self.sf_dtype`，`sfa_smem_one`。 [moe_static_kernel.py 第 810 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L810)

<a id="args-4876cc125dc33f"></a> `MoEStaticKernel.kernel`：`self.sf_dtype`，`sfb_smem_one`。 [moe_static_kernel.py 第 811 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L811)

<a id="args-edc9a96d88b4b0"></a> `NVFP4QuantizeTMAKernel.__call__`：`self.dtype`，`smem_outer_single`。 [nvfp4_quantize.py 第 1025 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1025)

<a id="args-d6bd9626d3468b"></a> `PersistentDenseGemmKernel.__call__`：`self.a_dtype`，`a_smem_layout`。 [dense_gemm_persistent.py 第 494 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L494)

<a id="args-5a958cd462445a"></a> `PersistentDenseGemmKernel.__call__`：`self.b_dtype`，`b_smem_layout`。 [dense_gemm_persistent.py 第 495 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L495)

<a id="args-829413aa95aedf"></a> `PersistentDenseGemmKernel._compute_stages`：`a_dtype`，`a_smem_layout_stage_one`。 [gemm_allreduce_two_shot.py 第 1746 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1746)

<a id="args-1cbec09481a1c7"></a> `PersistentDenseGemmKernel._compute_stages`：`b_dtype`，`b_smem_layout_staged_one`。 [gemm_allreduce_two_shot.py 第 1748 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1748)

<a id="args-ac9ab754b7737b"></a> `PersistentDenseGemmKernel._compute_stages`：`c_dtype`，`c_smem_layout_staged_one`。 [gemm_allreduce_two_shot.py 第 1751 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1751)

<a id="args-690330db656837"></a> `SSDKernel._setup_attributes`：`self.cumsum_delta_dtype`，`cute.slice_(self.cumsum_delta_linear_smem_layout, (None, 0))`。 [ssd_kernel.py 第 345 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L345)

<a id="args-d44f84093b2f58"></a> `SSDKernel._setup_attributes`：`self.io_dtype`，`cute.slice_(self.b_smem_layout, (None, None, None, 0))`。 [ssd_kernel.py 第 216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L216)

<a id="args-25fbe9e871c5ac"></a> `SSDKernel._setup_attributes`：`self.io_dtype`，`cute.slice_(self.c_smem_layout, (None, None, None, 0))`。 [ssd_kernel.py 第 261 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L261)

<a id="args-42dfff6bdd80ec"></a> `SSDKernel._setup_attributes`：`self.io_dtype`，`cute.slice_(self.d_linear_smem_layout, (None, 0))`。 [ssd_kernel.py 第 357 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L357)

<a id="args-ea3caafcb7e491"></a> `SSDKernel._setup_attributes`：`self.io_dtype`，`cute.slice_(self.delta_linear_smem_layout, (None, 0))`。 [ssd_kernel.py 第 337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L337)

<a id="args-66315b63553e98"></a> `SSDKernel._setup_attributes`：`self.io_dtype`，`cute.slice_(self.x_smem_layout, (None, None, None, 0))`。 [ssd_kernel.py 第 195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L195)

<a id="args-aebd4adcc761d0"></a> `SSDKernel._setup_attributes`：`self.state_dtype`，`cute.slice_(self.p_smem_layout_load, (None, None, 0))`。 [ssd_kernel.py 第 317 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L317)

<a id="args-502234c2b6b081"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`self.a_dtype`，`a_smem_layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 807 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L807)

<a id="args-0f9e2af9639f5b"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`self.b_dtype`，`b_smem_layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 808 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L808)

<a id="args-84fb6942b09f0a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`self.sf_dtype`，`sfa_smem_layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L809)

<a id="args-7fd6c8c80090ca"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`self.sf_dtype`，`sfb_smem_layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 810 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L810)

<a id="args-8d72dff8b573df"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`：`a_dtype`，`a_smem_layout_stage_one`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2328 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2328)

<a id="args-e70ae66510ed75"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`：`b_dtype`，`b_smem_layout_staged_one`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2329 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2329)

<a id="args-b82371f950e3d2"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`：`out_dtype`，`c_smem_layout_staged_one`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2336 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2336)

<a id="args-0c88d1139db91e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`：`sf_dtype`，`sfa_smem_layout_staged_one`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2330 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2330)

<a id="args-e05a1e479bee25"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`：`sf_dtype`，`sfb_smem_layout_staged_one`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2331 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2331)

<a id="args-efc5b6ca590899"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`self.a_dtype`，`a_smem_layout`。 [dense_blockscaled_gemm_sm100.py 第 481 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L481)

<a id="args-f5b098802f8a47"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`self.b_dtype`，`b_smem_layout`。 [dense_blockscaled_gemm_sm100.py 第 482 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L482)

<a id="args-d31860e8d9781f"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`self.sf_dtype`，`sfa_smem_layout`。 [dense_blockscaled_gemm_sm100.py 第 483 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L483)

<a id="args-d6c90512ce1b73"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`self.sf_dtype`，`sfb_smem_layout`。 [dense_blockscaled_gemm_sm100.py 第 484 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L484)

<a id="args-0358bfcd29a937"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_stages`：`a_dtype`，`a_smem_layout_stage_one`。 [dense_blockscaled_gemm_sm100.py 第 1801 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1801)

<a id="args-da9d69dca63a22"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_stages`：`b_dtype`，`b_smem_layout_staged_one`。 [dense_blockscaled_gemm_sm100.py 第 1802 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1802)

<a id="args-0beef54393e290"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_stages`：`c_dtype`，`c_smem_layout_staged_one`。 [dense_blockscaled_gemm_sm100.py 第 1807 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1807)

<a id="args-e403ed20895751"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_stages`：`sf_dtype`，`sfa_smem_layout_staged_one`。 [dense_blockscaled_gemm_sm100.py 第 1803 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1803)

<a id="args-065bd1fbbe0aa5"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_stages`：`sf_dtype`，`sfb_smem_layout_staged_one`。 [dense_blockscaled_gemm_sm100.py 第 1804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1804)

<a id="args-2fe5e44491cc6d"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`cutlass.Uint8`，`cute.slice_(self.a_smem_layout_staged_tma, (None, None, None, 0))`。 [dense_blockscaled_gemm_sm103.py 第 471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L471)

<a id="args-dc71f0d013ce4c"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`cutlass.Uint8`，`cute.slice_(self.b_smem_layout_staged_tma, (None, None, None, 0))`。 [dense_blockscaled_gemm_sm103.py 第 475 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L475)

<a id="args-17b6f17979ac07"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`cutlass.Uint8`，`cute.slice_(self.sfa_smem_layout_staged, (None, None, None, 0))`。 [dense_blockscaled_gemm_sm103.py 第 479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L479)

<a id="args-c4e6fe0760afe6"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`cutlass.Uint8`，`cute.slice_(self.sfb_smem_layout_staged, (None, None, None, 0))`。 [dense_blockscaled_gemm_sm103.py 第 483 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L483)

<a id="args-1103c074ed4743"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_stages`：`c_dtype`，`c_smem_layout_staged_one`。 [dense_blockscaled_gemm_sm103.py 第 2097 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2097)

<a id="args-6bd32b93e6732e"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_stages`：`cutlass.Uint8`，`a_smem_layout_stage_one`。 [dense_blockscaled_gemm_sm103.py 第 2100 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2100)

<a id="args-166f12ec271a9b"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_stages`：`cutlass.Uint8`，`b_smem_layout_staged_one`。 [dense_blockscaled_gemm_sm103.py 第 2102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2102)

<a id="args-16432bef878c98"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_stages`：`sf_dtype`，`sfa_smem_layout_staged_one`。 [dense_blockscaled_gemm_sm103.py 第 2103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2103)

<a id="args-3deeb9ae0ac12a"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_stages`：`sf_dtype`，`sfb_smem_layout_staged_one`。 [dense_blockscaled_gemm_sm103.py 第 2105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2105)

<a id="args-fb15b0d102dcbf"></a> `TensorSpec.tma_copy_bytes`：`self.dtype`，`cute.select(self.smem_layout(), mode=modes)`。 [tensor_spec.py 第 306 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L306)

<a id="args-fde8a06f95a530"></a> `_compute_stages`：`a_dtype`，`a_smem_layout_stage_one`。 [dense_gemm_persistent.py 第 163 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L163)

<a id="args-2951734338af73"></a> `_compute_stages`：`b_dtype`，`b_smem_layout_staged_one`。 [dense_gemm_persistent.py 第 165 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L165)

<a id="args-3f386cef3dc6b7"></a> `_compute_stages`：`c_dtype`，`c_smem_layout`。 [dense_gemm_persistent.py 第 168 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L168)

<a id="args-fbc061f5d49e2c"></a> `build_fmha_launch_params`：`k_dtype`，`k_smem_layout`。 [collective_builder.py 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L165)

<a id="args-28a5efc2b1f251"></a> `build_fmha_launch_params`：`q_dtype`，`q_smem_layout`。 [collective_builder.py 第 164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L164)

<a id="args-9909df974c5140"></a> `build_mla_fp8_launch_params`：`k_dtype`，`cute.select(kc_latent_smem_layout_staged, mode=[0, 1, 2])`。 [collective_builder.py 第 821 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L821)

<a id="args-b6cf433c4cc2ce"></a> `build_mla_fp8_launch_params`：`k_dtype`，`cute.select(kc_rope_smem_layout_staged, mode=[0, 1, 2])`。 [collective_builder.py 第 829 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L829)

<a id="args-33f293fcbb9b40"></a> `build_mla_fp8_launch_params`：`q_dtype`，`q_rope_smem_layout`。 [collective_builder.py 第 814 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L814)

[返回cute.size_in_bytes 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
