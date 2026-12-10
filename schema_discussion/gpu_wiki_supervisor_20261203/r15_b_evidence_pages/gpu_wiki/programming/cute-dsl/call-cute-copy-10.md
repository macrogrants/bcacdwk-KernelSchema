# cute.copy · 调用时的参数与作用域（10）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ae10ab16151581"></a> `MoEMicroKernel.kernel`：`smem_copy_A`，`csA_phase2[None, None, 0]`，`crA_tile[None, None, 0]`。 [moe_micro_kernel.py 第 1984 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1984)

<a id="args-b14031e61c6f1d"></a> `MoEMicroKernel.kernel`：`smem_copy_A`，`csA_phase2[None, None, k_pre]`，`crA_tile[None, None, k_pre]`。 [moe_micro_kernel.py 第 1995 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1995)

<a id="args-870ffe02375701"></a> `MoEMicroKernel.kernel`：`smem_copy_B`，`csB_p[None, None, 0]`，`crB[None, None, 0]`。 [moe_micro_kernel.py 第 1582 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1582)

<a id="args-bb08166c9f167d"></a> `MoEMicroKernel.kernel`：`smem_copy_B`，`csB_p[None, None, k_next]`，`crB[None, None, k_next]`。 [moe_micro_kernel.py 第 1629 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1629)

<a id="args-81cd780243957a"></a> `MoEMicroKernel.kernel`：`smem_copy_B`，`csB_phase2[None, None, 0]`，`crB[None, None, 0]`。 [moe_micro_kernel.py 第 2034 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2034)

<a id="args-3f4c54c7420a01"></a> `MoEMicroKernel.kernel`：`smem_copy_B`，`csB_phase2[None, None, k_next]`，`crB[None, None, k_next]`。 [moe_micro_kernel.py 第 2051 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2051)

<a id="args-218c0c6abf3a36"></a> `MoEMicroKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_cur[None, None, k_next]`，`fz_crSFA[None, None, k_next]`。 [moe_micro_kernel.py 第 1640 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1640)

<a id="args-9869d971d23d02"></a> `MoEMicroKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p2[None, None, 0]`，`fz_crSFA_p2[None, None, 0]`。 [moe_micro_kernel.py 第 1988 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1988)

<a id="args-12b7a67a22af1e"></a> `MoEMicroKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p2[None, None, k_pre]`，`fz_crSFA_p2[None, None, k_pre]`。 [moe_micro_kernel.py 第 2000 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2000)

<a id="args-65879a253eb379"></a> `MoEMicroKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p[None, None, 0]`，`fz_crSFA[None, None, 0]`。 [moe_micro_kernel.py 第 1585 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1585)

<a id="args-7d5da614e621ca"></a> `MoEMicroKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p[None, None, k_next]`，`fz_crSFA[None, None, k_next]`。 [moe_micro_kernel.py 第 1666 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1666)

<a id="args-e21b74361e598d"></a> `MoEMicroKernel.kernel`：`smem_copy_SFB`，`f2[None, None, 0]`，`f4[None, None, 0]`。 [moe_micro_kernel.py 第 2039 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2039)

<a id="args-9a627f533725ef"></a> `MoEMicroKernel.kernel`：`smem_copy_SFB`，`f2[None, None, k_next]`，`f4[None, None, k_next]`。 [moe_micro_kernel.py 第 2058 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2058)

<a id="args-0c13201a516f06"></a> `MoEMicroKernel.kernel`：`smem_copy_SFB`，`fz_csSFB_cur[None, None, k_next]`，`fz_crSFB[None, None, k_next]`。 [moe_micro_kernel.py 第 1645 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1645)

<a id="args-88c67abd46289a"></a> `MoEMicroKernel.kernel`：`smem_copy_SFB`，`fz_csSFB_p[None, None, 0]`，`fz_crSFB[None, None, 0]`。 [moe_micro_kernel.py 第 1588 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1588)

<a id="args-e9acf4fad509b8"></a> `MoEMicroKernel.kernel`：`smem_copy_SFB`，`fz_csSFB_p[None, None, k_next]`，`fz_crSFB[None, None, k_next]`。 [moe_micro_kernel.py 第 1671 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1671)

<a id="args-e22f5f25e90141"></a> `MoEMicroKernel.kernel`：`tiled_copy_r2s`，`tRS_rD_out`，`tRS_sD[None, None, None, epi_buffer]`。 [moe_micro_kernel.py 第 2103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2103)

