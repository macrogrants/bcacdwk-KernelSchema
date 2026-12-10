# cute.arch.barrier · 调用时的参数与作用域（1）

参与线程在指定屏障会合。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a70677ea13adac"></a> 调用未传显式数据参数。 [merge.py 第 268 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L268)

<a id="args-b9fe3f5fb17baf"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`：`barrier_id=self.compute_sync_bar_id`，`number_of_threads=self.num_compute_warps * self.threads_per_warp`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2653 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2653)

<a id="args-c7f7ccf123c3df"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`barrier_id=self.cta_sync_bar_id`，`number_of_threads=self.threads_per_cta`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 982 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L982)

<a id="args-37b7dbe73b285d"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`barrier_id=self.epilogue_sync_bar_id`，`number_of_threads=self.num_compute_warps * self.threads_per_warp`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1494 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1494)

<a id="args-e418b7555769eb"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`barrier_id=5`，`number_of_threads=cta_threads`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3043 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3043)

<a id="args-a7c445879076ed"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`barrier_id=6`，`number_of_threads=cta_threads`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3087 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3087)

<a id="args-5e15e11cfba797"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`barrier_id=3`，`number_of_threads=128`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2259 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2259)

<a id="args-aad5bca0b0780d"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`barrier_id=self.schedule.cta_sync_bar_id`，`number_of_threads=self.schedule.threads_per_cta`。 [prefill.py 第 464 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L464)

<a id="args-e80cbec05d4d8d"></a> `CPDeltaRuleMNPrecomputeSm90._math_order_wait`：`barrier_id=NamedBarrier.MATH_WG0`，`number_of_threads=256`。 [delta_rule_cp_sm90.py 第 625 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L625)

<a id="args-e5045d80ab3b9d"></a> `CPDeltaRuleMNPrecomputeSm90._math_order_wait`：`barrier_id=NamedBarrier.MATH_WG1`，`number_of_threads=256`。 [delta_rule_cp_sm90.py 第 627 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L627)

<a id="args-f29120d3faed0a"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`barrier_id=NamedBarrier.MATH_SYNC`，`number_of_threads=128`。 [delta_rule_cp_sm90.py 第 429 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L429)

<a id="args-431a0bc685c457"></a> `ChunkDeltaRuleFwdH.kernel`：`barrier_id=0`，`number_of_threads=self.threads_per_cta`。 [chunk_delta_h_sm100.py 第 773 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L773)

<a id="args-756102ec54cdc4"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`barrier_id=barrier_id`，`number_of_threads=128`。 [collective_inverse_hmma.py 第 353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L353)

<a id="args-fda7c1f52283e4"></a> `CollectiveInverse.run`：`barrier_id=barrier_id`，`number_of_threads=128`。 [collective_inverse_hmma.py 第 386 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L386)

<a id="args-5966a1dec6f32f"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg1_one_m_block`：`barrier_id=int(NamedBarrierBwd.PEmpty)`，`number_of_threads=self.num_mma_threads`。 [_dkdv_d512_sm90.py 第 1216 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1216)

<a id="args-3d3ad3d4734d63"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg2_one_m_block`：`barrier_id=int(NamedBarrierBwd.PFull)`，`number_of_threads=self.num_mma_threads`。 [_dkdv_d512_sm90.py 第 1487 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1487)

<a id="args-4169a80ae5f6e1"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg2_one_m_block`：`barrier_id=int(NamedBarrierBwd.dSLocal)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dkdv_d512_sm90.py 第 1511 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1511)

<a id="args-552bb6c8d3b4b7"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dK_slice`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dkdv_d512_sm90.py 第 1688 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1688)

<a id="args-e6dd841528d2b1"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dK_slice`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG3)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dkdv_d512_sm90.py 第 1704 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1704)

<a id="args-55f7e5e7528af5"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dV_slice`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dkdv_d512_sm90.py 第 1619 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1619)

