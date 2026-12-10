# SM100 · 算法实参和分发对象（2）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-1c25dc6dfb844c4"></a> `KDAChunkwise.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, g, g_smem_layout, self.qk_mma_tiler, qk_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L713)

<a id="operand-100072d069f5fc9"></a> `KDAChunkwise.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L221)

<a id="operand-762a95b36490155"></a> `KDAChunkwise.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=3, num_threads=self.cuda_core_threads`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L226)

<a id="operand-42f0729f29f2c2e"></a> `KDAChunkwise.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=4, num_threads=32 * len([self.mma_warp_id])`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L231)

<a id="operand-bc53eb6db831dac"></a> `KDAChunkwise.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=5, num_threads=self.cuda_core_subchunk_threads`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L236)

<a id="operand-868204fca495152"></a> `KDAChunkwise._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccQK_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L279)

<a id="operand-2263270ea8a9c80"></a> `KDAChunkwise._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccPV_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L284)

<a id="operand-8cc9a2e30c1eaf2"></a> `KDAChunkwise._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccKV_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L288)

<a id="operand-9667a6b56a9e092"></a> `KDAChunkwise._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccSQ_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L296)

<a id="operand-bdbbcb1aec77ab6"></a> `KDAChunkwise.apply_mask`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'index_qk, {},{}', index_q, index_k`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5399)

<a id="operand-a2fb8fb81c4bd92"></a> `KDAChunkwise.compute_matrix_inverse_64x64`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'---------- Raw first 8x8 block:'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4726)

<a id="operand-018a2dc015273fe"></a> `KDAChunkwise.compute_matrix_inverse_64x64`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'---------- After Stage1, first 8x8 block:'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4747)

<a id="operand-a2779755546def0"></a> `KDAChunkwise.compute_matrix_inverse_64x64`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'-------------- After stage 2 inverse 16x16, first 16x16 block'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4759)

<a id="operand-d1f1f6817eb9b34"></a> `KDAChunkwise.compute_matrix_inverse_64x64`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'-------------- After stage 3 inverse 32x32, first 32x32 block'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4770)

<a id="operand-76d5749d3b17b47"></a> `KDAChunkwise.compute_matrix_inverse_64x64`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'-------------- Final inverse 64x64 block\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4776)

<a id="operand-4add3a667f4b14c"></a> `KDAChunkwise.epilog_tmem_copy_and_partition`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4602)

<a id="operand-9cd5ea7db675d0c"></a> `KDAChunkwise.epilog_tmem_copy_and_partition`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4602)

<a id="operand-62010edd4c2f9e7"></a> `KDAChunkwise.epilog_tmem_load_and_partition_acc`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4550)

<a id="operand-79e2afa9946e3b4"></a> `KDAChunkwise.epilog_tmem_load_and_partition_acc`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4550)

<a id="operand-88de09fc99cb867"></a> `KDAChunkwise.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1151)

<a id="operand-11f517fecd1b7a5"></a> `KDAChunkwise.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `v_smem_layout_epi, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1307)

<a id="operand-e815413570ac3a3"></a> `KDAChunkwise.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `q_smem_layout_epi, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1331)

<a id="operand-835d9a1eaef7e96"></a> `KDAChunkwise.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `q_k_scaled_layout_epi, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1343)

<a id="operand-15d27c73c1bce55"></a> `KDAChunkwise.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `k_smem_layout_epi, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1357)

<a id="operand-b3bed00d6812eb7"></a> `KDAChunkwise.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `g_smem_layout_epi, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1510)

<a id="operand-40fe8599d8e9bcb"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'TMA v producer idx={}, v_handle={}', idx, v_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1627)

<a id="operand-04c45baa058aa9e"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got k2 consumer={}', idx, k_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1773)

<a id="operand-d8a4adfc5eb7753"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got kt2 consumer={}', idx, kt_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1774)

<a id="operand-cd864ad2ec9c3be"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got mma_kk producer={}', idx, mma_kk_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1775)

<a id="operand-254dd06d085377f"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got q2 consumer={}', idx, q_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1793)

<a id="operand-5d757e724d3934a"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got kv16 consumer={}', idx, kv16_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1800)

<a id="operand-4ba15ab13c2f6f0"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got ks producer={}', idx, ks_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1805)

<a id="operand-6b9e5e42e0681a9"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, committed ks={}', idx, ks_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1819)

<a id="operand-cce6681c64f12f7"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got o_inter producer={}', idx, o_inter_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1825)

<a id="operand-f1412ce3543554c"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got s0 producer={}', idx, s0_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1843)

<a id="operand-87b861219eff50a"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got kk consumer={}', idx, kk_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1866)

<a id="operand-a2b98c53ef64c3d"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got v2 consumer={}', idx, v2_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1869)

<a id="operand-e1b7221412653a1"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got pseudo_v producer={}', idx, pseudo_v_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1872)

<a id="operand-4a76f1a4e1af57d"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got o_intra producer={}', idx, o_intra_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1894)

<a id="operand-102cee1cd9ac04f"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'sV_epi before PV mma:\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1900)

<a id="operand-81b84bbbd76193a"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got kv producer={}', idx, kv_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1923)

<a id="operand-b7bc08539efaa96"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'sK_flat before state mma:\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1924)

<a id="operand-ee0812058e83ddb"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'sV_epi before state mma:\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1926)

<a id="operand-0b3d257ba40a443"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'Full sV_epi before state mma:\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1928)

<a id="operand-6c4c154d6239693"></a> `KDAChunkwise.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2270)

