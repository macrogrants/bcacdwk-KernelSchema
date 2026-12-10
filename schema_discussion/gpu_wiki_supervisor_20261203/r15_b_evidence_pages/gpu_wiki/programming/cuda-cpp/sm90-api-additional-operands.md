# SM90 · 算法实参和分发对象

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-1d52094349407bb"></a> `CPDeltaRuleFixupSm90.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2179)

<a id="operand-dd73c8d9ef89675"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1894)

<a id="operand-4f701f9db63c1f0"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1944)

<a id="operand-e6259273a894e44"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1966)

<a id="operand-efd5043ea4ef953"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L838)

<a id="operand-b2d1a15afe0f73f"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L864)

<a id="operand-7ea56337e07a2b4"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.alpha_mbar_ptr.data_ptr(), num_stages=self.alpha_stage, producer_group=alpha_producer_group, consumer_group=alpha_consumer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1428)

<a id="operand-29311fac6b824aa"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1458)

<a id="operand-3902d58845474e0"></a> `CPDeltaRuleMNPrecomputeSm90.run_load_alpha_role`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1010)

<a id="operand-11ce7d028858925"></a> `CPDeltaRuleMNPrecomputeSm90.run_load_alpha_role`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1027)

<a id="operand-a7627c8be9c5921"></a> `CPDeltaRuleMNPrecomputeSm90.store_acc_to_gmem`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L669)

<a id="operand-a2fc6885348b882"></a> `CPDeltaRulePrefillSm90.__call__`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_Q, self.D, self.q_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3047)

<a id="operand-0648bd82039a080"></a> `CPDeltaRulePrefillSm90.__call__`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.k_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3056)

<a id="operand-16fa0b8b22bb056"></a> `CPDeltaRulePrefillSm90.__call__`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.v_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3065)

<a id="operand-487be10774668e5"></a> `CPDeltaRulePrefillSm90.cp_qk_and_t_epi`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `cutlass.Float32(alpha_log[s]) - cutlass.Float32(alpha_log[t]), fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2501)

<a id="operand-196271cc1a787ae"></a> `CPDeltaRulePrefillSm90.cp_qk_and_t_epi`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `cutlass.Float32(alpha_log[s]) - cutlass.Float32(alpha_log[t]), fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2526)

<a id="operand-cc1eda990a74e43"></a> `CPDeltaRulePrefillSm90.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_Q, self.D, self.q_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3309)

<a id="operand-c9f75184d186b48"></a> `CPDeltaRulePrefillSm90.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.k_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3319)

<a id="operand-29312faf6f32377"></a> `CPDeltaRulePrefillSm90.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.v_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3331)

<a id="operand-969d7c2bbd2cfa0"></a> `CPDeltaRulePrefillSm90.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.o_mbar_ptr.data_ptr(), num_stages=self.o_stage, producer_group=o_producer_group, consumer_group=o_consumer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3428)

<a id="operand-6ac789c4e6ce08f"></a> `CPDeltaRulePrefillSm90.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.alpha_mbar_ptr.data_ptr(), num_stages=self.alpha_beta_stage, producer_group=vector_producer_group, consumer_group=alpha_consumer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3458)

<a id="operand-63eb0135c4dd3e1"></a> `CPDeltaRulePrefillSm90.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3464)

<a id="operand-eef610d20b88664"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2592)

<a id="operand-a806462044b7774"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2609)

<a id="operand-de86609590aa9e9"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2622)

<a id="operand-321fde7005c2cd2"></a> `CPDeltaRuleTPrecomputeSm90.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.beta_mbar_ptr.data_ptr(), num_stages=1, producer_group=vector_producer_group, consumer_group=vector_consumer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L347)

<a id="operand-c6f20b20f33f2e9"></a> `CPDeltaRuleTPrecomputeSm90.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L365)

<a id="operand-7b1fbe4ed7b1e69"></a> `CPDeltaRuleTPrecomputeSm90.kernel`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L394)

<a id="operand-c445094f09d740c"></a> `CPDeltaRuleTPrecomputeSm90.load_beta_tile`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L115)

<a id="operand-75dbaf92d1dccc9"></a> `CPDeltaRuleTPrecomputeSm90.store_t_to_gmem`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L181)





