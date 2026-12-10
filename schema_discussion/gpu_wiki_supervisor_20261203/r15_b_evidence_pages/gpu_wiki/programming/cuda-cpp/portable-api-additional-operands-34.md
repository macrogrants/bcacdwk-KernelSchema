# PORTABLE · 算法实参和分发对象（34）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-5efd2fd5ded1915"></a> `gdn_verify_kernel_mtp`。计算倒平方根。实参 `sum_k + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L397)

<a id="operand-4705d583ccd7dae"></a> `gdn_verify_kernel_mtp`。计算自然指数。实参 `beta_x, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L418)

<a id="operand-a7ec4450c04ae30"></a> `gdn_verify_kernel_mtp`。计算自然指数。实参 `r_A_log, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L432)

<a id="operand-f77e9d0fe2714f9"></a> `gdn_verify_kernel_mtp`。计算自然指数。实参 `-r_b, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L434)

<a id="operand-a4a7a864b6444fa"></a> `gdn_verify_kernel_mtp`。计算自然指数。实参 `r_g_value, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L436)

<a id="operand-82337e05198a28a"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[0, i], r_h[0, i + 1]), src_b=(r_k[i], r_k[i + 1]), src_c=(sum_hk_a, sum_hk_a2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L989)

<a id="operand-1b4ee8addfd9f2c"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[1, i], r_h[1, i + 1]), src_b=(r_k[i], r_k[i + 1]), src_c=(sum_hk_b, sum_hk_b2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L994)

<a id="operand-1100973e775c732"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[2, i], r_h[2, i + 1]), src_b=(r_k[i], r_k[i + 1]), src_c=(sum_hk_c, sum_hk_c2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L999)

<a id="operand-e7441654da68e1f"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[3, i], r_h[3, i + 1]), src_b=(r_k[i], r_k[i + 1]), src_c=(sum_hk_d, sum_hk_d2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1004)

<a id="operand-cf5135a2fe53277"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_k[i], r_k[i + 1]), src_b=(v_new_a, v_new_a), src_c=(r_h[0, i], r_h[0, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1090)

<a id="operand-95eaf942a76d40f"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_k[i], r_k[i + 1]), src_b=(v_new_b, v_new_b), src_c=(r_h[1, i], r_h[1, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1095)

<a id="operand-71b3cffcca4c24d"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_k[i], r_k[i + 1]), src_b=(v_new_c, v_new_c), src_c=(r_h[2, i], r_h[2, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1100)

<a id="operand-42e768ebb7ea1d9"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_k[i], r_k[i + 1]), src_b=(v_new_d, v_new_d), src_c=(r_h[3, i], r_h[3, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1105)

<a id="operand-59b85f281f37cd8"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[0, i], r_h[0, i + 1]), src_b=(r_q[i], r_q[i + 1]), src_c=(sum_hq_a, sum_hq_a2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1110)

<a id="operand-e66416b4fd2a736"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[1, i], r_h[1, i + 1]), src_b=(r_q[i], r_q[i + 1]), src_c=(sum_hq_b, sum_hq_b2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1115)

<a id="operand-3fd48b82d538253"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[2, i], r_h[2, i + 1]), src_b=(r_q[i], r_q[i + 1]), src_c=(sum_hq_c, sum_hq_c2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1120)

<a id="operand-d8169ff7e9da836"></a> `gdn_verify_kernel_mtp`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[3, i], r_h[3, i + 1]), src_b=(r_q[i], r_q[i + 1]), src_c=(sum_hq_d, sum_hq_d2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1125)

<a id="operand-cc73d2a06b81cfc"></a> `gdn_verify_kernel_mtp_inline`。计算自然指数。实参 `beta_x_val, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1794)

<a id="operand-d32b52ed4a48a43"></a> `gdn_verify_kernel_mtp_inline`。计算自然指数。实参 `r_A_log, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1804)

