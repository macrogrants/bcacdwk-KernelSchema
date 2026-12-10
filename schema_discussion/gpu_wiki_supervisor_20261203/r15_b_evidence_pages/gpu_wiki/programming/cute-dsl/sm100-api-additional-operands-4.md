# SM100 · 算法实参和分发对象（4）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-1c124783db4154e"></a> `FlashAttentionForwardSm100.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1981)

<a id="operand-a187d2f09f77d56"></a> `FlashAttentionForwardSm100.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `1`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1987)

<a id="operand-4f5bee0bbcfdd3d"></a> `FlashAttentionForwardSm100.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(1)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1987)

<a id="operand-3c3be1aa7269231"></a> `FlashAttentionForwardSm100.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1994)

<a id="operand-d39e8155a950a1e"></a> `FlashAttentionForwardSm100.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(16)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1994)

<a id="operand-033f2733718536c"></a> `FlashAttentionForwardSm100.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2350)

<a id="operand-c4d756bc36e9b7d"></a> `FlashAttentionForwardSm100.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2353)

<a id="operand-e464ecc0f64afa5"></a> `FlashAttentionForwardSm100.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2133)

<a id="operand-1c66436bed844d3"></a> `FlashAttentionForwardSm100.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2136)

<a id="operand-4bc7f8d1db534fd"></a> `FlashAttentionForwardSm100.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2456)

<a id="operand-8b36714b54dd8e2"></a> `FlashAttentionForwardSm100.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2459)

<a id="operand-c3d20add65e59d8"></a> `FlashAttentionForwardSm100Simple.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mQ, cute.select(sQ_layout, mode=[0, 1, 2]), self.mma_tiler_qk, tiled_mma_qk, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L414)

<a id="operand-d303a418b83eb89"></a> `FlashAttentionForwardSm100Simple.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mK, cute.select(sK_layout, mode=[0, 1, 2]), self.mma_tiler_qk, tiled_mma_qk, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L424)

<a id="operand-d743a8dbc315160"></a> `FlashAttentionForwardSm100Simple.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mV, cute.select(sV_layout, mode=[0, 1, 2]), self.mma_tiler_pv, tiled_mma_pv, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L433)

<a id="operand-9254ba6b3151aff"></a> `FlashAttentionForwardSm100Simple.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L446)

<a id="operand-f3f8fe71fb13510"></a> `FlashAttentionForwardSm100Simple.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mQ, cute.select(sQ_layout, mode=[0, 1, 2]), self.mma_tiler_qk, tiled_mma_qk, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L423)

<a id="operand-c437a771c60736f"></a> `FlashAttentionForwardSm100Simple.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mK, cute.select(sK_layout, mode=[0, 1, 2]), self.mma_tiler_qk, tiled_mma_qk, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L433)

<a id="operand-4b666367e846000"></a> `FlashAttentionForwardSm100Simple.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mV, cute.select(sV_layout, mode=[0, 1, 2]), self.mma_tiler_pv, tiled_mma_pv, cta_layout_vmnk.shape`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L442)

<a id="operand-86d4b0d20da349e"></a> `FlashAttentionForwardSm100Simple.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L455)

<a id="operand-7d9b6f06406e04d"></a> `FlashAttentionForwardSm100Simple.__init__`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L172)

<a id="operand-7080be3384682c0"></a> `FlashAttentionForwardSm100Simple.__init__`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L174)

<a id="operand-e03d49421ff334d"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`。对两个 FP32 lane 分别乘法。实参 `(tOrO_frg[j], tOrO_frg[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2207)

<a id="operand-0bb9cdeb789581d"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2211)

<a id="operand-9fa6ce63414d965"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`。对两个 FP32 lane 分别乘法。实参 `(tOrO_frg[j], tOrO_frg[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2310)

<a id="operand-f3a4c4370091a07"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2314)

<a id="operand-00d80dc9fa0d752"></a> `FlashAttentionForwardSm100Simple.correction_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `1`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1868)

<a id="operand-739364b5cbe0f65"></a> `FlashAttentionForwardSm100Simple.correction_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(1)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1868)

<a id="operand-88d6ea9164d9a73"></a> `FlashAttentionForwardSm100Simple.correction_loop`。计算近似倒数，精度须以实际误差对照。实参 `row_sum if not acc_O_mn_row_is_zero_or_nan else 1.0`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1984)

<a id="operand-dc611f0a0f53050"></a> `FlashAttentionForwardSm100Simple.correction_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `1`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1963)

