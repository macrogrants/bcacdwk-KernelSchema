# Python 调用 · 流水、张量和测试实参（3）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-ae1b5e94ef270c"></a> `BlockSparsityKernel.kernel`。只要参与 lane 中有一个谓词成立就返回真。本处传入 `Boolean(not thread_result) & thread_is_valid`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L187)

<a id="python-43a95f51c0323c"></a> `BlockSparsityKernel.kernel`。只要参与 lane 中有一个谓词成立就返回真。本处传入 `Boolean(not thread_result) & thread_is_valid`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L241)

<a id="python-58539562b58243"></a> `BlockSparsityKernel.kernel`。只要参与 lane 中有一个谓词成立就返回真。本处传入 `lane_masked`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L303)

<a id="python-8b410c9c757452"></a> `BlockSparsityKernel.kernel`。只要参与 lane 中有一个谓词成立就返回真。本处传入 `lane_unmasked`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L302)

<a id="python-ddaf9528d07be5"></a> `BlockSparsityKernel.kernel`。只要参与 lane 中有一个谓词成立就返回真。本处传入 `thread_has_masked & thread_in_bounds`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L287)

<a id="python-c420d09c591c4d"></a> `BlockSparsityKernel.kernel`。只要参与 lane 中有一个谓词成立就返回真。本处传入 `thread_has_masked & thread_is_valid`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L233)

<a id="python-e2309e4bb1ccfd"></a> `BlockSparsityKernel.kernel`。只要参与 lane 中有一个谓词成立就返回真。本处传入 `thread_has_unmasked & thread_in_bounds`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L286)

<a id="python-fdb658645aa60e"></a> `BlockSparsityKernel.kernel`。只要参与 lane 中有一个谓词成立就返回真。本处传入 `thread_has_unmasked & thread_is_valid`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L230)

<a id="python-9f4626d3f5fb21"></a> `BlockSparsityKernel.kernel`。只要参与 lane 中有一个谓词成立就返回真。本处传入 `thread_result & thread_is_valid`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L186)

<a id="python-64d4dbc5d895d3"></a> `BlockSparsityKernel.kernel`。只要参与 lane 中有一个谓词成立就返回真。本处传入 `thread_result & thread_is_valid`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L240)

<a id="python-8f999804183c5e"></a> `CPDeltaRuleFixupSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2032)

<a id="python-5ca4f909f4a77f"></a> `CPDeltaRuleFixupSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.m_mbar_ptr.data_ptr()`，环形缓冲级数 `self.m_stage`，生产参与组 `producer_group`，消费参与组 `consumer_group`，该阶段预期事务字节 `self.tma_load_m_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2151)

<a id="python-9c48a4d6720a88"></a> `CPDeltaRuleFixupSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.n_mbar_ptr.data_ptr()`，环形缓冲级数 `self.n_stage`，生产参与组 `producer_group`，消费参与组 `consumer_group`，该阶段预期事务字节 `self.tma_load_n_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2159)

<a id="python-63280a93e66789"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `tSMrM[None, None, iter_k]`，`cutlass.TFloat32`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1978)

<a id="python-7d4561f31c5292"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `tSMrM[None, None, iter_k]`，`cutlass.TFloat32`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1990)

<a id="python-c78dd05a7add13"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`。按目标元素重解释同一存储，访问宽度与对齐须满足新表示。本处传入 `tSMrS[None, None, iter_k]`，`cutlass.TFloat32`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1975)

<a id="python-d4e34045129bd2"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1220)

<a id="python-ea213515795f35"></a> `CPDeltaRuleMNPrecomputeSm90._math_order_init`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `NamedBarrier.MATH_WG0`，number_of_threads `256`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L618)

<a id="python-8bf0fc7d6bc900"></a> `CPDeltaRuleMNPrecomputeSm90._math_order_notify`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `NamedBarrier.MATH_WG0`，number_of_threads `256`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L636)

<a id="python-d573796802b0fb"></a> `CPDeltaRuleMNPrecomputeSm90._math_order_notify`。向具名 barrier 报告到达；还需配对参与数和等待/完成机制。本处传入 屏障编号 `NamedBarrier.MATH_WG1`，number_of_threads `256`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L632)

<a id="python-a78b0e830f2665"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L858)

<a id="python-befebc8933a360"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L886)

<a id="python-36cf9d06d86c58"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L897)

<a id="python-19c04172b5a7a2"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L929)

<a id="python-162d392aa31a9f"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L946)

<a id="python-eb5de75f45ce54"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L855)

<a id="python-60c7be7d473da4"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L883)

<a id="python-af5f47995b1753"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L894)

<a id="python-cc8688dab7c5db"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L926)

<a id="python-171dfcce5033ae"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L943)

<a id="python-9584d5aed2d821"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.BLK, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L797)

<a id="python-472fd5685451a5"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.BLK, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.MN, cute.nvgpu.OperandMajorMode.K)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L784)

