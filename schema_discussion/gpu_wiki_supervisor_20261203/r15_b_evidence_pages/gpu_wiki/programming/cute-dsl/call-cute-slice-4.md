# cute.slice_ · 调用时的参数与作用域（4）

固定给定 mode 的坐标获得较低秩的视图。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a80f60fb992f8c"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`self.mma_tiler`，`(None, 0, None)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1220 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1220)

<a id="args-705d19ec792d92"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`self.mma_tiler`，`(None, None, 0)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1352 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1352)

<a id="args-87e22ea4f61380"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`self.mma_tiler_sfb`，`(0, None, None)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1235)

<a id="args-372850edf92d82"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`sfa_smem_layout_staged`，`(None, None, None, 0)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1643 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1643)

<a id="args-4d8303be5fd6d7"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`sfb_smem_layout_staged`，`(None, None, None, 0)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1658 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1658)

<a id="args-20b2c8fdd7c0da"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`self.a_smem_layout_staged`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm100.py 第 403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L403)

<a id="args-f33258cf7557cc"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`self.b_smem_layout_staged`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm100.py 第 417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L417)

<a id="args-333bebaa30a3ff"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`self.c_smem_layout_staged`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm100.py 第 490 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L490)

<a id="args-e813860cbae8b8"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`self.sfa_smem_layout_staged`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm100.py 第 431 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L431)

<a id="args-c6f3c42dc52eca"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`self.sfb_smem_layout_staged`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm100.py 第 448 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L448)

<a id="args-3ada4138d36145"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_grid`：`cta_tile_shape_mnk`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm100.py 第 1853 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1853)

<a id="args-69e6a0bc394f85"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_sfb_vmnk`，`(0, None, 0, 0)`。 [dense_blockscaled_gemm_sm100.py 第 846 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L846)

<a id="args-4622e760e1291a"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, 0, None, 0)`。 [dense_blockscaled_gemm_sm100.py 第 805 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L805)

<a id="args-bead7f6298cda9"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [dense_blockscaled_gemm_sm100.py 第 818 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L818)

<a id="args-0e75dd80959a29"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`self.mma_tiler`，`(0, None, None)`。 [dense_blockscaled_gemm_sm100.py 第 766 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L766)

<a id="args-e802d8f436804d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`self.mma_tiler`，`(None, 0, None)`。 [dense_blockscaled_gemm_sm100.py 第 762 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L762)

<a id="args-c3df783bf43cc3"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`self.mma_tiler`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm100.py 第 780 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L780)

<a id="args-8731b91648bf3c"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`self.mma_tiler_sfb`，`(0, None, None)`。 [dense_blockscaled_gemm_sm100.py 第 775 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L775)

<a id="args-9f4e94610e72a9"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`sfa_smem_layout_staged`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm100.py 第 1103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1103)

<a id="args-c623a9dca24216"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`sfb_smem_layout_staged`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm100.py 第 1117 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1117)

<a id="args-8455ec592682f8"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`self.a_smem_layout_staged_tma`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm103.py 第 473 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L473)

<a id="args-566aee73b2ed2b"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`self.b_smem_layout_staged_tma`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm103.py 第 477 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L477)

<a id="args-9ab9698d8399b0"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`self.c_smem_layout_staged`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm103.py 第 463 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L463)

<a id="args-d811f34fb8d530"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`self.sfa_smem_layout_staged`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm103.py 第 429 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L429)

<a id="args-1c3b1fdf0462e0"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`self.sfb_smem_layout_staged`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm103.py 第 446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L446)

<a id="args-51fb57f897a8a6"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_grid`：`cta_tile_shape_mnk`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm103.py 第 2159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2159)

<a id="args-0f9ff5aa29c6d6"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`(self.mma_tiler[0], self.mma_tiler[1], 384)`，`(0, None, None)`。 [dense_blockscaled_gemm_sm103.py 第 770 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L770)

<a id="args-50ba359a0412bd"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`(self.mma_tiler[0], self.mma_tiler[1], 384)`，`(None, 0, None)`。 [dense_blockscaled_gemm_sm103.py 第 764 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L764)

<a id="args-77a86b41e62816"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_sfb_vmnk`，`(0, None, 0, 0)`。 [dense_blockscaled_gemm_sm103.py 第 879 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L879)

<a id="args-3143c6290f6a08"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, 0, None, 0)`。 [dense_blockscaled_gemm_sm103.py 第 844 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L844)

<a id="args-4d705e9785e08c"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [dense_blockscaled_gemm_sm103.py 第 856 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L856)

<a id="args-df668131145f7b"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`self.mma_sf_tiler`，`(0, None, None)`。 [dense_blockscaled_gemm_sm103.py 第 780 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L780)

<a id="args-84b3d347d0691f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`self.mma_sf_tiler`，`(None, 0, None)`。 [dense_blockscaled_gemm_sm103.py 第 775 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L775)

<a id="args-77bacc09aad7d8"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`self.mma_tiler`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm103.py 第 784 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L784)

<a id="args-310beddc2aa11d"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sfa_smem_layout_staged`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm103.py 第 1119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1119)

<a id="args-5a0beca0e153dc"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sfb_smem_layout_staged`，`(None, None, None, 0)`。 [dense_blockscaled_gemm_sm103.py 第 1157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1157)

<a id="args-8d66bef2549a9d"></a> `_FullyFusedDeltaRuleSm120.__call__`：`k_storage_layout_ds`，`(None, None, 0)`。 [delta_rule_sm120.py 第 1508 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1508)

