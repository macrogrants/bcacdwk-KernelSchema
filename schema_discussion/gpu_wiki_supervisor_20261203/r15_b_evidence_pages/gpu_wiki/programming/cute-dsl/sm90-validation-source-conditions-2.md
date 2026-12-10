# SM90 · 输入与测试条件（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b23eee0911dfa"></a> `GemmSm90.__init__`。分支 `gather_A`。断言要求 `cluster_shape_mnk[1]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L154)

<a id="rule-4f7d7c0ee4a9c"></a> `GemmSm90.__init__`。分支 `not self.pingpong`。断言要求 （`atom_layout_m` 属于 `[1, 2, 3]`） 且 （`atom_layout_n` 属于 `[1, 2]`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L200)

<a id="rule-143f8646cad15"></a> `GemmSm90.__init__`。分支 `self.gather_A`。断言要求 `self.num_mcast_ctas_a` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L207)

<a id="rule-a874af542a68c"></a> `GemmSm90.__init__`。分支 `self.pingpong`。断言要求 `self.is_persistent`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L149)

<a id="rule-f1c0ca5d0943d"></a> `GemmSm90.__init__`。分支 `self.pingpong`。断言要求 `self.mma_warp_groups` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L215)

<a id="rule-71e79433e46b0"></a> `GemmSm90.__init__`。分支 `self.use_clc_persistence`。断言要求 `self.arch` 等于 `100`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L146)

<a id="rule-aa8a251d7efe3"></a> `GemmSm90._make_smem_layouts`。分支 `c_dtype is not None`。断言要求 `c_layout` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1424)

<a id="rule-c7f220e1d31ce"></a> `GemmSm90._setup_tiled_mma`。断言要求 `tile_k % mma_inst_shape_k` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L294)

<a id="rule-0ea83f2626032"></a> `GemmSm90._setup_tiled_mma`。断言要求 `tile_k` 大于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L293)

<a id="rule-888ef46a77234"></a> `GemmSm90.epi_retile_acc`。断言要求 `cute.size(acc_divide, mode=[3])` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1136)

<a id="rule-af91dd2b3c080"></a> `GemmSm90.kernel`。断言要求 以下条件不成立（（`varlen_m`） 且 （`varlen_k`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L579)

<a id="rule-f43ed1002e037"></a> `GemmSm90.kernel`。分支 `const_expr(self.gather_A)`。断言要求 （`varlen_m`） 或 （`varlen_k`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L581)

<a id="rule-a545f341547df"></a> `GemmSm90.pingpong_barrier_arrive`。断言要求 `stage` 属于 `['mma', 'epi']`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1205)

<a id="rule-8d7c2fcd15435"></a> `GemmSm90.pingpong_barrier_sync`。断言要求 `stage` 属于 `['mma', 'epi']`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1197)

<a id="rule-7a43792ca0678"></a> `_ffpa_attn_backward_sm90`。抛出 `NotImplementedError` 的分支条件为 `local`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm90.py#L187)

<a id="rule-08210f4be3b62"></a> `_ffpa_attn_backward_sm90`。抛出 `NotImplementedError` 的分支条件为 `softcap` 不等于 `0.0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm90.py#L181)

<a id="rule-b7eb0400837c0"></a> `_ffpa_attn_forward_sm90`。抛出 `NotImplementedError` 的分支条件为 （`mask_mod` 对象不同于 `None`） 且 （`is_varlen`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm90.py#L171)

<a id="rule-42a39e12ad869"></a> `_ffpa_attn_forward_sm90`。抛出 `ValueError` 的分支条件为 （`softcap` 对象不同于 `None`） 且 （`score_mod` 对象不同于 `None`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm90.py#L158)

<a id="rule-cb75becb93f9a"></a> `_generic_tile_head_dim`。抛出 `ValueError` 的分支条件为 `head_dim` 不等于 `head_dim_v`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm90.py#L19)

<a id="rule-d79c9206e94d6"></a> `_generic_tile_head_dim`。抛出 `ValueError` 的分支条件为 （`head_dim` 小于 `MIN_SUPPORTED_HEAD_DIM`） 或 （`head_dim` 大于 `SM90_SUPPORTED_HEAD_DIM`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm90.py#L24)

<a id="rule-67fbdd30c5018"></a> `partition_fragment_ABC`。分支 `const_expr(not swap_AB)`。断言要求 `sB` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L180)

<a id="rule-8b38fa0e3091a"></a> `partition_fragment_ABC`。分支 `const_expr(not swap_AB)；const_expr(not is_rs)`。断言要求 `sA` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L176)

<a id="rule-c53b251635405"></a> `partition_fragment_ABC`。分支 `非（const_expr(not swap_AB)）`。断言要求 `sA` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L191)

<a id="rule-3d4638322b86b"></a> `partition_fragment_ABC`。分支 `非（const_expr(not swap_AB)）；const_expr(not is_rs)`。断言要求 `sB` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L187)

[返回SM90 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-907c823e8)