<a id="args-842c47d8568355"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dV_slice`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG2)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dkdv_d512_sm90.py 第 1629 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1629)

<a id="args-2430aaa6bc31c1"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dkdv_d512_sm90.py 第 967 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L967)

<a id="args-4dfc5f46518ca0"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg1`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dkdv_d512_sm90.py 第 1134 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1134)

<a id="args-8d4847ff0daabd"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg2`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dkdv_d512_sm90.py 第 1417 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1417)

<a id="args-402e1deb9fc107"></a> `FFPAAttnBwdDKDVSm90SplitD.zero_v_tail_smem_wg2`：`barrier_id=int(NamedBarrierBwd.VTailZero)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dkdv_d512_sm90.py 第 1566 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1566)

<a id="args-4e46ac14839b2c"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg1_one_m_block`：`barrier_id=int(NamedBarrierBwd.PEmpty)`，`number_of_threads=self.num_mma_threads`。 [_dkdv_d384_sm90.py 第 1653 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1653)

<a id="args-54640032b5e41e"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg2_one_m_block`：`barrier_id=int(NamedBarrierBwd.PFull)`，`number_of_threads=self.num_mma_threads`。 [_dkdv_d384_sm90.py 第 2004 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2004)

<a id="args-aaa532ca79bc8c"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg2_one_m_block`：`barrier_id=int(NamedBarrierBwd.dSLocal)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dkdv_d384_sm90.py 第 2028 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2028)

<a id="args-58b2a8467aa155"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_slice`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dkdv_d384_sm90.py 第 2212 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2212)

<a id="args-16ed92002ba6a9"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_slice`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG3)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dkdv_d384_sm90.py 第 2223 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2223)

<a id="args-933b95f1b52ea9"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_tail_slice`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dkdv_d384_sm90.py 第 2336 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2336)

<a id="args-461dc922a26702"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_tail_slice`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG3)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dkdv_d384_sm90.py 第 2347 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2347)

<a id="args-716218ec354fc9"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_slice`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dkdv_d384_sm90.py 第 2149 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2149)

<a id="args-118c1cac3ac7d2"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_slice`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG2)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dkdv_d384_sm90.py 第 2156 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2156)

<a id="args-f91a846a612963"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_tail_slice`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dkdv_d384_sm90.py 第 2274 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2274)

<a id="args-843a26d5e666f6"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_tail_slice`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG2)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dkdv_d384_sm90.py 第 2281 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2281)

<a id="args-ec9fdc986e5475"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dkdv_d384_sm90.py 第 1335 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1335)

<a id="args-4931232f78fe87"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg1`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dkdv_d384_sm90.py 第 1552 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1552)

<a id="args-95b17c86cf20ce"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg2`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dkdv_d384_sm90.py 第 1915 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1915)

<a id="args-09a811321689cc"></a> `FFPAAttnBwdDKDVSm90SplitDD384.zero_v_tail_smem_wg2`：`barrier_id=int(NamedBarrierBwd.VTailZero)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dkdv_d384_sm90.py 第 2102 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2102)

<a id="args-d47edae98ef93d"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block`：`barrier_id=int(NamedBarrierBwd.PEmpty)`，`number_of_threads=self.num_mma_threads`。 [_dq_d512_sm90.py 第 1264 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1264)

<a id="args-805812803dc0ab"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block`：`barrier_id=int(NamedBarrierBwd.dSFull)`，`number_of_threads=self.num_mma_threads`。 [_dq_d512_sm90.py 第 1279 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1279)

<a id="args-17a9279c34e828"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg2_one_n_block`：`barrier_id=int(NamedBarrierBwd.PFull)`，`number_of_threads=self.num_mma_threads`。 [_dq_d512_sm90.py 第 1609 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1609)

