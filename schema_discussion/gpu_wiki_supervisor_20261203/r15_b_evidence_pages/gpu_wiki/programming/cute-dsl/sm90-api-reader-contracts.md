# SM90 · 读具名调用的输入

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-9e804605eb93a7"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 将值以 warp 一致形式供后续运算使用。实际传入 `tidx // self.num_threads_per_warp_group`。 [flash_fwd_sm90.py 第 440 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L440)

<a id="read-4f0dbe7dc0a804"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 将值以 warp 一致形式供后续运算使用。实际传入 `tidx // self.num_threads_per_warp_group`。 [_fwd_d512_sm90.py 第 601 行等 4 处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L601)

<a id="read-e30afc4a8d2ae7"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 将值以 warp 一致形式供后续运算使用。实际传入 `tidx // self.num_threads_per_warp_group`。 [flash_bwd_sm90.py 第 671 行等 6 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L671)

<a id="read-88ee535df2f918"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 将值以 warp 一致形式供后续运算使用。实际传入 `tidx // self.num_threads_per_warp_group`。 [flash_fwd_sm90.py 第 441 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L441)

<a id="read-89fb7205223687"></a> `cute.arch.make_warp_uniform`。将值以 warp 一致形式供后续运算使用。实际传入 `cute.arch.warp_idx()`。 将值以 warp 一致形式供后续运算使用。实际传入 `tidx // self.num_threads_per_warp_group`。 [flash_bwd_sm90.py 第 658 行等 6 处](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L658)

<a id="read-7aee810093a721"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [gemm_sm90.py 第 586 行等 2 处](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L586)

<a id="read-6ff64d7f5aab96"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [_dq_d512_sm90.py 第 537 行等 3 处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L537)

<a id="read-5da279d7e43e32"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [delta_rule_cp_sm90.py 第 286 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L286)

<a id="read-6aee0b52d61e68"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_fwd_sm90.py 第 440 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L440)

<a id="read-da8e85668185ea"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [_fwd_d512_sm90.py 第 601 行等 3 处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L601)

<a id="read-5493fd278c0c84"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [delta_rule_sm90.py 第 1971 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1971)

<a id="read-9f195d0e62b22b"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_bwd_sm90.py 第 671 行等 5 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L671)

<a id="read-fd0d53ff852bf9"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [_dkdv_d384_sm90.py 第 716 行等 7 处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L716)

<a id="read-9a7689159cddb9"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_fwd_sm90.py 第 441 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L441)

<a id="read-abda416ee9fa2d"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [_dkdv_d512_sm90.py 第 524 行等 5 处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L524)

<a id="read-1530c2d78e1af8"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [_dq_d384_sm90.py 第 632 行等 3 处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L632)

<a id="read-d5e64d4237fa73"></a> `cute.arch.warp_idx`。读 CTA 内 warp 编号。本调用没有显式数据实参。 [flash_bwd_sm90.py 第 658 行等 5 处](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L658)

<a id="read-8ae59618564501"></a> `from_dlpack`。运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `k_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `beta.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `t.view(-1), assumed_align=128`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `cu_seqlens, assumed_align=8`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `v_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `t_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `alpha.view(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `transfer_t.view(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `state_t.view(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `initial_state.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `local_transfer_tma, assumed_align=128`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `local_state_tma, assumed_align=128`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `fixed_state.reshape(-1), assumed_align=128`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `q_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `o_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `alpha.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `state.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `fixed_state.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `tensormaps_t, assumed_align=128`。 [delta_rule_cp_sm90.py 第 537 行等 27 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L537)

<a id="read-98eaf0feb856e1"></a> `from_dlpack`。运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `q_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `k_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `v_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `o_tma, assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `alpha.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `beta.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `state.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `init_state.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `state_checkpoints.reshape(-1), assumed_align=16`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `checkpoint_cu_starts, assumed_align=8`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `tensormaps_t, assumed_align=128`。 运行时张量到 DSL 类型的桥接保留对齐、动态尺寸和 layout 约束；编译输入必须能代表实参。。实际传入 `cu_seqlens, assumed_align=8`。 [delta_rule_sm90.py 第 2399 行等 12 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2399)

[返回SM90 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
