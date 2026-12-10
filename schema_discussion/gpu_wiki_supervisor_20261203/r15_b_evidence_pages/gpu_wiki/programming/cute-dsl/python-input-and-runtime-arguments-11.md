# Python 调用 · 流水、张量和测试实参（11）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-96f4255fdc5427"></a> `PersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_a`，`tAgA_slice[None, pf_k_tile]`。 [原调用](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L861)

<a id="python-58f9c76141d1ae"></a> `PersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_b`，`tBgB_slice[None, future_k_tile]`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L907)

<a id="python-23118a2527c150"></a> `PersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_b`，`tBgB_slice[None, future_k_tile]`。 [原调用](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L905)

<a id="python-e40ac34c2c00c8"></a> `PersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_b`，`tBgB_slice[None, pf_k_tile]`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L867)

<a id="python-b4059056f719c0"></a> `PersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_b`，`tBgB_slice[None, pf_k_tile]`。 [原调用](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L865)

<a id="python-13260b8927be89"></a> `PersistentDenseGemmKernel.kernel`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1390)

<a id="python-3c3a9a9e8761ee"></a> `PersistentDenseGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.ab_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `ab_pipeline_producer_group`，消费参与组 `ab_pipeline_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L728)

<a id="python-01b0b89889c40e"></a> `PersistentDenseGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.ab_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `ab_pipeline_producer_group`，消费参与组 `ab_pipeline_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L610)

<a id="python-e58c5b70421a95"></a> `PersistentDenseGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.ab_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `ab_pipeline_producer_group`，消费参与组 `ab_pipeline_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L665)

<a id="python-f36be684555a56"></a> `PersistentDenseGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.ab_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `ab_pipeline_producer_group`，消费参与组 `ab_pipeline_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L663)

<a id="python-0f78ed2362854f"></a> `PersistentDenseGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.ab_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `ab_pipeline_producer_group`，消费参与组 `ab_pipeline_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L598)

<a id="python-614c7b9d3c6821"></a> `PersistentDenseGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L745)

<a id="python-ff1333a4856e0a"></a> `PersistentDenseGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L628)

<a id="python-5979d599af2735"></a> `PersistentDenseGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L683)

<a id="python-6376128caac599"></a> `PersistentDenseGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L681)

<a id="python-96feb77a663718"></a> `PersistentDenseGemmKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_full_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L616)

<a id="python-919108090d71a4"></a> `QKRMSNormKernel.kernel`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L592)

<a id="python-4d8301f62ebff3"></a> `RMSNormBackward.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L657)

<a id="python-0c67e77e311771"></a> `RMSNormBackward.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `tma_mbar_ptr`，环形缓冲级数 `NUM_PIPE_STAGES`，生产参与组 `producer_group`，消费参与组 `consumer_group`，该阶段预期事务字节 `tma_bytes_x + tma_bytes_do`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L840)

<a id="python-90172eaaf154f2"></a> `RMSNormBackward.kernel`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1023)

<a id="python-581213213d05e2"></a> `RMSNormFP4QuantKernel.kernel`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L416)

<a id="python-f4577bd8f2af8f"></a> `RMSNormKernel.kernel`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L326)

<a id="python-8130d87cfd70f6"></a> `RMSNormQuantKernel.kernel`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L879)

<a id="python-ca155c1f88891a"></a> `RotaryKernel.compile`。把 64 位动态整数作为 DSL 编译签名的一部分。本处传入 divisibility `1`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L320)

<a id="python-98c0dfa009f2da"></a> `RowVecReduce.end_loop`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1025)

<a id="python-b2426f5a23e98b"></a> `SM90.warpgroup_fence_operand`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `frg`，`cutlass.Float32`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L317)

<a id="python-b5c8c237ab5190"></a> `SM90.warpgroup_fence_operand`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `frg`，`cutlass.Uint32`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L321)

<a id="python-b804d4bd5e91f8"></a> `SSDKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L545)

