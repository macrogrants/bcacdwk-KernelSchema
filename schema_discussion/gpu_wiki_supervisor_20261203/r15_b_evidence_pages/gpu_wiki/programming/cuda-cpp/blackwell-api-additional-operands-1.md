# BLACKWELL · 算法实参和分发对象（1）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-30aa4903c85bc96"></a> 比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `D_torch.float(), ref, atol=0.01, rtol=0.01`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L603)

<a id="operand-35f007c506f1b57"></a> `DenseGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if a.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L384)

<a id="operand-96a8cb071caa885"></a> `DenseGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if b.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L401)

<a id="operand-356c5d3ed50d20d"></a> `DenseGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if a.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L381)

<a id="operand-1984fec46ad5ba2"></a> `DenseGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if b.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L398)

<a id="operand-1fa21c34fa82efa"></a> `DenseGemmKernel._compute_grid`。向上对齐到给定粒度后再分配或切块。实参 `(cute.ceil_div(c.layout.shape[0], cta_tile_shape_mnk[0]), cute.ceil_div(c.layout.shape[1], cta_tile_shape_mnk[1]), c.layout.shape[2]), cluster_shape_mnl`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1240)

<a id="operand-df87521a0f83d59"></a> `DenseGemmKernel._compute_grid`。向上对齐到给定粒度后再分配或切块。实参 `(cute.ceil_div(c.layout.shape[0], cta_tile_shape_mnk[0]), cute.ceil_div(c.layout.shape[1], cta_tile_shape_mnk[1]), c.layout.shape[2]), cluster_shape_mnl`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1199)

<a id="operand-85f5b190a7819eb"></a> `DenseGemmKernel.epilogue`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1094)

<a id="operand-c2b32e017fda091"></a> `DenseGemmKernel.epilogue`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1053)

<a id="operand-e8501cce01a5bd5"></a> `DenseGemmKernel.epilogue_tma_store`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1006)

<a id="operand-ef9e72c2c602f52"></a> `DenseGemmKernel.epilogue_tma_store`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1034)

<a id="operand-462c3ea8b6d8fd0"></a> `DenseGemmKernel.epilogue_tma_store`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L965)

<a id="operand-51ae1a0947b79a5"></a> `DenseGemmKernel.epilogue_tma_store`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L993)

<a id="operand-3ba9e51c731e8f6"></a> `DenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L498)

<a id="operand-fce65306faf6b55"></a> `DenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=0, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L564)

<a id="operand-d21539ebee85f8e"></a> `DenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L495)

<a id="operand-2eacadc584b915f"></a> `DenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=0, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L562)

<a id="operand-9c69ea73eebde77"></a> `GatedDeltaNetChunkedKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q, q_smem_layout, self.mma_tiler_qk, tiled_mma_qk, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L736)

<a id="operand-13221139a75b430"></a> `GatedDeltaNetChunkedKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, k, k_smem_layout, self.mma_tiler_qk, tiled_mma_qk, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L746)

<a id="operand-087b2089f90fd2e"></a> `GatedDeltaNetChunkedKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, v, v_smem_layout, self.mma_tiler_qkv, tiled_mma_qkv_ss, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L756)

<a id="operand-b627aab50ed0f00"></a> `GatedDeltaNetChunkedKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.threads_per_warp * len((self.mma_warp_id, *self.compute_group_0_warp_ids, *self.compute_group_1_warp_ids))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L271)

<a id="operand-53f10c289e256fb"></a> `GatedDeltaNetChunkedKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_warp * len(self.compute_group_0_warp_ids)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L282)

<a id="operand-c9a3b44b43b6faa"></a> `GatedDeltaNetChunkedKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=3, num_threads=self.threads_per_warp * 2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L286)

