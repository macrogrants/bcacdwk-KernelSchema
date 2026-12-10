# cute.make_identity_tensor · 调用时的参数与作用域（4）

生成携带逻辑坐标的 tensor，便于边缘谓词比较。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-61ecf2a58c46c2"></a> `_FullyFusedDeltaRuleSm120.kv_store`：`(self.D, self.D)`。 [delta_rule_sm120.py 第 641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L641)

<a id="args-7de73d0a38c71f"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：`(d, blk_kv)`。 [delta_rule_sm90.py 第 820 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L820)

<a id="args-6821906e969d64"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：`(d, blk_q)`。 [delta_rule_sm90.py 第 818 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L818)

<a id="args-d63a295c67af30"></a> `_FullyFusedDeltaRuleSm90.run_aux_math_role`：`(self.BLK_Q, self.BLK_KV)`。 [delta_rule_sm90.py 第 1625 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1625)

<a id="args-17e211ca010834"></a> `_tail_store_pred`：`pred_shape`。 [hadamard.py 第 511 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L511)

<a id="args-7115955271343a"></a> `dKGemmKernel.kernel`：`cute.append(cute.slice_(self.mma_tiler_dK, (None, None, 0)), 1, up_to_rank=5)`。 [flash_bwd_mla_dk_sm100.py 第 618 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L618)

<a id="args-628bafb42a44da"></a> `gather_k_get_copy_fn`：`tile_shape_mk`。 [copy_utils.py 第 1300 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1300)

<a id="args-5eb6f4e5d6dc82"></a> `gather_m_get_copy_fn`：`(tile_M, tile_K)`。 [copy_utils.py 第 1226 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1226)

<a id="args-525020bc515d11"></a> `get_smem_load_C`：`sC.shape[:2]`。 [copy_utils.py 第 576 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L576)

<a id="args-da808ebfa9a7ac"></a> `get_smem_store_epi`：`sC_shape`。 [copy_utils.py 第 625 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L625)

<a id="args-0f3406c0d10606"></a> `load_scale_from_smem`：`(tile_m, tile_n)`。 [softmax.py 第 232 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L232)

<a id="args-6ce32cae6a72f6"></a> `store_scale_to_smem`：`(tile_m, tile_n)`。 [softmax.py 第 209 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L209)

<a id="args-fd903af8a320ac"></a> `test_patched_getitem_reaches_real_cute_tensor`：`((2, 3), 4)`。 [test_cute_tensor_indexing.py 第 59 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L59)

<a id="args-5f8f0e44201b68"></a> `test_patched_getitem_reaches_real_cute_tensor`：`(2, 3, 4)`。 [test_cute_tensor_indexing.py 第 55 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L55)

<a id="args-860b74f30f96d1"></a> `test_patched_setitem_forwards_canonicalized_index`：`(2, 3, 4)`。 [test_cute_tensor_indexing.py 第 83 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L83)

<a id="args-7633d76afa7e27"></a> `test_tmem_store_shapes`：`reg_shape`。 [minimal_tmem_shape.py 第 31 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L31)

<a id="args-8d90ee0457b043"></a> `test_tmem_store_shapes`：`tmem_shape`。 [minimal_tmem_shape.py 第 25 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L25)

[返回cute.make_identity_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