<a id="python-0110625eca9c2d"></a> `SSDKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L557)

<a id="python-fec9f5f1c4bfa0"></a> `SSDKernel.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L483)

<a id="python-67b1e4a0f44274"></a> `SSDKernel.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L500)

<a id="python-e009a4a54c625b"></a> `SSDKernel.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L516)

<a id="python-191c60ab84b17b"></a> `SSDKernel.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L532)

<a id="python-d294d53456b486"></a> `SSDKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。本处传入 `c_op`，`c`，`cute.slice_(self.c_smem_layout, (None, None, None, 0))`，`self.tile_shape_mnk_intra1`，`tiled_mma_intra1`，`self.cluster_layout_vmnk.shape`，internal_type `cutlass.TFloat32 if c.element_type is cutlass.Float32 else None`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L464)

<a id="python-923bb2b5bc61cd"></a> `SSDKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。本处传入 `b_op`，`b`，`cute.slice_(self.b_smem_layout, (None, None, None, 0))`，`self.tile_shape_mnk_intra1`，`tiled_mma_intra1`，`self.cluster_layout_vmnk.shape`，internal_type `cutlass.TFloat32 if b.element_type is cutlass.Float32 else None`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L448)

<a id="python-c749585025dcc9"></a> `SSDKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。本处传入 `x_op`，`x`，`cute.slice_(self.x_smem_layout, (None, None, None, 0))`，`self.tile_shape_mnk_intra2`，`tiled_mma_intra2`，`self.cluster_layout_vmnk.shape`，internal_type `cutlass.TFloat32 if x.element_type is cutlass.Float32 else None`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L432)

<a id="python-dfea41c72e0cb2"></a> `SSDKernel.__call__`。按相同逻辑形状产生用于坐标识别的布局。本处传入 `cumsum_delta.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L491)

<a id="python-8749e6ec4666d6"></a> `SSDKernel.__call__`。按相同逻辑形状产生用于坐标识别的布局。本处传入 `d.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L510)

<a id="python-62077aaa1fc4e3"></a> `SSDKernel.__call__`。按相同逻辑形状产生用于坐标识别的布局。本处传入 `delta.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L479)

<a id="python-2e020c54d7e5c0"></a> `SSDKernel.__call__`。按相同逻辑形状产生用于坐标识别的布局。本处传入 `fstate.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L553)

<a id="python-dd300a55f94c0b"></a> `SSDKernel.__call__`。按相同逻辑形状产生用于坐标识别的布局。本处传入 `init_states.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L527)

<a id="python-29a79e7931a814"></a> `SSDKernel.__call__`。按相同逻辑形状产生用于坐标识别的布局。本处传入 `y.shape`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L541)

<a id="python-fed4e89bc84b5e"></a> `SSDKernel._setup_attributes`。在兼容形状/步长上合并 mode，保留原有坐标的实际地址。本处传入 `sm100_utils.make_smem_layout_epi(self.io_dtype, utils.LayoutEnum.COL_MAJOR, (self.tile_shape_mnk_inter1[0], self.tile_shape_mnk_inter1[2]), self.input_stages)`，target_profile `(1, 1, 1)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L231)