<a id="operand-f601c4d5d4eac69"></a> `GatedDeltaNetChunkedKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=4, num_threads=self.threads_per_warp * len(self.compute_group_1_warp_ids)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L290)

<a id="operand-c4644361450d9f6"></a> `GatedDeltaNetChunkedKernel._invert_diagonal_NxN`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `row[i], src_row, mask=4294967295, mask_and_clamp=6175`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2629)

<a id="operand-f00e1ea093d47e1"></a> `GatedDeltaNetChunkedKernel._load_initial_state`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2968)

<a id="operand-138a4cd45a99daa"></a> `GatedDeltaNetChunkedKernel._load_initial_state`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2968)

<a id="operand-5c507cc9a9f4d2b"></a> `GatedDeltaNetChunkedKernel._load_initial_state`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3005)

<a id="operand-777b7c5331b9c8d"></a> `GatedDeltaNetChunkedKernel._store_final_state`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3056)

<a id="operand-57c7ff0041feb1b"></a> `GatedDeltaNetChunkedKernel._store_final_state`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3056)

<a id="operand-0db29f7e5cd9710"></a> `GatedDeltaNetChunkedKernel._transform_to_position_independent_layout`。组合外/内布局及偏移形成新的坐标映射。实参 `pisl_swizzle, 0, tensor.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3696)

<a id="operand-0e0e3a38d20b43d"></a> `GatedDeltaNetChunkedKernel.compute_group_0`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2304)

<a id="operand-04e5a60007810bf"></a> `GatedDeltaNetChunkedKernel.compute_group_0`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(8)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2304)

<a id="operand-6f505371462bba5"></a> `GatedDeltaNetChunkedKernel.compute_group_0`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sCumsumlog[coord[0]] - sCumsumlog[coord[1]], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2366)

<a id="operand-1829a0e2e7a4cd3"></a> `GatedDeltaNetChunkedKernel.compute_group_0`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2463)

<a id="operand-bfb58433facd415"></a> `GatedDeltaNetChunkedKernel.compute_group_0`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2563)

<a id="operand-619706253d5c015"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3173)

<a id="operand-830e7abf611ea82"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3173)

<a id="operand-99c0e971a93e572"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3176)

<a id="operand-9fdf60387846f1e"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3176)

<a id="operand-1b1f14446393579"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3204)

<a id="operand-eb6105c6958abd3"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(16)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3204)

<a id="operand-b696ed7ab5094a9"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3234)

<a id="operand-22c49453ff357f3"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(8)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3234)

<a id="operand-cb1bcf246fe704e"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3259)

<a id="operand-89d2834694ac243"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(8)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3259)

<a id="operand-8bfee50b6b15512"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3286)

<a id="operand-19bb8ced4d8dc01"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(8)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3286)

<a id="operand-e3beaeec6438584"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3289)

<a id="operand-8364d337e4d1223"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(8)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3289)

<a id="operand-2f24d5c7a1ed833"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3321)

<a id="operand-0cb97854417130e"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(8)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3321)

<a id="operand-a3ed678a7e026ff"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3388)

<a id="operand-4d9a453623af266"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3403)

<a id="operand-b24dd9f54326e91"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `last_cumsumlog - sCumsumlog[coord[1], 0, gate_handle.index], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3425)

<a id="operand-46364982fd4323f"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3466)

<a id="operand-48a31cb10096a6f"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3492)

<a id="operand-a3fe26109a14b22"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3519)

<a id="operand-e1dfa5004143edd"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3540)

<a id="operand-6e4c1679c3b3fd1"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3560)

<a id="operand-6504891790e4107"></a> `GatedDeltaNetChunkedKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。实参 `num_stages=self.smem_k_stages, producer_group=cg_tma, consumer_group=cg_mma, tx_count=self.tma_k_bytes, barrier_storage=storage.load_k_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1024)

<a id="operand-7827afef339aa39"></a> `GatedDeltaNetChunkedKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。实参 `num_stages=self.smem_q_stages, producer_group=cg_tma, consumer_group=cg_mma, tx_count=self.tma_q_bytes, barrier_storage=storage.load_q_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1033)

<a id="operand-9d3f785cb8e0fb9"></a> `GatedDeltaNetChunkedKernel.kernel`。以 TMA 完成记账衔接生产者和消费者。实参 `num_stages=self.smem_v_stages, producer_group=cg_tma, consumer_group=cg_cg1_v, tx_count=self.tma_v_bytes, barrier_storage=storage.load_v_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1041)

