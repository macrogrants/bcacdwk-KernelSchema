# PORTABLE · 算法实参和分发对象（3）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-85cb48f148e1f37"></a> `GemmBase.epilogue`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L160)

<a id="operand-1ef844075c3c21b"></a> `GemmBase.epilogue`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L244)

<a id="operand-483b0c0cbdf3bdc"></a> `GemmSymmetricMixin.epilogue`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L145)

<a id="operand-4f62bdc4f11e75a"></a> `GemmSymmetricMixin.epilogue`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L225)

<a id="operand-b0e7f5d8a60ec38"></a> `GemmTmaBase.make_epi_store_pipeline`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.epi_stage, producer_group=epi_store_producer_group`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L694)

<a id="operand-0e9f18e62fe1062"></a> `GroupedQueryAttentionDecode.__call__`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L299)

<a id="operand-c4c4b42231bd16d"></a> `GroupedQueryAttentionDecode.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mQ_nkl, cute.select(smem_layout_q, mma_modes), tma_tile_mnk, tiled_mma_kq`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L383)

<a id="operand-b533028896f02da"></a> `GroupedQueryAttentionDecode.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mK_mkl, cute.select(smem_layout_k, mma_modes), tma_tile_mnk, tiled_mma_kq`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L390)

<a id="operand-5a4b3a297408c11"></a> `GroupedQueryAttentionDecode.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mV_mkl, cute.select(smem_layout_v, mma_modes), tma_tile_mnk, tiled_mma_vp`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L397)

<a id="operand-b3911a47a93d9ff"></a> `GroupedQueryAttentionDecode.decode`。按 layout 将偏移解释成相应的逻辑坐标。实参 `coord_hb, tiles_hb`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L620)

<a id="operand-75da7c01a874bee"></a> `GroupedQueryAttentionDecode.decode`。按 layout 将偏移解释成相应的逻辑坐标。实参 `coord_hp, tiles_hp`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L621)

<a id="operand-9241b656c5afab9"></a> `GroupedQueryAttentionDecode.decode`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L693)

<a id="operand-3f40a79c35f7add"></a> `GroupedQueryAttentionDecode.decode`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L696)

<a id="operand-770dacf8315c1f1"></a> `GroupedQueryAttentionDecode.decode`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L704)

<a id="operand-8c6ba6cbb79e559"></a> `GroupedQueryAttentionDecode.decode`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。实参 `num_stages=kv_stages, producer_group=tma_group, consumer_group=mma_group, tx_count=kv_stage_bytes, barrier_storage=kv_pipeline_ptr, cta_layout_vmnk=mcast_layout, defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L712)

<a id="operand-a97bfd4cd40fd44"></a> `GroupedQueryAttentionDecode.decode`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `num_stages=s_stages, producer_group=mma_group, consumer_group=softmax_group, barrier_storage=s_pipeline_ptr, defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L724)

<a id="operand-98e088fe87e36d4"></a> `GroupedQueryAttentionDecode.decode`。按阶段连接普通 producer 到 UMMA consumer。实参 `num_stages=p_stages, producer_group=softmax_group, consumer_group=mma_group, barrier_storage=p_pipeline_ptr, defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L734)

<a id="operand-32c076fb8471929"></a> `GroupedQueryAttentionDecode.decode`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `num_stages=o_stages, producer_group=mma_group, consumer_group=correction_group, barrier_storage=o_pipeline_ptr, defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L744)

<a id="operand-d70d38e5202f0f0"></a> `GroupedQueryAttentionDecode.decode`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L840)

<a id="operand-88245198f564c6b"></a> `GroupedQueryAttentionDecode.decode`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtS`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L857)

<a id="operand-292308e29689ef9"></a> `GroupedQueryAttentionDecode.decode`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtL`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L862)

<a id="operand-feab64b8bb9ab2d"></a> `GroupedQueryAttentionDecode.decode`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtO`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L867)

<a id="operand-5e6a1ff242d4b2a"></a> `GroupedQueryAttentionDecode.decode`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L938)

<a id="operand-ce17026403187e5"></a> `GroupedQueryAttentionDecode.decode`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1002)

<a id="operand-caecdbee2001994"></a> `GroupedQueryAttentionDecode.decode`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `tmem_repeat_op_s`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1186)