<a id="args-0ffaf3d0ce3e6c"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg2_one_n_block`：`barrier_id=int(NamedBarrierBwd.dSEmpty)`，`number_of_threads=self.num_mma_threads`。 [_dq_d512_sm90.py 第 1627 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1627)

<a id="args-3443fc0c02da3c"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg2_one_n_block`：`barrier_id=int(NamedBarrierBwd.dSLocal)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dq_d512_sm90.py 第 1637 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1637)

<a id="args-7c074bcab1f96c"></a> `FFPAAttnBwdDQSm90SplitD.epilogue_dQ_half_slice`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dq_d512_sm90.py 第 1786 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1786)

<a id="args-1951ff99bb5eb5"></a> `FFPAAttnBwdDQSm90SplitD.epilogue_dQ_half_slice`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG2 if is_front_wg else NamedBarrierBwd.WarpSchedulerWG3)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dq_d512_sm90.py 第 1815 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1815)

<a id="args-1a39180818cb9c"></a> `FFPAAttnBwdDQSm90SplitD.load`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dq_d512_sm90.py 第 985 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L985)

<a id="args-d11977d811c19a"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg1`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dq_d512_sm90.py 第 1159 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1159)

<a id="args-1102ac41fd58ba"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg1`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dq_d512_sm90.py 第 1169 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1169)

<a id="args-0362fd62e34d57"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dq_d512_sm90.py 第 1495 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1495)

<a id="args-b22d349648de12"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dq_d512_sm90.py 第 1505 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1505)

<a id="args-6c5a731d59a3f0"></a> `FFPAAttnBwdDQSm90SplitD.zero_kv_tail_smem_wg2`：`barrier_id=int(NamedBarrierBwd.VTailZero)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dq_d512_sm90.py 第 1729 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1729)

<a id="args-cf47fa5b46bbb8"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg1_one_n_block`：`barrier_id=int(NamedBarrierBwd.PEmpty)`，`number_of_threads=self.num_mma_threads`。 [_dq_d384_sm90.py 第 1470 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1470)

<a id="args-1185a0d76dd667"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg1_one_n_block`：`barrier_id=int(NamedBarrierBwd.dSFull)`，`number_of_threads=self.num_mma_threads`。 [_dq_d384_sm90.py 第 1485 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1485)

<a id="args-d592f9798d2bb4"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block`：`barrier_id=int(NamedBarrierBwd.PFull)`，`number_of_threads=self.num_mma_threads`。 [_dq_d384_sm90.py 第 1853 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1853)

<a id="args-13f00e9900b87c"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block`：`barrier_id=int(NamedBarrierBwd.dSEmpty)`，`number_of_threads=self.num_mma_threads`。 [_dq_d384_sm90.py 第 1871 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1871)

<a id="args-b38c4e12980944"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block`：`barrier_id=int(NamedBarrierBwd.dSLocal)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dq_d384_sm90.py 第 1881 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1881)

<a id="args-3a451fd9103ba0"></a> `FFPAAttnBwdDQSm90SplitDD384.epilogue_dQ_half_slice`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dq_d384_sm90.py 第 2019 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L2019)

<a id="args-e81e46872af2b0"></a> `FFPAAttnBwdDQSm90SplitDD384.epilogue_dQ_half_slice`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG2 if is_front_wg else NamedBarrierBwd.WarpSchedulerWG3)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dq_d384_sm90.py 第 2040 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L2040)

<a id="args-a8d249f9f08053"></a> `FFPAAttnBwdDQSm90SplitDD384.epilogue_dQ_half_slice`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG2)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dq_d384_sm90.py 第 2075 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L2075)

<a id="args-9354985c9111e4"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dq_d384_sm90.py 第 1159 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1159)

<a id="args-0aac68b4c5ce7b"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg1`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dq_d384_sm90.py 第 1342 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1342)

<a id="args-434d5aba82a9df"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg1`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dq_d384_sm90.py 第 1352 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1352)

<a id="args-7e50f8718199a0"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`：`barrier_id=int(NamedBarrierBwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_dq_d384_sm90.py 第 1710 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1710)

[返回cute.arch.barrier 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
