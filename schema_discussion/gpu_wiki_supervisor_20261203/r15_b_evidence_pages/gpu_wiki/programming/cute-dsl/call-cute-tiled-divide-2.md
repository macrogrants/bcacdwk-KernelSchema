# cute.tiled_divide · 调用时的参数与作用域（2）

把布局分解为 tile 内部及剩余的 tile 索引。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6ea0205f2eda21"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(dummy_tiled_mma_sfb.thr_id.shape,)`。 [dense_blockscaled_gemm_sm103.py 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L230)

<a id="args-7c4e40f61edd8f"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(tiled_mma.thr_id.shape,)`。 [dense_blockscaled_gemm_sm103.py 第 226 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L226)

<a id="args-a97bad0a90b7ac"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cta_tCgA.layout`，`(cute.size(tiled_mma.tv_layout_A[1][0]), 128)`。 [dense_blockscaled_gemm_sm103.py 第 800 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L800)

<a id="args-dc155c13302d70"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cta_tCgB.layout`，`(cute.size(tiled_mma.tv_layout_B[1][0]), 128)`。 [dense_blockscaled_gemm_sm103.py 第 811 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L811)

<a id="args-44668ace259365"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`gSFA_mkl.layout`，`(self.mma_sf_tiler[0], self.mma_sf_tiler[2])`。 [dense_blockscaled_gemm_sm103.py 第 818 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L818)

<a id="args-a6aff478a734b6"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`gSFB_nkl.layout`，`(self.mma_sf_tiler[1], self.mma_sf_tiler[2])`。 [dense_blockscaled_gemm_sm103.py 第 825 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L825)

<a id="args-b670dce82f5f38"></a> `TopK.kernel`：`mIndices[row, None]`，`(vecsize_out,)`。 [topk.py 第 209 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L209)

<a id="args-f14fd7052bf6de"></a> `TopK.kernel`：`mValues[row, None]`，`(vecsize_out,)`。 [topk.py 第 208 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L208)

<a id="args-666c5a2982529b"></a> `build_fmha_launch_params`：`cute.make_layout(cluster_shape_mnk)`，`(qk_tiled_mma.thr_id.shape,)`。 [collective_builder.py 第 87 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L87)

<a id="args-3bbac7f68b2243"></a> `build_mla_fp8_launch_params`：`cute.make_layout(config.cluster_shape_mnk)`，`(qk_tiled_mma.thr_id.shape,)`。 [collective_builder.py 第 627 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L627)

<a id="args-0ccadfe1ad9f17"></a> `build_mla_fp8_launch_params`：`kc_latent_smem_layout_for_tma`，`(kc_page_tile_size, config.mma_qk_tiler[2])`。 [collective_builder.py 第 673 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L673)

<a id="args-2298d06f7371b9"></a> `build_mla_fp8_launch_params`：`kc_rope_smem_layout_for_tma`，`(kc_page_tile_size, config.mma_qk_rope_tiler[2])`。 [collective_builder.py 第 698 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L698)

<a id="args-a528886f4cdf65"></a> `build_mla_fp8_launch_params`：`vc_smem_layout_for_tma`，`(pv_tiled_mma.op.shape_mnk[1] // pv_tiled_mma.thr_id.shape, vc_page_tile_size)`。 [collective_builder.py 第 736 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L736)

<a id="args-f8465da4f3e135"></a> `build_mla_launch_params`：`cute.make_layout(config.cluster_shape_mnk)`，`(qk_tiled_mma.thr_id.shape,)`。 [collective_builder.py 第 353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L353)

<a id="args-7dd6ff5a52975e"></a> `build_mla_launch_params`：`kc_smem_layout_for_tma`，`(kc_page_tile_size, config.mma_qk_tiler[2])`。 [collective_builder.py 第 393 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L393)

<a id="args-e950ae63bf71f4"></a> `build_mla_launch_params`：`vc_smem_layout_for_tma`，`(pv_tiled_mma.op.shape_mnk[1] // pv_tiled_mma.thr_id.shape, vc_page_tile_size)`。 [collective_builder.py 第 420 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L420)

<a id="args-856c9ac2569a72"></a> `dKGemmKernel.__call__`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(self.atom_thr_size,)`。 [flash_bwd_mla_dk_sm100.py 第 192 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L192)

<a id="args-275a9554c7e433"></a> `dQdQvGemmKernel.__call__`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(tiled_mma_v.thr_id.shape,)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 233 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L233)

<a id="args-e0c50fee4b05ed"></a> `gather_m_get_copy_fn.copy_fn`：`cute.append_ones(mA_cur[m_idx[m], None], up_to_rank=2)`，`(elems_per_load, 1)`。 [copy_utils.py 第 1263 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1263)

<a id="args-4960741ba5c5db"></a> `host_function`：`cute.make_layout((*cluster_shape_mn, 1))`，`(tiled_mma.thr_id.shape,)`。 [dense_gemm_3.py 第 393 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L393)

<a id="args-4c0c3a121ea2d4"></a> `sm100_4x4x1_kernel_builder.kernel`：`cute.make_layout(CLUSTER_SHAPE)`，`cute.core._pack_shape((cute.size(tiled_mma.thr_id.shape),))`。 [dense_gemm_2sm.py 第 163 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L163)

[返回cute.tiled_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
