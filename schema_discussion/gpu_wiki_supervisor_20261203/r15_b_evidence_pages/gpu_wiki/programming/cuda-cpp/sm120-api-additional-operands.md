# SM120 · 算法实参和分发对象

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-74596a04cd194dd"></a> 以 TMA 完成记账衔接生产者和消费者。实参 `Stages`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/pipeline.cuh#L32)



<a id="operand-31387596d1d5834"></a> `DenseGemmKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=1, num_threads=self.num_mma_warps * self.num_threads_per_warp`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L272)

<a id="operand-93b29feecccdfa9"></a> `DenseGemmKernel.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=self.num_mma_warps * self.num_threads_per_warp`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L276)

<a id="operand-9aa146e0ca62ed1"></a> `DenseGemmKernel._make_scale_tiled_copy`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L731)

<a id="operand-5a357a9bdb234d2"></a> `DenseGemmKernel._scale_copy_2d`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tC[i][0][0][0], row_limit`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L801)

<a id="operand-909e09fc8f6fffa"></a> `DenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L866)

<a id="operand-c1b9159d3ea9ff9"></a> `DenseGemmKernel.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `num_stages=self.ab_stage, producer_group=mainloop_pipeline_producer_group, consumer_group=mainloop_pipeline_consumer_group, barrier_storage=mainloop_pipeline_array_ptr`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L911)

<a id="operand-ae433bd5f77fb4e"></a> `DenseGemmKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L928)

<a id="operand-127e346e8cd688f"></a> `DenseGemmKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1130)

<a id="operand-85c1ffd68b515cf"></a> `DenseGemmKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1195)

<a id="operand-b44792edb760e3d"></a> `DenseGemmKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1561)

<a id="operand-9a12ac7495c3d8a"></a> `DenseGemmKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1575)

<a id="operand-fa1b62fb75c03ca"></a> `DenseGemmKernel.kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.epi_stage, producer_group=tma_store_producer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1623)

<a id="operand-9f8c8d99d02c1c7"></a> `DenseGemmKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(m_coord0, n_coord0, Int32(0)), directC_mnl.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1698)

<a id="operand-4be465ffb5d48db"></a> `DenseGemmKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(m_coord, n_coord, Int32(0)), directC_mnl.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1732)

<a id="operand-15570626e3158d2"></a> `DenseGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1796)

<a id="operand-3a33f8cdebbeda5"></a> `DenseGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2051)

<a id="operand-8e5b6c379a297f3"></a> `DenseGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2123)

<a id="operand-98124ed9b7c6f6c"></a> `_FullyFusedDeltaRuleSm120.__call__`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_Q, self.D, self.q_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1481)

<a id="operand-5ada1a1aeac3dea"></a> `_FullyFusedDeltaRuleSm120.__call__`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.k_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1490)

<a id="operand-64d6f92b12117f2"></a> `_FullyFusedDeltaRuleSm120.__call__`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.v_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1499)

<a id="operand-9c613445f9c7959"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L893)

<a id="operand-ded2d13ffe6425d"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L896)

<a id="operand-ccaba0f404331c8"></a> `_FullyFusedDeltaRuleSm120.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_Q, self.D, self.q_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1720)

<a id="operand-dd807af1403dccb"></a> `_FullyFusedDeltaRuleSm120.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.k_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1730)

<a id="operand-fa0952b4843f8f9"></a> `_FullyFusedDeltaRuleSm120.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.v_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1742)

<a id="operand-bcf60021e2512fc"></a> `_FullyFusedDeltaRuleSm120.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.o_mbar_ptr.data_ptr(), num_stages=self.o_stage, producer_group=o_producer_group, consumer_group=o_consumer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1818)

<a id="operand-f2364dd130b9458"></a> `_FullyFusedDeltaRuleSm120.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.alpha_mbar_ptr.data_ptr(), num_stages=self.alpha_beta_stage, producer_group=vector_producer_group, consumer_group=vector_consumer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1824)

<a id="operand-3cca1de9f1ea727"></a> `_FullyFusedDeltaRuleSm120.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.beta_mbar_ptr.data_ptr(), num_stages=self.alpha_beta_stage, producer_group=vector_producer_group, consumer_group=vector_consumer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1830)