<a id="operand-d867adffab669ed"></a> `KDAChunkwise.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `q_sml_epi_half, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2296)

<a id="operand-339d398cfa33313"></a> `KDAChunkwise.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `k_sml_epi_half, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2311)

<a id="operand-2fc44b117876f66"></a> `KDAChunkwise.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `g_sml_epi_half, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2325)

<a id="operand-0c2c5d310a53d36"></a> `KDAChunkwise.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `qks_sml_epi_half, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2339)

<a id="operand-7b750e67eb4972e"></a> `KDAChunkwise.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2401)

<a id="operand-aa8c8b7be1e7533"></a> `KDAChunkwise.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2408)

<a id="operand-97c28ad27ebc0a6"></a> `KDAChunkwise.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tQrG_persists[half_idx][i], fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2477)

<a id="operand-91708eb01fe0542"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2503)

<a id="operand-de4a28c09f4151a"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2570)

<a id="operand-245b60454ded36a"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2590)

<a id="operand-7905f8f09e97638"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2607)

<a id="operand-4d573b383369f23"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2630)

<a id="operand-661e764c3122306"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2653)

<a id="operand-947128fc2188a67"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2664)

<a id="operand-23a53b46f501087"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2685)

<a id="operand-d3a6f1cc599c59c"></a> `KDAChunkwise.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2695)

<a id="operand-b29bac6b030354c"></a> `KDAChunkwise.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `g_last_val - g_i, fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2732)

<a id="operand-b49c7a84608afcf"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2741)

<a id="operand-0a452a039f81b28"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2754)

<a id="operand-e0ed7ac95f10dcb"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2763)

<a id="operand-05e48c03066c940"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2781)

<a id="operand-1137f01e9c596c8"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2799)

<a id="operand-e714022e06e6fe4"></a> `KDAChunkwise.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2816)

<a id="operand-d95639ede4a18e2"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got g consumer={}', idx, g_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2855)

<a id="operand-3fb173ae0d21787"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2860)

<a id="operand-cdd55d236877fb0"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got q consumer={}', idx, q_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2868)

<a id="operand-cbf940d9907c03c"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2872)

<a id="operand-1ff9fa494ce310d"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got k consumer={}', idx, k_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2880)

<a id="operand-263773b72e37456"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2885)

<a id="operand-ef6ce62ce3b2fd0"></a> `KDAChunkwise.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `g_i, fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2917)

<a id="operand-e5f4375b5825108"></a> `KDAChunkwise.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `-g_i, fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2922)

<a id="operand-6c53e06714747a2"></a> `KDAChunkwise.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `g_i, fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2925)

<a id="operand-db4ceca7d8ecfa7"></a> `KDAChunkwise.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `-g_i, fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2930)

<a id="operand-1d207d16dff9c6e"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got k2 producer={}', idx, k2_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2946)

<a id="operand-5b44cd03dfac885"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got kt2 producer={}, g_stage_idx={}', idx, kt2_handle.index, g_stage_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2957)

<a id="operand-e9373a1cb9b2dbd"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got q2 producer={}', idx, q2_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2966)

<a id="operand-86f6504b6b93ea8"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2974)

<a id="operand-ee0938f0dbf52dc"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'-------------------- sQ_flat: q * exp(g)'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2981)

<a id="operand-c4b4d6cde3ad586"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'-------------------- k * exp(g)'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2983)

<a id="operand-511da4dcba87940"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'-------------------- k * exp(-g):'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2986)

<a id="operand-c74b61e7af03e4c"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got mma_kk consumer={}', idx, mma_kk_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3008)

<a id="operand-d77a74d22e92bc1"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3011)

<a id="operand-9e01d1a8dc1e2a6"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got smem_kk producer={}', idx, smem_kk_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3024)

<a id="operand-2bdabf5e75ec0cb"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3029)

<a id="operand-2be32c0aae0dfdd"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'--------------- M after inverse and beta scale:'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3055)

<a id="operand-f6dd70acea54c5b"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got v consumer={}, sV:', idx, v_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3071)

<a id="operand-c3f1ae06374ab4a"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3076)

<a id="operand-9e37add2d727791"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got ks consumer={}', idx, ks_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3092)

<a id="operand-8f6295ba7829b6d"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3097)

<a id="operand-d57adbdd62f6c66"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got v2 producer={}', idx, v2_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3110)

<a id="operand-84b8217d0d068b4"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, V rmem chunk:', idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3118)

<a id="operand-dc22cc3524b9243"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, V-KS rmem chunk:', idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3130)

<a id="operand-1c02734c516f264"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3136)

<a id="operand-6ae893937fe6812"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got pseudo_v consumer={}', idx, pseudo_v_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3152)

<a id="operand-a206e11af225f8c"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3158)

<a id="operand-f8b7c51042a5ba3"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got v3 producer={}', idx, v3_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3166)

<a id="operand-779272a8fdadcc6"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3169)

<a id="operand-d4303a1958c2b32"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'------------ begin pseudov dump, idx={}', idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3177)

<a id="operand-a9e1d7a72904ffc"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'------------ end pseudov dump'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3179)

<a id="operand-5248a66c8799701"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got s0 consumer={}', idx, s0_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3192)

<a id="operand-cdf9a6df3a1c119"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3204)

<a id="operand-b4a6bdb7ad002c1"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got p producer={}', idx, p_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3212)

<a id="operand-bf5329e94978f27"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3219)

<a id="operand-15c62bc2af803b1"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'------- smem QK:'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3236)

<a id="operand-db413780a71e1c6"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'------- smem QK, last row:'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3238)

[返回SM100 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-14ced4b88)