<a id="operand-ece9c30f244d5af"></a> `_FullyFusedDeltaRuleSm90.__call__`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_Q, self.D, self.q_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1762)

<a id="operand-aa89521b4692e64"></a> `_FullyFusedDeltaRuleSm90.__call__`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.k_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1771)

<a id="operand-f6ac3acc7a8d6f9"></a> `_FullyFusedDeltaRuleSm90.__call__`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.v_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1780)

<a id="operand-815461a7d7ba773"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L829)

<a id="operand-887085cd508d691"></a> `_FullyFusedDeltaRuleSm90.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_Q, self.D, self.q_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2008)

<a id="operand-10361f47459be8a"></a> `_FullyFusedDeltaRuleSm90.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.k_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2018)

<a id="operand-ae389317c6a13c6"></a> `_FullyFusedDeltaRuleSm90.kernel`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.tile_to_shape(qkv_smem_layout_atom, (self.BLK_KV, self.D, self.v_stage), order=(0, 1, 2)), target_profile=(1, 1, 1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2030)

<a id="operand-8982e450c44fc26"></a> `_FullyFusedDeltaRuleSm90.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.o_mbar_ptr.data_ptr(), num_stages=self.o_stage, producer_group=o_producer_group, consumer_group=o_consumer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2120)

<a id="operand-efaffa37a0f9643"></a> `_FullyFusedDeltaRuleSm90.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.alpha_mbar_ptr.data_ptr(), num_stages=self.alpha_beta_stage, producer_group=vector_producer_group, consumer_group=alpha_consumer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2150)

<a id="operand-5ba6048b7eb6d3d"></a> `_FullyFusedDeltaRuleSm90.kernel`。按指定组的到达/释放轮换缓冲 stage。实参 `barrier_storage=storage.beta_mbar_ptr.data_ptr(), num_stages=self.alpha_beta_stage, producer_group=vector_producer_group, consumer_group=beta_consumer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2156)

<a id="operand-e470bd45c5718bd"></a> `_FullyFusedDeltaRuleSm90.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2162)

<a id="operand-0fbb27062ce2ed1"></a> `_FullyFusedDeltaRuleSm90.kv_decay_v`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `block_log - cutlass.Float32(alpha_cumlog[tok]), fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L419)

<a id="operand-888145c0b07c702"></a> `_FullyFusedDeltaRuleSm90.kv_load`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L619)

<a id="operand-b0f770b8916ca92"></a> `_FullyFusedDeltaRuleSm90.kv_store`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L635)

<a id="operand-7ca75d6de56309f"></a> `_FullyFusedDeltaRuleSm90.o_store`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L447)

<a id="operand-0b52a62cc20dc6c"></a> `_FullyFusedDeltaRuleSm90.o_store`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L449)

<a id="operand-0430c1e0038a730"></a> `_FullyFusedDeltaRuleSm90.qk_and_kk_epi`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `cutlass.Float32(alpha_cumlog[s]) - cutlass.Float32(alpha_cumlog[t]), fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L306)

<a id="operand-4612d0111b0d812"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1504)

<a id="operand-aa4b61ecbb62cc7"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1531)

<a id="operand-840d105413ffd7f"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1542)

<a id="operand-7c449c0477ca8b2"></a> `_FullyFusedDeltaRuleSm90.run_load_alpha_role`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1070)

<a id="operand-0d648d87d4226b5"></a> `_FullyFusedDeltaRuleSm90.run_load_alpha_role`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1083)

<a id="operand-6e738ee6712ce76"></a> `_FullyFusedDeltaRuleSm90.run_load_beta_role`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1106)

<a id="operand-6f6168736f5cfc3"></a> `_FullyFusedDeltaRuleSm90.run_load_beta_role`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1116)

<a id="operand-4e88bd3fb8283e9"></a> `sm90_fp8_gemm_1d1d`。按给定生成器填入输出范围。实参 `args`。 [源中调用或条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L140)

<a id="operand-deb4a243ac1e85a"></a> `sm90_k_grouped_fp8_gemm_1d1d`。按给定生成器填入输出范围。实参 `args`。 [源中调用或条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L223)

[返回SM90 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-7d38859d0)