<a id="operand-4b968188f9f2c50"></a> `gdn_verify_kernel_mtp_inline`。计算自然指数。实参 `r_g_value, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1805)

<a id="operand-29ec4ee3ca7626b"></a> `gdn_verify_kernel_mtp_inline`。计算自然指数。实参 `-r_b_val, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1807)

<a id="operand-225d0c8ee0bc68e"></a> `gdn_verify_kernel_mtp_inline`。计算倒平方根。实参 `sum_sq_k + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1904)

<a id="operand-8fbf1ac25902701"></a> `gdn_verify_kernel_mtp_inline`。计算倒平方根。实参 `sum_sq_q + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2058)

<a id="operand-7ea12665acbdced"></a> `gdn_verify_kernel_mtp_inline`。计算倒平方根。实参 `sum_sq_k + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2222)

<a id="operand-aca7a1cec051c17"></a> `gdn_verify_kernel_mtp_inline`。计算倒平方根。实参 `sum_sq_q + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2224)

<a id="operand-c86fdb2ad8aa40a"></a> `gdn_wide_vec_kernel`。计算倒平方根。实参 `sum_k + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1135)

<a id="operand-32f650a9a4d6448"></a> `gdn_wide_vec_kernel`。计算倒平方根。实参 `sum_q + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1148)

<a id="operand-42af074a4c537b6"></a> `gdn_wide_vec_kernel`。计算自然指数。实参 `beta_x_pre, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1173)

<a id="operand-7206dbb04ef735f"></a> `gdn_wide_vec_kernel`。计算自然指数。实参 `-cute.exp(r_A_log, fastmath=True) * softplus_x_pre, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1186)

<a id="operand-6bfd0f0fed5c54e"></a> `gdn_wide_vec_kernel`。计算自然指数。实参 `r_A_log, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1187)

<a id="operand-c5c7d067e789554"></a> `gdn_wide_vec_kernel`。计算自然指数。实参 `-r_b_pre, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1190)

<a id="operand-d0003a6fcc24115"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[0, i], r_h[0, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1386)

<a id="operand-108e76a99f50c9d"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[1, i], r_h[1, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1391)

<a id="operand-791a26d6be8a86b"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[2, i], r_h[2, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1396)

<a id="operand-be8d5ada169d119"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[3, i], r_h[3, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1401)

<a id="operand-150e3a44ab446fd"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn0, vn0), src_c=(r_h[0, i], r_h[0, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1467)

<a id="operand-9dd75a6fa4cc517"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn1, vn1), src_c=(r_h[1, i], r_h[1, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1472)

<a id="operand-f6c13a49f75aabd"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn2, vn2), src_c=(r_h[2, i], r_h[2, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1477)

<a id="operand-ef441a66af597dd"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn3, vn3), src_c=(r_h[3, i], r_h[3, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1482)

<a id="operand-637100084447668"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[0, i], r_h[0, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1653)

<a id="operand-76b2d4d4ffe9895"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[1, i], r_h[1, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1658)

<a id="operand-87185a011e4cc21"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[2, i], r_h[2, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1663)

<a id="operand-e72f403df4bb85f"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[3, i], r_h[3, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1668)

<a id="operand-fb7bdaa8362d991"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn0, vn0), src_c=(r_h[0, i], r_h[0, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1727)

<a id="operand-c0a7395a0b0f9cc"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn1, vn1), src_c=(r_h[1, i], r_h[1, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1732)

<a id="operand-0a4ea38aa94fe36"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn2, vn2), src_c=(r_h[2, i], r_h[2, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1737)

<a id="operand-e9d28c9ddbfe04f"></a> `gdn_wide_vec_kernel`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn3, vn3), src_c=(r_h[3, i], r_h[3, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1742)

<a id="operand-a391636eadcb8b4"></a> `gdn_wide_vec_kernel_t1`。计算倒平方根。实参 `sum_q + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2108)

<a id="operand-523cb444ee2c118"></a> `gdn_wide_vec_kernel_t1`。计算倒平方根。实参 `sum_k + 1e-06, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2109)

