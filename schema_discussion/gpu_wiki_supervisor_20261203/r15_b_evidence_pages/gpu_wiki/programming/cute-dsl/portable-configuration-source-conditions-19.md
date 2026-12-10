# PORTABLE · 内核配置如何取值（19）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f4e29a80b15b0"></a> `unswizzle_sf`。tile 配置 `num_m_tiles` 取 `(row + 128 - 1) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L936)

<a id="rule-58532c572428b"></a> `warp_reduce`。分支 `const_expr(threads_in_group == cute.arch.WARP_SIZE)`。数据类型 `val_dtype` 取 `dtype if const_expr(dtype is not None) else getattr(val, 'dtype', None)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L29)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
