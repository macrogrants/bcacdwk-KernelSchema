# SM100 · 算法实参和分发对象（1）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-38ad6ce52b2de71"></a> `ChunkDeltaRuleFwdH.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, w, w_smem, self.wh_mma_tiler, wh_tiled_mma, cluster_layout.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L408)

<a id="operand-8c0a52b97eca53e"></a> `ChunkDeltaRuleFwdH.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, kt, kt_smem, self.kv_mma_tiler, kv_tiled_mma, cluster_layout.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L418)

<a id="operand-b5646b541eaaa00"></a> `ChunkDeltaRuleFwdH.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L470)

<a id="operand-50279cd13e9240e"></a> `ChunkDeltaRuleFwdH.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L158)

<a id="operand-f04f0e6a17000b0"></a> `ChunkDeltaRuleFwdH.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=3, num_threads=self.threads_per_warp * len(self.cuda_warp_ids)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L163)

<a id="operand-6f3deb6b744696e"></a> `ChunkDeltaRuleFwdH._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `wh_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L179)

<a id="operand-7e217142c8047c3"></a> `ChunkDeltaRuleFwdH._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCrState_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L182)

<a id="operand-aa1b5cde623f40e"></a> `ChunkDeltaRuleFwdH._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCrVnew_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L185)

<a id="operand-1970b9227b97a24"></a> `ChunkDeltaRuleFwdH._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `kv_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L189)

<a id="operand-44a7bf025f81781"></a> `ChunkDeltaRuleFwdH.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L772)

<a id="operand-479fa778cead47c"></a> `ChunkDeltaRuleFwdH.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L776)

<a id="operand-5542d9985c4a556"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[LD] wi=%d bidx=%d NT=%d h0=%d\n', work_idx, bidx, NT, use_initial_state`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L933)

<a id="operand-3c32bebaeb74a10"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[LD] wi=%d h0_P.acq\n', work_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L999)

<a id="operand-e1f2c343653e59c"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[LD] wi=%d skip_h0\n', work_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1011)

<a id="operand-10e4a3061826e45"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[LD] wi=%d c=%d w_P.acq\n', work_idx, chunk_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1017)

<a id="operand-eba90b9ef09efad"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[LD] wi=%d end_wu\n', work_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1055)

<a id="operand-27906d2722322d9"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[MMA] wi=%d NT=%d\n', work_idx, NT`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1110)

<a id="operand-161cd4ed8419c07"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[MMA] wi=%d c=%d state_C.wait\n', work_idx, chunk_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1116)

<a id="operand-fa308d39ff4a50f"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[MMA] wi=%d c=%d done\n', work_idx, chunk_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1156)

<a id="operand-0a21132eb9414b8"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[MMA] wi=%d end_wu, wait_sched\n', work_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1162)

<a id="operand-941cda4f8ebbc1d"></a> `ChunkDeltaRuleFwdH.kernel`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1192)

<a id="operand-4a786d6358c378d"></a> `ChunkDeltaRuleFwdH.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(16), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1192)

<a id="operand-21bf6bb5c730e2c"></a> `ChunkDeltaRuleFwdH.kernel`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1210)

<a id="operand-abde0029c175859"></a> `ChunkDeltaRuleFwdH.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(8), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1210)

<a id="operand-3722358053b641a"></a> `ChunkDeltaRuleFwdH.kernel`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1226)

<a id="operand-85dc28b98fe3d68"></a> `ChunkDeltaRuleFwdH.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(16), tcgen05.Unpack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1226)

<a id="operand-2fe1ac18d0b1f24"></a> `ChunkDeltaRuleFwdH.kernel`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1259)

<a id="operand-86bca5236fa61d9"></a> `ChunkDeltaRuleFwdH.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(8), tcgen05.Unpack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1259)

<a id="operand-5dfc06702d5e3aa"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[CC] wi=%d NT=%d h0=%d\n', work_idx, NT, use_initial_state`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1308)

<a id="operand-671f50efe7f7667"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[CC] wi=%d c=%d state_P.acq\n', work_idx, chunk_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1329)

<a id="operand-5a769c267e7a666"></a> `ChunkDeltaRuleFwdH.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1345)

<a id="operand-f3ff2c6e7666346"></a> `ChunkDeltaRuleFwdH.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1352)

<a id="operand-1f693f29a60f2e5"></a> `ChunkDeltaRuleFwdH.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1372)

<a id="operand-e7f7e070a65f57b"></a> `ChunkDeltaRuleFwdH.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1398)

<a id="operand-1cf51973c1f4a7a"></a> `ChunkDeltaRuleFwdH.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1406)

<a id="operand-2af7bcc61f4233a"></a> `ChunkDeltaRuleFwdH.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `gk_raw, fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1426)

<a id="operand-b8b4e6582ca1e03"></a> `ChunkDeltaRuleFwdH.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1441)