<a id="operand-91b6573924c3d8b"></a> `gdn_wide_vec_kernel_t1`。计算自然指数。实参 `beta_x_pre, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2136)

<a id="operand-53de805bb159bb5"></a> `gdn_wide_vec_kernel_t1`。计算自然指数。实参 `-cute.exp(r_A_log, fastmath=True) * softplus_x_pre, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2149)

<a id="operand-bba80fba0352b2f"></a> `gdn_wide_vec_kernel_t1`。计算自然指数。实参 `r_A_log, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2150)

<a id="operand-9bb5ca20e635f55"></a> `gdn_wide_vec_kernel_t1`。计算自然指数。实参 `-r_b_pre, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2153)

<a id="operand-d1d0c7edd092796"></a> `gdn_wide_vec_kernel_t1`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[0, i], r_h[0, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2222)

<a id="operand-2a44a3b64896d2a"></a> `gdn_wide_vec_kernel_t1`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[1, i], r_h[1, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2227)

<a id="operand-74f2968d9529dc6"></a> `gdn_wide_vec_kernel_t1`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[2, i], r_h[2, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2232)

<a id="operand-67734593fff1d24"></a> `gdn_wide_vec_kernel_t1`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(r_h[3, i], r_h[3, i + 1]), src_b=(r_g, r_g), src_c=(cutlass.Float32(0.0), cutlass.Float32(0.0))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2237)

<a id="operand-3862c6f9a89d909"></a> `gdn_wide_vec_kernel_t1`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn0, vn0), src_c=(r_h[0, i], r_h[0, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2296)

<a id="operand-691dde2c50ee647"></a> `gdn_wide_vec_kernel_t1`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn1, vn1), src_c=(r_h[1, i], r_h[1, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2301)

<a id="operand-591184627bfb13e"></a> `gdn_wide_vec_kernel_t1`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn2, vn2), src_c=(r_h[2, i], r_h[2, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2306)

<a id="operand-1590a47e26c9180"></a> `gdn_wide_vec_kernel_t1`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `src_a=(kv0, kv1), src_b=(vn3, vn3), src_c=(r_h[3, i], r_h[3, i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2311)

<a id="operand-94faf9998d7cc1e"></a> `gen_uniform_offsets`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `device_policy, segment_offsets.begin(), segment_offsets.end(), segment_offsets.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/generators_uniform_offsets.cu#L35)

<a id="operand-a9e2e5ec6ab4699"></a> `gen_values_between`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `device_policy, dist, dist + data.size(), data.begin(), random_to_item_t<T>(min, max)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/generators_gen_values.cu#L20)

<a id="operand-8d0e07a5fbc38c8"></a> `generate`。按给定生成器填入输出范围。实参 `select_system(system), first, last, gen`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/generate.inl#L69)

<a id="operand-105945a96e4baab"></a> `generate`。把给定操作应用到范围内每个输入。实参 `exec, first, last, generate_functor<Generator>{::cuda::std::move(gen)}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/generate.inl#L41)

<a id="operand-2356dea9f4b990f"></a> `generate_lhs_rhs`。统计满足谓词的输入数。实参 `rnd_selector_val.begin(), rnd_selector_val.end(), select_lhs_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L98)

<a id="operand-dea5e4508b4a69b"></a> `generate_lhs_rhs`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `increasing_input.begin(), increasing_input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L124)

<a id="operand-efdc4f31cc01740"></a> `generate_lhs_rhs`。只将满足谓词的元素转入输出范围。实参 `increasing_input.cbegin(), increasing_input.cbegin() + pivot_point_val, rnd_selector_val.cbegin(), keys_lhs.begin(), select_lhs_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L127)

<a id="operand-ecf6b5e77788638"></a> `generate_lhs_rhs`。只将满足谓词的元素转入输出范围。实参 `increasing_input.cbegin(), increasing_input.cbegin() + pivot_point_val, rnd_selector_val.cbegin(), keys_rhs.begin(), select_rhs_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L134)

