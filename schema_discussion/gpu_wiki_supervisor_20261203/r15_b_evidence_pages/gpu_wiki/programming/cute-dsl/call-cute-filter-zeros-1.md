# cute.filter_zeros · 调用时的参数与作用域（1）

去除零 stride 维所造成的重复覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7d463b54348009"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tBgSFB`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1430 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1430)

<a id="args-bd3b1607af85ea"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tBsSFB`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1429 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1429)

<a id="args-8308612004fe3e"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tCgSFC_mnl`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2456 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2456)

<a id="args-67c8c7d692a419"></a> `BlockScaledContiguousGatherGroupedGemmKernel.mainloop_s2t_copy_and_partition`：`sSF`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1114 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1114)

<a id="args-44e43b5e1f0188"></a> `BlockScaledContiguousGatherGroupedGemmKernel.mainloop_s2t_copy_and_partition`：`tSF`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1116)

<a id="args-82a5258de967cb"></a> `ColVecReduce.end_loop`：`tDrReduce_cur`。 [epi_ops.py 第 921 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L921)

<a id="args-11fae8be22773c"></a> `DenseGemmKernel._compute_stages`：`sfa_smem_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2195)

<a id="args-2a819f498d7002"></a> `DenseGemmKernel._compute_stages`：`sfb_smem_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2196)

<a id="args-a0e806a8f9933e"></a> `DenseGemmKernel.kernel`：`cute.slice_(tAcSFA_cpasync_mkl, (None, None, None, cpasync_sfa_tile_coord_m, k_tile_global, tile_coord_mnl[2]))`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1978 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1978)

<a id="args-4b215eab40ef95"></a> `DenseGemmKernel.kernel`：`cute.slice_(tBcSFB_cpasync_nkl, (None, None, None, cpasync_sfb_tile_coord_n, k_tile_global, tile_coord_mnl[2]))`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2008 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2008)

<a id="args-3e1957a26557e8"></a> `DenseGemmKernel.kernel`：`tAgSFA`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1029 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1029)

<a id="args-e190a68bfde0fb"></a> `DenseGemmKernel.kernel`：`tAgSFA_cpasync_mkl[None, None, None, cpasync_sfa_tile_coord_m, k_tile_global, tile_coord_mnl[2]]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1961 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1961)

<a id="args-aed2425fdd68d2"></a> `DenseGemmKernel.kernel`：`tAsSFA`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1028 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1028)

<a id="args-32b9c11d3a4249"></a> `DenseGemmKernel.kernel`：`tAsSFA_cpasync[None, None, None, mainloop_producer_state.index]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1973 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1973)

<a id="args-354ae56fe2606e"></a> `DenseGemmKernel.kernel`：`tBgSFB`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1041 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1041)

<a id="args-7cf0ca25e424d7"></a> `DenseGemmKernel.kernel`：`tBgSFB_cpasync_nkl[None, None, None, cpasync_sfb_tile_coord_n, k_tile_global, tile_coord_mnl[2]]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1991 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1991)

<a id="args-be6c01c8420a44"></a> `DenseGemmKernel.kernel`：`tBsSFB`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1040 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1040)

<a id="args-b990bf916e7a47"></a> `DenseGemmKernel.kernel`：`tBsSFB_cpasync[None, None, None, mainloop_producer_state.index]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2003 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2003)

<a id="args-a61b4784858cdc"></a> `DenseGemmKernel.kernel`：`tCrSFA_tile_copy_view`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1355 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1355)

<a id="args-1d5971bea0a706"></a> `DenseGemmKernel.kernel`：`tCrSFB_tile_copy_view`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1356 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1356)

<a id="args-9dd152cf6ea99e"></a> `DenseGemmKernel.kernel`：`tCsSFA_p`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1353)

<a id="args-03e4d31e620586"></a> `DenseGemmKernel.kernel`：`tCsSFB_p`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1354 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1354)

