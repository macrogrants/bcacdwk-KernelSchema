# cute.group_modes · 调用时的参数与作用域（2）

合并指定半开区间内的 mode 并保留嵌套逻辑。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-bf863c760f0dd9"></a> `ChunkDeltaRuleFwdH._epilog_partition`：`gC_epi`，`0`，`2`。 [chunk_delta_h_sm100.py 第 1716 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1716)

<a id="args-d3ae367247b909"></a> `ChunkDeltaRuleFwdH._epilog_partition`：`sC`，`0`，`2`。 [chunk_delta_h_sm100.py 第 1715 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1715)

<a id="args-768b4f93e81b46"></a> `ChunkDeltaRuleFwdH._tma_partition_B`：`smem`，`0`，`3`。 [chunk_delta_h_sm100.py 第 1706 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1706)

<a id="args-172d673a5c1c31"></a> `ChunkDeltaRuleFwdH._tma_partition_B`：`tCgX`，`0`，`3`。 [chunk_delta_h_sm100.py 第 1707 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1707)

<a id="args-ebda2bff17c798"></a> `ChunkDeltaRulePreScanFused._epilog_partition`：`gC_epi`，`0`，`2`。 [pre_scan.py 第 175 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L175)

<a id="args-f39089a7b8353b"></a> `ChunkDeltaRulePreScanFused._epilog_partition`：`sC`，`0`，`2`。 [pre_scan.py 第 174 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L174)

<a id="args-c368ec9418aaa4"></a> `ChunkDeltaRulePreScanFused._tma_partition_B`：`smem`，`0`，`3`。 [pre_scan.py 第 165 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L165)

<a id="args-aa33c4a378ef10"></a> `ChunkDeltaRulePreScanFused._tma_partition_B`：`tCgX`，`0`，`3`。 [pre_scan.py 第 166 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L166)

<a id="args-f75eaeeea9b222"></a> `ChunkGlaFwdO._epilog_partition`：`gC_epi`，`0`，`2`。 [fwd_o_sm100.py 第 1406 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1406)

<a id="args-43c57bcce13aa9"></a> `ChunkGlaFwdO._epilog_partition`：`sC`，`0`，`2`。 [fwd_o_sm100.py 第 1405 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1405)

<a id="args-12af632b785033"></a> `ChunkGlaFwdO._epilog_partition_3d`：`gC`，`0`，`2`。 [fwd_o_sm100.py 第 1386 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1386)

<a id="args-b394de44bca568"></a> `ChunkGlaFwdO._epilog_partition_3d`：`sC`，`0`，`2`。 [fwd_o_sm100.py 第 1385 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1385)

<a id="args-7cd04c3b338b47"></a> `ChunkGlaFwdO._epilog_partition_varlen`：`gC_tiled`，`0`，`2`。 [fwd_o_sm100.py 第 1433 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1433)

<a id="args-b46570b6eb25ee"></a> `ChunkGlaFwdO._epilog_partition_varlen`：`sC`，`0`，`2`。 [fwd_o_sm100.py 第 1432 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1432)

<a id="args-bb07bc84e7843d"></a> `ChunkGlaFwdO._tma_partition_B`：`smem`，`0`，`3`。 [fwd_o_sm100.py 第 1356 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1356)

<a id="args-249fb5659eb274"></a> `ChunkGlaFwdO._tma_partition_B`：`tCgX`，`0`，`3`。 [fwd_o_sm100.py 第 1357 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1357)

<a id="args-e76d3731674c04"></a> `ChunkKdaBwdWyDqkgFused._epilog_partition_varlen`：`gC_tiled`，`0`，`2`。 [chunk_wy_dqkg_sm100.py 第 2863 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2863)

<a id="args-597c869ea0448e"></a> `ChunkKdaBwdWyDqkgFused._epilog_partition_varlen`：`sC`，`0`，`2`。 [chunk_wy_dqkg_sm100.py 第 2862 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2862)

<a id="args-3b013c9bcaa674"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_A`：`smem`，`0`，`3`。 [chunk_wy_dqkg_sm100.py 第 2819 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2819)

<a id="args-0084ccdcb6f485"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_A`：`tCgX`，`0`，`3`。 [chunk_wy_dqkg_sm100.py 第 2820 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2820)