<a id="operand-37ba9b8c7396d31"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[CC] wi=%d c=%d done\n', work_idx, chunk_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1450)

<a id="operand-bc20df1df2f4992"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[CC] wi=%d end_wu, wait_sched\n', work_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1463)

<a id="operand-9e00b6978f2ba04"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[ST] wi=%d NT=%d\n', work_idx, NT`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1523)

<a id="operand-e55bc98e7d86a89"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[ST] wi=%d c=%d hout_C.wait\n', work_idx, chunk_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1556)

<a id="operand-0926a22118bc11c"></a> `ChunkDeltaRuleFwdH.kernel`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `HV * V, divby=128 // self.io_dtype.width`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1611)

<a id="operand-6aa3fbd6107863f"></a> `ChunkDeltaRuleFwdH.kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[ST] wi=%d end_wu, wait_sched\n', work_idx`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1649)

<a id="operand-b9128270908c401"></a> `ChunkGlaFwdO.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, h_T, h_smem_1, self.qh_mma_tiler, qh_tiled_mma, cluster_layout.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L483)

<a id="operand-7a1a7a5207db923"></a> `ChunkGlaFwdO.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, v_T, v_smem_1, self.av_mma_tiler, av_tiled_mma, cluster_layout.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L494)

<a id="operand-ece5f14dfa086b2"></a> `ChunkGlaFwdO.__call__`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L586)

<a id="operand-acd73d58912ab26"></a> `ChunkGlaFwdO.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L195)

<a id="operand-306471cecedf728"></a> `ChunkGlaFwdO._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `acc_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L236)

<a id="operand-ceedea234ce0e63"></a> `ChunkGlaFwdO._plan_tmem_offsets`。把目标 tensor 的 TMEM 列范围映射到所需列偏移。实参 `tCrQG_fake`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L240)

<a id="operand-a73e22333aab881"></a> `ChunkGlaFwdO.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L741)

<a id="operand-5e8275d45baff6f"></a> `ChunkGlaFwdO.kernel`。按阶段连接普通 producer 到 UMMA consumer。实参 `num_stages=1, producer_group=make_thread_cooperative_group(num_cuda_threads), consumer_group=make_thread_cooperative_group(1), barrier_storage=storage.qg_mbar.data_ptr()`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L831)

<a id="operand-27ed34470b21618"></a> `ChunkGlaFwdO.kernel`。按阶段连接普通 producer 到 UMMA consumer。实参 `num_stages=1, producer_group=make_thread_cooperative_group(num_cuda_threads), consumer_group=make_thread_cooperative_group(1), barrier_storage=storage.am_mbar.data_ptr()`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L838)

<a id="operand-84e6a30f2bdaf67"></a> `ChunkGlaFwdO.kernel`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `HV * V, divby=128 // self.io_dtype.width`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1014)

<a id="operand-826b920a9cb3c28"></a> `ChunkGlaFwdO.kernel`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1152)

<a id="operand-7c34365bdeeff4d"></a> `ChunkGlaFwdO.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(16), tcgen05.Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1152)

<a id="operand-9fc4d783ff40021"></a> `ChunkGlaFwdO.kernel`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `16`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1171)

<a id="operand-c725e78851d5023"></a> `ChunkGlaFwdO.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(16), tcgen05.Unpack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1171)

<a id="operand-59018dfbdc61993"></a> `ChunkGlaFwdO.kernel`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1188)

<a id="operand-4b9f86f67d6f4e7"></a> `ChunkGlaFwdO.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(8), tcgen05.Unpack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1188)

<a id="operand-00154aeb5ccdf90"></a> `ChunkGlaFwdO.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `g_val, fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1248)

<a id="operand-6d699a222e0e0d1"></a> `ChunkGlaFwdO.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `g_val, fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1253)

<a id="operand-799090e0080803b"></a> `ChunkGlaFwdO.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1261)

<a id="operand-33e34f14c6d75c4"></a> `ChunkGlaFwdO.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1292)

<a id="operand-b22a539efc83ef2"></a> `ChunkGlaFwdO.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1303)

<a id="operand-49bfcaaaceaa8dd"></a> `ChunkGlaFwdO.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1309)

<a id="operand-9880e7a00ea43dd"></a> `ChunkGlaFwdO.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1321)

<a id="operand-5545d94d47bd663"></a> `ChunkKdaBwdWyDqkgFused.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, dv, vloop_opA_smem_no_stage, self.vloop_gemm_tiler, vloop_tiled_mma, cluster_layout.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L818)

<a id="operand-e1809e58a4415ad"></a> `ChunkKdaBwdWyDqkgFused.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, A_T, A_mn_opA_smem_no_stage, self.dvb_tiler, dvb_tiled_mma, cluster_layout.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L827)