<a id="operand-000a5f90080411c"></a> `GatedDeltaNetChunkedKernel.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `num_stages=self.smem_gate_stages, producer_group=cg_gate, consumer_group=cg_both, barrier_storage=storage.load_gate_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1051)

<a id="operand-73ecce7177da1f7"></a> `GatedDeltaNetChunkedKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `num_stages=self.tmem_kv_acc_stages, producer_group=cg_mma, consumer_group=cg_cg1, barrier_storage=storage.kv_acc_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1068)

<a id="operand-7c71e296f8eecd2"></a> `GatedDeltaNetChunkedKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `num_stages=self.tmem_q_state_acc_stages, producer_group=cg_mma, consumer_group=cg_cg1, barrier_storage=storage.q_state_acc_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1077)

<a id="operand-ed93c8916956460"></a> `GatedDeltaNetChunkedKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `num_stages=self.tmem_shared_acc_stages, producer_group=cg_mma, consumer_group=cg_cg0, barrier_storage=storage.shared_acc_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1086)

<a id="operand-ef77dd9e900e7a1"></a> `GatedDeltaNetChunkedKernel.kernel`。按阶段连接普通 producer 到 UMMA consumer。实参 `num_stages=self.smem_ainv_stages, producer_group=cg_cg0, consumer_group=cg_mma, barrier_storage=storage.ainv_ready_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1095)

<a id="operand-c93074fe394df53"></a> `GatedDeltaNetChunkedKernel.kernel`。按阶段连接普通 producer 到 UMMA consumer。实参 `num_stages=self.smem_qk_stages, producer_group=cg_cg0, consumer_group=cg_mma, barrier_storage=storage.qk_ready_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1104)

<a id="operand-274a2c0a4d358a9"></a> `GatedDeltaNetChunkedKernel.kernel`。按阶段连接普通 producer 到 UMMA consumer。实参 `num_stages=self.tmem_state_inp_stages, producer_group=cg_cg1, consumer_group=cg_mma, barrier_storage=storage.state_inp_ready_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1114)

<a id="operand-579b60eb471ca84"></a> `GatedDeltaNetChunkedKernel.kernel`。按阶段连接普通 producer 到 UMMA consumer。实参 `num_stages=self.tmem_shared_inp_stages, producer_group=cg_cg1, consumer_group=cg_mma, barrier_storage=storage.shared_inp_ready_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1125)

<a id="operand-998190854ee6cde"></a> `GatedDeltaNetChunkedKernel.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `num_stages=self.smem_o_stages, producer_group=cg_cg1, consumer_group=cg_epi, barrier_storage=storage.o_store_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1135)

<a id="operand-67766da770e89e0"></a> `GatedDeltaNetChunkedKernel.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `num_stages=self.smem_group_order_stages, producer_group=cg_cg0, consumer_group=cg_cg1, barrier_storage=storage.group_order_mbar_ptr.data_ptr(), defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1143)

<a id="operand-cdeb9dee930c6c8"></a> `GatedDeltaNetChunkedKernel.kernel`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1223)

<a id="operand-3a98d351b6892a4"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1847)

<a id="operand-4198fac9eb21879"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tGcGate[i][0], batch_end`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1890)

<a id="operand-78c57f3358e9a41"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `tGrGate[col - 1], self.threads_per_warp - 1, mask=4294967295, mask_and_clamp=self.threads_per_warp - 1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1912)

<a id="operand-b01e5e881c22153"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tGrGate[col], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1920)

<a id="operand-ecb25a20d726fe5"></a> `GatedDeltaNetChunkedKernel.transform_partitioned_tensor_layout`。组合外/内布局及偏移形成新的坐标映射。实参 `stored_layout.inner, stored_layout.offset, new_layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3681)

<a id="operand-a67a2e46e47b45c"></a> `MaskedBatchedMatmulCuteDSL.__call__`。把给定指针/引擎和布局组成 view。实参 `a_ptr, layout=cute.make_ordered_layout((self._m, self._k, self._l), order=(0, 1, 2) if self._a_major == 'm' else (1, 0, 2))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3001)

