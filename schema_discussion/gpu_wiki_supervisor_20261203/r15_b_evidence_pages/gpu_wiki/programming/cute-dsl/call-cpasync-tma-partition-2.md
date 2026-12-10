# cpasync.tma_partition · 调用时的参数与作用域（2）

按 TMA atom 及参与 CTA 取得 shared/global 两侧对应分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-2097c6a3bb797f"></a> `MLALoaderRole._setup_tma_partitions`：TMA 或 CTA 坐标为 `qk_params.tma_atom_q_latent`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(qk_params.sQ, 0, 3)`，`cute.group_modes(tSgQL, 0, 3)`。 [mla_loader.py 第 284 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L284)

<a id="args-c45e47b6c83dc8"></a> `MLALoaderRole._setup_tma_partitions`：TMA 或 CTA 坐标为 `qk_params.tma_atom_q_rope`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(qk_params.sQ_rope, 0, 3)`，`cute.group_modes(tSgQR, 0, 3)`。 [mla_loader.py 第 292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L292)

<a id="args-7543a09c0b2813"></a> `MLALoaderRole._setup_tma_partitions`：TMA 或 CTA 坐标为 `v_params.tma_atom_c_latent_transpose`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`v_params.sVC`，`tOgCLT`。 [mla_loader.py 第 336 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L336)

<a id="args-0d32098b23b916"></a> `MoEDynamicKernel.kernel`：TMA 或 CTA 坐标为 `tma_a`，CTA 布局或分片为 `a_cta_crd`，其余操作数为 `a_cta_layout`，`cute.group_modes(sA, 0, 2)`，`cute.group_modes(gA, 0, 2)`。 [moe_dynamic_kernel.py 第 1538 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1538)

<a id="args-17cea93896dc51"></a> `MoEDynamicKernel.kernel`：TMA 或 CTA 坐标为 `tma_b_down`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 2)`，`cute.group_modes(gB_down, 0, 2)`。 [moe_dynamic_kernel.py 第 1600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1600)

<a id="args-319a09d025e21a"></a> `MoEDynamicKernel.kernel`：TMA 或 CTA 坐标为 `tma_b_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 2)`，`cute.group_modes(gB_w13_tiled, 0, 2)`。 [moe_dynamic_kernel.py 第 1556 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1556)

<a id="args-e3f1735408e6bd"></a> `MoEDynamicKernel.kernel`：TMA 或 CTA 坐标为 `tma_b_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB_up, 0, 2)`，`cute.group_modes(gB_w13_tiled, 0, 2)`。 [moe_dynamic_kernel.py 第 1563 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1563)

<a id="args-9ea87cac581ec3"></a> `MoEDynamicKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfa`，CTA 布局或分片为 `a_cta_crd`，其余操作数为 `a_cta_layout`，`cute.group_modes(sSFA, 0, 2)`，`cute.group_modes(gSFA, 0, 2)`。 [moe_dynamic_kernel.py 第 1545 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1545)

<a id="args-f6a1fa4855e0b8"></a> `MoEDynamicKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfb_down`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sSFB, 0, 2)`，`cute.group_modes(gSFB_down, 0, 2)`。 [moe_dynamic_kernel.py 第 1607 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1607)

<a id="args-e8bce5f95b10c3"></a> `MoEDynamicKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfb_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sSFB, 0, 2)`，`cute.group_modes(gSFB_w13_tiled, 0, 2)`。 [moe_dynamic_kernel.py 第 1570 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1570)

<a id="args-6b29a48a9b2ab9"></a> `MoEDynamicKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfb_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sSFB_up, 0, 2)`，`cute.group_modes(gSFB_w13_tiled, 0, 2)`。 [moe_dynamic_kernel.py 第 1577 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1577)

<a id="args-391bd578fb2c6f"></a> `MoEMicroKernel.kernel`：TMA 或 CTA 坐标为 `tma_a`，CTA 布局或分片为 `a_cta_crd`，其余操作数为 `a_cta_layout`，`cute.group_modes(sA, 0, 2)`，`cute.group_modes(gA, 0, 2)`。 [moe_micro_kernel.py 第 1185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1185)

<a id="args-eb48c56b3b5ba8"></a> `MoEMicroKernel.kernel`：TMA 或 CTA 坐标为 `tma_b_down`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 2)`，`cute.group_modes(gB_down, 0, 2)`。 [moe_micro_kernel.py 第 1245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1245)

