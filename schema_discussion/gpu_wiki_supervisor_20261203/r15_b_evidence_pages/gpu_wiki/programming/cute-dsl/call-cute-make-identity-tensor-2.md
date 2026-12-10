# cute.make_identity_tensor · 调用时的参数与作用域（2）

生成携带逻辑坐标的 tensor，便于边缘谓词比较。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-4f755bbd1f52b3"></a> `FFPAAttnFwdSm80SplitD.load_K`：`(self.tile_n, self.tile_hdim)`。 [_fwd_generic_sm80.py 第 858 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L858)

<a id="args-c3c34410fc983c"></a> `FFPAAttnFwdSm80SplitD.load_Q`：`(self.tile_m, self.tile_hdim)`。 [_fwd_generic_sm80.py 第 841 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L841)

<a id="args-76336bae574c39"></a> `FFPAAttnFwdSm80SplitD.load_V`：`(self.tile_n, self.tile_hdimv)`。 [_fwd_generic_sm80.py 第 875 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L875)

<a id="args-ca796d361b21e7"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`(self.tile_m, self.tile_hdimv)`。 [_fwd_generic_sm80.py 第 944 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L944)

<a id="args-81437586cc364b"></a> `FFPAAttnFwdSm90SplitD.apply_score_mod`：`(self.tile_m, self.tile_n)`。 [_fwd_d512_sm90.py 第 1860 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1860)

<a id="args-99fd1ce1edce49"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：`(self.tile_m, self.tile_hdimv_half)`。 [_fwd_d512_sm90.py 第 1791 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1791)

<a id="args-c3931d65766058"></a> `FFPAAttnSm80SplitDPersistQ.load_K`：`(self.tile_n, self.tile_hdim)`。 [_fwd_generic_sm80.py 第 1729 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1729)

<a id="args-3abbe64cfb0cbb"></a> `FFPAAttnSm80SplitDPersistQ.load_Q_full`：`(self.tile_m, self.head_dim)`。 [_fwd_generic_sm80.py 第 1710 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1710)

<a id="args-e0f31789846537"></a> `FFPAAttnSm80SplitDPersistQ.load_V`：`(self.tile_n, self.tile_hdimv)`。 [_fwd_generic_sm80.py 第 1746 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1746)

<a id="args-21dc392cf9778e"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`(self.tile_m, self.tile_hdimv)`。 [_fwd_generic_sm80.py 第 1815 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1815)

<a id="args-f80c5ec17395ca"></a> `FlashAttentionBackwardPostprocess.kernel`：`(self.tile_m, self.tile_hdim)`。 [flash_bwd_postprocess.py 第 390 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L390)

<a id="args-804260e054c3f5"></a> `FlashAttentionBackwardPreprocess.kernel`：`blk_shape`。 [flash_bwd_preprocess.py 第 362 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L362)

<a id="args-52cb5a3f988712"></a> `FlashAttentionBackwardSm100.apply_score_mod`：`(cluster_tile_n, self.tile_m)`。 [flash_bwd_sm100.py 第 2764 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2764)

<a id="args-1507a127d00b18"></a> `FlashAttentionBackwardSm100.apply_score_mod`：`(self.tile_n, self.tile_m)`。 [flash_bwd_sm100.py 第 2757 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2757)

<a id="args-768273d098ccc2"></a> `FlashAttentionBackwardSm100.compute_loop`：`(cluster_tile_n, self.tile_hdim)`。 [flash_bwd_sm100.py 第 3405 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3405)

<a id="args-24d4f9ab92120d"></a> `FlashAttentionBackwardSm100.compute_loop`：`(cluster_tile_n, self.tile_hdimv)`。 [flash_bwd_sm100.py 第 3406 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3406)

<a id="args-7b93e71c330961"></a> `FlashAttentionBackwardSm100.compute_loop`：`(cluster_tile_n, self.tile_m)`。 [flash_bwd_sm100.py 第 3201 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3201)

<a id="args-eb73f15ffb54d9"></a> `FlashAttentionBackwardSm100.compute_loop`：`(self.tile_n, self.tile_m)`。 [flash_bwd_sm100.py 第 3190 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3190)

<a id="args-48e61de14e99e2"></a> `FlashAttentionBackwardSm100.compute_loop`：`self.mma_tiler_kq[:2]`。 [flash_bwd_sm100.py 第 2897 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2897)

<a id="args-c403263ec730ad"></a> `FlashAttentionBackwardSm100.compute_loop`：`self.mma_tiler_vdo[:2]`。 [flash_bwd_sm100.py 第 2901 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2901)