<a id="python-7be2e322f8d946"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.D, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.MN)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L811)

<a id="python-b9861c5aa0ddf5"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。本处传入 `cute.make_mma_atom(warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.BLK, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K))`，`cute.make_layout((2, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L796)

<a id="python-86ac6e00dec4e2"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。本处传入 `cute.make_mma_atom(warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.BLK, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.MN, cute.nvgpu.OperandMajorMode.K))`，`cute.make_layout((2, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L783)

<a id="python-caf66a22e61923"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。本处传入 `cute.make_mma_atom(warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.D, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.MN))`，`cute.make_layout((2, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L810)

<a id="python-c4fbf91f5a97d7"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L860)

<a id="python-79c6e79ffe3a0c"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L888)

<a id="python-fb1f2b51f4c105"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L899)

<a id="python-7e3a37fbcfc7dd"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L931)

<a id="python-be624c3c20f69f"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L948)

<a id="python-5e2175b40b246d"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.k_mbar_ptr.data_ptr()`，环形缓冲级数 `self.k_stage`，生产参与组 `load_producer_group`，消费参与组 `load_consumer_group`，该阶段预期事务字节 `self.tma_load_k_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1404)

<a id="python-b5a3d5b8c6d05d"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.t_mbar_ptr.data_ptr()`，环形缓冲级数 `self.t_stage`，生产参与组 `load_producer_group`，消费参与组 `load_consumer_group`，该阶段预期事务字节 `self.tma_load_t_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1420)

<a id="python-08ea98bb85f472"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.v_mbar_ptr.data_ptr()`，环形缓冲级数 `self.v_stage`，生产参与组 `load_producer_group`，消费参与组 `load_consumer_group`，该阶段预期事务字节 `self.tma_load_v_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1412)

<a id="python-07ca512dc424d1"></a> `CPDeltaRuleMNPrecomputeSm90.run_math_role`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.D, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.MN)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1060)

<a id="python-4342e9ec0c1be7"></a> `CPDeltaRuleMNPrecomputeSm90.run_math_role`。用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。本处传入 `cute.make_mma_atom(warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.D, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.MN))`，`cute.make_layout((2, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1059)

<a id="python-cf7454855016b3"></a> `CPDeltaRulePrefillSm90.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3107)

<a id="python-35ee8becf50e26"></a> `CPDeltaRulePrefillSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3093)

<a id="python-e3a92c24e4edd9"></a> `CPDeltaRulePrefillSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.k_mbar_ptr.data_ptr()`，环形缓冲级数 `self.k_stage`，生产参与组 `load_producer_group`，消费参与组 `qk_load_consumer_group`，该阶段预期事务字节 `self.tma_load_k_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3404)

<a id="python-aac6484abface4"></a> `CPDeltaRulePrefillSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.q_mbar_ptr.data_ptr()`，环形缓冲级数 `self.q_stage`，生产参与组 `load_producer_group`，消费参与组 `qk_load_consumer_group`，该阶段预期事务字节 `self.tma_load_q_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3396)

<a id="python-bf258fc60c2fb6"></a> `CPDeltaRulePrefillSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.t_mbar_ptr.data_ptr()`，环形缓冲级数 `self.t_stage`，生产参与组 `load_producer_group`，消费参与组 `t_consumer_group`，该阶段预期事务字节 `self.tma_load_t_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3420)

<a id="python-362b3e232ea700"></a> `CPDeltaRulePrefillSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.v_mbar_ptr.data_ptr()`，环形缓冲级数 `self.v_stage`，生产参与组 `load_producer_group`，消费参与组 `v_consumer_group`，该阶段预期事务字节 `self.tma_load_v_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3412)

<a id="python-34af8192eaf0d0"></a> `CPDeltaRulePrefillSm90.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 屏障存储 `storage.kk_mbar_ptr.data_ptr()`，环形缓冲级数 `self.kk_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, NUM_AUX_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, NUM_STATE_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3446)

<a id="python-623d0a8697f199"></a> `CPDeltaRulePrefillSm90.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 屏障存储 `storage.qk_mbar_ptr.data_ptr()`，环形缓冲级数 `self.qk_stage`，生产参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, NUM_AUX_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP)`，消费参与组 `pipeline.CooperativeGroup(pipeline.Agent.Thread, NUM_STATE_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3434)

<a id="python-fdce60fc354600"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2583)

<a id="python-29b9ae9c7a83a6"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2576)

<a id="python-4860fb46efeeb0"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2584)

<a id="python-8c6a945748ac8a"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (self.BLK_KV, self.BLK_KV, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2673)

<a id="python-6d05637baac045"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (self.BLK_Q, self.BLK_KV, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2660)

<a id="python-bb212cf898def9"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`。用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。本处传入 `cute.make_mma_atom(warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (self.BLK_KV, self.BLK_KV, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K))`，`cute.make_layout((1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2672)

<a id="python-b136fcf30e0a01"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`。用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。本处传入 `cute.make_mma_atom(warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (self.BLK_Q, self.BLK_KV, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K))`，`cute.make_layout((1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2659)

<a id="python-24b4371f88b5d0"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.D, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.MN)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2848)

<a id="python-b6bfc2704ad630"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`。用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。本处传入 `cute.make_mma_atom(warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (64, self.D, 16), warpgroup.OperandSource.RMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.MN))`，`cute.make_layout((2, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2847)

<a id="python-5031ffc0373a2f"></a> `CPDeltaRuleTPrecomputeSm90.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L230)