<a id="operand-efb8a78462b4a75"></a> `_FullyFusedDeltaRuleSm120.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1836)

<a id="operand-6f922a3bb322335"></a> `_FullyFusedDeltaRuleSm120.kk_epi`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `cutlass.Float32(alpha_cumlog[s]) - cutlass.Float32(alpha_cumlog[t]), fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L282)

<a id="operand-8e9465f3bd1d443"></a> `_FullyFusedDeltaRuleSm120.kv_decay_v`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `block_log - cutlass.Float32(alpha_cumlog[tok]), fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L430)

<a id="operand-75e287390c0eb21"></a> `_FullyFusedDeltaRuleSm120.o_store`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L458)

<a id="operand-ea0086b12f35609"></a> `_FullyFusedDeltaRuleSm120.o_store`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L460)

<a id="operand-b9a72f320c527ac"></a> `_FullyFusedDeltaRuleSm120.qk_epi`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `cutlass.Float32(alpha_cumlog[s]) - cutlass.Float32(alpha_cumlog[t]), fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L327)

<a id="operand-ae60a0310ebc794"></a> `_FullyFusedDeltaRuleSm120.run_load_alpha_role`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1116)

<a id="operand-1fcbe854d576e35"></a> `_FullyFusedDeltaRuleSm120.run_load_alpha_role`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1129)

<a id="operand-fbdfc787635a823"></a> `_FullyFusedDeltaRuleSm120.run_load_beta_role`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1152)

<a id="operand-06fe77f3acedcb2"></a> `_FullyFusedDeltaRuleSm120.run_load_beta_role`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1162)

<a id="operand-1f16bf34335c382"></a> `consumer_release`。本组结束读取后归还槽，防止提前覆盖。实参 `state`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/pipeline.cuh#L75)

<a id="operand-6cd4307ef5fd95f"></a> `consumer_wait`。等当前 stage 的满屏障达到所需 phase。实参 `state, barrier_token`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/pipeline.cuh#L66)

<a id="operand-470dd695b3bfaf8"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template_sm120.h#L54)

<a id="operand-0b2c73ef2a01949"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template_sm120.h#L54)

<a id="operand-271514ff00be735"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template_sm120.h#L59)

<a id="operand-6d0f06b4412d944"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `64`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template_sm120.h#L59)

<a id="operand-ef8c848a2dfb042"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template_sm120.h#L64)

<a id="operand-1889633db5dbd85"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template_sm120.h#L69)

<a id="operand-d97d34d98832e29"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template_sm120.h#L69)

<a id="operand-4a8eb87e6a240be"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template_sm120.h#L74)

<a id="operand-cbf72e3b329f74c"></a> `dispatchMXFP8xMXFP8GemmCTAShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `256`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_cutlass_template_sm120.h#L74)

<a id="operand-7dc0e91583bd799"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L59)

<a id="operand-e73689c09de7b4b"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L60)

<a id="operand-9c0b156ab9e050c"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L64)

<a id="operand-5c29f5df065072a"></a> `dispatchNVFP4xNVFP4GemmClusterShapeSm120`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L65)

<a id="operand-c9d52c43665fa85"></a> `pipeline_consumer_compute`。等当前 stage 的满屏障达到所需 phase。实参 `state`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/pipeline.cuh#L124)

<a id="operand-88d2eacdfc35803"></a> `pipeline_consumer_compute`。本组结束读取后归还槽，防止提前覆盖。实参 `state`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/pipeline.cuh#L128)

<a id="operand-6c245c5e236ac19"></a> `pipeline_producer_load`。等当前 stage 变为空闲，取得生产槽。实参 `state`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/pipeline.cuh#L113)

<a id="operand-a9b630291999ed9"></a> `pipeline_producer_load`。把本 stage 的生产完成交给消费者。实参 `state`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/pipeline.cuh#L117)

<a id="operand-f80e842734af0cb"></a> `producer_acquire`。等当前 stage 变为空闲，取得生产槽。实参 `state`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/pipeline.cuh#L44)

<a id="operand-08a87b4d460d28c"></a> `producer_commit`。把本 stage 的生产完成交给消费者。实参 `state`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/pipeline.cuh#L52)

[返回SM120 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-9ceb6c40e)
