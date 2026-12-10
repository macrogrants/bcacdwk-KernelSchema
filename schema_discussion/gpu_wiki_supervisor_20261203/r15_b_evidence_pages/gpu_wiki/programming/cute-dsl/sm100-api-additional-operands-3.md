# SM100 · 算法实参和分发对象（3）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-07ef0501c1ead13"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3685)

<a id="operand-ab7d9481b0969d3"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(16)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3685)

<a id="operand-d5ce3f265f06ab2"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3705)

<a id="operand-3c3ae42bdad52ce"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3709)

<a id="operand-7c1b9471fc335ec"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3757)

<a id="operand-521f77a9323f906"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3761)

<a id="operand-da68c3aa8f7b35b"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `self.dK_reduce_ncol`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3950)

<a id="operand-c0426198d0b92b7"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(self.dK_reduce_ncol)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3950)

<a id="operand-11183cc011d78e1"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3987)

<a id="operand-4055d23c95a9627"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。对两个 FP32 lane 分别乘法。实参 `(tdKVrdKV_t2r[2 * i], tdKVrdKV_t2r[2 * i + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3992)

<a id="operand-eaa6e32db75be89"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L4001)

<a id="operand-87c76a3a06d0f04"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L4023)

<a id="operand-8e739c00b805ee0"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `self.dK_reduce_ncol`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3890)

<a id="operand-ec6989b49f39930"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(self.dK_reduce_ncol)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3890)

<a id="operand-44cc0ecc75ce211"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3927)

<a id="operand-1be3c20e21a0918"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。对两个 FP32 lane 分别乘法。实参 `(tdKVrdKV_t2r[2 * i], tdKVrdKV_t2r[2 * i + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3932)

<a id="operand-3eaa1b2c93b9f71"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3941)

<a id="operand-dc5c1eff9910861"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3963)

<a id="operand-13d42f4dd631fb3"></a> `FlashAttentionBackwardSm100.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1087)

<a id="operand-8dee008a09dc677"></a> `FlashAttentionBackwardSm100.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwdSm100.TmemPtr), num_threads=cute.arch.WARP_SIZE * len((self.mma_warp_id, *self.compute_warp_ids, *self.reduce_warp_ids))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1149)

<a id="operand-19b8c855c06ca1e"></a> `FlashAttentionBackwardSm100.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1077)

<a id="operand-8d383209cbceaae"></a> `FlashAttentionBackwardSm100.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwdSm100.TmemPtr), num_threads=cute.arch.WARP_SIZE * len((self.mma_warp_id, *self.compute_warp_ids, *self.reduce_warp_ids))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1139)

<a id="operand-54e40084331920a"></a> `FlashAttentionBackwardSm100.load`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1740)

<a id="operand-7b8b11609afe7d1"></a> `FlashAttentionBackwardSm100.load`。等当前 stage 变为空闲，取得生产槽。实参 `producer_state_dO_dPsum, extra_tx_count=self.tma_copy_bytes['V'] + self.tma_copy_bytes['dO'] if const_expr(tma_atom_dOt is not None) else self.tma_copy_bytes['V']`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2088)

<a id="operand-1e2b1ea9a88f20d"></a> `FlashAttentionBackwardSm100.load`。等当前 stage 变为空闲，取得生产槽。实参 `producer_state_dO_dPsum, extra_tx_count=self.tma_copy_bytes['dO'] if const_expr(tma_atom_dOt is not None) else 0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2148)

<a id="operand-f8f4a35a8d02e74"></a> `FlashAttentionBackwardSm100.load`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1737)

<a id="operand-1112130abbc1bc9"></a> `FlashAttentionBackwardSm100.load`。等当前 stage 变为空闲，取得生产槽。实参 `producer_state_dO_dPsum, extra_tx_count=self.tma_copy_bytes['V'] + self.tma_copy_bytes['dO'] if const_expr(tma_atom_dOt is not None) else self.tma_copy_bytes['V']`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2085)

<a id="operand-eef063d2f9abaae"></a> `FlashAttentionBackwardSm100.load`。等当前 stage 变为空闲，取得生产槽。实参 `producer_state_dO_dPsum, extra_tx_count=self.tma_copy_bytes['dO'] if const_expr(tma_atom_dOt is not None) else 0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2145)

<a id="operand-fc2f395539d73f5"></a> `FlashAttentionBackwardSm100.mma`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2351)

<a id="operand-0a230b8c43f92ca"></a> `FlashAttentionBackwardSm100.mma`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2348)

<a id="operand-43f402231a6ab02"></a> `FlashAttentionBackwardSm100.relay`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1634)

