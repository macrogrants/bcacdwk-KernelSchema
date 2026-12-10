# cpasync.create_tma_multicast_mask · 调用时的参数与作用域

按 CTA 坐标和集群布局构造多播目标位图。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-66f56a7605461c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cluster_layout_sfb_vmnk`，`block_in_cluster_coord_sfb_vmnk`，`mcast_mode=1`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1343)

<a id="args-c62512570e60b1"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=1`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1340 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1340)

<a id="args-a3e91b905a3f1e"></a> `DenseGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=1`。 [dense_gemm.py 第 615 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L615)

<a id="args-0145595acfc5d0"></a> `DenseGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=2`。 [dense_gemm.py 第 612 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L612)

<a id="args-6519f580bfd77a"></a> `FlashAttentionBackwardSm100.load`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=1`。 [flash_bwd_sm100.py 第 1744 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1744)

<a id="args-49e23789a1e8db"></a> `GemmSm100.kernel`：`cluster_layout_sfb_vmnk`，`block_in_cluster_coord_sfb_vmnk`，`mcast_mode=1`。 [gemm_sm100.py 第 1069 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1069)

<a id="args-344289a3946a69"></a> `GemmSm100.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=1`。 [gemm_sm100.py 第 1062 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1062)

<a id="args-da1213b68e2a7e"></a> `GemmSm100.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=2`。 [gemm_sm100.py 第 1059 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1059)

<a id="args-c5ff235a6ed8f9"></a> `PersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=1`。 [dense_gemm_persistent.py 第 686 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L686)

<a id="args-dada294647bd3a"></a> `PersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=2`。 [dense_gemm_persistent.py 第 683 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L683)

<a id="args-810d4c5e82100f"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`cluster_layout_sfb_vmnk`，`block_in_cluster_coord_sfb_vmnk`，`mcast_mode=1`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1211)

<a id="args-d951b52416a67b"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=1`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1205)

<a id="args-b0211730d273c1"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=2`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1202)

<a id="args-5ab87abd39abc7"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_sfb_vmnk`，`block_in_cluster_coord_sfb_vmnk`，`mcast_mode=1`。 [dense_blockscaled_gemm_sm100.py 第 753 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L753)

<a id="args-3758f6ff8fe4e7"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=1`。 [dense_blockscaled_gemm_sm100.py 第 747 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L747)

<a id="args-73d7c435d2a42e"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=2`。 [dense_blockscaled_gemm_sm100.py 第 744 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L744)

<a id="args-087e5d5a0d2afe"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_sfb_vmnk`，`block_in_cluster_coord_sfb_vmnk`，`mcast_mode=1`。 [dense_blockscaled_gemm_sm103.py 第 754 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L754)

<a id="args-c00bf976df40a8"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=1`。 [dense_blockscaled_gemm_sm103.py 第 748 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L748)

<a id="args-097dd67572e12d"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=2`。 [dense_blockscaled_gemm_sm103.py 第 745 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L745)

<a id="args-725319604d1630"></a> `dKGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=1`。 [flash_bwd_mla_dk_sm100.py 第 578 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L578)

<a id="args-f89d57a16efbcf"></a> `dKGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=2`。 [flash_bwd_mla_dk_sm100.py 第 575 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L575)

<a id="args-6460436a0011a0"></a> `dQdQvGemmKernel.kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=2`。 [flash_bwd_mla_dq_dqv_sm100.py 第 609 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L609)

<a id="args-d39a4c1ca2c900"></a> `kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=1`。 [dense_gemm_3.py 第 290 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L290)

<a id="args-86c79ef0d1301b"></a> `kernel`：`cluster_layout_vmnk`，`block_in_cluster_coord_vmnk`，`mcast_mode=2`。 [dense_gemm_3.py 第 287 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L287)

[返回cpasync.create_tma_multicast_mask 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