<a id="operand-16605bd6efaf365"></a> `FlashAttentionForwardSm100Simple.correction_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(1)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1963)

<a id="operand-abc60b6d76b480e"></a> `FlashAttentionForwardSm100Simple.correction_loop`。计算近似倒数，精度须以实际误差对照。实参 `row_sum if not acc_O_mn_row_is_zero_or_nan else 1.0`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2084)

<a id="operand-3c8be26dc52168f"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2083)

<a id="operand-75506682b484027"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2083)

<a id="operand-258631d2df81b2a"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2087)

<a id="operand-e593568028960f9"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2087)

<a id="operand-b8e829b02a6b963"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。对两个 FP32 lane 分别乘法。实参 `(tOrO_frg[j], tOrO_frg[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2112)

<a id="operand-4bb4aab9895767a"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2119)

<a id="operand-6b74bcb74c784d9"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2184)

<a id="operand-d5df8b9666fd387"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2184)

<a id="operand-5ddb5f40b53664d"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2188)

<a id="operand-db3745da4066604"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2188)

<a id="operand-0c69ab505b454dc"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。对两个 FP32 lane 分别乘法。实参 `(tOrO_frg[j], tOrO_frg[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2213)

<a id="operand-661f86508f5181f"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2220)

<a id="operand-14fbf2d1c0f4ff1"></a> `FlashAttentionForwardSm100Simple.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierFwd.TmemPtr), num_threads=cute.arch.WARP_SIZE * len((self.mma_warp_id, *self.softmax0_warp_ids, *self.softmax1_warp_ids, *self.correction_warp_ids))`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L665)

<a id="operand-c88e5f2805f5b5e"></a> `FlashAttentionForwardSm100Simple.kernel`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L895)

<a id="operand-a60c6e02d1612fd"></a> `FlashAttentionForwardSm100Simple.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierFwd.TmemPtr), num_threads=cute.arch.WARP_SIZE * len((self.mma_warp_id, *self.softmax0_warp_ids, *self.softmax1_warp_ids, *self.correction_warp_ids))`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L683)

<a id="operand-7f054a7289d87fc"></a> `FlashAttentionForwardSm100Simple.kernel`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L914)

<a id="operand-f9887212abd8f2d"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1541)

<a id="operand-b7bb2899061ee57"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1541)

<a id="operand-12da8050a9e4319"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `1`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1547)

<a id="operand-3e512402339b0d3"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(1)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1547)

<a id="operand-ba775eef1407aa5"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1555)

<a id="operand-164327f0d6b99bb"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(16)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1555)

<a id="operand-cb0f22c909c5882"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1617)

<a id="operand-a4c5b5908ff6156"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1617)

<a id="operand-dac2b4784a76909"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `1`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1624)

<a id="operand-27e15f3a0f093a5"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(1)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1624)

<a id="operand-d6abde59df62967"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1632)

<a id="operand-67cf0c802a6b1ce"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(16)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1632)

<a id="operand-13def62d8f8f02a"></a> `FlashAttentionForwardSm100Simple.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1807)

<a id="operand-d2f2b97c675d6ae"></a> `FlashAttentionForwardSm100Simple.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1810)

<a id="operand-ef5fe1ea7a2ca21"></a> `FlashAttentionForwardSm100Simple.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1901)

<a id="operand-022332193e936fe"></a> `FlashAttentionForwardSm100Simple.softmax_step`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1904)

<a id="operand-b4118ad67406a29"></a> `FlashAttentionMLAForwardSm100.__call__`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `s, divby=128 // mX.element_type.width`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L394)

<a id="operand-8b0b02493c20e4d"></a> `FlashAttentionMLAForwardSm100.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L618)

<a id="operand-cb6457a896bc56a"></a> `FlashAttentionMLAForwardSm100.__call__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierFwdSm100_MLA2CTA.Cpasync), num_threads=self.num_cpasync_load_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L678)

<a id="operand-3a64efa3c326796"></a> `FlashAttentionMLAForwardSm100.__call__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierFwdSm100_MLA2CTA.Softmax), num_threads=self.num_softmax_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L682)

<a id="operand-f188968165a423c"></a> `FlashAttentionMLAForwardSm100.__call__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierFwdSm100_MLA2CTA.Epilogue), num_threads=self.num_epilogue_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L686)

<a id="operand-1f45b3859c0bced"></a> `FlashAttentionMLAForwardSm100.__call__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierFwdSm100_MLA2CTA.SoftmaxStatsFull), num_threads=self.num_softmax_threads + self.num_epilogue_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L691)

<a id="operand-aed20b9dc5902ea"></a> `FlashAttentionMLAForwardSm100.__call__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierFwdSm100_MLA2CTA.SoftmaxStatsEmpty), num_threads=self.num_softmax_threads + self.num_epilogue_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L695)

<a id="operand-24c1147170eea16"></a> `FlashAttentionMLAForwardSm100.correction_loop`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2909)

<a id="operand-1098a1039a47439"></a> `FlashAttentionMLAForwardSm100.correction_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2920)

<a id="operand-67ea7727ae0afdb"></a> `FlashAttentionMLAForwardSm100.correction_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2920)