<a id="args-8ec6479869000f"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_B`：`smem`，`0`，`3`。 [chunk_wy_dqkg_sm100.py 第 2845 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2845)

<a id="args-8ece419e6f4b30"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_B`：`tCgX`，`0`，`3`。 [chunk_wy_dqkg_sm100.py 第 2846 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2846)

<a id="args-141ab33668268a"></a> `ColVecLoad.begin`：`tDsV`，`3`，`cute.rank(tDsV)`。 [epi_ops.py 第 454 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L454)

<a id="args-dab4d34044265c"></a> `CollectiveStoreTma.partition_sd`：`gO`，`0`，`2`。 [collective_store_tma.py 第 97 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_store_tma.py#L97)

<a id="args-7648b0621d1763"></a> `CollectiveStoreTma.partition_sd`：`sO_pipe`，`0`，`2`。 [collective_store_tma.py 第 96 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_store_tma.py#L96)

<a id="args-677d83db5fbac7"></a> `DenseGemmKernel._partition_fragment_SFA`：`cute.flatten(partitioned_sfa)`，`0`，`2`。 [dense_blockscaled_gemm_sm120_b12x.py 第 548 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L548)

<a id="args-e0ed233a6169c4"></a> `DenseGemmKernel._partition_fragment_SFB`：`cute.flatten(partitioned_sfb)`，`0`，`2`。 [dense_blockscaled_gemm_sm120_b12x.py 第 562 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L562)

<a id="args-c469d138c48f8e"></a> `DenseGemmKernel._partition_fragment_SFB`：`partitioned_sfb`，`1`，`3`。 [dense_blockscaled_gemm_sm120_b12x.py 第 563 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L563)

<a id="args-c84718c844099a"></a> `DenseGemmKernel.epilogue`：`tTR_gC`，`3`，`cute.rank(tTR_gC)`。 [dense_gemm.py 第 1098 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1098)

<a id="args-ab7ffd12f20d4a"></a> `DenseGemmKernel.epilogue`：`tTR_tAcc`，`3`，`cute.rank(tTR_tAcc)`。 [dense_gemm.py 第 1080 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1080)

<a id="args-e0da8aa43fc995"></a> `DenseGemmKernel.epilogue_tma_store`：`bSG_gC`，`1`，`cute.rank(bSG_gC)`。 [dense_gemm.py 第 1000 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1000)

<a id="args-e02860d7d348d3"></a> `DenseGemmKernel.epilogue_tma_store`：`sC`，`0`，`2`。 [dense_gemm.py 第 995 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L995)

<a id="args-f4481a497b14bd"></a> `DenseGemmKernel.epilogue_tma_store`：`tCgC_epi`，`0`，`2`。 [dense_gemm.py 第 996 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L996)

<a id="args-a2cbc73275663d"></a> `DenseGemmKernel.epilogue_tma_store`：`tTR_tAcc`，`3`，`cute.rank(tTR_tAcc)`。 [dense_gemm.py 第 977 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L977)

<a id="args-643c2e978ea2ca"></a> `DenseGemmKernel.kernel`：`gA_mkl`，`0`，`2`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1004 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1004)

<a id="args-a691f7b31a3e69"></a> `DenseGemmKernel.kernel`：`gB_nkl`，`0`，`2`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1016 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1016)

<a id="args-872a1575693db1"></a> `DenseGemmKernel.kernel`：`gSFA_mkl`，`0`，`2`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1026 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1026)

<a id="args-3c5f5606e4cf8b"></a> `DenseGemmKernel.kernel`：`gSFB_nkl`，`0`，`2`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1038 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1038)

<a id="args-6b1b459c5a834e"></a> `DenseGemmKernel.kernel`：`sA`，`0`，`2`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1003 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1003)

<a id="args-dc24faa2a33f8f"></a> `DenseGemmKernel.kernel`：`sA`，`0`，`3`。 [dense_gemm.py 第 660 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L660)

<a id="args-8408121d502a5c"></a> `DenseGemmKernel.kernel`：`sB`，`0`，`2`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1015 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1015)

<a id="args-54c3149d971070"></a> `DenseGemmKernel.kernel`：`sB`，`0`，`3`。 [dense_gemm.py 第 673 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L673)