<a id="args-4e925ab686cd74"></a> `MoEMicroKernel.kernel`：`tiled_copy_r2s`，`tRS_rD_out`，`tRS_sD[None, None, None, silu_epi_buffer]`。 [moe_micro_kernel.py 第 1887 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1887)

<a id="args-108c37aa339fe4"></a> `MoEMicroKernel.kernel`：`tma_a`，`tAgA_mk[None, k_tile]`，`tAsA[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_micro_kernel.py 第 2301 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2301)

<a id="args-8bf3f9ad10cc40"></a> `MoEMicroKernel.kernel`：`tma_a`，`tAgA_mk[None, k_tile]`，`tAsA[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_micro_kernel.py 第 2337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2337)

<a id="args-37f8206a26407d"></a> `MoEMicroKernel.kernel`：`tma_b_down`，`tBgB_down[None, output_tile_idx, intermediate_slice, weight_expert_idx]`，`tBsB_down[None, phase2_prod_state.index]`，`tma_bar_ptr=phase2_pipeline.producer_get_barrier(phase2_prod_state)`。 [moe_micro_kernel.py 第 2374 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2374)

<a id="args-ec298b36ede55a"></a> `MoEMicroKernel.kernel`：`tma_b_w13`，`tBgB_w13_gate_nk[None, k_tile]`，`tBsB_w13[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_micro_kernel.py 第 2307 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2307)

<a id="args-7534a76cf2a86f"></a> `MoEMicroKernel.kernel`：`tma_b_w13`，`tBgB_w13_up_nk[None, k_tile]`，`tBsB_w13_up[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_micro_kernel.py 第 2343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2343)

<a id="args-b7fda8a9f3db66"></a> `MoEMicroKernel.kernel`：`tma_sfa`，`tAgSFA_mk[None, k_tile]`，`tAsSFA[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_micro_kernel.py 第 2313 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2313)

<a id="args-891ba84c0b5984"></a> `MoEMicroKernel.kernel`：`tma_sfa`，`tAgSFA_mk[None, k_tile]`，`tAsSFA[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_micro_kernel.py 第 2349 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2349)

<a id="args-811dda8e18c9fc"></a> `MoEMicroKernel.kernel`：`tma_sfb_down`，`tBgSFB_down[None, output_tile_idx // self.sfb_tiles_per_block, intermediate_slice, weight_expert_idx]`，`tBsSFB_down[None, phase2_prod_state.index]`，`tma_bar_ptr=phase2_pipeline.producer_get_barrier(phase2_prod_state)`。 [moe_micro_kernel.py 第 2389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2389)

<a id="args-e377a62b9805a7"></a> `MoEMicroKernel.kernel`：`tma_sfb_w13`，`tBgSFB_w13_gate_nk[None, k_tile]`，`tBsSFB_w13[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_micro_kernel.py 第 2319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2319)

<a id="args-48715812c22183"></a> `MoEMicroKernel.kernel`：`tma_sfb_w13`，`tBgSFB_w13_up_nk[None, k_tile]`，`tBsSFB_w13_up[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_micro_kernel.py 第 2355 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2355)

<a id="args-a607e7ef134454"></a> `MoEStaticKernel.kernel`：`smem_copy_A`，`csA_p[None, None, 0]`，`crA_tile[None, None, 0]`。 [moe_static_kernel.py 第 1503 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1503)

<a id="args-4831d8399ca45a"></a> `MoEStaticKernel.kernel`：`smem_copy_A`，`csA_p[None, None, k_next]`，`crA_tile[None, None, k_next]`。 [moe_static_kernel.py 第 1546 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1546)

<a id="args-28a6d8de11e5ad"></a> `MoEStaticKernel.kernel`：`smem_copy_A`，`csA_phase2[None, None, 0]`，`crA_tile[None, None, 0]`。 [moe_static_kernel.py 第 1901 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1901)

<a id="args-be161680eeff1b"></a> `MoEStaticKernel.kernel`：`smem_copy_A`，`csA_phase2[None, None, k_pre]`，`crA_tile[None, None, k_pre]`。 [moe_static_kernel.py 第 1912 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1912)

<a id="args-299a35657c0e01"></a> `MoEStaticKernel.kernel`：`smem_copy_B`，`csB_p[None, None, 0]`，`crB[None, None, 0]`。 [moe_static_kernel.py 第 1504 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1504)

