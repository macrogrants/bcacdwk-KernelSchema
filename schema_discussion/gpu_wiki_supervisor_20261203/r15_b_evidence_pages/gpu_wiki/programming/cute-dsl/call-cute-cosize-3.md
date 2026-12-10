# cute.cosize · 调用时的参数与作用域（3）

按布局映射求所需存储跨度，分配时要计入 stride 的空位。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-9d357b4ccdecd3"></a> `FlashAttentionBackwardSm100.__call__.SharedStorage`：`self.sLSE_layout`。 [flash_bwd_sm100.py 第 832 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L832)

<a id="args-b289d24249c221"></a> `FlashAttentionBackwardSm100.__call__.SharedStorage`：`self.sQ_layout`。 [flash_bwd_sm100.py 第 796 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L796)

<a id="args-38646eefb5c6b0"></a> `FlashAttentionBackwardSm100.__call__.SharedStorage`：`self.sV_layout`。 [flash_bwd_sm100.py 第 804 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L804)

<a id="args-2855ba0391f80a"></a> `FlashAttentionBackwardSm100.__call__.SharedStorage`：`self.sdO_layout`。 [flash_bwd_sm100.py 第 808 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L808)

<a id="args-523b5b5793afb5"></a> `FlashAttentionBackwardSm100.__call__.SharedStorage`：`self.sdPsum_layout`。 [flash_bwd_sm100.py 第 836 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L836)

<a id="args-8c61858a0279ae"></a> `FlashAttentionBackwardSm100.__call__.SharedStorage`：`self.sdQaccum_layout`。 [flash_bwd_sm100.py 第 840 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L840)

<a id="args-5ba5ed4c6be833"></a> `FlashAttentionBackwardSm100.__call__.SharedStorage`：`self.sdSt_layout`。 [flash_bwd_sm100.py 第 828 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L828)

<a id="args-cb5fc80c9f0b27"></a> `FlashAttentionBackwardSm80._get_shared_storage_cls`：`layout`。 [flash_bwd.py 第 331 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L331)

<a id="args-fda05163f70709"></a> `FlashAttentionBackwardSm80._get_shared_storage_cls`：`self.sQ_layout`。 [flash_bwd.py 第 334 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L334)

<a id="args-8d8148022022b4"></a> `FlashAttentionBackwardSm90._get_shared_storage_cls`：`layout`。 [flash_bwd_sm90.py 第 302 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L302)

<a id="args-3f0641a8e6560e"></a> `FlashAttentionBackwardSm90._get_shared_storage_cls`：`self.sPdS_layout`。 [flash_bwd_sm90.py 第 312 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L312)

<a id="args-5855ea1f8cad94"></a> `FlashAttentionForwardCombine.__call__.SharedStorage`：`self.smem_layout_lse`。 [flash_fwd_combine.py 第 268 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L268)

<a id="args-568b98d3ed16a4"></a> `FlashAttentionForwardCombine.__call__.SharedStorage`：`self.smem_layout_o`。 [flash_fwd_combine.py 第 272 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L272)

<a id="args-1095cbf4a9a57f"></a> `FlashAttentionForwardSm100.__call__`：`sO_layout`。 [flash_fwd_sm100.py 第 721 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L721)

<a id="args-483dd7518505c5"></a> `FlashAttentionForwardSm100.__call__`：`sQ_layout`。 [flash_fwd_sm100.py 第 723 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L723)

<a id="args-7d7f835c9a789c"></a> `FlashAttentionForwardSm100.__call__.SharedStorage`：`sK_layout`。 [flash_fwd_sm100.py 第 758 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L758)

<a id="args-2fc3a20cd3f115"></a> `FlashAttentionForwardSm100Simple.__call__`：`sO_layout`。 [flash_fwd_sm100_trace.py 第 517 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L517)

<a id="args-6f90c933207e81"></a> `FlashAttentionForwardSm100Simple.__call__`：`sQ_layout`。 [flash_fwd_sm100_trace.py 第 519 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L519)

<a id="args-c083fcbafcd37f"></a> `FlashAttentionForwardSm100Simple.__call__.SharedStorage`：`sK_layout`。 [flash_fwd_sm100_trace.py 第 554 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L554)

<a id="args-d126c446a0388b"></a> `FlashAttentionForwardSm80._get_shared_storage_cls`：`layout`。 [flash_fwd.py 第 603 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L603)

<a id="args-56e56f4810dbfb"></a> `FlashAttentionForwardSm80._get_shared_storage_cls`：`self.sQ_layout`。 [flash_fwd.py 第 606 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L606)