<a id="operand-34ab6c4398bfbcc"></a> `FlashAttentionBackwardSm100.relay`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1631)

<a id="operand-28ccf36f6da845f"></a> `FlashAttentionForwardSm100.__call__`。组合外/内布局及偏移形成新的坐标映射。实参 `sK_layout.inner, 0, cute.make_layout((*sK_layout.outer.shape[:-1], self.kv_stage), stride=(*sK_layout.outer.stride[:-1], stage_stride))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L536)

<a id="operand-12c2c960898281f"></a> `FlashAttentionForwardSm100.__call__`。组合外/内布局及偏移形成新的坐标映射。实参 `sV_layout.inner, 0, cute.make_layout((*sV_layout.outer.shape[:-1], self.kv_stage), stride=(*sV_layout.outer.stride[:-1], stage_stride))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L544)

<a id="operand-440cefca6dd673d"></a> `FlashAttentionForwardSm100.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mQ, cute.select(sQ_layout, mode=[0, 1, 2]), self.mma_tiler_qk, tiled_mma_qk, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L576)

<a id="operand-0dd33ed9054c199"></a> `FlashAttentionForwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mK, cute.select(sK_layout, mode=[0, 1, 2]), self.mma_tiler_qk, tiled_mma_qk, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L598)

<a id="operand-fb8c070ba3ea5a4"></a> `FlashAttentionForwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mV, cute.select(sV_layout, mode=[0, 1, 2]), self.mma_tiler_pv, tiled_mma_pv, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L607)

<a id="operand-ac9d5f6ec2e0913"></a> `FlashAttentionForwardSm100.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L627)

<a id="operand-aa38a3cd3e46c2c"></a> `FlashAttentionForwardSm100.__call__`。组合外/内布局及偏移形成新的坐标映射。实参 `sK_layout.inner, 0, cute.make_layout((*sK_layout.outer.shape[:-1], self.kv_stage), stride=(*sK_layout.outer.stride[:-1], stage_stride))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L449)

<a id="operand-aa6a1a1bbbd1517"></a> `FlashAttentionForwardSm100.__call__`。组合外/内布局及偏移形成新的坐标映射。实参 `sV_layout.inner, 0, cute.make_layout((*sV_layout.outer.shape[:-1], self.kv_stage), stride=(*sV_layout.outer.stride[:-1], stage_stride))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L457)

<a id="operand-8ab066bc7662f40"></a> `FlashAttentionForwardSm100.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mQ, cute.select(sQ_layout, mode=[0, 1, 2]), self.mma_tiler_qk, tiled_mma_qk, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L489)

<a id="operand-64c8792f3aeb4c0"></a> `FlashAttentionForwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mK, cute.select(sK_layout, mode=[0, 1, 2]), self.mma_tiler_qk, tiled_mma_qk, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L511)

<a id="operand-34faebffa792bb3"></a> `FlashAttentionForwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mV, cute.select(sV_layout, mode=[0, 1, 2]), self.mma_tiler_pv, tiled_mma_pv, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L520)

<a id="operand-d2b23a315b4bccd"></a> `FlashAttentionForwardSm100.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L540)

<a id="operand-9ec72fa5fb88431"></a> `FlashAttentionForwardSm100.__call__`。组合外/内布局及偏移形成新的坐标映射。实参 `sK_layout.inner, 0, cute.make_layout((*sK_layout.outer.shape[:-1], self.kv_stage), stride=(*sK_layout.outer.stride[:-1], stage_stride))`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L538)

<a id="operand-63a7421e9b54828"></a> `FlashAttentionForwardSm100.__call__`。组合外/内布局及偏移形成新的坐标映射。实参 `sV_layout.inner, 0, cute.make_layout((*sV_layout.outer.shape[:-1], self.kv_stage), stride=(*sV_layout.outer.stride[:-1], stage_stride))`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L546)

<a id="operand-669276b235bbd24"></a> `FlashAttentionForwardSm100.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mQ, cute.select(sQ_layout, mode=[0, 1, 2]), self.mma_tiler_qk, tiled_mma_qk, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L619)

<a id="operand-ad34a74a00cb195"></a> `FlashAttentionForwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mK, cute.select(sK_layout, mode=[0, 1, 2]), self.mma_tiler_qk, tiled_mma_qk, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L632)

<a id="operand-65eb20c0f97d2ef"></a> `FlashAttentionForwardSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mV, cute.select(sV_layout, mode=[0, 1, 2]), self.mma_tiler_pv, tiled_mma_pv, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L641)

<a id="operand-1689a44afc29310"></a> `FlashAttentionForwardSm100.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L661)

