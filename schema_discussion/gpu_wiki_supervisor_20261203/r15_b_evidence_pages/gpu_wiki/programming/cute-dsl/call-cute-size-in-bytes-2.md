# cute.size_in_bytes · 调用时的参数与作用域（2）

按元素类型和布局计算该缓冲需要的字节。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-d1abb553dfceb7"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`mK.element_type`，`sB_layout_sel`。 [_dq_d512_sm90.py 第 369 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L369)

<a id="args-fe349c779c5b1f"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`mK.element_type`，`sKt_half_layout_sel`。 [_dq_d512_sm90.py 第 365 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L365)

<a id="args-9c079048dfae7f"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`mQ.element_type`，`sA_layout_sel`。 [_dq_d512_sm90.py 第 367 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L367)

<a id="args-ebcca561b82be4"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mK.element_type`，`sB_layout_sel`。 [_dq_d384_sm90.py 第 414 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L414)

<a id="args-66457998e648b7"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mK.element_type`，`sB_tail_layout_sel`。 [_dq_d384_sm90.py 第 416 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L416)

<a id="args-ec2e82d5e24c63"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mK.element_type`，`sKt_half_layout_sel`。 [_dq_d384_sm90.py 第 409 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L409)

<a id="args-7adbaaba17bdb0"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mQ.element_type`，`sA_layout_sel`。 [_dq_d384_sm90.py 第 411 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L411)

