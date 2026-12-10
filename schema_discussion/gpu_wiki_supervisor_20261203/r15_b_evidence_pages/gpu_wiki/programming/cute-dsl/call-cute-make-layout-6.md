# cute.make_layout · 调用时的参数与作用域（6）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ec47aa23be844b"></a> `FFPAAttnBwdDQSm90SplitD.load`：`1`。 [_dq_d512_sm90.py 第 833 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L833)

<a id="args-9ea3e55310f96a"></a> `FFPAAttnBwdDQSm90SplitDD384._setup_attributes`：`sA_tail_base_layout.outer.shape`，`stride=(sA_tail_base_layout.outer.stride[0], sA_tail_base_layout.outer.stride[1], (0, self.tile_m * self.d_chunk))`。 [_dq_d384_sm90.py 第 182 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L182)

<a id="args-4a1bbe56894933"></a> `FFPAAttnBwdDQSm90SplitDD384._setup_attributes`：`sB_tail_base_layout.outer.shape`，`stride=(sB_tail_base_layout.outer.stride[0], sB_tail_base_layout.outer.stride[1], (0, self.tile_n * self.d_chunk))`。 [_dq_d384_sm90.py 第 210 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L210)

<a id="args-af42b24e50ce92"></a> `FFPAAttnBwdDQSm90SplitDD384.epilogue_dQ_half_slice`：`1`。 [_dq_d384_sm90.py 第 2033 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L2033)

