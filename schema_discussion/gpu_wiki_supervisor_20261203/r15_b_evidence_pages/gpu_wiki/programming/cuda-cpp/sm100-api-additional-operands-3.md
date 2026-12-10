# SM100 · 算法实参和分发对象（3）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-63b06c5ac065f03"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got o_intra consumer={}', idx, o_intra_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3244)

<a id="operand-13c2eafd5ec1684"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3248)

<a id="operand-f19185dec6d9f28"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got o_inter consumer={}', idx, o_inter_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3255)

<a id="operand-0571009a6b25cde"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3259)

<a id="operand-6e4f23992981764"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got smem_o producer={}', idx, smem_o_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3272)

<a id="operand-faa9142908d677c"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3275)

<a id="operand-88f24fe88e49625"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got kv consumer={}', idx, kv_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3289)

<a id="operand-d5cda6031eb7af7"></a> `KDAChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3293)

<a id="operand-4d13ddd1b12a1f0"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'--------------- before decay KV state chunk idx={}', idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3297)

<a id="operand-260325d602ed371"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'--------------- after decay KV state chunk idx={}', idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3311)

<a id="operand-a97e31bb1d4c49e"></a> `KDAChunkwise.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3322)

<a id="operand-edcb3805d8fe259"></a> `KDAChunkwise.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'chunk idx={}, got kv16 producer={}', idx, kv16_handle.index`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3330)

<a id="operand-4f15122069f2149"></a> `KDAChunkwise.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3336)

<a id="operand-4a1db8361ea15a0"></a> `KDAChunkwise.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3375)

<a id="operand-03da7b63b43cb3f"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3543)

<a id="operand-42386984c9914e2"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3814)

<a id="operand-7139cfdc9fac5bb"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3990)

<a id="operand-78f54d897eb72ac"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4012)

<a id="operand-9715880ad28948d"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4141)

<a id="operand-8251c3fcb582931"></a> `KDAChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4171)

<a id="operand-1ee296c52c41be0"></a> `KDAChunkwise.load_row_mat8x8`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4952)

<a id="operand-c26ae7db481d6f5"></a> `KDAChunkwise.make_s2r_partitions_prologue`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5808)

<a id="operand-b2be4384aa28544"></a> `KDAChunkwise.make_s2r_partitions_v`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5763)

<a id="operand-12d0dd47a72ff89"></a> `KDAChunkwise.s2r_compute_subchunk_operand_A`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `g_val - g_first_val, fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5630)

<a id="operand-16302a6cb4145df"></a> `KDAChunkwise.s2r_compute_subchunk_operand_B`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `g_first_val - g_val, fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5681)

<a id="operand-5bfcd8c5393cfb3"></a> `KDAChunkwise.scale_M_inverse_with_beta`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4814)

<a id="operand-713eca7a38f63ba"></a> `KDAChunkwise.scale_M_inverse_with_beta`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4820)

<a id="operand-5b71faca9015db2"></a> `KDAChunkwise.scale_M_inverse_with_beta`。在兼容的形状与 stride 上合并相邻 mode。实参 `sM_f16.layout, target_profile=(1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4826)

<a id="operand-43b3d4e30f808da"></a> `KDAChunkwise.scale_M_inverse_with_beta`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4867)

<a id="operand-08619bf2e2ff945"></a> `KDAChunkwise.scale_M_inverse_with_beta`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4897)

<a id="operand-50bf6bdc94aada7"></a> `KDAChunkwise.scale_state`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sG_last[i], fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4198)

<a id="operand-747e8ecd180d5cf"></a> `KDAChunkwise.store_row_mat8x8`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4974)

<a id="operand-3d47729cc3772cc"></a> `KDAChunkwise.tmem_load_and_partition_kk`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4384)

<a id="operand-0961e7b43428bef"></a> `KDAChunkwise.tmem_load_and_partition_kk`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(8), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4384)

<a id="operand-605098e3fad3b7c"></a> `KDAChunkwise.tmem_load_and_partition_qk`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4415)

<a id="operand-740ce05469db0d7"></a> `KDAChunkwise.tmem_load_and_partition_qk`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(8), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4415)

<a id="operand-e135a86dba23925"></a> `KDAChunkwise.tmem_load_partition_kv`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4326)

<a id="operand-2bf65ed49e96a96"></a> `KDAChunkwise.tmem_load_partition_kv`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4326)

<a id="operand-3a3dc6f6351d1e6"></a> `KDAChunkwise.tmem_store_and_partition_acc`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4356)

<a id="operand-85747e3818b8cd1"></a> `KDAChunkwise.tmem_store_and_partition_acc`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32), tcgen05.Unpack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4356)