<a id="operand-31c42f68c545007"></a> `GroupedQueryAttentionDecode.decode`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tmem_repeat_op_s`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1187)

<a id="operand-1cbd17302b428a7"></a> `GroupedQueryAttentionDecode.decode`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `blk_tile_n`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1202)

<a id="operand-90cc9693ff91ebd"></a> `GroupedQueryAttentionDecode.decode`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tmem_repeat_op_l`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1203)

<a id="operand-a83b7dce27694ef"></a> `GroupedQueryAttentionDecode.decode`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tmem_repeat_op_l`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1204)

<a id="operand-efc7002e99b3f90"></a> `GroupedQueryAttentionDecode.decode`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1270)

<a id="operand-c5fb58acffa4ef0"></a> `GroupedQueryAttentionDecode.decode`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1341)

<a id="operand-b1d1fa821b6fc25"></a> `GroupedQueryAttentionDecode.decode`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1354)

<a id="operand-5f9290a79ca0c86"></a> `GroupedQueryAttentionDecode.decode`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `blk_tile_n`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1370)

<a id="operand-4a3f6a86969c924"></a> `GroupedQueryAttentionDecode.decode`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tmem_repeat_op_o`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1371)

<a id="operand-96cf0c2fc1ffd0c"></a> `GroupedQueryAttentionDecode.decode`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tmem_repeat_op_o`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1372)

<a id="operand-e3bcf5833d3f3ec"></a> `GroupedQueryAttentionDecode.decode`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1414)

<a id="operand-dd053521657b2b2"></a> `GroupedQueryAttentionDecode.decode`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `correction_lane, n`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1460)

<a id="operand-b548200ce7de17b"></a> `GroupedQueryAttentionDecode.decode`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1471)

<a id="operand-8280129d0421da0"></a> `GroupedQueryAttentionDecode.decode`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `correction_lane, n`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1498)

<a id="operand-2a63f350d31b12e"></a> `GroupedQueryAttentionDecode.decode`。在选定 warp 参与范围内归约和。实参 `colsum_final[n]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1514)

<a id="operand-a6f866106e528a7"></a> `GroupedQueryAttentionDecode.decode`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1531)

<a id="operand-b24f2e992db23fe"></a> `GroupedQueryAttentionDecode.decode`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1550)

<a id="operand-aa25a10934c6319"></a> `GroupedQueryAttentionDecode.decode`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1604)

<a id="operand-7fe3a9c82151ff4"></a> `GroupedQueryAttentionDecode.decode.colsum_load`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1404)

<a id="operand-4d05c7a365647ee"></a> `GroupedQueryAttentionDecode.reduction_cluster`。按所选浮点规则取较大值。实参 `tRrM_final[j], tRrR[j]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1758)

<a id="operand-72356f6682dd645"></a> `GroupedQueryAttentionDecode.reduction_cluster`。计算近似倒数，精度须以实际误差对照。实参 `colsum[i]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1797)

<a id="operand-3c14528c6d3729e"></a> `GroupedQueryAttentionDecode.reduction_kernel`。按 layout 将偏移解释成相应的逻辑坐标。实参 `coord_hs, (h_q, s_q)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1885)

<a id="operand-0604f61b9b43af4"></a> `GroupedQueryAttentionDecode.reduction_kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1916)

<a id="operand-6be79da9c979ab2"></a> `GroupedQueryAttentionDecode.reduction_kernel`。构造按该初值或参照布局的输入张量，保留显式形状、device 与 dtype。实参 `tCgO, Float32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1925)

<a id="operand-244624bd14de314"></a> `GroupedQueryAttentionDecode.reduction_kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1928)

<a id="operand-0494d004ea7df34"></a> `GroupedQueryAttentionDecode.reduction_kernel`。计算近似倒数，精度须以实际误差对照。实参 `sum_final`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1959)

<a id="operand-0b024b820ad2eea"></a> `GroupedQueryAttentionDecode.reduction_kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1961)

<a id="operand-cf2a6716b9a8ebc"></a> `GroupedQueryAttentionDecode.reduction_none`。计算近似倒数，精度须以实际误差对照。实参 `colsum`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1631)

<a id="operand-7d05a778bdd4a78"></a> `GroupedQueryAttentionDecodePaged.__call__`。查询该接口用于 TMEM 分配的最大列数。实参 `'sm_100'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L257)

<a id="operand-2d586247935ad56"></a> `GroupedQueryAttentionDecodePaged.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, mQ_nkl, cute.select(smem_layout_q, mma_modes), tma_tile_mnk, tiled_mma_kq`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L373)