<a id="args-f05be573c2e11d"></a> `MoEMicroKernel.kernel`：TMA 或 CTA 坐标为 `tma_b_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 2)`，`cute.group_modes(gB_w13_tiled, 0, 2)`。 [moe_micro_kernel.py 第 1203 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1203)

<a id="args-cf184d04d3d540"></a> `MoEMicroKernel.kernel`：TMA 或 CTA 坐标为 `tma_b_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB_up, 0, 2)`，`cute.group_modes(gB_w13_tiled, 0, 2)`。 [moe_micro_kernel.py 第 1210 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1210)

<a id="args-d98a07d160c9ef"></a> `MoEMicroKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfa`，CTA 布局或分片为 `a_cta_crd`，其余操作数为 `a_cta_layout`，`cute.group_modes(sSFA, 0, 2)`，`cute.group_modes(gSFA, 0, 2)`。 [moe_micro_kernel.py 第 1192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1192)

<a id="args-bda1909e8f6722"></a> `MoEMicroKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfb_down`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sSFB, 0, 2)`，`cute.group_modes(gSFB_down, 0, 2)`。 [moe_micro_kernel.py 第 1252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1252)

<a id="args-6ada16b8076f8b"></a> `MoEMicroKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfb_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sSFB, 0, 2)`，`cute.group_modes(gSFB_w13_tiled, 0, 2)`。 [moe_micro_kernel.py 第 1217 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1217)

<a id="args-1fc2223e9b373c"></a> `MoEMicroKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfb_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sSFB_up, 0, 2)`，`cute.group_modes(gSFB_w13_tiled, 0, 2)`。 [moe_micro_kernel.py 第 1224 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1224)

<a id="args-643b43792e8547"></a> `MoEStaticKernel.kernel`：TMA 或 CTA 坐标为 `tma_a`，CTA 布局或分片为 `a_cta_crd`，其余操作数为 `a_cta_layout`，`cute.group_modes(sA, 0, 2)`，`cute.group_modes(gA, 0, 2)`。 [moe_static_kernel.py 第 1134 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1134)

<a id="args-f82a61d387dcd7"></a> `MoEStaticKernel.kernel`：TMA 或 CTA 坐标为 `tma_b_down`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 2)`，`cute.group_modes(gB_down, 0, 2)`。 [moe_static_kernel.py 第 1194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1194)

<a id="args-22da073836ce53"></a> `MoEStaticKernel.kernel`：TMA 或 CTA 坐标为 `tma_b_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 2)`，`cute.group_modes(gB_w13_tiled, 0, 2)`。 [moe_static_kernel.py 第 1152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1152)

<a id="args-4c467756b95021"></a> `MoEStaticKernel.kernel`：TMA 或 CTA 坐标为 `tma_b_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB_up, 0, 2)`，`cute.group_modes(gB_w13_tiled, 0, 2)`。 [moe_static_kernel.py 第 1159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1159)

<a id="args-1f5a25f79b11d9"></a> `MoEStaticKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfa`，CTA 布局或分片为 `a_cta_crd`，其余操作数为 `a_cta_layout`，`cute.group_modes(sSFA, 0, 2)`，`cute.group_modes(gSFA, 0, 2)`。 [moe_static_kernel.py 第 1141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1141)

<a id="args-3174db8fa02653"></a> `MoEStaticKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfb_down`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sSFB, 0, 2)`，`cute.group_modes(gSFB_down, 0, 2)`。 [moe_static_kernel.py 第 1201 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1201)

<a id="args-ee2308aa4c614f"></a> `MoEStaticKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfb_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sSFB, 0, 2)`，`cute.group_modes(gSFB_w13_tiled, 0, 2)`。 [moe_static_kernel.py 第 1166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1166)

<a id="args-dea57e03a3e812"></a> `MoEStaticKernel.kernel`：TMA 或 CTA 坐标为 `tma_sfb_w13`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sSFB_up, 0, 2)`，`cute.group_modes(gSFB_w13_tiled, 0, 2)`。 [moe_static_kernel.py 第 1173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1173)

