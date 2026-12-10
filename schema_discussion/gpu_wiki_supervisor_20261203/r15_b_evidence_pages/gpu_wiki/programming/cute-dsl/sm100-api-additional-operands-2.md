# SM100 · 算法实参和分发对象（2）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-9a8de36d22964d7"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(16)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1746)

<a id="operand-f7e31659fe6476d"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`。对两个 FP32 lane 分别乘法。实参 `(tTMrO[j, (i - 1) % 2], tTMrO[j + 1, (i - 1) % 2]), (scale, scale)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1768)

<a id="operand-f63ba9a6fd43d14"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`。对两个 FP32 lane 分别乘法。实参 `(tTMrO[j, (iter_num - 1) % 2], tTMrO[j + 1, (iter_num - 1) % 2]), (scale, scale)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1777)

<a id="operand-8c21c060d9bb4bc"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1790)

<a id="operand-c26ca69ebf3db02"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L600)

<a id="operand-3aa8e674e187d5a"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1039)

<a id="operand-ea49f2ec5e22f74"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1524)

<a id="operand-24530ffe1e55678"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1548)

<a id="operand-399279b55bbf2f0"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1548)

<a id="operand-0caed6bf5508551"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1557)

<a id="operand-aa468726e7ad6d4"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `2`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1587)

<a id="operand-4efd689f8396fe4"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(2)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1587)

<a id="operand-6392b962ee92a5a"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1598)

<a id="operand-ad88d278608c070"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(tTMEM_LOADrS_ex2[k, j], tTMEM_LOADrS_ex2[k + 1, j]), (scale, scale), (minus_row_max_scale, minus_row_max_scale)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1614)

<a id="operand-ec510efb3efdcfb"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tTMEM_LOADrS_ex2[k, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1620)

<a id="operand-29570949991cc1d"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tTMEM_LOADrS_ex2[k + 1, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1621)

<a id="operand-fde12671b97be64"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tTMEM_LOADrS_ex2[k, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1630)

<a id="operand-120b0087bb89a19"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tTMEM_LOADrS_ex2[k + 1, j], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1633)

<a id="operand-f88a1df70db86a1"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1642)

<a id="operand-2af7cd27ced0592"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1642)

<a id="operand-060249a205695ef"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1662)

<a id="operand-d69af7f668fbf5b"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_scale_, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1666)

<a id="operand-4ea78f6d50866cc"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_0, (tTMEM_LOADrS_frg[j, 0], tTMEM_LOADrS_frg[j + 1, 0])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1677)

<a id="operand-8277eba76c0fb80"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_1, (tTMEM_LOADrS_frg[j, 1], tTMEM_LOADrS_frg[j + 1, 1])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1680)

<a id="operand-b6961c43337cf13"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_2, (tTMEM_LOADrS_frg[j, 2], tTMEM_LOADrS_frg[j + 1, 2])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1683)

<a id="operand-147a1646ef27987"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_3, (tTMEM_LOADrS_frg[j, 3], tTMEM_LOADrS_frg[j + 1, 3])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1686)

<a id="operand-f0484be9710f552"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_0, local_row_sum_1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1689)

<a id="operand-7aaf61c910c5b79"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_2, local_row_sum_3`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1690)

<a id="operand-fb2e3ba2445b3b6"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。对两个 FP32 lane 分别加法。实参 `local_row_sum_0, local_row_sum_2`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1691)

<a id="operand-40f56a4777f0750"></a> `BlackwellFusedMultiHeadAttentionForward.store_sum_max`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1868)

<a id="operand-c398e0df62c8620"></a> `FlashAttentionBackwardSm100.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L590)

<a id="operand-89195e14603bc87"></a> `FlashAttentionBackwardSm100.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mK, cute.select(self.sK_layout, mode=[0, 1, 2]), self.mma_tiler_kq, self.tiled_mma_S, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L604)

<a id="operand-261666a0d3b1da8"></a> `FlashAttentionBackwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `Q_tma_op, mQ, cute.select(self.sQ_layout, mode=[0, 1, 2]), self.mma_tiler_kq, self.tiled_mma_S, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L615)

<a id="operand-f12c98a9e5521ab"></a> `FlashAttentionBackwardSm100.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mV, cute.select(self.sV_layout, mode=[0, 1, 2]), self.mma_tiler_vdo, self.tiled_mma_dP, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L624)

<a id="operand-08d4aead53e99ea"></a> `FlashAttentionBackwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `dO_tma_op, mdO, cute.select(self.sdO_layout, mode=[0, 1, 2]), self.mma_tiler_pdo, self.tiled_mma_dV, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L636)

<a id="operand-07d9c86be83d753"></a> `FlashAttentionBackwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `dO_tma_op, layout_utils.select(mdO, mode=transpose_sh_q), cute.select(self.sdOt_layout, mode=[0, 1, 2]), self.mma_tiler_vdo, self.tiled_mma_dP, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L649)