<a id="operand-d4f41220d6e8e47"></a> `generate_lhs_rhs`。按原输入范围次序搬到目标起点。实参 `increasing_input.cbegin() + pivot_point_val, increasing_input.cbegin() + elements, end_rhs`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L140)

<a id="operand-fdaaff25aea6061"></a> `generate_random_data`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `sizeof(T), sizeof(uint32_t)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/nvbench_helper/device_side_benchmark.cuh#L13)

<a id="operand-17022dfe276dee5"></a> `generate_segment_offsets`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `num_items, num_segments`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L449)

<a id="operand-f6cb131b0ab9dde"></a> `generate_segment_offsets`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `c2h::device_policy, offsets.begin(), offsets.end(), offsets.begin(), OffsetT{0}, radix_offset_scan_op_t<OffsetT>{static_cast<OffsetT>(num_items)}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L452)

<a id="operand-43467bae8ca1825"></a> `getBufSymPtr`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `char`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__types.h#L114)

<a id="operand-f7e9740a384ac7d"></a> `getKernel`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `cuLibraryLoadData(&lib_, cubin_.data(), nullptr, nullptr, 0, nullptr, nullptr, 0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/runtime.cuh#L92)

<a id="operand-7d5788717c758ce"></a> `getKernel`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `cuLibraryGetKernelCount(&numKernels, lib_)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/runtime.cuh#L95)

<a id="operand-6767e5d4de08104"></a> `getKernel`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `cuLibraryEnumerateKernels(kernels.data(), numKernels, lib_)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/runtime.cuh#L98)

<a id="operand-a8c4a8fae54c709"></a> `getKernel`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `cuKernelGetName(&kernelName, kernel)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/runtime.cuh#L102)

<a id="operand-5a9c618f06c69c3"></a> `getNewClientEntry`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&client, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L227)

<a id="operand-7f045b447f83567"></a> `getNewCollEntry`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&coll, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L73)

<a id="operand-773cf89f6752a04"></a> `getNewCollEntry`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&coll->fwdConns, nRasConns`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L81)

<a id="operand-d008a75081aa743"></a> `getNewConnEntry`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&conn, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/rasnet.cc#L58)

<a id="operand-fbeab2242cd8ef0"></a> `getNewSockEntry`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&sock, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/rasnet.cc#L439)

<a id="operand-1eef50a7a62a997"></a> `getOptions`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `0 <= actTypeInt && actTypeInt < static_cast<int64_t>(ActivationType::InvalidType), "Unknown activation type", serializeActivationType(activationType), "of enum", actTypeInt`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L359)

<a id="operand-901921e8439a935"></a> `getOptions`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `isGatedAct, "PermuteGemm1 BiasType::Mn requires a gated activation (SwiGlu/GeGlu)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L369)

<a id="operand-78da7ab41864952"></a> `getOptions`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `!useDeepSeekFp8, "PermuteGemm1 BiasType::Mn requires fusedAct=true (not DeepSeek FP8)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L371)

<a id="operand-0df0fc3258a6127"></a> `getOptions`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `useShuffledMatrix, "PermuteGemm1 BiasType::Mn requires useShuffledMatrix=true"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L373)

<a id="operand-d3971128369c211"></a> `getStateSymPtr`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `char`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__types.h#L88)

<a id="operand-8097b429d36db9e"></a> `getStateSymPtr`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `ncclGinOutboxState`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__types.h#L90)

<a id="operand-86f8ccd75fad569"></a> `getTileConfigAsInt`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `false && "Invalid SM version"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L409)

<a id="operand-01fdea04b11cfdb"></a> `getWorkspaceSizeInBytes`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `tactic >= 0 && tactic < gemm.getNumGemmConfigs(), "Invalid tactic in getWorkspaceSizeInBytes"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_gemm_runner.cu#L119)