<a id="args-3722ead34872ed"></a> `_FullyFusedDeltaRuleSm120.__call__`：`o_storage_layout`，`(None, None, 0)`。 [delta_rule_sm120.py 第 1519 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1519)

<a id="args-8f54e2636d330e"></a> `_FullyFusedDeltaRuleSm120.__call__`：`q_storage_layout`，`(None, None, 0)`。 [delta_rule_sm120.py 第 1489 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1489)

<a id="args-553bb3a809a706"></a> `_FullyFusedDeltaRuleSm120.__call__`：`v_storage_layout_ds`，`(None, None, 0)`。 [delta_rule_sm120.py 第 1509 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1509)

<a id="args-953dd5de910972"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`tile_shape_o1`，`(0, None, None)`。 [delta_rule_sm120.py 第 860 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L860)

<a id="args-2e02992ea22c48"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`tile_shape_sk`，`(0, None, None)`。 [delta_rule_sm120.py 第 831 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L831)

<a id="args-8d921584699dd5"></a> `_FullyFusedDeltaRuleSm90.__call__`：`k_storage_layout_ds`，`(None, None, 0)`。 [delta_rule_sm90.py 第 1789 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1789)

<a id="args-9cff9d832b6356"></a> `_FullyFusedDeltaRuleSm90.__call__`：`o_storage_layout`，`(None, None, 0)`。 [delta_rule_sm90.py 第 1800 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1800)

<a id="args-8cf25c150d3b1e"></a> `_FullyFusedDeltaRuleSm90.__call__`：`q_storage_layout`，`(None, None, 0)`。 [delta_rule_sm90.py 第 1770 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1770)

<a id="args-a79f797a55f75f"></a> `_FullyFusedDeltaRuleSm90.__call__`：`v_storage_layout_ds`，`(None, None, 0)`。 [delta_rule_sm90.py 第 1790 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1790)

<a id="args-5ac793fbe26e82"></a> `_sm100_dense_tma_layout_and_cta_v_map`：`smem_layout`，`(None, None, None, 0)`。 [tma.py 第 247 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L247)

<a id="args-f781843a856e60"></a> `dKGemmKernel.__call__`：`self.Q_smem_layout_staged`，`(None, None, None, 0)`。 [flash_bwd_mla_dk_sm100.py 第 296 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L296)

<a id="args-4a655b5d930cb4"></a> `dKGemmKernel.__call__`：`self.dS_smem_layout_staged`，`(None, None, None, 0)`。 [flash_bwd_mla_dk_sm100.py 第 282 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L282)

<a id="args-e6b15a0cc0e6c3"></a> `dKGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, 0, None, 0)`。 [flash_bwd_mla_dk_sm100.py 第 630 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L630)

<a id="args-a7adeade2f9ecd"></a> `dKGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [flash_bwd_mla_dk_sm100.py 第 641 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L641)

<a id="args-534f917c088ba4"></a> `dKGemmKernel.kernel`：`self.mma_tiler_dK`，`(0, None, 0)`。 [flash_bwd_mla_dk_sm100.py 第 601 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L601)

<a id="args-1b6358e00d0795"></a> `dKGemmKernel.kernel`：`self.mma_tiler_dK`，`(0, None, None)`。 [flash_bwd_mla_dk_sm100.py 第 594 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L594)

<a id="args-3da7b66289f6f8"></a> `dKGemmKernel.kernel`：`self.mma_tiler_dK`，`(None, 0, 0)`。 [flash_bwd_mla_dk_sm100.py 第 590 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L590)

<a id="args-0cab90d09d2d23"></a> `dKGemmKernel.kernel`：`self.mma_tiler_dK`，`(None, 0, None)`。 [flash_bwd_mla_dk_sm100.py 第 587 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L587)

<a id="args-c6158da4a2c471"></a> `dKGemmKernel.kernel`：`self.mma_tiler_dK`，`(None, None, 0)`。 [flash_bwd_mla_dk_sm100.py 第 619 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L619)

<a id="args-3e2bcfa062d1ce"></a> `dQdQvGemmKernel.__call__`：`sdS_layout`，`(None, None, None, 0)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 305 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L305)

<a id="args-bc154889105afe"></a> `dQdQvGemmKernel._compute_grid`：`cta_tile_shape_mnk`，`(None, None, 0)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1283 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1283)

<a id="args-a9e9dc684f9ea6"></a> `dQdQvGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, 0, None, 0)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 645 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L645)

<a id="args-d512a7f2014c53"></a> `dQdQvGemmKernel.kernel`：`self.mma_tiler_dQ`，`(None, None, 0)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 623 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L623)

<a id="args-6ab833f00edf3d"></a> `dQdQvGemmKernel.kernel`：`self.mma_tiler_dQv`，`(None, 0, None)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 618 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L618)

<a id="args-bd5d9576d8e69b"></a> `dQdQvGemmKernel.kernel`：`self.mma_tiler_dQv`，`(None, None, 0)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 626 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L626)

<a id="args-26814959cf55c6"></a> `gather_m_get_copy_fn`：`tAsA`，`(None, None, 0, None)`。 [copy_utils.py 第 1220 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1220)

<a id="args-82fd889684efbe"></a> `gdn_verify_kernel_mtp`：`r_h`，`(0, None)`。 [gdn_decode_mtp.py 第 478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L478)

<a id="args-89012ad3a046a2"></a> `gdn_verify_kernel_mtp`：`r_h`，`(1, None)`。 [gdn_decode_mtp.py 第 479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L479)

[返回cute.slice_ 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