<a id="args-80dd8c992b20fd"></a> `FlashAttentionForwardSm90._get_shared_storage_cls`：`layout`。 [flash_fwd_sm90.py 第 123 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L123)

<a id="args-927b97d4252755"></a> `FlashAttentionForwardSm90._get_shared_storage_cls`：`self.sP_layout`。 [flash_fwd_sm90.py 第 129 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L129)

<a id="args-9e50e5df32845a"></a> `FlashAttentionForwardSm90._get_shared_storage_cls`：`self.sQ_layout`。 [flash_fwd_sm90.py 第 127 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L127)

<a id="args-00e6be27d6dad1"></a> `FlashAttentionMLAForwardSm100._get_shared_storage_cls`：`self.sBitmask_layout`。 [flash_fwd_mla_sm100.py 第 279 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L279)

<a id="args-cf073e27a8596f"></a> `FlashAttentionMLAForwardSm100._get_shared_storage_cls`：`self.sScale_layout`。 [flash_fwd_mla_sm100.py 第 278 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L278)

<a id="args-474abf8aae68ca"></a> `FlashAttentionMLAForwardSm100._get_shared_storage_cls`：`self.sStats_layout`。 [flash_fwd_mla_sm100.py 第 277 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L277)

<a id="args-7c16bac6f8565e"></a> `FlashAttentionMLAForwardSm100._get_shared_storage_cls.smem_struct_align`：`staged_layout`。 [flash_fwd_mla_sm100.py 第 260 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L260)

<a id="args-6ac4c2a425e3f4"></a> `FlashAttentionMLAForwardSm100.kernel`：`sO_layout`。 [flash_fwd_mla_sm100.py 第 939 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L939)

<a id="args-d45acbd275e987"></a> `FlashAttentionSparseMLABackwardSm100._get_shared_storage_cls.smem_struct_align`：`staged_layout`。 [flash_bwd_mla_sm100.py 第 241 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L241)

<a id="args-c238eb58dceef2"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`sdOt`。 [flash_bwd_mla_sm100.py 第 811 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L811)

<a id="args-c314b94e7c446f"></a> `GatedDeltaNetChunkedKernel.__call__.SharedStorage`：`ainv_smem_layout_staged`。 [gated_delta_net_chunked.py 第 702 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L702)

<a id="args-7c0006bf96514b"></a> `GatedDeltaNetChunkedKernel.__call__.SharedStorage`：`beta_smem_layout_staged`。 [gated_delta_net_chunked.py 第 723 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L723)

<a id="args-04ae96d113572d"></a> `GatedDeltaNetChunkedKernel.__call__.SharedStorage`：`cumsumlog_smem_layout_staged`。 [gated_delta_net_chunked.py 第 717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L717)

<a id="args-904c98ebe03c2a"></a> `GatedDeltaNetChunkedKernel.__call__.SharedStorage`：`k_smem_layout_staged`。 [gated_delta_net_chunked.py 第 691 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L691)

<a id="args-898f2e52a739a3"></a> `GatedDeltaNetChunkedKernel.__call__.SharedStorage`：`o_smem_layout_staged`。 [gated_delta_net_chunked.py 第 712 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L712)

<a id="args-65db97d4ba2c06"></a> `GatedDeltaNetChunkedKernel.__call__.SharedStorage`：`q_smem_layout_staged`。 [gated_delta_net_chunked.py 第 687 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L687)

<a id="args-5b0a10e5c31be3"></a> `GatedDeltaNetChunkedKernel.__call__.SharedStorage`：`qk_smem_layout_staged`。 [gated_delta_net_chunked.py 第 708 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L708)

<a id="args-10191ab5c9147f"></a> `GatedDeltaNetChunkedKernel.__call__.SharedStorage`：`v_smem_layout_staged`。 [gated_delta_net_chunked.py 第 696 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L696)

<a id="args-c0d08d9e106951"></a> `GemmSm100.__call__`：`self.epi_c_smem_layout_staged`。 [gemm_sm100.py 第 745 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L745)

<a id="args-7c9900bc998e03"></a> `GemmSm100.__call__`：`self.epi_smem_layout_staged`。 [gemm_sm100.py 第 744 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L744)

<a id="args-d2829cd29be88b"></a> `GemmSm100.__call__`：`self.sfa_smem_layout_staged`。 [gemm_sm100.py 第 748 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L748)

<a id="args-aa5994a3acf528"></a> `GemmSm100.__call__`：`self.sfb_smem_layout_staged`。 [gemm_sm100.py 第 751 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L751)