<a id="args-1427b95c02866b"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mQ.element_type`，`sA_tail_layout_sel`。 [_dq_d384_sm90.py 第 413 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L413)

<a id="args-3e933be9871e36"></a> `FFPAAttnFwdSm90SplitD.__call__`：`mK.element_type`，`cute.select(self.sK_layout, mode=[0, 1])`。 [_fwd_d512_sm90.py 第 429 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L429)

<a id="args-2ca77230af58c1"></a> `FFPAAttnFwdSm90SplitD.__call__`：`mQ.element_type`，`cute.select(self.sQ_layout, mode=[0, 1])`。 [_fwd_d512_sm90.py 第 425 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L425)

<a id="args-e01e4d624f24a9"></a> `FFPAAttnFwdSm90SplitD.__call__`：`mV.element_type`，`cute.select(self.sV_layout, mode=[0, 1])`。 [_fwd_d512_sm90.py 第 433 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L433)

<a id="args-cfb1f7c32722a2"></a> `FlashAttentionBackwardPostprocess.__call__`：`cutlass.Float32`，`self.sdQaccum_layout`。 [flash_bwd_postprocess.py 第 234 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L234)

<a id="args-4fbd5d00112bfc"></a> `FlashAttentionBackwardPostprocess.__call__`：`self.dtype`，`self.sdQ_layout`。 [flash_bwd_postprocess.py 第 235 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L235)

<a id="args-1a191037e880d5"></a> `FlashAttentionBackwardSm100.__call__`：`mX.element_type`，`cute.select(layout, mode=[0, 1, 2])`。 [flash_bwd_sm100.py 第 683 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L683)

<a id="args-edd5aa93c182d0"></a> `FlashAttentionBackwardSm100.__call__`：`self.dk_dtype`，`self.sdK_layout`。 [flash_bwd_sm100.py 第 742 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L742)

<a id="args-82d0f22d20f65a"></a> `FlashAttentionBackwardSm100.__call__`：`self.do_dtype`，`self.sdO_layout`。 [flash_bwd_sm100.py 第 746 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L746)

<a id="args-99d23e3453bd82"></a> `FlashAttentionBackwardSm100.__call__`：`self.ds_dtype`，`self.sdS_layout`。 [flash_bwd_sm100.py 第 695 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L695)

<a id="args-b222de571bdcd9"></a> `FlashAttentionBackwardSm100.__call__`：`self.dv_dtype`，`self.sdV_layout`。 [flash_bwd_sm100.py 第 745 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L745)

<a id="args-f347855bcba40c"></a> `FlashAttentionBackwardSm100.__call__`：`self.k_dtype`，`self.sK_layout`。 [flash_bwd_sm100.py 第 755 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L755)

<a id="args-0bea76184a5b6d"></a> `FlashAttentionBackwardSm100.__call__`：`self.q_dtype`，`self.sQ_layout`。 [flash_bwd_sm100.py 第 741 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L741)

<a id="args-e96c36f4481f5f"></a> `FlashAttentionBackwardSm100.__call__`：`self.v_dtype`，`self.sV_layout`。 [flash_bwd_sm100.py 第 754 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L754)

<a id="args-25990649b5f8bf"></a> `FlashAttentionBackwardSm90.__call__`：`mX.element_type`，`cute.select(layout, mode=[0, 1])`。 [flash_bwd_sm90.py 第 446 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L446)

<a id="args-ee9412759a1d26"></a> `FlashAttentionForwardSm100.__call__`：`mX.element_type`，`cute.select(layout, mode=[0, 1, 2])`。 [flash_fwd_sm100.py 第 603 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L603)

<a id="args-ac0f17f6e65881"></a> `FlashAttentionForwardSm100Simple.__call__`：`mX.element_type`，`cute.select(layout, mode=[0, 1, 2])`。 [flash_fwd_sm100_trace.py 第 406 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L406)

<a id="args-8a788152caeb7e"></a> `FlashAttentionForwardSm90.__call__`：`mX.element_type`，`cute.select(layout, mode=[0, 1])`。 [flash_fwd_sm90.py 第 265 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L265)

<a id="args-c6209b8af2c703"></a> `FlashAttentionMLAForwardSm100.__call__`：`dtype`，`layout`。 [flash_fwd_mla_sm100.py 第 518 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L518)

<a id="args-be7389602f2ade"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`dtype`，`layout`。 [flash_bwd_mla_sm100.py 第 492 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L492)

<a id="args-8da9d5d7b9244c"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`self.dtype`，`self.sP_layout`。 [flash_bwd_mla_sm100.py 第 495 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L495)

<a id="args-e19ab7f2cd1aab"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`self.dtype_scale`，`self.sScaleP_layout`。 [flash_bwd_mla_sm100.py 第 496 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L496)

<a id="args-bf60403b21d3f7"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`self.dtype_scale`，`self.sdPsum_layout`。 [flash_bwd_mla_sm100.py 第 497 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L497)

<a id="args-aeb7b772d0769a"></a> `GatedDeltaNetChunkedKernel.__call__`：`self.io_dtype`，`k_smem_layout`。 [gated_delta_net_chunked.py 第 780 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L780)

<a id="args-2b425182a2e546"></a> `GatedDeltaNetChunkedKernel.__call__`：`self.io_dtype`，`o_smem_layout`。 [gated_delta_net_chunked.py 第 782 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L782)

<a id="args-ffc0339abecb6e"></a> `GatedDeltaNetChunkedKernel.__call__`：`self.io_dtype`，`q_smem_layout`。 [gated_delta_net_chunked.py 第 779 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L779)

<a id="args-c3024561d5ae31"></a> `GatedDeltaNetChunkedKernel.__call__`：`self.io_dtype`，`v_smem_layout`。 [gated_delta_net_chunked.py 第 781 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L781)

<a id="args-9d46794f104d8b"></a> `GemmSm100.__call__`：`self.a_dtype`，`a_smem_layout`。 [gemm_sm100.py 第 708 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L708)

<a id="args-3830ab524f0d1c"></a> `GemmSm100.__call__`：`self.b_dtype`，`b_smem_layout`。 [gemm_sm100.py 第 706 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L706)

<a id="args-9cb5fa28345d72"></a> `GemmSm100.__call__`：`self.c_dtype`，`c_smem_layout`。 [gemm_sm100.py 第 731 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L731)

<a id="args-52c8cb059f53bc"></a> `GemmSm100.__call__`：`self.sf_dtype`，`sfa_smem_layout`。 [gemm_sm100.py 第 710 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L710)

<a id="args-ec9bc6531ac2ca"></a> `GemmSm100.__call__`：`self.sf_dtype`，`sfb_smem_layout`。 [gemm_sm100.py 第 711 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L711)

<a id="args-937d36e3cc5d4d"></a> `GemmSm100._compute_stages`：`a_dtype`，`a_smem_layout_staged_one`。 [gemm_sm100.py 第 2332 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2332)

<a id="args-236888d891cdbe"></a> `GemmSm100._compute_stages`：`b_dtype`，`b_smem_layout_staged_one`。 [gemm_sm100.py 第 2334 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2334)

<a id="args-c7628667f0addb"></a> `GemmSm100._compute_stages`：`c_dtype`，`c_smem_layout_staged_one`。 [gemm_sm100.py 第 2350 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2350)

<a id="args-8a4367f09dcf9e"></a> `GemmSm100._compute_stages`：`d_dtype`，`d_smem_layout_staged_one`。 [gemm_sm100.py 第 2345 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2345)

<a id="args-2bdaa5cbb4a953"></a> `GemmSm100._compute_stages`：`sf_dtype`，`sfa_smem_layout_staged_one`。 [gemm_sm100.py 第 2338 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2338)

<a id="args-4a9db6a4efa2e0"></a> `GemmSm100._compute_stages`：`sf_dtype`，`sfb_smem_layout_staged_one`。 [gemm_sm100.py 第 2340 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2340)

<a id="args-df15148ccd4aa5"></a> `GemmSm90.__call__`：`self.a_dtype`，`a_smem_layout`。 [gemm_sm90.py 第 434 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L434)

<a id="args-791101957dc2e7"></a> `GemmSm90.__call__`：`self.b_dtype`，`b_smem_layout`。 [gemm_sm90.py 第 432 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L432)

<a id="args-e9b4d0032c4142"></a> `GemmSm90.__call__`：`self.c_dtype`，`c_smem_layout`。 [gemm_sm90.py 第 451 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L451)

<a id="args-91d15f6993885f"></a> `GroupedQueryAttentionDecode.decode`：`q_dtype`，`smem_layout_q`。 [gqa_decode.py 第 701 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L701)

<a id="args-54733a83219092"></a> `GroupedQueryAttentionDecodePaged.decode`：`q_dtype`，`smem_layout_q`。 [gqa_decode_paged.py 第 738 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L738)

<a id="args-073475671c3c76"></a> `KDAChunkwise.__call__`：`self.g_dtype`，`g_smem_layout`。 [kda_fully_fused_sm100_wip.py 第 734 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L734)

<a id="args-7ad9b5c8ea8c75"></a> `KDAChunkwise.__call__`：`self.k_dtype`，`k_smem_layout`。 [kda_fully_fused_sm100_wip.py 第 733 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L733)

<a id="args-6f693aea1550d3"></a> `KDAChunkwise.__call__`：`self.q_dtype`，`q_smem_layout`。 [kda_fully_fused_sm100_wip.py 第 732 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L732)

<a id="args-3ba0f5c275bc46"></a> `LinearAttentionChunkwise.__call__`：`self.k_dtype`，`k_smem_layout`。 [linear_attn_sm100.py 第 535 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L535)

<a id="args-97e2e92922015b"></a> `LinearAttentionChunkwise.__call__`：`self.q_dtype`，`q_smem_layout`。 [linear_attn_sm100.py 第 534 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L534)

<a id="args-db4c301c14b140"></a> `LinearAttentionChunkwise.__call__`：`self.v_dtype`，`v_smem_layout`。 [linear_attn_sm100.py 第 536 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L536)

<a id="args-803f014f7b29be"></a> `LinearAttentionChunkwiseDecay.__call__`：`self.k_dtype`，`k_smem_layout`。 [lightning_attn_sm100.py 第 619 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L619)

<a id="args-777d5bc1b6a51e"></a> `LinearAttentionChunkwiseDecay.__call__`：`self.q_dtype`，`q_smem_layout`。 [lightning_attn_sm100.py 第 618 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L618)

<a id="args-d5deb889d2536d"></a> `LinearAttentionChunkwiseDecay.__call__`：`self.v_dtype`，`v_smem_layout`。 [lightning_attn_sm100.py 第 620 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L620)

<a id="args-42e37b24fc883c"></a> `MoEDynamicKernel.kernel`：`self.a_dtype`，`a_smem_one`。 [moe_dynamic_kernel.py 第 758 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L758)

<a id="args-8536bb7664823d"></a> `MoEDynamicKernel.kernel`：`self.b_dtype`，`b_smem_one`。 [moe_dynamic_kernel.py 第 759 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L759)

<a id="args-e42fdc52efba97"></a> `MoEDynamicKernel.kernel`：`self.sf_dtype`，`sfa_smem_one`。 [moe_dynamic_kernel.py 第 760 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L760)

<a id="args-a8d62aeafa1f3e"></a> `MoEDynamicKernel.kernel`：`self.sf_dtype`，`sfb_smem_one`。 [moe_dynamic_kernel.py 第 761 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L761)

<a id="args-224b5caca1e7f6"></a> `MoEMicroKernel._shared_storage_size_bytes`：`cutlass.BFloat16`，`epi_smem_staged`。 [moe_micro_kernel.py 第 504 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L504)

<a id="args-1c568b9295aa74"></a> `MoEMicroKernel._shared_storage_size_bytes`：`self.a_dtype`，`a_smem_staged`。 [moe_micro_kernel.py 第 500 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L500)

[返回cute.size_in_bytes 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