<a id="args-314f7d6f6a42e4"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`self.mma_tiler_dsk[:2]`。 [flash_bwd_sm100.py 第 3483 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3483)

<a id="args-81159ed7a13069"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`(self.mma_tiler_dsq[0], self.mma_tiler_dsq[1])`。 [flash_bwd_sm100.py 第 3807 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3807)

<a id="args-0a45c6d9b4ffd3"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`(self.mma_tiler_pdo[0], self.mma_tiler_pdo[1])`。 [flash_bwd_sm100.py 第 3755 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3755)

<a id="args-b04c0ca5af5ffc"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`(cta_group_tile_n, tile_hdim)`。 [flash_bwd_sm100.py 第 3972 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3972)

<a id="args-3c336384f56f4a"></a> `FlashAttentionBackwardSm80.epilogue`：`(self.n_block_size, self.head_dim_padded)`。 [flash_bwd.py 第 1120 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1120)

<a id="args-4f22d3c94c9336"></a> `FlashAttentionBackwardSm80.epilogue`：`(self.n_block_size, self.head_dim_v_padded)`。 [flash_bwd.py 第 1127 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1127)

<a id="args-d8811b5fe2065d"></a> `FlashAttentionBackwardSm80.kernel`：`(self.m_block_size, self.head_dim_padded)`。 [flash_bwd.py 第 718 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L718)

<a id="args-283352c1ea3b6a"></a> `FlashAttentionBackwardSm80.kernel`：`(self.m_block_size, self.head_dim_v_padded)`。 [flash_bwd.py 第 725 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L725)

<a id="args-f1574cc50171ec"></a> `FlashAttentionBackwardSm80.kernel`：`(self.m_block_size,)`。 [flash_bwd.py 第 728 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L728)

<a id="args-3d9acf96879d9f"></a> `FlashAttentionBackwardSm80.load_K`：`(self.n_block_size, self.head_dim_padded)`。 [flash_bwd.py 第 1192 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1192)

<a id="args-06d6d85e668bd5"></a> `FlashAttentionBackwardSm80.load_V`：`(self.n_block_size, self.head_dim_v_padded)`。 [flash_bwd.py 第 1221 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1221)

<a id="args-98e5f8e8e85d84"></a> `FlashAttentionBackwardSm90.apply_score_mod`：`(self.tile_n, self.tile_m) if self.SdP_swapAB else (self.tile_m, self.tile_n)`。 [flash_bwd_sm90.py 第 1030 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1030)

<a id="args-0134694cff7fbe"></a> `FlashAttentionBackwardSm90.apply_score_mod_bwd`：`(self.tile_n, self.tile_m) if self.SdP_swapAB else (self.tile_m, self.tile_n)`。 [flash_bwd_sm90.py 第 1073 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1073)

<a id="args-a588a48814131b"></a> `FlashAttentionForwardBase.epilogue`：`(self.tile_m, self.tile_hdimv)`。 [flash_fwd.py 第 362 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L362)

<a id="args-dfdc8b046b1775"></a> `FlashAttentionForwardBase.load_Q`：`(self.tile_m, self.tile_hdim)`。 [flash_fwd.py 第 466 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L466)

<a id="args-dd91982b7a794b"></a> `FlashAttentionForwardCombine.kernel`：`(self.max_splits, self.tile_m)`。 [flash_fwd_combine.py 第 413 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L413)

<a id="args-0c6fb62a641d5b"></a> `FlashAttentionForwardCombine.kernel`：`(self.tile_m, self.k_block_size)`。 [flash_fwd_combine.py 第 446 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L446)

<a id="args-7d2fecbd03561f"></a> `FlashAttentionForwardSm100._store_O_to_gmem`：`(self.m_block_size, self.head_dim_v_padded)`。 [flash_fwd_sm100.py 第 3003 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3003)

<a id="args-a0d36b1031565b"></a> `FlashAttentionForwardSm100.apply_score_mod`：`(self.m_block_size, self.n_block_size)`。 [flash_fwd_sm100.py 第 3256 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3256)

<a id="args-5c71bc955512c9"></a> `FlashAttentionForwardSm100.correction_epilogue`：`self.mma_tiler_pv[:2]`。 [flash_fwd_sm100.py 第 2923 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2923)

<a id="args-39f98384bfbb86"></a> `FlashAttentionForwardSm100.correction_loop`：`self.mma_tiler_qk[:2]`。 [flash_fwd_sm100.py 第 2508 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2508)