<a id="args-9a98fff8fae6e8"></a> `GemmSm100.__call__.SharedStorage`：`self.a_smem_layout_staged.outer`。 [gemm_sm100.py 第 789 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L789)

<a id="args-9d62bb82847f0f"></a> `GemmSm100.__call__.SharedStorage`：`self.b_smem_layout_staged.outer`。 [gemm_sm100.py 第 794 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L794)

<a id="args-f12edd7db54aee"></a> `GemmSm90.__call__`：`self.epi_c_smem_layout_staged`。 [gemm_sm90.py 第 463 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L463)

<a id="args-28d98db4bd464e"></a> `GemmSm90.__call__`：`self.epi_smem_layout_staged`。 [gemm_sm90.py 第 462 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L462)

<a id="args-10f4f9d853e076"></a> `GemmSm90.__call__.SharedStorage`：`self.a_smem_layout_staged`。 [gemm_sm90.py 第 485 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L485)

<a id="args-92bae41a6aab67"></a> `GemmSm90.__call__.SharedStorage`：`self.b_smem_layout_staged`。 [gemm_sm90.py 第 489 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L489)

<a id="args-7deebe04de8ebc"></a> `KDAChunkwise.__call__.SharedStorage`：`beta_layout`。 [kda_fully_fused_sm100_wip.py 第 829 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L829)

<a id="args-1910abfa857ebb"></a> `KDAChunkwise.__call__.SharedStorage`：`g_last_layout`。 [kda_fully_fused_sm100_wip.py 第 823 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L823)

<a id="args-256ad8a28438f6"></a> `KDAChunkwise.__call__.SharedStorage`：`g_smem_layout_staged`。 [kda_fully_fused_sm100_wip.py 第 807 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L807)

<a id="args-de412774b67ffb"></a> `KDAChunkwise.__call__.SharedStorage`：`k_smem_layout_staged`。 [kda_fully_fused_sm100_wip.py 第 793 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L793)

<a id="args-47f1cbdf626325"></a> `KDAChunkwise.__call__.SharedStorage`：`m_smem_layout_staged`。 [kda_fully_fused_sm100_wip.py 第 817 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L817)

<a id="args-8bf1c6d20dfeb3"></a> `KDAChunkwise.__call__.SharedStorage`：`o_smem_layout_staged`。 [kda_fully_fused_sm100_wip.py 第 785 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L785)

<a id="args-5556867bd35539"></a> `KDAChunkwise.__call__.SharedStorage`：`p_smem_layout_staged`。 [kda_fully_fused_sm100_wip.py 第 812 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L812)

<a id="args-c376aefc0224ca"></a> `KDAChunkwise.__call__.SharedStorage`：`q_k_scaled_smem_layout`。 [kda_fully_fused_sm100_wip.py 第 802 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L802)

<a id="args-d00ff751ebdae5"></a> `KDAChunkwise.__call__.SharedStorage`：`q_smem_layout_staged`。 [kda_fully_fused_sm100_wip.py 第 789 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L789)

<a id="args-8f1d506910e2f4"></a> `KDAChunkwise.__call__.SharedStorage`：`v_smem_layout_staged`。 [kda_fully_fused_sm100_wip.py 第 797 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L797)

<a id="args-c5872ae42b81ec"></a> `LinearAttentionChunkwise.__call__.SharedStorage`：`k_smem_layout_staged`。 [linear_attn_sm100.py 第 613 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L613)

<a id="args-052df7029dae30"></a> `LinearAttentionChunkwise.__call__.SharedStorage`：`o_smem_layout_staged`。 [linear_attn_sm100.py 第 605 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L605)

<a id="args-d363ac41651faa"></a> `LinearAttentionChunkwise.__call__.SharedStorage`：`p_smem_layout_staged`。 [linear_attn_sm100.py 第 622 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L622)

<a id="args-9f2880d73d69d4"></a> `LinearAttentionChunkwise.__call__.SharedStorage`：`q_smem_layout_staged`。 [linear_attn_sm100.py 第 609 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L609)

<a id="args-c3df0fddcbe322"></a> `LinearAttentionChunkwise.__call__.SharedStorage`：`state_tmem_layout_staged`。 [linear_attn_sm100.py 第 627 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L627)

<a id="args-0dee711d974f34"></a> `LinearAttentionChunkwise.__call__.SharedStorage`：`v_smem_layout_staged`。 [linear_attn_sm100.py 第 617 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L617)

[返回cute.cosize 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
