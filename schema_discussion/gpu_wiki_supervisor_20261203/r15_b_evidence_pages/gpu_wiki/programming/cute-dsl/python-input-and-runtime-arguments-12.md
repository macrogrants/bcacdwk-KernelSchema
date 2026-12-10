# Python 调用 · 流水、张量和测试实参（12）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-e21fd1623effca"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_sfa`，`tAgSFA_slice[None, pf_k_block]`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L970)

<a id="python-924d6591eb4fed"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_sfb`，`tBgSFB_slice[None, future_k_block]`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1044)

<a id="python-2c5a53febcb97d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_sfb`，`tBgSFB_slice[None, pf_k_block]`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L974)

<a id="python-4381cf1dc0d6c5"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `tCtAcc_fake.iterator`，`cute.make_layout(tCtAcc_fake.shape, stride=(tCtAcc_fake.stride[0], tCtAcc_fake.stride[1], tCtAcc_fake.stride[2], (256 - self.num_sf_tmem_cols) * tCtAcc_fake.stride[0][1]))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L876)

<a id="python-5cb91036c60289"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.ab_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `ab_pipeline_producer_group`，消费参与组 `ab_pipeline_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1230)

<a id="python-92c90f22b6779a"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1249)

<a id="python-a5fed90a4cd573"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L465)

<a id="python-3b603e8dfff2ed"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `a_tensor`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L396)

<a id="python-9b1fbf6ffddfd5"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `b_tensor`，`cutlass.Uint8`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L415)

<a id="python-2500f11441a9f3"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.ab_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `ab_producer_group`，消费参与组 `ab_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes_ab`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L659)

<a id="python-3af7cbfed9c9b2"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.sf_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_sf_stage`，生产参与组 `sf_producer_group`，消费参与组 `sf_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes_sf`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L675)

<a id="python-29df59962bc403"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L693)

<a id="python-41da98c469988b"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_blockscaled_trivial_tiled_mma`。构造具名矩阵运算的基础 atom。本处传入 `mma_op`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1744)

<a id="python-1406b7d1cdac2d"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfa`。在每个指定层级分别求维度乘积。本处传入 `sf_atom.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1889)

<a id="python-310cde37238561"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfb`。在每个指定层级分别求维度乘积。本处传入 `sf_atom.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1932)

<a id="python-91b5fb6d07f80a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfb`。在每个指定层级分别求维度乘积。本处传入 `sf_k_major_atom256.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1950)

<a id="python-1bbdaa8b14351f"></a> `Softmax.finalize`。取以 2 为底的对数。本处传入 `row_sum_cur`，fastmath `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L223)

<a id="python-e05c22351fc251"></a> `Softmax.finalize`。取以 2 为底的对数。本处传入 `row_sum_cur`，fastmath `True`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L160)

<a id="python-d332bbc942682e"></a> `Softmax.finalize`。取以 2 为底的对数。本处传入 `row_sum_cur`，fastmath `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L149)

<a id="python-1ec89cee8d7075"></a> `Softmax.online_softmax`。在调用规定的活跃 warp 成员内求最大值。本处传入 `row_max_cur`，threads_in_group `4`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L159)

<a id="python-068e7698124a38"></a> `Softmax.online_softmax`。在调用规定的活跃 warp 成员内求最大值。本处传入 `row_max_cur`，threads_in_group `4`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L89)

<a id="python-e632a2f1dbe907"></a> `Softmax.online_softmax`。在调用规定的活跃 warp 成员内求最大值。本处传入 `row_max_cur`，threads_in_group `4`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L85)

<a id="python-75161c852a4cbb"></a> `TF32.convert_fp32_to_tf32_residual`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `residual`，`cutlass.TFloat32`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L71)

<a id="python-5996e7cc92a325"></a> `TensorSpec._make_tma_atom`。按相同逻辑形状产生用于坐标识别的布局。本处传入 `gmem_tensor.shape`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L335)