<a id="operand-2ec568daceb69e9"></a> `FlashAttentionBackwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `Q_tma_op, layout_utils.select(mQ, mode=transpose_sh_q), cute.select(self.sQt_layout, mode=[0, 1, 2]), self.mma_tiler_dsq, self.tiled_mma_dK, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L659)

<a id="operand-0e7abd334ad332d"></a> `FlashAttentionBackwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `Kt_tma_op, layout_utils.select(mK, mode=transpose_sh_k), cute.select(self.sKt_layout, mode=[0, 1, 2]), self.mma_tiler_dsk, self.tiled_mma_dQ, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L672)

<a id="operand-b52a1192d7b3f4e"></a> `FlashAttentionBackwardSm100.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L594)

<a id="operand-41cf429bb38e833"></a> `FlashAttentionBackwardSm100.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mK, cute.select(self.sK_layout, mode=[0, 1, 2]), self.mma_tiler_kq, self.tiled_mma_S, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L608)

<a id="operand-85c1874d02c4beb"></a> `FlashAttentionBackwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `Q_tma_op, mQ, cute.select(self.sQ_layout, mode=[0, 1, 2]), self.mma_tiler_kq, self.tiled_mma_S, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L619)

<a id="operand-5aa39a81334be9a"></a> `FlashAttentionBackwardSm100.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mV, cute.select(self.sV_layout, mode=[0, 1, 2]), self.mma_tiler_vdo, self.tiled_mma_dP, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L628)

<a id="operand-a1535790d62c82b"></a> `FlashAttentionBackwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `dO_tma_op, mdO, cute.select(self.sdO_layout, mode=[0, 1, 2]), self.mma_tiler_pdo, self.tiled_mma_dV, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L640)

<a id="operand-9689354a70872f0"></a> `FlashAttentionBackwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `dO_tma_op, layout_utils.select(mdO, mode=transpose_sh_q), cute.select(self.sdOt_layout, mode=[0, 1, 2]), self.mma_tiler_vdo, self.tiled_mma_dP, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L653)

<a id="operand-f1db9ca5d689c80"></a> `FlashAttentionBackwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `Q_tma_op, layout_utils.select(mQ, mode=transpose_sh_q), cute.select(self.sQt_layout, mode=[0, 1, 2]), self.mma_tiler_dsq, self.tiled_mma_dK, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L663)

<a id="operand-a9b4c648e6cbb8d"></a> `FlashAttentionBackwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `Kt_tma_op, layout_utils.select(mK, mode=transpose_sh_k), cute.select(self.sKt_layout, mode=[0, 1, 2]), self.mma_tiler_dsk, self.tiled_mma_dQ, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L676)

<a id="operand-1362b84ed05e466"></a> `FlashAttentionBackwardSm100.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwdSm100.Compute), num_threads=len(self.compute_warp_ids) * cute.arch.WARP_SIZE`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L155)

<a id="operand-6838d709dbcabb6"></a> `FlashAttentionBackwardSm100.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwdSm100.dQaccReduce), num_threads=len(self.reduce_warp_ids) * cute.arch.WARP_SIZE`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L163)

<a id="operand-e6de44ca62fc6d1"></a> `FlashAttentionBackwardSm100.__init__`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L168)

<a id="operand-2435152346a7b95"></a> `FlashAttentionBackwardSm100.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwdSm100.Compute), num_threads=len(self.compute_warp_ids) * cute.arch.WARP_SIZE`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L158)

<a id="operand-28a615f65ea0ebe"></a> `FlashAttentionBackwardSm100.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwdSm100.dQaccReduce), num_threads=len(self.reduce_warp_ids) * cute.arch.WARP_SIZE`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L166)

<a id="operand-9f1c9ccf924087b"></a> `FlashAttentionBackwardSm100.__init__`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L171)

<a id="operand-9aa2ba18955b928"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L402)

<a id="operand-9cf42d9c0bf3148"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L406)

<a id="operand-01621e3e2ee5d3c"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L405)

<a id="operand-4b267d71073aeed"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L409)

<a id="operand-0084b3e87696d48"></a> `FlashAttentionBackwardSm100.compute_loop`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2867)

<a id="operand-c6301dd0bd658a3"></a> `FlashAttentionBackwardSm100.compute_loop`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2874)

<a id="operand-878e80cfba10043"></a> `FlashAttentionBackwardSm100.compute_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2906)

<a id="operand-f5385c741180b2f"></a> `FlashAttentionBackwardSm100.compute_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2906)

<a id="operand-6c2bf0892a74321"></a> `FlashAttentionBackwardSm100.compute_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2909)