<a id="args-1542733c214f81"></a> `FlashAttentionForwardSm100.correction_rescale`：`self.mma_tiler_pv[:2]`。 [flash_fwd_sm100.py 第 2842 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2842)

<a id="args-c1bac2b1c227b3"></a> `FlashAttentionForwardSm100.softmax_loop`：`self.mma_tiler_qk[:2]`。 [flash_fwd_sm100.py 第 1970 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1970)

<a id="args-64129a57ab7e51"></a> `FlashAttentionForwardSm100.softmax_step`：`self.mma_tiler_qk[:2]`。 [flash_fwd_sm100.py 第 2371 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2371)

<a id="args-da9b340cfa1019"></a> `FlashAttentionForwardSm100.softmax_step`：`tScP_shape`。 [flash_fwd_sm100.py 第 2426 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2426)

<a id="args-8dc21108250c47"></a> `FlashAttentionForwardSm100Simple._store_O_to_gmem`：`(self.m_block_size, self.head_dim_v_padded)`。 [flash_fwd_sm100_trace.py 第 2329 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2329)

<a id="args-af6b6c7e74a443"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`：`self.mma_tiler_pv[:2]`。 [flash_fwd_sm100_trace.py 第 2262 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2262)

<a id="args-e4c25921bfc701"></a> `FlashAttentionForwardSm100Simple.correction_loop`：`self.mma_tiler_qk[:2]`。 [flash_fwd_sm100_trace.py 第 1951 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1951)

<a id="args-093968e9bd5b3b"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`self.mma_tiler_pv[:2]`。 [flash_fwd_sm100_trace.py 第 2181 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2181)

<a id="args-46f2a11a335761"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`self.mma_tiler_qk[:2]`。 [flash_fwd_sm100_trace.py 第 1600 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1600)

<a id="args-40ec5356933784"></a> `FlashAttentionForwardSm100Simple.softmax_step`：`self.mma_tiler_qk[:2]`。 [flash_fwd_sm100_trace.py 第 1826 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1826)

<a id="args-184b9ec433c554"></a> `FlashAttentionForwardSm100Simple.softmax_step`：`tScP_shape`。 [flash_fwd_sm100_trace.py 第 1870 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1870)

<a id="args-3e225ec181abc9"></a> `FlashAttentionForwardSm80.apply_score_mod`：`(self.tile_m, self.tile_n)`。 [flash_fwd.py 第 1210 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L1210)

<a id="args-9e51c253c6bb81"></a> `FlashAttentionForwardSm80.kernel`：`(self.tile_n, self.tile_hdim)`。 [flash_fwd.py 第 889 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L889)

<a id="args-9e9067c5810b40"></a> `FlashAttentionForwardSm80.kernel`：`(self.tile_n, self.tile_hdimv)`。 [flash_fwd.py 第 896 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L896)

<a id="args-751336b244282d"></a> `FlashAttentionForwardSm90.apply_score_mod`：`(self.tile_m, self.tile_n)`。 [flash_fwd_sm90.py 第 1504 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1504)

<a id="args-612a3ec08c3fcd"></a> `FlashAttentionForwardSm90.mma`：`(self.tile_m, self.tile_n)`。 [flash_fwd_sm90.py 第 1236 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1236)

<a id="args-ec9be51b337e0b"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`(self.cta_tile_m, self.hdimv // self.num_hdimv_splits)`。 [flash_fwd_mla_sm100.py 第 2938 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2938)

<a id="args-3b43e896774f70"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`(cta_tile_n, head_dim)`。 [flash_fwd_mla_sm100.py 第 1778 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1778)

<a id="args-93fef70632ce1a"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`self.mma_tiler_QK[:2]`。 [flash_fwd_mla_sm100.py 第 2521 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2521)

<a id="args-af87c0a489228b"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`self.mma_tiler_VdO[:2]`。 [flash_bwd_mla_sm100.py 第 1783 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1783)

<a id="args-19dda67d853394"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`cute.product_each(sdV.shape[:2])`。 [flash_bwd_mla_sm100.py 第 2031 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2031)

<a id="args-faeee50bdd4511"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`self.mma_tiler_PtdOt[:2]`。 [flash_bwd_mla_sm100.py 第 2015 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2015)

<a id="args-84d59f5f75eb72"></a> `FusedAddRMSNormKernel.kernel`：`mX.shape`。 [fused_add_rmsnorm.py 第 289 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L289)

<a id="args-fb21c8c1a3c5f4"></a> `FusedAddRMSNormQuantKernel.kernel`：`mX.shape`。 [fused_add_rmsnorm.py 第 611 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L611)

[返回cute.make_identity_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