<a id="operand-47e6662648a1d2d"></a> `GroupedQueryAttentionDecodePaged.decode`。按 layout 将偏移解释成相应的逻辑坐标。实参 `coord_hb, tiles_hb`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L632)

<a id="operand-ddd7d36e42adee0"></a> `GroupedQueryAttentionDecodePaged.decode`。按 layout 将偏移解释成相应的逻辑坐标。实参 `coord_hp, tiles_hp`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L633)

<a id="operand-e7127ec1ea9b43d"></a> `GroupedQueryAttentionDecodePaged.decode`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L652)

<a id="operand-1b81897ec971152"></a> `GroupedQueryAttentionDecodePaged.decode`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L730)

<a id="operand-0ec3c156c2b5caf"></a> `GroupedQueryAttentionDecodePaged.decode`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L733)

<a id="operand-e9b5086dedd941d"></a> `GroupedQueryAttentionDecodePaged.decode`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L741)

<a id="operand-2a5ad7f7e0007e9"></a> `GroupedQueryAttentionDecodePaged.decode`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。实参 `num_stages=kv_stages, producer_group=tma_group, consumer_group=mma_group, tx_count=kv_stage_bytes, barrier_storage=kv_pipeline_ptr, cta_layout_vmnk=mcast_layout, defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L749)

<a id="operand-d3b1dc3c6bcff58"></a> `GroupedQueryAttentionDecodePaged.decode`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `num_stages=self.s_stages, producer_group=mma_group, consumer_group=softmax_group, barrier_storage=s_pipeline_ptr, defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L761)

<a id="operand-9d2e88ee72b2f24"></a> `GroupedQueryAttentionDecodePaged.decode`。按阶段连接普通 producer 到 UMMA consumer。实参 `num_stages=self.p_stages, producer_group=softmax_group, consumer_group=mma_group, barrier_storage=p_pipeline_ptr, defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L771)

<a id="operand-1de6ad6b41aa16f"></a> `GroupedQueryAttentionDecodePaged.decode`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。实参 `num_stages=o_stages, producer_group=mma_group, consumer_group=correction_group, barrier_storage=o_pipeline_ptr, defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L781)

<a id="operand-8d80d6ff46ae809"></a> `GroupedQueryAttentionDecodePaged.decode`。按指定组的到达/释放轮换缓冲 stage。实参 `num_stages=sp_stages, producer_group=softmax_group, consumer_group=skip_group, barrier_storage=sp_pipeline_ptr, defer_sync=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L794)

<a id="operand-b14cb9ed2e5ed16"></a> `GroupedQueryAttentionDecodePaged.decode`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L905)

<a id="operand-0f5db8c64996441"></a> `GroupedQueryAttentionDecodePaged.decode`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtS`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L937)

<a id="operand-d8094dea587afea"></a> `GroupedQueryAttentionDecodePaged.decode`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtL`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L942)

<a id="operand-cfd68fa14c01e42"></a> `GroupedQueryAttentionDecodePaged.decode`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCtO`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L947)

<a id="operand-10fc7eff8e436d8"></a> `GroupedQueryAttentionDecodePaged.decode`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1025)

<a id="operand-f371c77d59bc9d7"></a> `GroupedQueryAttentionDecodePaged.decode`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `tmem_repeat_op_s`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1382)

<a id="operand-8b556fb9f9b60ae"></a> `GroupedQueryAttentionDecodePaged.decode`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tmem_repeat_op_s`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1383)

<a id="operand-997df5fcf042d7e"></a> `GroupedQueryAttentionDecodePaged.decode`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `blk_tile_n`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1398)

<a id="operand-dfd04063bf2dd6c"></a> `GroupedQueryAttentionDecodePaged.decode`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tmem_repeat_op_l`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1399)

<a id="operand-27c108ffe39384e"></a> `GroupedQueryAttentionDecodePaged.decode`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tmem_repeat_op_l`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1400)

<a id="operand-6d7c53335a40006"></a> `GroupedQueryAttentionDecodePaged.decode`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1472)

<a id="operand-eccd524dbf3d714"></a> `GroupedQueryAttentionDecodePaged.decode`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1570)

<a id="operand-0874946709ec024"></a> `GroupedQueryAttentionDecodePaged.decode`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1583)

<a id="operand-b80934517ebe2f5"></a> `GroupedQueryAttentionDecodePaged.decode`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `blk_tile_n`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1602)

<a id="operand-f7cede73584f251"></a> `GroupedQueryAttentionDecodePaged.decode`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tmem_repeat_op_o`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1603)