<a id="operand-01a415d0a101ff5"></a> `ChunkKdaBwdWyDqkgFused.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, h, vloop_opB_smem_no_stage, self.vloop_gemm_tiler, vloop_tiled_mma, cluster_layout.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L836)

<a id="operand-44a1e9f4846a264"></a> `ChunkKdaBwdWyDqkgFused.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, dh, vloop_opB_smem_no_stage, self.vloop_gemm_tiler, vloop_tiled_mma, cluster_layout.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L845)

<a id="operand-b548ab944d8785f"></a> `ChunkKdaBwdWyDqkgFused.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, do, vloop_opA_smem_no_stage, self.vloop_gemm_tiler, vloop_tiled_mma, cluster_layout.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L854)

<a id="operand-84316e0ea22d167"></a> `ChunkKdaBwdWyDqkgFused.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, v_new, vloop_opA_smem_no_stage, self.vloop_gemm_tiler, vloop_tiled_mma, cluster_layout.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L863)

<a id="operand-440d5107956a31f"></a> `ChunkKdaBwdWyDqkgFused.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, v, v_opB_smem_no_stage, self.dA_vloop_tiler, dA_vloop_tiled_mma, cluster_layout.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L872)

<a id="operand-7de38c0dfa23dbb"></a> `ChunkKdaBwdWyDqkgFused.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L446)

<a id="operand-e5ad8a12b2c0b0d"></a> `ChunkKdaBwdWyDqkgFused.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=3, num_threads=32 * 8`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L450)

<a id="operand-a84cdce38f07f79"></a> `ChunkKdaBwdWyDqkgFused.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.threads_per_cta`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1368)

<a id="operand-96214bd00906b69"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1704)

<a id="operand-3624b64a12a572c"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1738)

<a id="operand-7df6ffd3aa0a3a1"></a> `ChunkKdaBwdWyDqkgFused.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `rG_val, fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1821)

<a id="operand-36c10b6caca70ea"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1828)

<a id="operand-39d14ef76e4b58b"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在 TMEM 异步写的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1843)

<a id="operand-3d9b3f2d19982e8"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1857)

<a id="operand-d3086e3c3681f53"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1880)

<a id="operand-8374a6b251ca86e"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1917)

<a id="operand-f7225d716dce8c7"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1926)

<a id="operand-08e09733f80cb78"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1968)

<a id="operand-f3e39db18d96d3c"></a> `ChunkKdaBwdWyDqkgFused.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sGn[bk_col_base + i,] - rG_val[i], fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1979)

<a id="operand-b31dd800189a9c9"></a> `ChunkKdaBwdWyDqkgFused.kernel`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sGn[local_tidx,], fastmath=self.use_fast_math`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2016)

<a id="operand-7ae6eb24d597ff8"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2047)

<a id="operand-b35b76466c22d1e"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2069)

<a id="operand-fb08c1a925ca4ba"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2080)

<a id="operand-bed98e1704603dd"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2112)

<a id="operand-d86655672597c95"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2124)

<a id="operand-d7413da212c8312"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2140)

<a id="operand-c746046a02a7a75"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2149)

<a id="operand-4377d88d4162eba"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2459)

<a id="operand-9878c4b0f36e12b"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2477)

<a id="operand-dc4c5b784ee0938"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2513)

<a id="operand-266b0db811c62da"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2557)

<a id="operand-9214d7df225546b"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2596)

<a id="operand-5601dfcb55a1ee8"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2631)

<a id="operand-1b016b2f46d1285"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2648)

<a id="operand-fcc5f55de4b3561"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2671)

<a id="operand-6b5af2cd945b66b"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2689)

<a id="operand-05ba0daaf255055"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2738)

<a id="operand-a101a62e50acbb1"></a> `ChunkKdaBwdWyDqkgFused.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2780)

<a id="operand-0c541fea68f70dd"></a> `KDAChunkwise.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, q, q_smem_layout, self.qk_mma_tiler, qk_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L672)

<a id="operand-2bd1dbe2bcd6d61"></a> `KDAChunkwise.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, k, k_smem_layout, self.qk_mma_tiler, qk_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L683)

<a id="operand-0c494b520d0c1ec"></a> `KDAChunkwise.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, kt, kv_k_smem_layout, self.kv_mma_tiler, kv_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L692)

<a id="operand-d29154ea42fb0d5"></a> `KDAChunkwise.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `tma_load_op, v, v_smem_layout, self.vp_mma_tiler, vp_tiled_mma, cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L702)

[返回SM100 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-14ced4b88)