<a id="operand-01330cf61462d67"></a> `LinearAttentionChunkwise.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q, q_smem_layout, self.qk_mma_tiler, qk_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L488)

<a id="operand-fb9283bc6c06a82"></a> `LinearAttentionChunkwise.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, k, k_smem_layout, self.qk_mma_tiler, qk_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L499)

<a id="operand-24859d429721f43"></a> `LinearAttentionChunkwise.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, kt, kv_k_smem_layout, self.kv_mma_tiler, kv_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L508)

<a id="operand-6908447d9470d3f"></a> `LinearAttentionChunkwise.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, v, v_smem_layout, self.vp_mma_tiler, vp_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L518)

<a id="operand-7fc78cb57f71bbd"></a> `LinearAttentionChunkwise.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L160)

<a id="operand-a58d150b851df5a"></a> `LinearAttentionChunkwise._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccQK_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L187)

<a id="operand-ef2fac8038c6b5c"></a> `LinearAttentionChunkwise._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccQK_fake2`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L188)

<a id="operand-a85a7acd0e7cfae"></a> `LinearAttentionChunkwise._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccPV_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L195)

<a id="operand-a204561702733a4"></a> `LinearAttentionChunkwise._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccKV_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L202)

<a id="operand-b681b63d777ac28"></a> `LinearAttentionChunkwise._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccSQ_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L212)

<a id="operand-e3175741a12b1ad"></a> `LinearAttentionChunkwise.apply_mask`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'index_qk, {},{}', index_q, index_k`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1862)

<a id="operand-d063ecc96a6f551"></a> `LinearAttentionChunkwise.epilog_tmem_copy_and_partition`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1794)

<a id="operand-4813b224c86c518"></a> `LinearAttentionChunkwise.epilog_tmem_copy_and_partition`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1794)

<a id="operand-ed0c0f9d9ebded0"></a> `LinearAttentionChunkwise.epilog_tmem_load_and_partition_acc`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1742)

<a id="operand-f0935ac11965f7d"></a> `LinearAttentionChunkwise.epilog_tmem_load_and_partition_acc`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1742)

<a id="operand-7d82b24dc62ae80"></a> `LinearAttentionChunkwise.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L807)

<a id="operand-04364ce03eb1a82"></a> `LinearAttentionChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1306)

<a id="operand-85de0177af35cef"></a> `LinearAttentionChunkwise.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1320)

<a id="operand-65ac79044ae34ef"></a> `LinearAttentionChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1336)

<a id="operand-2f74a47b0c2367b"></a> `LinearAttentionChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1349)

<a id="operand-51eea1aab6df070"></a> `LinearAttentionChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1362)

<a id="operand-53b2b9742f77838"></a> `LinearAttentionChunkwise.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1371)

<a id="operand-2e763df8f4ede6a"></a> `LinearAttentionChunkwise.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1385)

<a id="operand-329302792232034"></a> `LinearAttentionChunkwise.tmem_load_and_partition_qk`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1640)

<a id="operand-ede9c84b37283f1"></a> `LinearAttentionChunkwise.tmem_load_and_partition_qk`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(8), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1640)

<a id="operand-0889e75aee94f27"></a> `LinearAttentionChunkwise.tmem_store_and_partition_acc`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1612)

<a id="operand-babeac0bfd0b624"></a> `LinearAttentionChunkwise.tmem_store_and_partition_acc`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32), tcgen05.Unpack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1612)

<a id="operand-10417d9177b9b5c"></a> `LinearAttentionChunkwise.tmem_store_and_partition_kv`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1590)

<a id="operand-72d5472518118f4"></a> `LinearAttentionChunkwise.tmem_store_and_partition_kv`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(8), tcgen05.Unpack.UNPACK_32b_IN_16b`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1590)

<a id="operand-fa996d4720af245"></a> `LinearAttentionChunkwiseDecay.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q, q_smem_layout, self.qk_mma_tiler, qk_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L581)

<a id="operand-433c59059cbee36"></a> `LinearAttentionChunkwiseDecay.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, k, k_smem_layout, self.qk_mma_tiler, qk_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L592)

<a id="operand-d74f44c6eeb89a9"></a> `LinearAttentionChunkwiseDecay.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, v, v_smem_layout, self.vp_mma_tiler, vp_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L602)

<a id="operand-db2d044436b36c7"></a> `LinearAttentionChunkwiseDecay.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L194)

<a id="operand-5ccd838745c2c22"></a> `LinearAttentionChunkwiseDecay.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=3, num_threads=self.threads_per_warp * len(self.cuda_warp_ids)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L201)

