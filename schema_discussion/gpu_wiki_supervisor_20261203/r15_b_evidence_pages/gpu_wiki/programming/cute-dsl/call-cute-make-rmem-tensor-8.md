# cute.make_rmem_tensor · 调用时的参数与作用域（8）

按 shape 与元素类型申请寄存器 tensor。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-4de6a9c6a10096"></a> `score_mod_global_q_and_kv_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 272 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L272)

<a id="args-d1d8013c6ed79b"></a> `score_mod_global_q_and_kv_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 274 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L274)

<a id="args-f2ee2f8f1c0507"></a> `score_mod_global_q_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 230 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L230)

<a id="args-5377f4c727ca70"></a> `score_mod_global_q_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 232 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L232)

<a id="args-cf9eb19ec9938b"></a> `score_mod_global_rel_plus_kv_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 251 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L251)

<a id="args-08974b4aaaab0b"></a> `score_mod_global_rel_plus_kv_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 253 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L253)

<a id="args-13b1c98183fe7c"></a> `score_mod_rel_bias_vectorized`：`kv_idx.shape`，`dtype=diff0.dtype`。 [score_mod_definitions.py 第 52 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L52)

<a id="args-bf3886c248b681"></a> `score_mod_rel_bias_x2_vectorized`：`kv_idx.shape`，`dtype=diff0.dtype`。 [score_mod_definitions.py 第 74 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L74)

<a id="args-5252354efbf742"></a> `score_mod_stress_complex_arithmetic`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 328 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L328)

<a id="args-59b70e45a07dd3"></a> `score_mod_stress_complex_arithmetic`：`1`，`dtype`。 [score_mod_definitions.py 第 330 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L330)

<a id="args-8342a7bba8cc15"></a> `score_mod_stress_conditional_mask`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 353 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L353)

<a id="args-70f975df8d6451"></a> `score_mod_stress_conditional_mask`：`1`，`dtype`。 [score_mod_definitions.py 第 355 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L355)

<a id="args-4610bcbab978bc"></a> `score_mod_stress_global_offset`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 440 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L440)

<a id="args-2c88d9d829ff4c"></a> `score_mod_stress_global_offset`：`1`，`dtype`。 [score_mod_definitions.py 第 442 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L442)

<a id="args-e0682fc250b6e8"></a> `score_mod_stress_multi_buffer`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 388 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L388)

<a id="args-a92bf9481e10af"></a> `score_mod_stress_multi_buffer`：`1`，`dtype`。 [score_mod_definitions.py 第 390 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L390)

<a id="args-b90c62f0ffcdb9"></a> `score_mod_stress_xor_pattern`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 462 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L462)

<a id="args-7defeed0eb5adf"></a> `score_mod_stress_xor_pattern`：`1`，`dtype`。 [score_mod_definitions.py 第 464 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L464)

<a id="args-fd6428d55bf50e"></a> `shuffle_sync`：`cute.make_layout((1,), stride=(1,))`，`type(value)`。 [utils.py 第 540 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L540)

<a id="args-0708dd91377c79"></a> `silu_mul_16`：`(16,)`，`Float32`。 [fp4_common.py 第 2449 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L2449)

<a id="args-b231e1d83e03aa"></a> `tensor_bias_and_scalar_scale_score`：`1`，`batch_bias.element_type`。 [test_score_mod.py 第 136 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L136)

<a id="args-030c16ceb2c565"></a> `tensor_bias_and_scalar_scale_score`：`1`，`cutlass.Int32`。 [test_score_mod.py 第 134 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L134)

<a id="args-b51bfbbed7bb6f"></a> `test_float32_writes_promote_to_complex64.body`：`2`，`Complex64`。 [test_complex.py 第 646 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L646)

<a id="args-7a0c857c811ffa"></a> `test_float64_writes_promote_to_complex64.body`：`1`，`Complex64`。 [test_complex.py 第 661 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L661)

<a id="args-5f06a4af4013c4"></a> `test_recast_to_complex64_kernel.body`：`16`，`Float32`。 [test_complex.py 第 519 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L519)

<a id="args-54d570c1ba2722"></a> `tmem_reg_frag`：`(val_shape, *iters)`，`frag_dtype`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 1103 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1103)

<a id="args-688aef19921c7d"></a> `warp_reduce`：`val.shape`，`val.dtype`。 [utils.py 第 403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L403)

[返回cute.make_rmem_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