<a id="operand-bbcafb71f0275e3"></a> `FlashAttentionBackwardSm100.compute_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(16)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2909)

<a id="operand-7d64be8e2c4f208"></a> `FlashAttentionBackwardSm100.compute_loop`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2950)

<a id="operand-e7544a6b14fa682"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3060)

<a id="operand-45528927fe13f1d"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3067)

<a id="operand-6df67eb21f2ffb9"></a> `FlashAttentionBackwardSm100.compute_loop`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(tSrS_cur[2 * v], tSrS_cur[2 * v + 1]), (softmax_scale_log2, softmax_scale_log2), (-lse_pair[0], -lse_pair[1])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3124)

<a id="operand-b05216fda186bb5"></a> `FlashAttentionBackwardSm100.compute_loop`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tSrS_cur[2 * v], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3129)

<a id="operand-ed900aace61d26a"></a> `FlashAttentionBackwardSm100.compute_loop`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tSrS_cur[2 * v + 1], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3130)

<a id="operand-8445735edc07dfe"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3133)

<a id="operand-24ae05251605526"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3143)

<a id="operand-30260eaef643a62"></a> `FlashAttentionBackwardSm100.compute_loop`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3144)

<a id="operand-492d5b6e7deb1e9"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3169)

<a id="operand-e25461525f859cf"></a> `FlashAttentionBackwardSm100.compute_loop`。对两个 FP32 lane 分别乘法。实参 `(tSrS_cur[2 * v], tSrS_cur[2 * v + 1]), (tdPrdP_cur[2 * v], tdPrdP_cur[2 * v + 1])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3192)

<a id="operand-aaaf2890d1f985a"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3247)

<a id="operand-95409769b9df29e"></a> `FlashAttentionBackwardSm100.compute_loop`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3264)

<a id="operand-358683d0ad4694e"></a> `FlashAttentionBackwardSm100.compute_loop`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2860)

<a id="operand-410f2e096465fa9"></a> `FlashAttentionBackwardSm100.compute_loop`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2867)

<a id="operand-8bd3c2e4c8b4aac"></a> `FlashAttentionBackwardSm100.compute_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2899)

<a id="operand-6818160279ed30a"></a> `FlashAttentionBackwardSm100.compute_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2899)

<a id="operand-1f38fcd057ada79"></a> `FlashAttentionBackwardSm100.compute_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2902)

<a id="operand-1f3b4e284768d2c"></a> `FlashAttentionBackwardSm100.compute_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(16)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2902)

<a id="operand-847dd9a7b6d71b3"></a> `FlashAttentionBackwardSm100.compute_loop`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2943)

<a id="operand-2f531a295c67d3d"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3051)

<a id="operand-0581598276018bf"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3058)

<a id="operand-74c1608669b000a"></a> `FlashAttentionBackwardSm100.compute_loop`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `(tSrS_cur[2 * v], tSrS_cur[2 * v + 1]), (softmax_scale_log2, softmax_scale_log2), (-lse_pair[0], -lse_pair[1])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3115)

<a id="operand-d2aa0e1a26f4128"></a> `FlashAttentionBackwardSm100.compute_loop`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tSrS_cur[2 * v], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3120)

<a id="operand-9311a8b9911b07c"></a> `FlashAttentionBackwardSm100.compute_loop`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tSrS_cur[2 * v + 1], fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3121)

<a id="operand-6d796f353f58069"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3124)

<a id="operand-b43e4ce94325144"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3134)

<a id="operand-17b57e18999aa72"></a> `FlashAttentionBackwardSm100.compute_loop`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3135)

<a id="operand-65cb2f9029e5b34"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3160)

<a id="operand-c48d445e8a4b983"></a> `FlashAttentionBackwardSm100.compute_loop`。对两个 FP32 lane 分别乘法。实参 `(tSrS_cur[2 * v], tSrS_cur[2 * v + 1]), (tdPrdP_cur[2 * v], tdPrdP_cur[2 * v + 1])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3183)

<a id="operand-2a95eac3e192a8e"></a> `FlashAttentionBackwardSm100.compute_loop`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3235)

<a id="operand-17e91796b98a5c3"></a> `FlashAttentionBackwardSm100.compute_loop`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3252)

<a id="operand-9f00f9cb60b78a1"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3476)

<a id="operand-711c6828586c672"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `self.dQ_reduce_ncol_t2r`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3479)

<a id="operand-d2d104f31c8d6c6"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(self.dQ_reduce_ncol_t2r)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3479)

<a id="operand-72b53642f1b8f0f"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3595)

<a id="operand-5bf46bd7414863b"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3617)

<a id="operand-0dc5840dbfbb93a"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3435)

<a id="operand-0ef2ff2446e66c2"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `self.dQ_reduce_ncol_t2r`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3438)

<a id="operand-bb2aadd2a217d39"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(self.dQ_reduce_ncol_t2r)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3438)

<a id="operand-a498b5513500c95"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3539)

<a id="operand-3903d846b1080c5"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3559)

<a id="operand-885547790a1c4b1"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3744)

<a id="operand-65eccac99e4a8a8"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(16)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3744)

<a id="operand-b7e2755bbba4a5f"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3764)

<a id="operand-fb2021fe91b20f9"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3768)

<a id="operand-1095bb52b707859"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3816)

<a id="operand-05b13312e4aadbd"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3820)

[返回SM100 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-14ced4b88)