<a id="python-aaf15147ba38ba"></a> `SSDKernel._setup_attributes`。在兼容形状/步长上合并 mode，保留原有坐标的实际地址。本处传入 `sm100_utils.make_smem_layout_epi(self.io_dtype, utils.LayoutEnum.ROW_MAJOR, (self.tile_shape_mnk_inter1[0], self.tile_shape_mnk_inter1[2]), self.internal_stages)`，target_profile `(1, 1, 1)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L244)

<a id="python-21a03af1dd1c4e"></a> `SSDKernel._warp_epilog`。将两个 FP32 lane 各自做一次 fused multiply-add。本处传入 `(tRS_rD.to(self.acc_dtype), tRS_rD.to(self.acc_dtype))`，`(tSR_rX[reg_idx].to(self.acc_dtype), tSR_rX[reg_idx + 1].to(self.acc_dtype))`，`(tRS_rCompute[reg_idx], tRS_rCompute[reg_idx + 1])`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2035)

<a id="python-f0ae4c2b1cc553"></a> `SSDKernel._warp_epilog`。将两个 FP32 lane 各自做一次 fused multiply-add。本处传入 `(tRS_rD[reg_idx].to(self.acc_dtype), tRS_rD[reg_idx + 1].to(self.acc_dtype))`，`(tSR_rX[reg_idx].to(self.acc_dtype), tSR_rX[reg_idx + 1].to(self.acc_dtype))`，`(tRS_rCompute[reg_idx], tRS_rCompute[reg_idx + 1])`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2017)

<a id="python-984de14ebed859"></a> `SSDKernel._warp_epilog`。将两个 FP32 lane 各自做一次 fused multiply-add。本处传入 `(tTR_rInter[reg_idx], tTR_rInter[reg_idx + 1])`，`(cute.math.exp(tTR_rDeltaA[reg_idx], fastmath=True), cute.math.exp(tTR_rDeltaA[reg_idx + 1], fastmath=True))`，`(tTR_rIntra[reg_idx], tTR_rIntra[reg_idx + 1])`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2002)

<a id="python-856ff855a4ca5c"></a> `SSDKernel._warp_pre_inter`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.tile_shape_mnk_inter1`，`(1, None, 1)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1264)

<a id="python-a34edd69050d9f"></a> `SSDKernel._warp_pre_intra`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.tile_shape_mnk_intra1`，`(1, 1, None)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2260)

<a id="python-5f76f70ce0af03"></a> `SSDKernel.epilog_smem_load_and_partition_x`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `False`，num_matrices `4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4277)

<a id="python-62bfac5e8d1004"></a> `SSDKernel.kernel`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `self.tmem_dealloc_sync_bar_id`，number_of_threads `self.threads_per_cta`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1177)

<a id="python-134c32543bbc51"></a> `SSDKernel.make_and_init_deltas_pipeline`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.input_stages`，生产参与组 `deltas_producer_group`，消费参与组 `deltas_consumer_group`，该阶段预期事务字节 `self.num_delta_load_bytes + self.num_cumsum_delta_load_bytes`，屏障存储 `deltas_full_mbar_ptr`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3483)

<a id="python-f08651fe5eb8df"></a> `SSDKernel.make_and_init_initial_states_pipeline`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.initial_state_load_stages`，生产参与组 `init_states_producer_group`，消费参与组 `init_states_consumer_group`，该阶段预期事务字节 `self.num_init_state_load_bytes`，屏障存储 `initial_states_full_mbar_ptr`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3500)

<a id="python-bb8655007accb3"></a> `SSDKernel.pre_inter_scale_bt_with_delta`。对两个 FP32 lane 分别乘法。本处传入 `(cute.math.exp(last_column - tBrDeltaA_Compute[reg_idx], fastmath=True), cute.math.exp(last_column - tBrDeltaA_Compute[reg_idx + 1], fastmath=True))`，`(tBrDelta_Compute[reg_idx], tBrDelta_Compute[reg_idx + 1])`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4212)

<a id="python-51ca5d97dec34b"></a> `SSDKernel.pre_intra_make_delta`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `delta_linear_smem_layout`，选择 mode `[0]`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3912)

<a id="python-58d2509d5b71cb"></a> `SSDKernel.pre_intra_make_delta`。从嵌套 shape/tuple 的指定 mode 提取子对象。本处传入 `delta_linear_smem_layout`，选择 mode `[1]`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3915)

<a id="python-1b44a206e244a2"></a> `SSDKernel.pre_intra_tmem_load_and_partition_q`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.tile_shape_mnk_intra1`，`(1, 1, None)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3886)

<a id="python-160f29fbd03ca1"></a> `SSDKernel.smem_load_and_partition_istate`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `True`，num_matrices `4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4102)

<a id="python-b3c84d7d6fd6b3"></a> `SSDKernel.smem_load_and_partition_istate_state`。warp 从 shared 读取 8×8 的 16 位矩阵片段到寄存器，重复数与转置取参数。本处传入 transpose `True`，num_matrices `4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4122)