<a id="operand-7f6e903adf4acf5"></a> `MaskedBatchedMatmulCuteDSL.__call__`。把给定指针/引擎和布局组成 view。实参 `b_ptr, layout=cute.make_ordered_layout((self._n, self._k, self._l), order=(0, 1, 2) if self._b_major == 'n' else (1, 0, 2))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3008)

<a id="operand-97f85669777db71"></a> `MaskedBatchedMatmulCuteDSL.__call__`。把给定指针/引擎和布局组成 view。实参 `c_ptr, layout=cute.make_ordered_layout((self._m, self._n, self._l), order=(0, 1, 2) if self._c_major == 'm' else (1, 0, 2))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3015)

<a id="operand-4df8bf413e4ff2d"></a> `PersistentDenseGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if a.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L465)

<a id="operand-0fc5aaa70090211"></a> `PersistentDenseGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if b.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L482)

<a id="operand-114bef3ed1c8a2f"></a> `PersistentDenseGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if a.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L520)

<a id="operand-83a2d4572f41690"></a> `PersistentDenseGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if b.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L537)

<a id="operand-b5e7662df953bfc"></a> `PersistentDenseGemmKernel.epilogue`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1275)

<a id="operand-19d8965b132f3e3"></a> `PersistentDenseGemmKernel.epilogue_tma_store`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1149)

<a id="operand-577414b71d6ea0a"></a> `PersistentDenseGemmKernel.epilogue_tma_store`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.epilog_sync_bar_id, num_threads=32 * len(self.epilog_warp_id)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1153)

<a id="operand-2a2918aea41c2eb"></a> `PersistentDenseGemmKernel.epilogue_tma_store`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1213)

<a id="operand-05f06a4ebd1ac3c"></a> `PersistentDenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L580)

<a id="operand-8cd438f9499cf68"></a> `PersistentDenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_alloc_sync_bar_id, num_threads=32 * len((self.mma_warp_id, *self.epilogue_warp_id))`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L637)

<a id="operand-8cc2ef1ae9ac489"></a> `PersistentDenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_dealloc_sync_bar_id, num_threads=32 * len(self.epilogue_warp_id)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L643)

<a id="operand-ab2ce200ab1bf57"></a> `PersistentDenseGemmKernel.kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L989)

<a id="operand-30f610d7de839f1"></a> `PersistentDenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L635)

<a id="operand-06fe8db9aa26be0"></a> `PersistentDenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_alloc_sync_bar_id, num_threads=32 * len((self.mma_warp_id, *self.epilog_warp_id))`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L692)

<a id="operand-a11f2605c622acc"></a> `PersistentDenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_dealloc_sync_bar_id, num_threads=32 * len(self.epilog_warp_id)`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L698)

<a id="operand-1ddd9ec633e3fff"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a_tensor, a_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L950)

<a id="operand-da0a7d74caa1fe5"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b_tensor, b_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L964)

<a id="operand-7738ecd1bd8117f"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `sfa_op, sfa_tensor, sfa_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.Int16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L980)

<a id="operand-d7cd076ad2775de"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `sfb_op, sfb_tensor, sfb_smem_layout, self.mma_tiler_sfb, tiled_mma_sfb, self.cluster_layout_sfb_vmnk.shape, internal_type=cutlass.Int16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L997)

<a id="operand-5d49ad9d56e02de"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.mma_inst_shape_mnk[1], 128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L722)

<a id="operand-f506cab067bc5f1"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1204)

<a id="operand-aca746180546199"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1265)

<a id="operand-a941b3ae27b61fc"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1269)

<a id="operand-d3d3255afb3bae5"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1438)

<a id="operand-0815cedc8aa5bb7"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAcc_base`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1584)

<a id="operand-b4b68a14a2a0707"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAcc_base`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1599)

<a id="operand-aa0e05def2a0a85"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtSFA`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1600)

<a id="operand-aee3209baaa43d1"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1819)

[返回BLACKWELL 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-9a9112e5e)