<a id="operand-7632c913e937541"></a> `FlashAttentionMLAForwardSm100.correction_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `corr_tile_size`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2924)

<a id="operand-213bb9927b9b7fb"></a> `FlashAttentionMLAForwardSm100.correction_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(corr_tile_size)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2924)

<a id="operand-3f6b119f43d09ef"></a> `FlashAttentionMLAForwardSm100.correction_loop`。计算近似倒数，精度须以实际误差对照。实参 `row_sum if not acc_O_mn_row_is_zero_or_nan else 1.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3045)

<a id="operand-fbeb3590abc145b"></a> `FlashAttentionMLAForwardSm100.correction_loop`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3116)

<a id="operand-17f5b502936b1f9"></a> `FlashAttentionMLAForwardSm100.correction_loop`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3129)

<a id="operand-36dc6e0f8e7935d"></a> `FlashAttentionMLAForwardSm100.correction_rescale`。对两个 FP32 lane 分别乘法。实参 `(tOrO_t2r_frg[j], tOrO_t2r_frg[j + 1]), (scale, scale)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3156)

<a id="operand-15f358836aa9dad"></a> `FlashAttentionMLAForwardSm100.correction_rescale`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3160)

<a id="operand-a3195af0d773bf7"></a> `FlashAttentionMLAForwardSm100.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L809)

<a id="operand-aa377591628555a"></a> `FlashAttentionMLAForwardSm100.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierFwdSm100_MLA2CTA.TmemPtr), num_threads=self.num_mma_threads + self.num_softmax_threads + self.num_epilogue_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L818)

<a id="operand-8c70ad6ade6a6d7"></a> `FlashAttentionMLAForwardSm100.load_cpasync`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1392)

<a id="operand-8ea38b7b7c68f92"></a> `FlashAttentionMLAForwardSm100.softmax_loop`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2516)

<a id="operand-80c1e319de0bd81"></a> `FlashAttentionMLAForwardSm100.softmax_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2526)

<a id="operand-bd5252cc83aa668"></a> `FlashAttentionMLAForwardSm100.softmax_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2526)

<a id="operand-a7831c95e41e417"></a> `FlashAttentionMLAForwardSm100.softmax_loop`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2542)

<a id="operand-bc1ea66985be48e"></a> `FlashAttentionMLAForwardSm100.softmax_step`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2798)

<a id="operand-8657d7f299d1292"></a> `FlashAttentionMLAForwardSm100.softmax_step`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2854)

<a id="operand-63718884ea7f61a"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `s, divby=128 // mX.element_type.width`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L371)

<a id="operand-569f599309f54cc"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwdSm100_MLA2CTA.Cpasync), num_threads=self.num_cpasync_load_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L590)

<a id="operand-858a7a0e681be73"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwdSm100_MLA2CTA.Softmax), num_threads=self.num_softmax_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L594)

<a id="operand-1384b5bc912f499"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwdSm100_MLA2CTA.Epilogue), num_threads=self.num_epilogue_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L598)

<a id="operand-1b57084de70b791"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1766)

<a id="operand-be5e09387e48db4"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `tmem_rep`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1772)

<a id="operand-2f691bfac7bfa2c"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(tmem_rep)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1772)

<a id="operand-bb05138a54aab67"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1886)

<a id="operand-776873b4e1bb0ba"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1904)

<a id="operand-5a2b154c9bcb866"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1929)

<a id="operand-a7ec308309ec772"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1995)

<a id="operand-7f22edd232c9481"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2006)

<a id="operand-c291e39777a7a21"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2006)

<a id="operand-f2a125586f9675e"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2091)

<a id="operand-de0ef7b2638d2c1"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2122)

<a id="operand-52f4e2530cf67d1"></a> `FlashAttentionSparseMLABackwardSm100.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L701)

<a id="operand-b700fa96c3bd954"></a> `FlashAttentionSparseMLABackwardSm100.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwdSm100_MLA2CTA.TmemPtr), num_threads=self.num_mma_threads + self.num_softmax_threads + self.num_epilogue_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L709)

<a id="operand-d53b69187ff264e"></a> `FlashAttentionSparseMLABackwardSm100.load`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1319)

<a id="operand-b35e22ed2382a7d"></a> `FlashAttentionSparseMLABackwardSm100.load_cpasync`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1178)

<a id="operand-45848c4f28bb2a7"></a> `GemmSm100.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `sfa_op, mSFA, sfa_smem_layout, self.mma_tiler, self.tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.Int16`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L662)

<a id="operand-e6a9d8bfd0ef654"></a> `GemmSm100.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `sfb_op, mSFB, sfb_smem_layout, self.mma_tiler_sfb, self.tiled_mma_sfb, self.cluster_layout_sfb_vmnk.shape, internal_type=cutlass.Int16`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L676)

[返回SM100 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-14ced4b88)