<a id="python-117a19b7924cc2"></a> `TileLoad.smem_bytes`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `epi_tile`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L624)

<a id="python-1a0cfb9e7899ad"></a> `TileScheduler._fetch_next_work_idx`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `mbarrier_addr`，`16`，loc `loc`，ip `ip`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L435)

<a id="python-7b2238b61b76f9"></a> `TileScheduler.write_work_tile_to_smem`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L475)

<a id="python-c48b27b1c7a9ec"></a> `TileScheduler.write_work_tile_to_smem`。在同一 phase 报告到达并增加预期事务字节，完成须满足两套计数。本处传入 `mbar_ptr`，`16`，`peer_cta_rank_in_cluster`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L492)

<a id="python-6fb5e4c87bb0c0"></a> `TileStore.smem_bytes`。取得所选 tensor 或 mode 的逻辑形状。本处传入 `epi_tile`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L509)

<a id="python-a91a5fecfe65dc"></a> `TopK.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `tXrX_f32`，`Int32`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L116)

<a id="python-f0e62a05ec7741"></a> `TopK.kernel`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `topk_vals_split`，`Int32`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L157)

<a id="python-6881b30f277f0e"></a> `VarlenMTileScheduler._delinearize_work_idx`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1088)

<a id="python-250be107675eea"></a> `VarlenMTileScheduler._delinearize_work_idx`。按参与 lane 对谓词投票并返回位掩码。本处传入 `problems_start_tile + num_clusters_cumulative <= next_tile_idx`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1130)

<a id="python-eb044c092fb90a"></a> `_FullyFusedDeltaRuleSm120.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1532)

<a id="python-1492ef031510da"></a> `_FullyFusedDeltaRuleSm120.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1521)

<a id="python-951a7116b7bfeb"></a> `_FullyFusedDeltaRuleSm120._math_order_init`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `NamedBarrier.MATH_WG0`，number_of_threads `256`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L184)

<a id="python-85d80003abccf0"></a> `_FullyFusedDeltaRuleSm120._math_order_notify`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `NamedBarrier.MATH_WG0`，number_of_threads `256`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L204)

<a id="python-f3860d38ccbb4d"></a> `_FullyFusedDeltaRuleSm120._math_order_notify`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `NamedBarrier.MATH_WG1`，number_of_threads `256`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L200)

<a id="python-13db034c865e9b"></a> `_FullyFusedDeltaRuleSm120.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.k_mbar_ptr.data_ptr()`，环形缓冲级数 `self.k_stage`，生产参与组 `load_producer_group`，消费参与组 `load_consumer_group`，该阶段预期事务字节 `self.tma_load_k_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1802)

<a id="python-3731d7bc7770fa"></a> `_FullyFusedDeltaRuleSm120.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.q_mbar_ptr.data_ptr()`，环形缓冲级数 `self.q_stage`，生产参与组 `load_producer_group`，消费参与组 `load_consumer_group`，该阶段预期事务字节 `self.tma_load_q_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1794)

<a id="python-d5b61008ce6cf1"></a> `_FullyFusedDeltaRuleSm120.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.v_mbar_ptr.data_ptr()`，环形缓冲级数 `self.v_stage`，生产参与组 `load_producer_group`，消费参与组 `load_consumer_group`，该阶段预期事务字节 `self.tma_load_v_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1810)

<a id="python-3ed4aedf696cb2"></a> `_FullyFusedDeltaRuleSm120.load_alpha`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L581)

<a id="python-b1bd387de27a17"></a> `_FullyFusedDeltaRuleSm120.load_beta`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L608)

<a id="python-6966b5fc493c5c"></a> `_FullyFusedDeltaRuleSm90.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1813)

<a id="python-629d934b9b3162"></a> `_FullyFusedDeltaRuleSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1802)