<a id="python-e4693182df9960"></a> `SSDKernel.smem_store_and_partition_p_state`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `True`，num_matrices `4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4155)

<a id="python-1677adc1fc5fc5"></a> `SSDKernel.smem_store_and_partition_p_y`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `True`，num_matrices `4`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4138)

<a id="python-0c2370090789c2"></a> `SingleTileVarlenScheduler._varlen_coord_map`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L952)

<a id="python-23fd1d9a166f37"></a> `SingleTileVarlenScheduler._varlen_coord_map`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L633)

<a id="python-fd73bb0c53d91c"></a> `SingleTileVarlenScheduler._varlen_coord_map`。按参与 lane 对谓词投票并返回位掩码。本处传入 `group_start_tile + num_m_blocks_cumulative * params.num_head <= next_tile_idx`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L983)

<a id="python-f3d727ed1c4cfa"></a> `SingleTileVarlenScheduler._varlen_coord_map`。按参与 lane 对谓词投票并返回位掩码。本处传入 `group_start_tile + num_m_blocks_cumulative * params.num_head <= next_tile_idx`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L665)

<a id="python-1b13f697fb280c"></a> `SingleTileVarlenScheduler.get_current_work`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L615)

<a id="python-bf5b0605f5bc38"></a> `SingleTileVarlenScheduler.get_current_work`。按参与 lane 对谓词投票并返回位掩码。本处传入 `group_start_tile + num_m_blocks_cumulative * params.num_head <= next_tile_idx`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L646)

<a id="python-c93ce0c250205a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._get_tma_atom_kind`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `tcgen05.CtaGroup.ONE`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2421)

<a id="python-7e28ca78deee9a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._get_tma_atom_kind`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `tcgen05.CtaGroup.TWO`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2417)

<a id="python-fc70985b8320dd"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。把具体存储引擎/指针及逻辑布局组合为 tensor view。本处传入 `tCtAcc_fake.iterator`，`cute.make_layout(tCtAcc_fake.shape, stride=(tCtAcc_fake.stride[0], tCtAcc_fake.stride[1], tCtAcc_fake.stride[2], (256 - self.num_sf_tmem_cols) * tCtAcc_fake.stride[0][1]))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1333)

<a id="python-64592b4d9dbaa0"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 屏障存储 `storage.tile_info_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_tile_stage`，生产参与组 `tile_info_pipeline_producer_group`，消费参与组 `tile_info_pipeline_consumer_group`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1128)

<a id="python-07fb1e0b29dc5a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.ab_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_ab_stage`，生产参与组 `ab_pipeline_producer_group`，消费参与组 `ab_pipeline_consumer_group`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1092)

<a id="python-c0bcbaaf1902a5"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。让 UMMA 完成与异步消费者通过 pipeline 阶段协调。本处传入 屏障存储 `storage.acc_mbar_ptr.data_ptr()`，环形缓冲级数 `self.num_acc_stage`，生产参与组 `acc_pipeline_producer_group`，消费参与组 `acc_pipeline_consumer_group`，参与 CTA 排布 `cluster_layout_vmnk`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1111)

<a id="python-e3e04e12f877ba"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L492)

<a id="python-94514e3a6121f5"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1020)

<a id="python-aa77c29ae1501d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_a`，`tAgA_slice[None, future_k_block]`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1032)

<a id="python-071f1f2c92cd2c"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_a`，`tAgA_slice[None, pf_k_block]`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L962)

<a id="python-c1a39723607232"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_b`，`tBgB_slice[None, future_k_block]`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1036)

<a id="python-b2159bf43024e2"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_b`，`tBgB_slice[None, pf_k_block]`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L966)

<a id="python-adad53a1e01e6b"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。为之后的访问发出预取提示；命中率和时长必须另测。本处传入 `tma_atom_sfa`，`tAgSFA_slice[None, future_k_block]`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1040)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