<a id="operand-44c68084b58e501"></a> `LinearAttentionChunkwiseDecay._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccQK_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L230)

<a id="operand-9bdb71ca824bfb8"></a> `LinearAttentionChunkwiseDecay._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccQK_fake2`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L231)

<a id="operand-71c8ad82c957b09"></a> `LinearAttentionChunkwiseDecay._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccPV_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L238)

<a id="operand-56d1ee014ec1f7d"></a> `LinearAttentionChunkwiseDecay._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccKV_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L245)

<a id="operand-e516ea10cf3424b"></a> `LinearAttentionChunkwiseDecay._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtAccSQ_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L255)

<a id="operand-85ebef49a1a4163"></a> `LinearAttentionChunkwiseDecay.apply_decay_mask`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'index_qk[{}], {},{}', i, index_q0, index_k0`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2551)

<a id="operand-9e001168d6b19b5"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_copy_and_partition`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2484)

<a id="operand-2d847fcf2bfb263"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_copy_and_partition`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2484)

<a id="operand-85357ad828b32c7"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_load_and_partition_acc`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2433)

<a id="operand-5bf9470e96ad930"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_load_and_partition_acc`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2433)

<a id="operand-dc371f9381e8ebe"></a> `LinearAttentionChunkwiseDecay.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L922)

<a id="operand-75cbb22c6354e84"></a> `LinearAttentionChunkwiseDecay.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1042)

<a id="operand-e09b876ebd58379"></a> `LinearAttentionChunkwiseDecay.kernel`。计算自然指数。实参 `-decay_s * cutlass.Float32(C), fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1057)

<a id="operand-f470140f97c2adc"></a> `LinearAttentionChunkwiseDecay.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `k_smem_layout_epi, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1145)

<a id="operand-ede9c1a7d573b70"></a> `LinearAttentionChunkwiseDecay.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `k_sml_epi_half, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1179)

<a id="operand-d853ff01e77326f"></a> `LinearAttentionChunkwiseDecay.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `k_sml_epi_single, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1196)

<a id="operand-138aa616f58e8ca"></a> `LinearAttentionChunkwiseDecay.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `k_weighted_epi, target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1204)

<a id="operand-7a0f133c227766b"></a> `LinearAttentionChunkwiseDecay.kernel`。计算自然指数。实参 `-decay_s_cuda * cutlass.Float32(C), fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1713)

<a id="operand-63df15288018e66"></a> `LinearAttentionChunkwiseDecay.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1763)

<a id="operand-ffe3125b6f1f7ec"></a> `LinearAttentionChunkwiseDecay.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1771)

<a id="operand-dbdef5ca72d303b"></a> `LinearAttentionChunkwiseDecay.kernel`。计算自然指数。实参 `-decay_s_cuda * cutlass.Float32(lut_k), fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1779)

<a id="operand-dda3924c171a562"></a> `LinearAttentionChunkwiseDecay.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1780)

<a id="operand-e81792b6ca45f16"></a> `LinearAttentionChunkwiseDecay.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1802)

<a id="operand-e174bfba3f8263c"></a> `LinearAttentionChunkwiseDecay.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1809)

<a id="operand-ed3d7e8c545df8e"></a> `LinearAttentionChunkwiseDecay.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1815)

<a id="operand-15d8f25edcd8928"></a> `LinearAttentionChunkwiseDecay.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1841)

<a id="operand-989b949e23ada6e"></a> `LinearAttentionChunkwiseDecay.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1853)

<a id="operand-b3ec4cabfa4c0ee"></a> `LinearAttentionChunkwiseDecay.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1870)

<a id="operand-0b9631af2808fdd"></a> `LinearAttentionChunkwiseDecay.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1881)

<a id="operand-35beb544eee42ea"></a> `LinearAttentionChunkwiseDecay.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1889)

<a id="operand-67f36166f4db335"></a> `LinearAttentionChunkwiseDecay.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1911)

<a id="operand-ddacbb598cf35c8"></a> `LinearAttentionChunkwiseDecay.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1922)

<a id="operand-b8da51e5f54ac6a"></a> `LinearAttentionChunkwiseDecay.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2002)

<a id="operand-783659c4b9c0bc3"></a> `LinearAttentionChunkwiseDecay.tmem_load_and_partition_qk`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2345)

<a id="operand-a5ebbbdf7ead3af"></a> `LinearAttentionChunkwiseDecay.tmem_load_and_partition_qk`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(8), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2345)

<a id="operand-20862fbfa946cdd"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_acc`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2317)

[返回SM100 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-14ced4b88)