<a id="python-0e13d86bf6ffd4"></a> `_FullyFusedDeltaRuleSm90._math_order_init`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `NamedBarrier.MATH_WG0`，number_of_threads `256`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L198)

<a id="python-de0cd6700071f8"></a> `_FullyFusedDeltaRuleSm90._math_order_notify`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `NamedBarrier.MATH_WG0`，number_of_threads `256`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L218)

<a id="python-fcaa84e8afa7c4"></a> `_FullyFusedDeltaRuleSm90._math_order_notify`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `NamedBarrier.MATH_WG1`，number_of_threads `256`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L214)

<a id="python-44df0067a22c03"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L843)

<a id="python-a31413caed94ad"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L865)

<a id="python-c46743c7625a6f"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L901)

<a id="python-5ad5978fd2361d"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L923)

<a id="python-b8fa0bbc750196"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L970)

<a id="python-e1ee7833d9fc2c"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L835)

<a id="python-51867c6e260986"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L857)

<a id="python-faa66ec1d2ec90"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L893)

<a id="python-d209b4639b873e"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L914)

<a id="python-da95d7f44638b3"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L961)

<a id="python-60a2751616ee3a"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, blk_kv, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L749)

<a id="python-fb884014d3423f"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, blk_kv, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L759)

<a id="python-db6cab755c7dd7"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, blk_q, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L729)

<a id="python-a5e26a53740629"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, blk_q, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L739)

<a id="python-91e39dd2626b69"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L845)

<a id="python-9fa06b22902fa5"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L867)

<a id="python-2c58d56db60d57"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L903)

<a id="python-57d69d1109c2df"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L925)

<a id="python-e6684548f864ad"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L972)

<a id="python-d4be1a8753ff51"></a> `_FullyFusedDeltaRuleSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.k_mbar_ptr.data_ptr()`，环形缓冲级数 `self.k_stage`，生产参与组 `load_producer_group`，消费参与组 `qk_load_consumer_group`，该阶段预期事务字节 `self.tma_load_k_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2104)

<a id="python-d1f818867262f0"></a> `_FullyFusedDeltaRuleSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.q_mbar_ptr.data_ptr()`，环形缓冲级数 `self.q_stage`，生产参与组 `load_producer_group`，消费参与组 `qk_load_consumer_group`，该阶段预期事务字节 `self.tma_load_q_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2096)

<a id="python-fa3f694bcedac8"></a> `_FullyFusedDeltaRuleSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.v_mbar_ptr.data_ptr()`，环形缓冲级数 `self.v_stage`，生产参与组 `load_producer_group`，消费参与组 `v_consumer_group`，该阶段预期事务字节 `self.tma_load_v_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2112)

<a id="python-9a36186134f22a"></a> `_FullyFusedDeltaRuleSm90.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 屏障存储 `storage.kk_mbar_ptr.data_ptr()`，环形缓冲级数 `self.kk_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, NUM_AUX_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, NUM_STATE_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2138)

<a id="python-d7ce4e91ce1483"></a> `_FullyFusedDeltaRuleSm90.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 屏障存储 `storage.qk_mbar_ptr.data_ptr()`，环形缓冲级数 `self.qk_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, NUM_AUX_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, NUM_STATE_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2126)

<a id="python-bad948773a84d7"></a> `_FullyFusedDeltaRuleSm90.load_alpha`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L570)

<a id="python-3ab44a7065206d"></a> `_FullyFusedDeltaRuleSm90.load_beta`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L597)

<a id="python-4e84f8217f5253"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1477)

<a id="python-4cc263ba42e9fc"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1492)

<a id="python-d70ecbd827e8d3"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1470)

<a id="python-ae0508dbe51c66"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1485)

<a id="python-6a7d63e2e5dbc0"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1493)

<a id="python-3e006f5083bed7"></a> `_FullyFusedDeltaRuleSm90.run_aux_math_role`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (self.BLK_KV, self.BLK_KV, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1599)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