<a id="operand-ebb6599fea67985"></a> `getWorkspaceSizeInBytes`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `tactic >= 0 && tactic < gemm.getNumGemmConfigs(), "Invalid tactic in getWorkspaceSizeInBytes"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_low_latency_gemm_runner.cu#L122)

<a id="operand-9adc7f1a12c3c32"></a> `get_compute_capability`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `cudaDeviceGetAttribute(&capability_major, cudaDevAttrComputeCapabilityMajor, device)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/hardware_info.h#L32)

<a id="operand-eaee09851d386a0"></a> `get_compute_capability`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `cudaDeviceGetAttribute(&capability_minor, cudaDevAttrComputeCapabilityMinor, device)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/hardware_info.h#L33)

<a id="operand-2fed9dcf87ea102"></a> `get_cublas_handle`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDevice(&dev)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/gnu/06-pdgemm.cpp#L32)

<a id="operand-c189449ae2a5a19"></a> `get_cublas_handle`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cublasCreate(&result)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/gnu/06-pdgemm.cpp#L38)

<a id="operand-ec1bbdf58128948"></a> `get_current_device`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `cudaGetDevice(&device)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/hardware_info.h#L26)

<a id="operand-52a364b83a7300f"></a> `get_device_from_stream`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuStreamGetCtx(stream_driver, &ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/stream_to_dev.cuh#L44)

<a id="operand-2c95c66f0adb214"></a> `get_device_from_stream`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxPushCurrent(ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/stream_to_dev.cuh#L48)

<a id="operand-506b603fda0a412"></a> `get_device_from_stream`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetDevice(&stream_dev)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/stream_to_dev.cuh#L49)

<a id="operand-f1e610c6108ac96"></a> `get_device_from_stream`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxPopCurrent(&ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/stream_to_dev.cuh#L50)

<a id="operand-4f33f5de2b936ca"></a> `get_num_sm`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `cudaDeviceGetAttribute(&multiprocessor_count, cudaDevAttrMultiProcessorCount, device)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/hardware_info.h#L39)

<a id="operand-c9143bef223dd65"></a> `get_permutation`。从 init 按步长填充序列。实参 `h_permutation.begin(), h_permutation.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L253)

<a id="operand-4d2af0d984ca065"></a> `get_permutation`。从 init 按步长填充序列。实参 `h_permutation.begin(), h_permutation.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_custom.cu#L105)

<a id="operand-72d0f0f12c042ff"></a> `get_shuffled_buffer_offsets`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `BufferOffsetT{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched_common.cuh#L58)

<a id="operand-00b4abce1c05bb4"></a> `get_shuffled_buffer_offsets`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `permuted_buffer_sizes_it, permuted_buffer_sizes_it + num_buffers, permuted_offsets.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched_common.cuh#L68)

<a id="operand-8b655c44c22f119"></a> `get_shuffled_buffer_offsets`。按索引把输入各项写入输出。实参 `buffer_index_it, buffer_index_it + num_buffers, pmt_idxs.cbegin(), scatter_idxs.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched_common.cuh#L71)

<a id="operand-0fafdc88d83cb98"></a> `get_shuffled_buffer_offsets`。按索引从源范围收集并依次写出。实参 `scatter_idxs.cbegin(), scatter_idxs.cend(), permuted_offsets.cbegin(), buffer_offsets.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched_common.cuh#L75)

<a id="operand-0dffdea0d80444c"></a> `get_size`。在断言启用情况下检查传入布尔条件。实参 `error == cudaSuccess, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/temporary_storage.cuh#L284)

<a id="operand-eb1d8cfbc68b660"></a> `get_temporary_buffer`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `sizeof(T) * n, sizeof(value_type)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/execute_with_allocator.h#L40)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
