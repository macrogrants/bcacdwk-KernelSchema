# cute.recast_ptr · 调用时的参数与作用域（3）

按目标元素及空间重新解释指针。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-aebd36301c719e"></a> `TmemOperandA.view`：`base_ptr + col_offset`，`dtype=A.dtype`。 [tmem.py 第 190 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L190)

<a id="args-73251a86e556dc"></a> `_FullyFusedDeltaRuleSm120.kernel`：`storage.smem_kk.data_ptr()`，`dtype=self.dtype`。 [delta_rule_sm120.py 第 1763 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1763)

<a id="args-ba98db2958bc0b"></a> `_FullyFusedDeltaRuleSm90.kernel`：`storage.smem_kk.data_ptr()`，`dtype=self.dtype`。 [delta_rule_sm90.py 第 2051 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2051)

<a id="args-10b1bac299733b"></a> `alias_acc_as_tmem`：`acc.iterator`，`dtype=dtype`。 [tmem.py 第 242 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L242)

<a id="args-83c682eeb7719b"></a> `as_position_independent_swizzle_tensor`：`tensor.iterator`，`dtype=tensor.element_type`。 [copy_utils.py 第 427 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L427)

<a id="args-e1a4512de6f11b"></a> `dQdQvGemmKernel.kernel`：`sK.iterator`，`sdQ_layout.inner`，`self.dq_dtype`。 [flash_bwd_mla_dq_dqv_sm100.py 第 600 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L600)

<a id="args-bbee9e39415707"></a> `dQdQvGemmKernel.kernel`：`sV.iterator`，`sdQv_layout.inner`，`self.dq_dtype`。 [flash_bwd_mla_dq_dqv_sm100.py 第 606 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L606)

[返回cute.recast_ptr 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
