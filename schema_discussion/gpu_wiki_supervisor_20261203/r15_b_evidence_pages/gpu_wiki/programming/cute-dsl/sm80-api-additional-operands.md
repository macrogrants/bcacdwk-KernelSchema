# SM80 · 算法实参和分发对象

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-390fb6522110631"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L411)

<a id="operand-b3a99ebc90f6fb5"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.make_p_and_ds`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[row, None].load() * softmax_scale_log2 - mLSElog2[batch_idx, q_head_idx, q_idx], fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L734)

<a id="operand-0876f58907c81c4"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.make_p_and_ds`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[row, col] * softmax_scale_log2 - mLSElog2[batch_idx, q_head_idx, q_idx], fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L754)

<a id="operand-83752d59a065b5c"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.make_p_and_ds`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[row, col] * softmax_scale_log2 - mLSElog2[batch_idx, q_head_idx, q_idx], fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L774)

<a id="operand-70cd6a3d8c2c9d4"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L363)

<a id="operand-9f3e6be5d577053"></a> `FFPAAttnBwdDQSm80SplitDGeneric.make_ds`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[row, None].load() * softmax_scale_log2 - mLSElog2[batch_idx, q_head_idx, q_idx], fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L621)

<a id="operand-d49e4caaa44634f"></a> `FFPAAttnBwdDQSm80SplitDGeneric.make_ds`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[row, col] * softmax_scale_log2 - mLSElog2[batch_idx, q_head_idx, q_idx], fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L640)

<a id="operand-a5fc22e7b976f22"></a> `FFPAAttnBwdDQSm80SplitDGeneric.make_ds`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[row, col] * softmax_scale_log2 - mLSElog2[batch_idx, q_head_idx, q_idx], fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L658)

<a id="operand-2eaea2830528e45"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L239)

<a id="operand-eb2128f33f7a3ec"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L921)

<a id="operand-559f275f2d9113f"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1129)

<a id="operand-9a3e9af44ba6ad5"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1792)

<a id="operand-93519f62b7da04c"></a> `GemmSm80.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierGemm.Epilogue), num_threads=self.num_epi_warps * cute.arch.WARP_SIZE`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L101)

<a id="operand-758cfc80a684bd5"></a> `_compile_bwd_preprocess`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L101)

<a id="operand-6c8403c840ce655"></a> `_ffpa_attn_backward_sm80_dense`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm80.py#L289)

<a id="operand-f5cc5105cfc4581"></a> `_ffpa_attn_forward_sm80`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm80.py#L186)

<a id="operand-2fa17521decd735"></a> `_ffpa_attn_forward_sm80`。按提供的 host 签名、constexpr 和目标编译 DSL，可运行输入仍须满足编译时假设。实参 `*compile_args, options="--enable-tvm-ffi --ptxas-options '--verbose --warn-on-spills --warn-on-local-memory-usage'"`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm80.py#L394)

[返回SM80 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-1cf5fd1de)
