# SM120 · 读具名调用的输入

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-e7da77ad68509b"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [gemm_sm120.py 第 189 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L189)

<a id="read-20d80bf28f86ef"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [delta_rule_sm120.py 第 1683 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1683)

<a id="read-22c49f45cb8833"></a> `from_dlpack`。运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `q_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `k_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `v_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `o_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `alpha.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `beta.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `state.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `init_state.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `state_checkpoints.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `checkpoint_cu_starts, assumed_align=8`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `tensormaps_t, assumed_align=128`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `cu_seqlens, assumed_align=8`。 [delta_rule_sm120.py 第 2052 行等 12 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L2052)

[返回SM120 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