<a id="operand-76a89000ab1c84e"></a> `FlashAttentionForwardSm100.__init__`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L261)

<a id="operand-1efe0d8cd9cb97a"></a> `FlashAttentionForwardSm100.__init__`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L189)

<a id="operand-62cfeb33f582473"></a> `FlashAttentionForwardSm100.__init__`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L213)

<a id="operand-c88d3c49f18eac2"></a> `FlashAttentionForwardSm100.correction_epilogue`。对两个 FP32 lane 分别乘法。实参 `(tOrO_frg[j], tOrO_frg[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2797)

<a id="operand-378f2220eeab956"></a> `FlashAttentionForwardSm100.correction_epilogue`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2801)

<a id="operand-eaf4b5bf8fd3892"></a> `FlashAttentionForwardSm100.correction_epilogue`。对两个 FP32 lane 分别乘法。实参 `(tOrO_frg[j], tOrO_frg[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2564)

<a id="operand-9fa6effad67530e"></a> `FlashAttentionForwardSm100.correction_epilogue`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2568)

<a id="operand-5fce45447282466"></a> `FlashAttentionForwardSm100.correction_epilogue`。对两个 FP32 lane 分别乘法。实参 `(tOrO_frg[j], tOrO_frg[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2968)

<a id="operand-ae0dc01eef3dea2"></a> `FlashAttentionForwardSm100.correction_epilogue`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2972)

<a id="operand-4d8c9284e0d3a87"></a> `FlashAttentionForwardSm100.correction_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2404)

<a id="operand-f43d57e9512704c"></a> `FlashAttentionForwardSm100.correction_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(1)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2404)

<a id="operand-baf4516e32e57b9"></a> `FlashAttentionForwardSm100.correction_loop`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sink_val * LOG2_E - row_max * softmax_scale_log2_eff + max_offset, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2542)

<a id="operand-b31df75bec147d0"></a> `FlashAttentionForwardSm100.correction_loop`。计算近似倒数，精度须以实际误差对照。实参 `row_sum if not acc_O_mn_row_is_zero_or_nan else 1.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2547)

<a id="operand-67bc355a4b76e73"></a> `FlashAttentionForwardSm100.correction_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2186)

<a id="operand-5c68754568a92d8"></a> `FlashAttentionForwardSm100.correction_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(1)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2186)

<a id="operand-cf10798e5bfe5ef"></a> `FlashAttentionForwardSm100.correction_loop`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sink_val * LOG2_E - row_max * softmax_scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2311)

<a id="operand-b3ff3e78a3e77c5"></a> `FlashAttentionForwardSm100.correction_loop`。计算近似倒数，精度须以实际误差对照。实参 `row_sum if not acc_O_mn_row_is_zero_or_nan else 1.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2316)

<a id="operand-3c334a8075accac"></a> `FlashAttentionForwardSm100.correction_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `1`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2520)

<a id="operand-c23d4a181265efb"></a> `FlashAttentionForwardSm100.correction_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(1)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2520)

<a id="operand-47d1ff78c3b8170"></a> `FlashAttentionForwardSm100.correction_loop`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sink_val * LOG2_E - row_max * softmax_scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2683)

<a id="operand-dde86f291e9def8"></a> `FlashAttentionForwardSm100.correction_loop`。计算近似倒数，精度须以实际误差对照。实参 `row_sum if not acc_O_mn_row_is_zero_or_nan else 1.0`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2689)

<a id="operand-a8364ef2c766d50"></a> `FlashAttentionForwardSm100.correction_rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2697)

<a id="operand-e9b14bac693cd04"></a> `FlashAttentionForwardSm100.correction_rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2697)

<a id="operand-8dcc62089b343d2"></a> `FlashAttentionForwardSm100.correction_rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2700)

<a id="operand-f39800049ff43bf"></a> `FlashAttentionForwardSm100.correction_rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2700)

<a id="operand-84a5d54b007b4f9"></a> `FlashAttentionForwardSm100.correction_rescale`。对两个 FP32 lane 分别乘法。实参 `(tOrO_frg[j], tOrO_frg[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2718)

<a id="operand-209bb84a3d67725"></a> `FlashAttentionForwardSm100.correction_rescale`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2723)

<a id="operand-2e9f6fe35629211"></a> `FlashAttentionForwardSm100.correction_rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2464)

<a id="operand-f1feba07eed3201"></a> `FlashAttentionForwardSm100.correction_rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2464)

<a id="operand-d97a92da0a1f0d7"></a> `FlashAttentionForwardSm100.correction_rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2467)

<a id="operand-ab1d221bbb33595"></a> `FlashAttentionForwardSm100.correction_rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2467)