<a id="args-ab387f81c76150"></a> `NVFP4QuantizeTMAKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sData_staged, 0, 3)`，`cute.group_modes(gSrc_tiled, 0, 3)`。 [nvfp4_quantize.py 第 1135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1135)

<a id="args-4b7dbb8a7e6e6f"></a> `PersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_for_tma_partition`，`gC_for_tma_partition`。 [gemm_allreduce_two_shot.py 第 1657 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1657)

<a id="args-06c4b1bc8068da"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sC, 0, 2)`，`cute.group_modes(tCgC_epi, 0, 2)`。 [dense_gemm_persistent_prefetch.py 第 1132 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1132)

<a id="args-fab05c2ccfa140"></a> `PersistentDenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_a`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `a_cta_layout`，`cute.group_modes(sA, 0, 3)`，`cute.group_modes(tCgA, 0, 3)`。 [dense_gemm_persistent.py 第 727 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L727)

<a id="args-0c4cdf8e9cebeb"></a> `PersistentDenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_b`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 3)`，`cute.group_modes(tCgB, 0, 3)`。 [dense_gemm_persistent.py 第 740 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L740)

<a id="args-02c625843e884c"></a> `RMSNormBackward.kernel`：TMA 或 CTA 坐标为 `tma_atom_X`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sX, 0, 2)`，`cute.group_modes(gX_tma, 0, 2)`。 [rmsnorm.py 第 850 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L850)

<a id="args-6eb11832021a7c"></a> `RMSNormBackward.kernel`：TMA 或 CTA 坐标为 `tma_atom_dO`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sdO, 0, 2)`，`cute.group_modes(gdO_tma, 0, 2)`。 [rmsnorm.py 第 857 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L857)

<a id="args-63899f8608dbdf"></a> `SSDKernel.epilog_tma_partition_y`：TMA 或 CTA 坐标为 `tma_atom_y`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(smem_y, 0, 2)`，`cute.group_modes(gY_epi, 0, 2)`。 [ssd_kernel.py 第 4263 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4263)

<a id="args-b17b51394d6adb"></a> `SSDKernel.tma_partition_for_mma_a_operand`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `c_cta_layout`，`cute.group_modes(smem_c, 0, 3)`，`cute.group_modes(tCgC, 0, 3)`。 [ssd_kernel.py 第 3695 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3695)

<a id="args-6b9cbda62fb758"></a> `SSDKernel.tma_partition_for_mma_b_operand`：TMA 或 CTA 坐标为 `tma_atom_x`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `x_cta_layout`，`cute.group_modes(smem_x, 0, 3)`，`cute.group_modes(tCgX, 0, 3)`。 [ssd_kernel.py 第 3656 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3656)

<a id="args-42d85d44d2740b"></a> `SSDKernel.tma_partition_with_shape`：TMA 或 CTA 坐标为 `tma_atom_delta`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(smem_delta, 0, cute.rank(shape))`，`cute.group_modes(gDelta, 0, cute.rank(shape))`。 [ssd_kernel.py 第 3717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3717)

<a id="args-2829a2c5860007"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_a`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `a_cta_layout`，`cute.group_modes(sA, 0, 3)`，`cute.group_modes(tCgA, 0, 3)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1264 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1264)

<a id="args-c3779e42450a60"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_b`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 3)`，`cute.group_modes(tCgB, 0, 3)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1277 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1277)

<a id="args-f5e7990a4df2ba"></a> `Sm100BlockScaledPersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_for_tma_partition`，`gC_for_tma_partition`。 [dense_blockscaled_gemm_sm100.py 第 1710 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1710)

<a id="args-b4f1768123746b"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_a`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `a_cta_layout`，`cute.group_modes(sA, 0, 3)`，`cute.group_modes(tCgA, 0, 3)`。 [dense_blockscaled_gemm_sm100.py 第 809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L809)

<a id="args-4e4dcca391c373"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_b`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 3)`，`cute.group_modes(tCgB, 0, 3)`。 [dense_blockscaled_gemm_sm100.py 第 822 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L822)