<a id="args-332f38c9ee0991"></a> `MoEDynamicKernel.kernel`：`crSFA`。 [moe_dynamic_kernel.py 第 1890 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1890)

<a id="args-33fd60d2d4499a"></a> `MoEDynamicKernel.kernel`：`crSFB`。 [moe_dynamic_kernel.py 第 1891 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1891)

<a id="args-62d37e373d1f85"></a> `MoEDynamicKernel.kernel`：`csSFA[None, None, None, cons_state.index]`。 [moe_dynamic_kernel.py 第 1959 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1959)

<a id="args-f67238d3904941"></a> `MoEDynamicKernel.kernel`：`csSFA_p`。 [moe_dynamic_kernel.py 第 1902 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1902)

<a id="args-865da43590e506"></a> `MoEDynamicKernel.kernel`：`csSFA_phase2`。 [moe_dynamic_kernel.py 第 2316 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2316)

<a id="args-cf5b3ed993bb94"></a> `MoEDynamicKernel.kernel`：`csSFB[None, None, None, cons_state.index]`。 [moe_dynamic_kernel.py 第 1962 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1962)

<a id="args-279bfdc02e4ace"></a> `MoEDynamicKernel.kernel`：`csSFB_p`。 [moe_dynamic_kernel.py 第 1903 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1903)

<a id="args-94b6349f99229c"></a> `MoEDynamicKernel.kernel`：`csSFB_phase2`。 [moe_dynamic_kernel.py 第 2348 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2348)

<a id="args-13c5dc1630ba1e"></a> `MoEDynamicKernel.kernel`：`tAgSFA`。 [moe_dynamic_kernel.py 第 1553 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1553)

<a id="args-34dbc7be0dbfe1"></a> `MoEDynamicKernel.kernel`：`tAsSFA`。 [moe_dynamic_kernel.py 第 1552 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1552)

<a id="args-8afe55dfe1ef47"></a> `MoEDynamicKernel.kernel`：`tBgSFB_down`。 [moe_dynamic_kernel.py 第 1615 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1615)

<a id="args-3f0d28fb9a083f"></a> `MoEDynamicKernel.kernel`：`tBgSFB_w13`。 [moe_dynamic_kernel.py 第 1586 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1586)

<a id="args-9111c2a6e0ff3c"></a> `MoEDynamicKernel.kernel`：`tBsB_w13_up`。 [moe_dynamic_kernel.py 第 1584 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1584)

<a id="args-8e764cca0bc395"></a> `MoEDynamicKernel.kernel`：`tBsSFB_down`。 [moe_dynamic_kernel.py 第 1614 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1614)

<a id="args-7726e3e959ac7a"></a> `MoEDynamicKernel.kernel`：`tBsSFB_w13`。 [moe_dynamic_kernel.py 第 1585 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1585)

<a id="args-8a16b7a3acdbd2"></a> `MoEDynamicKernel.kernel`：`tBsSFB_w13_up`。 [moe_dynamic_kernel.py 第 1587 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1587)

<a id="args-aca7e2ce16807d"></a> `MoEMicroKernel.kernel`：`crSFA_tile`。 [moe_micro_kernel.py 第 1571 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1571)

<a id="args-e2544165fd4482"></a> `MoEMicroKernel.kernel`：`crSFB_phase2`。 [moe_micro_kernel.py 第 2038 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2038)

<a id="args-67d0024ac4bf63"></a> `MoEMicroKernel.kernel`：`crSFB_tile`。 [moe_micro_kernel.py 第 1572 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1572)

<a id="args-60601a6cc94648"></a> `MoEMicroKernel.kernel`：`csSFA_p`。 [moe_micro_kernel.py 第 1583 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1583)

<a id="args-e7753d91c13ced"></a> `MoEMicroKernel.kernel`：`csSFA_phase2`。 [moe_micro_kernel.py 第 1987 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1987)