<a id="args-aca7155b989d52"></a> `MoEStaticKernel.kernel`：`smem_copy_B`，`csB_p[None, None, k_next]`，`crB[None, None, k_next]`。 [moe_static_kernel.py 第 1551 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1551)

<a id="args-81d19e938229da"></a> `MoEStaticKernel.kernel`：`smem_copy_B`，`csB_phase2[None, None, 0]`，`crB[None, None, 0]`。 [moe_static_kernel.py 第 1951 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1951)

<a id="args-abbf67b16bacee"></a> `MoEStaticKernel.kernel`：`smem_copy_B`，`csB_phase2[None, None, k_next]`，`crB[None, None, k_next]`。 [moe_static_kernel.py 第 1968 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1968)

<a id="args-fde1ba4efb58fe"></a> `MoEStaticKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_cur[None, None, k_next]`，`fz_crSFA[None, None, k_next]`。 [moe_static_kernel.py 第 1562 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1562)

<a id="args-9098237954bd04"></a> `MoEStaticKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p2[None, None, 0]`，`fz_crSFA_p2[None, None, 0]`。 [moe_static_kernel.py 第 1905 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1905)

<a id="args-09c7d594cb2016"></a> `MoEStaticKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p2[None, None, k_pre]`，`fz_crSFA_p2[None, None, k_pre]`。 [moe_static_kernel.py 第 1917 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1917)

<a id="args-f3ab3425cbdbd1"></a> `MoEStaticKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p[None, None, 0]`，`fz_crSFA[None, None, 0]`。 [moe_static_kernel.py 第 1507 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1507)

<a id="args-a6eedc2b2cca5a"></a> `MoEStaticKernel.kernel`：`smem_copy_SFA`，`fz_csSFA_p[None, None, k_next]`，`fz_crSFA[None, None, k_next]`。 [moe_static_kernel.py 第 1588 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1588)

<a id="args-3fc60aedcc5dbf"></a> `MoEStaticKernel.kernel`：`smem_copy_SFB`，`f2[None, None, 0]`，`f4[None, None, 0]`。 [moe_static_kernel.py 第 1956 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1956)

<a id="args-79601ef71bdbe0"></a> `MoEStaticKernel.kernel`：`smem_copy_SFB`，`f2[None, None, k_next]`，`f4[None, None, k_next]`。 [moe_static_kernel.py 第 1975 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1975)

<a id="args-f4c6916508734c"></a> `MoEStaticKernel.kernel`：`smem_copy_SFB`，`fz_csSFB_cur[None, None, k_next]`，`fz_crSFB[None, None, k_next]`。 [moe_static_kernel.py 第 1567 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1567)

<a id="args-6714fc0998c4c5"></a> `MoEStaticKernel.kernel`：`smem_copy_SFB`，`fz_csSFB_p[None, None, 0]`，`fz_crSFB[None, None, 0]`。 [moe_static_kernel.py 第 1510 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1510)

<a id="args-be5ca0b9d80b92"></a> `MoEStaticKernel.kernel`：`smem_copy_SFB`，`fz_csSFB_p[None, None, k_next]`，`fz_crSFB[None, None, k_next]`。 [moe_static_kernel.py 第 1593 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1593)

<a id="args-9da72217c36c06"></a> `MoEStaticKernel.kernel`：`tiled_copy_r2s`，`tRS_rD_out`，`tRS_sD[None, None, None, epi_buffer]`。 [moe_static_kernel.py 第 2020 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2020)

<a id="args-4ff2e77d8af1e6"></a> `MoEStaticKernel.kernel`：`tiled_copy_r2s`，`tRS_rD_out`，`tRS_sD[None, None, None, silu_epi_buffer]`。 [moe_static_kernel.py 第 1804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1804)

<a id="args-edc8008a389e9b"></a> `MoEStaticKernel.kernel`：`tma_a`，`tAgA_mk[None, k_tile]`，`tAsA[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_static_kernel.py 第 2180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2180)

<a id="args-3356a4eed4bb38"></a> `MoEStaticKernel.kernel`：`tma_a`，`tAgA_mk[None, k_tile]`，`tAsA[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_static_kernel.py 第 2216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2216)

<a id="args-6ff33c725ebb49"></a> `MoEStaticKernel.kernel`：`tma_b_down`，`tBgB_down[None, output_tile_idx, intermediate_slice, weight_expert_idx]`，`tBsB_down[None, phase2_prod_state.index]`，`tma_bar_ptr=phase2_pipeline.producer_get_barrier(phase2_prod_state)`。 [moe_static_kernel.py 第 2253 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2253)