<a id="args-34185ac6d938ce"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_a`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `a_cta_layout`，`cute.group_modes(sA, 0, 3)`，`cute.group_modes(tCgA, 0, 1)`。 [dense_blockscaled_gemm_sm103.py 第 847 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L847)

<a id="args-26bc551e152f08"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_b`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 3)`，`cute.group_modes(tCgB, 0, 1)`。 [dense_blockscaled_gemm_sm103.py 第 858 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L858)

<a id="args-24d41ae1232335"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：TMA 或 CTA 坐标为 `tma_atom_k`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sK, 0, 2)`，`cute.group_modes(gK, 0, 2)`。 [delta_rule_sm120.py 第 498 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L498)

<a id="args-4f5066f064d982"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：TMA 或 CTA 坐标为 `tma_atom_q`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sQ, 0, 2)`，`cute.group_modes(gQ, 0, 2)`。 [delta_rule_sm120.py 第 523 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L523)

<a id="args-aa6894ba866912"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：TMA 或 CTA 坐标为 `tma_atom_v`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sV, 0, 2)`，`cute.group_modes(gV, 0, 2)`。 [delta_rule_sm120.py 第 548 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L548)

<a id="args-a2d5314076627a"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：TMA 或 CTA 坐标为 `tma_atom_k`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sK, 0, 2)`，`cute.group_modes(gK, 0, 2)`。 [delta_rule_sm90.py 第 487 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L487)

<a id="args-09a1dcf264f514"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：TMA 或 CTA 坐标为 `tma_atom_q`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sQ, 0, 2)`，`cute.group_modes(gQ, 0, 2)`。 [delta_rule_sm90.py 第 512 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L512)

<a id="args-cf2fa1fe69d87e"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：TMA 或 CTA 坐标为 `tma_atom_v`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sV, 0, 2)`，`cute.group_modes(gV, 0, 2)`。 [delta_rule_sm90.py 第 537 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L537)

<a id="args-103d379b13bf5a"></a> `dKGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_Q`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `b_cta_layout`，`cute.group_modes(sQ, 0, 3)`，`cute.group_modes(tCgQ, 0, 3)`。 [flash_bwd_mla_dk_sm100.py 第 643 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L643)

<a id="args-f387fb148913da"></a> `dKGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_dS`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `a_cta_layout`，`cute.group_modes(sdS, 0, 3)`，`cute.group_modes(tCgdS, 0, 3)`。 [flash_bwd_mla_dk_sm100.py 第 633 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L633)

<a id="args-43f83e6eced518"></a> `dQdQvGemmKernel.epilogue_gmem_copy_and_partition`：TMA 或 CTA 坐标为 `tma_atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_for_tma_partition`，`gC_for_tma_partition`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1257 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1257)

<a id="args-4d1aea9493f7ba"></a> `dQdQvGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_dS`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `dS_cta_layout`，`cute.group_modes(sdS, 0, 3)`，`cute.group_modes(tdQvgdS, 0, 3)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 648 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L648)

<a id="args-b9187544d59fee"></a> `kernel`：TMA 或 CTA 坐标为 `tma_atom`，CTA 布局或分片为 `Int32(0)`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(s, 0, 1)`，`cute.group_modes(cute.local_tile(tma_tensor, (TILE,), (None,)), 0, 1)`。 [racecheck_repro_1d_tensor.py 第 37 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L37)

<a id="args-c76331e45e8207"></a> `kernel`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sC, 0, 2)`，`cute.group_modes(tCgC_epi, 0, 2)`。 [dense_gemm_5.py 第 352 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L352)

<a id="args-48ff631c73cc0b"></a> `kernel`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sC, 0, 2)`，`cute.group_modes(tEPIgC, 0, 2)`。 [dense_gemm_7min.py 第 361 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L361)

<a id="args-682a046750d46d"></a> `tma_get_copy_fn`：TMA 或 CTA 坐标为 `atom`，CTA 布局或分片为 `cta_coord`，其余操作数为 `cta_layout`，`cute.group_modes(smem_tensor, 0, group_rank_smem)`，`cute.group_modes(gmem_tensor, 0, group_rank_gmem)`。 [copy_utils.py 第 342 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L342)

<a id="args-fce5126ae69d23"></a> `tma_get_copy_fn`：TMA 或 CTA 坐标为 `atom`，CTA 布局或分片为 `cta_coord`，其余操作数为 `cta_layout`，`cute.group_modes(smem_tensor, 0, group_rank_smem)`，`cute.group_modes(gmem_tensor, 0, group_rank_gmem)`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 1001 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1001)

[返回cpasync.tma_partition 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