<a id="args-bee91b26b3be1c"></a> `MoEMicroKernel.kernel`：`csSFA_tile[None, None, None, cons_state.index]`。 [moe_micro_kernel.py 第 1634 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1634)

<a id="args-6c06c856501c01"></a> `MoEMicroKernel.kernel`：`csSFB_p`。 [moe_micro_kernel.py 第 1584 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1584)

<a id="args-0a9e3504fcbf8d"></a> `MoEMicroKernel.kernel`：`csSFB_phase2`。 [moe_micro_kernel.py 第 2037 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2037)

<a id="args-fa736eb36bd180"></a> `MoEMicroKernel.kernel`：`csSFB_tile[None, None, None, cons_state.index]`。 [moe_micro_kernel.py 第 1637 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1637)

<a id="args-ef18f0b681b4b2"></a> `MoEMicroKernel.kernel`：`tAgSFA`。 [moe_micro_kernel.py 第 1200 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1200)

<a id="args-c5c894910ee646"></a> `MoEMicroKernel.kernel`：`tAsSFA`。 [moe_micro_kernel.py 第 1199 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1199)

<a id="args-29d73f2ceea8ea"></a> `MoEMicroKernel.kernel`：`tBgSFB_down`。 [moe_micro_kernel.py 第 1260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1260)

<a id="args-ac86b10cc258fc"></a> `MoEMicroKernel.kernel`：`tBgSFB_w13`。 [moe_micro_kernel.py 第 1233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1233)

<a id="args-f609fd350fc1f0"></a> `MoEMicroKernel.kernel`：`tBsB_w13_up`。 [moe_micro_kernel.py 第 1231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1231)

<a id="args-e4170c9082b986"></a> `MoEMicroKernel.kernel`：`tBsSFB_down`。 [moe_micro_kernel.py 第 1259 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1259)

<a id="args-01bd56881ee6fe"></a> `MoEMicroKernel.kernel`：`tBsSFB_w13`。 [moe_micro_kernel.py 第 1232 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1232)

<a id="args-1e11e9b5412edc"></a> `MoEMicroKernel.kernel`：`tBsSFB_w13_up`。 [moe_micro_kernel.py 第 1234 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1234)

<a id="args-320b55c2f48da0"></a> `MoEStaticKernel.kernel`：`crSFA_tile`。 [moe_static_kernel.py 第 1493 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1493)

<a id="args-304670756b41d1"></a> `MoEStaticKernel.kernel`：`crSFB_phase2`。 [moe_static_kernel.py 第 1955 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1955)

<a id="args-4e1dec354bee73"></a> `MoEStaticKernel.kernel`：`crSFB_tile`。 [moe_static_kernel.py 第 1494 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1494)

<a id="args-2b1a3dc05f40be"></a> `MoEStaticKernel.kernel`：`csSFA_p`。 [moe_static_kernel.py 第 1505 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1505)

<a id="args-eab326a6a5d3ab"></a> `MoEStaticKernel.kernel`：`csSFA_phase2`。 [moe_static_kernel.py 第 1904 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1904)

<a id="args-707467caf8fff6"></a> `MoEStaticKernel.kernel`：`csSFA_tile[None, None, None, cons_state.index]`。 [moe_static_kernel.py 第 1556 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1556)

<a id="args-061c8bf909e059"></a> `MoEStaticKernel.kernel`：`csSFB_p`。 [moe_static_kernel.py 第 1506 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1506)

<a id="args-25839ef20a6f72"></a> `MoEStaticKernel.kernel`：`csSFB_phase2`。 [moe_static_kernel.py 第 1954 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1954)

<a id="args-57294112083eb4"></a> `MoEStaticKernel.kernel`：`csSFB_tile[None, None, None, cons_state.index]`。 [moe_static_kernel.py 第 1559 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1559)

<a id="args-797b2c6eb68cce"></a> `MoEStaticKernel.kernel`：`tAgSFA`。 [moe_static_kernel.py 第 1149 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1149)

[返回cute.filter_zeros 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