<a id="operand-18cbdea787b4a65"></a> `FlashAttentionForwardSm100.correction_rescale`。对两个 FP32 lane 分别乘法。实参 `(tOrO_frg[j], tOrO_frg[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2485)

<a id="operand-08fcf1d3b6bcd9e"></a> `FlashAttentionForwardSm100.correction_rescale`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2490)

<a id="operand-cbcd876c15e956c"></a> `FlashAttentionForwardSm100.correction_rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2845)

<a id="operand-7bc3186fdf3d0c5"></a> `FlashAttentionForwardSm100.correction_rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2845)

<a id="operand-bcc6a922d002957"></a> `FlashAttentionForwardSm100.correction_rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2849)

<a id="operand-58503a758e2d05d"></a> `FlashAttentionForwardSm100.correction_rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2849)

<a id="operand-75a949417f772b7"></a> `FlashAttentionForwardSm100.correction_rescale`。对两个 FP32 lane 分别乘法。实参 `(tOrO_frg[j], tOrO_frg[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2873)

<a id="operand-8d969b7cb789c74"></a> `FlashAttentionForwardSm100.correction_rescale`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2880)

<a id="operand-b115c111563f03c"></a> `FlashAttentionForwardSm100.kernel`。按阶段连接普通 producer 到 UMMA consumer。实参 `barrier_storage=storage.mbar_load_KV.data_ptr(), num_stages=self.kv_stage, producer_group=load_threads, consumer_group=mma_warp, cta_layout_vmnk=cta_layout_vmnk, defer_sync=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L949)

<a id="operand-aacc128a287232c"></a> `FlashAttentionForwardSm100.kernel`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1187)

<a id="operand-c6f5f1a81ed5fac"></a> `FlashAttentionForwardSm100.kernel`。按阶段连接普通 producer 到 UMMA consumer。实参 `barrier_storage=storage.mbar_load_KV.data_ptr(), num_stages=self.kv_stage, producer_group=load_threads, consumer_group=mma_warp, cta_layout_vmnk=cta_layout_vmnk, defer_sync=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L844)

<a id="operand-3754d92dd56f3c4"></a> `FlashAttentionForwardSm100.kernel`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1029)

<a id="operand-1c19ce416dac3eb"></a> `FlashAttentionForwardSm100.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierFwd.TmemPtr), num_threads=cute.arch.WARP_SIZE * len((self.mma_warp_id, *self.softmax0_warp_ids, *self.softmax1_warp_ids, *self.correction_warp_ids))`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L924)

<a id="operand-affadce906bed4e"></a> `FlashAttentionForwardSm100.kernel`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1205)

<a id="operand-7c75d6321c992fb"></a> `FlashAttentionForwardSm100.offset_kv_smem`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `offset, divby=128 // self.k_dtype.width`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L3071)

<a id="operand-e341ed77e8caa61"></a> `FlashAttentionForwardSm100.offset_kv_smem`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `offset, divby=128 // self.k_dtype.width`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2806)

<a id="operand-1b3f62ea55e928f"></a> `FlashAttentionForwardSm100.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1924)

<a id="operand-0fb9473671e9f51"></a> `FlashAttentionForwardSm100.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1924)

<a id="operand-20260d7eb8e8a61"></a> `FlashAttentionForwardSm100.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1930)

<a id="operand-22567e04921d6bb"></a> `FlashAttentionForwardSm100.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(1)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1930)

<a id="operand-e06e5f53cd05882"></a> `FlashAttentionForwardSm100.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(8 if const_expr(self.q_dtype.width == 8) else 16)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1937)

<a id="operand-555237d98d6f859"></a> `FlashAttentionForwardSm100.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8 if const_expr(self.q_dtype.width == 8) else 16`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1938)

<a id="operand-4a1d900631c9245"></a> `FlashAttentionForwardSm100.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1731)

<a id="operand-f86a1083ca72921"></a> `FlashAttentionForwardSm100.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1731)

<a id="operand-3aa7e4233922dc8"></a> `FlashAttentionForwardSm100.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1737)

<a id="operand-8c2182c8f801b4a"></a> `FlashAttentionForwardSm100.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(1)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1737)

<a id="operand-2200f8f8af73119"></a> `FlashAttentionForwardSm100.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1744)

<a id="operand-752f7e0aa674833"></a> `FlashAttentionForwardSm100.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(16)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1744)

<a id="operand-7a39a1a9a3e54c2"></a> `FlashAttentionForwardSm100.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1981)

[返回SM100 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-14ced4b88)