<a id="python-b453666dc49847"></a> `CPDeltaRuleTPrecomputeSm90.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 屏障存储 `storage.k_mbar_ptr.data_ptr()`，环形缓冲级数 `1`，生产参与组 `load_producer_group`，消费参与组 `tma_consumer_group`，该阶段预期事务字节 `self.tma_load_k_bytes`，参与 CTA 排布 `cute.make_layout((1, 1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L339)

<a id="python-9a0e32f2904d6e"></a> `CPDeltaRuleTPrecomputeSm90.kernel`。将本 warpgroup 此前发出的异步矩阵运算组成提交组。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L423)

<a id="python-8f579dcd8c7632"></a> `CPDeltaRuleTPrecomputeSm90.kernel`。按所选 scope/proxy/warpgroup 建立指令顺序；该操作不等于完整线程会合。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L421)

<a id="python-41c001f3625689"></a> `CPDeltaRuleTPrecomputeSm90.kernel`。构造具名矩阵运算的基础 atom。本处传入 `warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (self.BLK, self.BLK, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K)`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L398)

<a id="python-b1336ccb714467"></a> `CPDeltaRuleTPrecomputeSm90.kernel`。用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。本处传入 `cute.make_mma_atom(warpgroup.MmaF16BF16Op(self.dtype, self.acc_dtype, (self.BLK, self.BLK, 16), warpgroup.OperandSource.SMEM, cute.nvgpu.OperandMajorMode.K, cute.nvgpu.OperandMajorMode.K))`，`cute.make_layout((1, 1, 1))`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L397)

<a id="python-a3ad081f52c05d"></a> `CPDeltaRuleTPrecomputeSm90.kernel`。等待已提交的相应 warpgroup 异步组降至允许的在飞数。本处传入 `0`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L424)

<a id="python-7a84522d98ca53"></a> `ChunkDeltaRuleFwdH.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L360)

<a id="python-3530f5c6db3c8f"></a> `ChunkDeltaRuleFwdH.__call__`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `self.cta_group`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L359)

<a id="python-2b3239318d7369"></a> `ChunkDeltaRuleFwdH.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `1`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len(self.cuda_warp_ids))`，该阶段预期事务字节 `self.tma_h0_bytes`，屏障存储 `storage.h0_load_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L752)

<a id="python-c5e1fc63108489"></a> `ChunkDeltaRuleFwdH.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.gk_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len(self.cuda_warp_ids))`，该阶段预期事务字节 `self.tma_gk_bytes`，屏障存储 `storage.load_gk_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L744)

<a id="python-ac4f74568b0cf1"></a> `ChunkDeltaRuleFwdH.kernel`。以 TMA 完成记账衔接生产者和消费者。本处传入 环形缓冲级数 `self.u_stage`，生产参与组 `make_thread_cooperative_group(len([self.load_warp_id]))`，消费参与组 `make_thread_cooperative_group(len(self.cuda_warp_ids))`，该阶段预期事务字节 `self.tma_u_bytes`，屏障存储 `storage.load_u_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L729)

<a id="python-90f8765846cbfd"></a> `ChunkDeltaRuleFwdH.kernel`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.kv_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1198)

<a id="python-afebb115006c23"></a> `ChunkDeltaRuleFwdH.kernel`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.kv_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1273)

<a id="python-40898f41e5d6b3"></a> `ChunkDeltaRuleFwdH.kernel`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.wh_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1216)

<a id="python-b103079db55a52"></a> `ChunkDeltaRuleFwdH.kernel`。按 pattern 选择相应的嵌套 mode 以投影 tensor 或形状。本处传入 `self.wh_mma_tiler`，`(1, 1, None)`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1268)

<a id="python-b6a230a66b4b04"></a> `ChunkDeltaRuleFwdH.kernel`。按指定组的到达/释放轮换缓冲 stage。本处传入 环形缓冲级数 `self.h_out_stage`，生产参与组 `make_thread_cooperative_group(self.threads_per_warp * len(self.cuda_warp_ids))`，消费参与组 `make_thread_cooperative_group(self.threads_per_warp)`，屏障存储 `storage.h_out_mbar.data_ptr()`。 [原调用](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L722)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