<a id="operand-814c82deb9b1ae8"></a> `GroupedQueryAttentionDecodePaged.decode`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tmem_repeat_op_o`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1604)

<a id="operand-8d54e61f4e473d8"></a> `GroupedQueryAttentionDecodePaged.decode`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1646)

<a id="operand-885dee77d8e176f"></a> `GroupedQueryAttentionDecodePaged.decode`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `correction_lane, n`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1704)

<a id="operand-c1da14ca7c6d67e"></a> `GroupedQueryAttentionDecodePaged.decode`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1716)

<a id="operand-9fad38e3dc83847"></a> `GroupedQueryAttentionDecodePaged.decode`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `correction_lane, n`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1742)

<a id="operand-1232a54dbf39d4d"></a> `GroupedQueryAttentionDecodePaged.decode`。在选定 warp 参与范围内归约和。实参 `colsum_final[n]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1758)

<a id="operand-7fc3a99f07b0692"></a> `GroupedQueryAttentionDecodePaged.decode`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1774)

<a id="operand-4c336ed6ba412fd"></a> `GroupedQueryAttentionDecodePaged.decode`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1793)

<a id="operand-366e2c4779de7be"></a> `GroupedQueryAttentionDecodePaged.decode`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1857)

<a id="operand-0bdccc1d0ced84a"></a> `GroupedQueryAttentionDecodePaged.decode.colsum_load`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1636)

<a id="operand-2c7f837abe34e1c"></a> `HadamardTransform.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L654)

<a id="operand-b7f60dbf06e2135"></a> `HadamardTransform.compile`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L815)

<a id="operand-d63af81c80ed5fd"></a> `HadamardTransform.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `tOrO`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L785)

<a id="operand-0ee30b8adc213c6"></a> `HadamardTransform.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `x_store`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L786)

<a id="operand-9ec6b00b3f31148"></a> `MLAComputeRole.exchange_p_cor_metadata`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `4`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L148)

<a id="operand-b22960714178a2a"></a> `MLAComputeRole.exchange_p_cor_metadata`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(4)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L148)

<a id="operand-d359e8cee1f8412"></a> `MLAComputeRole.exchange_p_cor_metadata`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L170)

<a id="operand-51bd4bfcc8b7389"></a> `MLAComputeRole.softmax`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L231)

<a id="operand-1dc007e1507f1eb"></a> `MLAComputeRole.softmax`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.copy.Repetition(32)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L231)

<a id="operand-13b18675b413e8a"></a> `MLAComputeRole.softmax`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tTR_tS[i][1] + self.mma_qk_tiler[1] * k_index, common_params.K`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L264)

<a id="operand-70eb662584a3553"></a> `MLAComputeRole.softmax`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `64`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L275)

<a id="operand-670160243c29000"></a> `MLAComputeRole.softmax`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tTR_tS[i][1] + self.mma_qk_tiler[1] * k_index, common_params.K`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L298)

<a id="operand-0e5ab1b6bee3fd4"></a> `MLAComputeRole.softmax`。按所选浮点规则取较大值。实参 `row_max_new, tTR_rMax[0]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L308)

<a id="operand-47175f2df729b22"></a> `MLAComputeRole.softmax`。按所选浮点规则取较大值。实参 `row_max_new, common_params.smem_exchange[(tidx + 64) % (self.num_compute_warps * self.threads_per_warp)]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L345)

<a id="operand-355c01b337a7a25"></a> `MLAComputeRole.softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `(row_max - row_max_new) * softmax_params.softmax_scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L353)

<a id="operand-578b35abdfb7fc6"></a> `MLAComputeRole.softmax`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `tTR_rAcc[i], fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L376)

<a id="operand-9648487862b2974"></a> `MLAComputeRole.softmax`。组合外/内布局及偏移形成新的坐标映射。实参 `sP_swizzle, 0, sP_mk_view.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L405)

<a id="operand-0bd1583ba86b640"></a> `MLAComputeRole.softmax`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L409)

<a id="operand-220f35a337850e9"></a> `MLAComputeRole.softmax`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L419)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-48e870b2a)