<a id="args-ba633e2539bbe0"></a> `MoEStaticKernel.kernel`：`tma_b_w13`，`tBgB_w13_gate_nk[None, k_tile]`，`tBsB_w13[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_static_kernel.py 第 2186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2186)

<a id="args-367c97625cf7cd"></a> `MoEStaticKernel.kernel`：`tma_b_w13`，`tBgB_w13_up_nk[None, k_tile]`，`tBsB_w13_up[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_static_kernel.py 第 2222 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2222)

<a id="args-16cab73328af6d"></a> `MoEStaticKernel.kernel`：`tma_sfa`，`tAgSFA_mk[None, k_tile]`，`tAsSFA[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_static_kernel.py 第 2192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2192)

<a id="args-349d8b79c89ac7"></a> `MoEStaticKernel.kernel`：`tma_sfa`，`tAgSFA_mk[None, k_tile]`，`tAsSFA[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_static_kernel.py 第 2228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2228)

<a id="args-07fd259c76d708"></a> `MoEStaticKernel.kernel`：`tma_sfb_down`，`tBgSFB_down[None, output_tile_idx // self.sfb_tiles_per_block, intermediate_slice, weight_expert_idx]`，`tBsSFB_down[None, phase2_prod_state.index]`，`tma_bar_ptr=phase2_pipeline.producer_get_barrier(phase2_prod_state)`。 [moe_static_kernel.py 第 2268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2268)

<a id="args-cef196a29fead1"></a> `MoEStaticKernel.kernel`：`tma_sfb_w13`，`tBgSFB_w13_gate_nk[None, k_tile]`，`tBsSFB_w13[None, prod_state.index]`，`tma_bar_ptr=ml_pipeline.producer_get_barrier(prod_state)`。 [moe_static_kernel.py 第 2198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2198)

<a id="args-96ac884a285d27"></a> `MoEStaticKernel.kernel`：`tma_sfb_w13`，`tBgSFB_w13_up_nk[None, k_tile]`，`tBsSFB_w13_up[None, up_prod_state.index]`，`tma_bar_ptr=up_pipeline.producer_get_barrier(up_prod_state)`。 [moe_static_kernel.py 第 2234 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2234)

<a id="args-baedc44962bba9"></a> `NVFP4QuantizeTMAKernel.kernel`：`tma_atom`，`tAgA[None, row_tile_idx, col_chunk, 0]`，`tAsA[None, producer_state.index]`，`tma_bar_ptr=load_pipeline.producer_get_barrier(producer_state)`。 [nvfp4_quantize.py 第 1162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1162)

<a id="args-4b65cd0c478516"></a> `PackGQA.load_Q`：`gmem_thr_copy`，`mQ_cur_copy[None, ki]`，`tQsQ[None, m, k]`，`pred=tQpQ[None, m, k] if cutlass.const_expr(self.check_hdim_oob) else None`。 [pack_gqa.py 第 179 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L179)

<a id="args-40ee31d30f2300"></a> `PackGQA.store_O`：`gmem_thr_copy`，`tOrO[None, m, k]`，`mO_cur_copy[None, ki]`，`pred=tOpO[None, m, k] if cutlass.const_expr(self.check_hdim_oob) else None`。 [pack_gqa.py 第 258 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L258)

<a id="args-23bb5a6df03272"></a> `PagedKVManager._copy_row_async`：`self.gmem_tiled_copy_KV`，`mX_paged_cur_copy_ki`，`tXsX_k`，`pred=should_load`。 [paged_kv.py 第 202 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L202)

<a id="args-a4e858aa594657"></a> `PagedKVManager.load_KV`：`self.gmem_tiled_copy_KV`，`mX_paged_cur_copy_ki`，`tXsX_k`，`pred=should_load`。 [paged_kv.py 第 229 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L229)

<a id="args-9e5fdc79826628"></a> `PersistentDenseGemmKernel.epilogue`：`simt_atom`，`tTR_rC`，`tTR_gC[None, None, None, subtile_idx]`。 [dense_gemm_persistent_prefetch.py 第 1334 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1334)

<a id="args-8756e26fa6ea3b"></a> `PersistentDenseGemmKernel.epilogue`：`tiled_copy_t2r`，`tTR_tAcc_mn`，`tTR_rAcc`。 [dense_gemm_persistent_prefetch.py 第 1322 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1322)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