<a id="args-1311ce35995ee1"></a> `DenseGemmKernel.kernel`：`sC`，`0`，`2`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1595 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1595)

<a id="args-dc9403d895c68d"></a> `DenseGemmKernel.kernel`：`sSFA`，`0`，`2`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1025 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1025)

<a id="args-e2089026785f2b"></a> `DenseGemmKernel.kernel`：`sSFB`，`0`，`2`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1037 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1037)

<a id="args-082ce478e625bc"></a> `DenseGemmKernel.kernel`：`tCgA`，`0`，`3`。 [dense_gemm.py 第 661 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L661)

<a id="args-e0978b268d8b07"></a> `DenseGemmKernel.kernel`：`tCgB`，`0`，`3`。 [dense_gemm.py 第 674 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L674)

<a id="args-c6a83067046e6c"></a> `EpilogueRole.partition_output`：`gO`，`0`，`2`。 [epilogue.py 第 64 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L64)

<a id="args-a327db093ad947"></a> `EpilogueRole.partition_output`：`sO`，`0`，`2`。 [epilogue.py 第 63 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L63)

<a id="args-84b07626640127"></a> `EpilogueRole.run`：`gO`，`0`，`2`。 [epilogue.py 第 151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L151)

<a id="args-4f62ee994e406e"></a> `EpilogueRole.run`：`sO`，`0`，`2`。 [epilogue.py 第 150 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L150)

<a id="args-a111f45a1dff15"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`gdKV_epi`，`0`，`2`。 [flash_bwd_sm100.py 第 3935 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3935)

<a id="args-439fc9cf56f336"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`sdKV`，`0`，`2`。 [flash_bwd_sm100.py 第 3934 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3934)

<a id="args-cb29000563fed1"></a> `FlashAttentionBackwardSm90.mma`：`tLSEsLSE`，`0`，`2`。 [flash_bwd_sm90.py 第 1247 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1247)

<a id="args-30dcf1cd1de614"></a> `FlashAttentionBackwardSm90.mma`：`tLSEsdPsum`，`0`，`2`。 [flash_bwd_sm90.py 第 1250 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1250)

<a id="args-4eae223d2ac878"></a> `FlashAttentionForwardSm100.load`：`sK`，`0`，`3`。 [flash_fwd_sm100.py 第 1430 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1430)

<a id="args-430b78dd914e7a"></a> `FlashAttentionForwardSm100.load`：`sV`，`0`，`3`。 [flash_fwd_sm100.py 第 1437 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1437)

<a id="args-b4c5420926077b"></a> `FlashAttentionForwardSm100.load`：`tOgV`，`0`，`3`。 [flash_fwd_sm100.py 第 1438 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1438)

<a id="args-6807f7ab6b1a10"></a> `FlashAttentionForwardSm100.load`：`tSgK`，`0`，`3`。 [flash_fwd_sm100.py 第 1431 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1431)

<a id="args-66b8e237f7add2"></a> `FlashAttentionForwardSm100Simple.load`：`sK`，`0`，`3`。 [flash_fwd_sm100_trace.py 第 1106 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1106)

<a id="args-fe4199f338c7ff"></a> `FlashAttentionForwardSm100Simple.load`：`sV`，`0`，`3`。 [flash_fwd_sm100_trace.py 第 1113 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1113)

<a id="args-afb52879eee109"></a> `FlashAttentionForwardSm100Simple.load`：`tOgV`，`0`，`3`。 [flash_fwd_sm100_trace.py 第 1114 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1114)

<a id="args-af0d69c3c1e636"></a> `FlashAttentionForwardSm100Simple.load`：`tSgK`，`0`，`3`。 [flash_fwd_sm100_trace.py 第 1107 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1107)

<a id="args-22395031ddceb1"></a> `FlashAttentionMLAForwardSm100.load`：`sK`，`0`，`3`。 [flash_fwd_mla_sm100.py 第 2014 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2014)

<a id="args-cfdf383505a517"></a> `FlashAttentionMLAForwardSm100.load`：`sQ`，`0`，`3`。 [flash_fwd_mla_sm100.py 第 1922 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1922)

[返回cute.group_modes 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