<a id="args-099c52ced869bc"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`：`(self.tile_m, self.A_stage)`，`stride=(1, cute.round_up(self.tile_m, 64))`。 [_dq_d384_sm90.py 第 719 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L719)

<a id="args-326dba3b502dc2"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：`1`。 [_dq_d384_sm90.py 第 962 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L962)

<a id="args-738385e2124b7b"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：`(1, async_copy_elems)`。 [_fwd_generic_sm80.py 第 253 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L253)

<a id="args-e9090a7b928208"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`(self.tile_hdimv,)`，`stride=(0,)`。 [_fwd_generic_sm80.py 第 935 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L935)

<a id="args-b5547ca8d2afb8"></a> `FFPAAttnFwdSm90SplitD.__call__`：`(self.tile_m, self.num_stages_p)`，`stride=(self.num_stages_p + 1, 1)`。 [_fwd_d512_sm90.py 第 394 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L394)

<a id="args-beccc54db1520e"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：`(self.tile_hdimv_half,)`，`stride=(0,)`。 [_fwd_d512_sm90.py 第 1796 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1796)

<a id="args-d08316dcfd144b"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：`1`。 [_fwd_d512_sm90.py 第 1782 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1782)

<a id="args-ab8266f7d7af11"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`self.num_wg_mma`，`stride=self.num_threads_per_warp_group`。 [_fwd_d512_sm90.py 第 1006 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1006)

<a id="args-acf5aee75f1357"></a> `FFPAAttnFwdSm90SplitD.mma_wg2`：`self.num_wg_mma`，`stride=self.num_threads_per_warp_group`。 [_fwd_d512_sm90.py 第 1523 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1523)

<a id="args-754d35d98730d5"></a> `FFPAAttnFwdSm90SplitD.producer`：`1`。 [_fwd_d512_sm90.py 第 904 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L904)

<a id="args-58287b47dbc9d6"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：`(1, async_copy_elems)`。 [_fwd_generic_sm80.py 第 1143 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1143)

<a id="args-39e090472a42c0"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`(self.tile_hdimv,)`，`stride=(0,)`。 [_fwd_generic_sm80.py 第 1806 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1806)

<a id="args-cc2b240c1ed68f"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：`(num_threads_per_warp_group, num_wg_mma)`。 [flash_bwd_postprocess.py 第 162 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L162)

<a id="args-f1deaf8cc8e498"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：`(self.tile_m * self.tile_hdim // dQaccum_reduce_stage, dQaccum_reduce_stage)`。 [flash_bwd_postprocess.py 第 175 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L175)

<a id="args-594e6e136c9a9d"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：`(self.tile_m * self.tile_hdim // num_wg_mma, num_wg_mma)`。 [flash_bwd_postprocess.py 第 165 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L165)

<a id="args-b68e36e9a3f76c"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：`128 // Float32.width`。 [flash_bwd_postprocess.py 第 163 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L163)

<a id="args-cdca47503fbe7d"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：`async_copy_elems_accum`。 [flash_bwd_postprocess.py 第 149 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L149)

<a id="args-bfd341a73adf87"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：`self.num_threads`。 [flash_bwd_postprocess.py 第 148 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L148)

<a id="args-5ee6054787d6cf"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：`self.tile_m * self.tile_hdim`。 [flash_bwd_postprocess.py 第 156 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L156)

<a id="args-61619283119821"></a> `FlashAttentionBackwardPostprocess.kernel`：`(1, 128 // self.dtype.width)`。 [flash_bwd_postprocess.py 第 547 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L547)

<a id="args-891cc92d32636c"></a> `FlashAttentionBackwardPostprocess.kernel`：`(self.num_threads, 1)`。 [flash_bwd_postprocess.py 第 546 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L546)

<a id="args-07e064d4aeb37e"></a> `FlashAttentionBackwardPostprocess.kernel`：`cute.size(sdQaccum)`。 [flash_bwd_postprocess.py 第 312 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L312)

<a id="args-ea1a132da9227d"></a> `FlashAttentionBackwardPostprocess.kernel`：`sdQaccum_src.shape`。 [flash_bwd_postprocess.py 第 465 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L465)

<a id="args-728760ca4c104a"></a> `FlashAttentionBackwardPostprocess.kernel`：`shape=(self.tile_m * self.dQ_reduce_ncol, 1)`，`stride=(1, 0)`。 [flash_bwd_postprocess.py 第 428 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L428)

<a id="args-72acfaa1185539"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQsdQaccum.shape`。 [flash_bwd_postprocess.py 第 528 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L528)

<a id="args-daa79c7ee1d5fc"></a> `FlashAttentionBackwardSm100.__call__`：`self.cluster_shape_mnk`。 [flash_bwd_sm100.py 第 546 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L546)

<a id="args-2b243a051dc7fd"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`(self.tile_m * self.dQ_reduce_ncol, self.sdQaccum_stage)`。 [flash_bwd_sm100.py 第 398 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L398)

<a id="args-1470b2dbd9bbfd"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`(self.tile_n * self.dK_reduce_ncol, 2)`。 [flash_bwd_sm100.py 第 435 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L435)

<a id="args-583a1f167fd124"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`shape=(self.tile_m, self.Q_stage)`，`stride=(1, cute.round_up(self.tile_m, 64))`。 [flash_bwd_sm100.py 第 401 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L401)

<a id="args-81c0e9a34f9d29"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`shape=(self.tile_m, self.dO_stage)`，`stride=(1, cute.round_up(self.tile_m, 64))`。 [flash_bwd_sm100.py 第 404 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L404)

<a id="args-f3a2ddd0ab3a3c"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`shape=(self.tile_n, self.tile_m // 2)`。 [flash_bwd_sm100.py 第 396 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L396)

<a id="args-b0e44719f22612"></a> `FlashAttentionBackwardSm100.compute_loop`：`(sdS_layout.shape,)`，`stride=(sdS_layout.stride,)`。 [flash_bwd_sm100.py 第 2940 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2940)

<a id="args-de8aa96037e282"></a> `FlashAttentionBackwardSm100.compute_loop`：`(self.tile_m, self.tile_n, self.Q_stage)`，`stride=(1, 0, cute.round_up(self.tile_m, 64))`。 [flash_bwd_sm100.py 第 2865 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2865)

<a id="args-3039dd36e3c5e7"></a> `FlashAttentionBackwardSm100.compute_loop`：`(self.tile_m, self.tile_n, self.dO_stage)`，`stride=(1, 0, cute.round_up(self.tile_m, 64))`。 [flash_bwd_sm100.py 第 2872 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2872)

<a id="args-b5af5c21dd172b"></a> `FlashAttentionBackwardSm100.compute_loop`：`(self.tile_n, tileP_f32_like)`。 [flash_bwd_sm100.py 第 2895 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2895)

<a id="args-e03a1cc04fcf08"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`1`。 [flash_bwd_sm100.py 第 3933 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3933)

<a id="args-666a99a8864c89"></a> `FlashAttentionBackwardSm100.kernel`：`self.cluster_shape_mnk`。 [flash_bwd_sm100.py 第 1108 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1108)

<a id="args-a8e6c45806473c"></a> `FlashAttentionBackwardSm100.load`：`1`。 [flash_bwd_sm100.py 第 1831 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1831)

<a id="args-9a8467e85f01ce"></a> `FlashAttentionBackwardSm100.load`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [flash_bwd_sm100.py 第 1801 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1801)

<a id="args-c41f287eba1e0d"></a> `FlashAttentionBackwardSm100.load`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [flash_bwd_sm100.py 第 1811 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1811)

<a id="args-053c591897136b"></a> `FlashAttentionBackwardSm80._setup_attributes`：`(1, async_copy_elems)`。 [flash_bwd.py 第 267 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L267)

<a id="args-e396e6b8f6b9bc"></a> `FlashAttentionBackwardSm80._setup_attributes`：`(self.m_block_size, self.n_block_size, self.num_stages_Q)`，`stride=(1, 0, cute.round_up(self.m_block_size, 64))`。 [flash_bwd.py 第 221 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L221)

<a id="args-fccef67d21e97a"></a> `FlashAttentionBackwardSm80._setup_attributes`：`(self.m_block_size, self.num_stages_Q)`，`stride=(1, cute.round_up(self.m_block_size, 64))`。 [flash_bwd.py 第 217 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L217)

<a id="args-c963e2da08f43c"></a> `FlashAttentionBackwardSm80._setup_attributes`：`(self.n_block_size, self.m_block_size, self.num_stages_Q)`，`stride=(0, 1, cute.round_up(self.m_block_size, 64))`。 [flash_bwd.py 第 225 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L225)

<a id="args-4dad2b3018d888"></a> `FlashAttentionBackwardSm80._setup_attributes`：`1`。 [flash_bwd.py 第 301 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L301)

<a id="args-0e556fab2fafc9"></a> `FlashAttentionBackwardSm80._setup_attributes`：`async_copy_elems_accum`。 [flash_bwd.py 第 294 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L294)

<a id="args-dd9f9ddf045f67"></a> `FlashAttentionBackwardSm80._setup_attributes`：`self.num_threads`。 [flash_bwd.py 第 293 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L293)

<a id="args-28932c5181d9b3"></a> `FlashAttentionBackwardSm90._setup_attributes`：`(self.num_threads_per_warp_group, self.num_wg_dQ)`。 [flash_bwd_sm90.py 第 244 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L244)

<a id="args-4976e25de442a8"></a> `FlashAttentionBackwardSm90._setup_attributes`：`(self.tile_m * self.tile_hdim // self.num_wg_dQ, self.num_wg_dQ)`。 [flash_bwd_sm90.py 第 237 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L237)

<a id="args-62e80098dd97fe"></a> `FlashAttentionBackwardSm90._setup_attributes`：`128 // Float32.width`。 [flash_bwd_sm90.py 第 245 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L245)

<a id="args-981215718683c9"></a> `FlashAttentionBackwardSm90.dQaccum_store`：`(self.tile_m * self.tile_hdim // self.num_wg_dQ, self.num_wg_dQ)`。 [flash_bwd_sm90.py 第 1803 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1803)

<a id="args-81bbb601f13f92"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`(sdKaccum_shape0, self.num_wg_mma)`。 [flash_bwd_sm90.py 第 1699 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1699)

<a id="args-58b00392a7be7b"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`(sdVaccum_shape0, self.num_wg_mma)`。 [flash_bwd_sm90.py 第 1700 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1700)

<a id="args-86efe58a264109"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`(self.num_threads_per_warp_group, self.num_wg_mma)`。 [flash_bwd_sm90.py 第 1724 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1724)

<a id="args-eedd98e5d81d9d"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`1`。 [flash_bwd_sm90.py 第 1658 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1658)

<a id="args-9b0d6b13016720"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`128 // Float32.width`。 [flash_bwd_sm90.py 第 1725 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1725)

<a id="args-b3cba34b80e590"></a> `FlashAttentionBackwardSm90.kernel`：`(self.tile_m, self.Q_stage)`，`stride=(1, cute.round_up(self.tile_m, 64))`。 [flash_bwd_sm90.py 第 712 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L712)

<a id="args-3a4a60aa2ec485"></a> `FlashAttentionBackwardSm90.kernel`：`(self.tile_m, self.dO_stage)`，`stride=(1, cute.round_up(self.tile_m, 64))`。 [flash_bwd_sm90.py 第 718 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L718)

<a id="args-a03813fe5980c5"></a> `FlashAttentionBackwardSm90.load`：`1`。 [flash_bwd_sm90.py 第 912 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L912)

<a id="args-8a7e58379aac76"></a> `FlashAttentionBackwardSm90.mma`：`self.num_wg_mma`，`stride=self.num_threads_per_warp_group`。 [flash_bwd_sm90.py 第 1142 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1142)

<a id="args-131cf1eaf9a484"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`tdQsdQaccum.shape`。 [flash_bwd_sm90.py 第 1593 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1593)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
