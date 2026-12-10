# PORTABLE · 算法实参和分发对象（52）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-be1c0936b45ee04"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.stride(2) == 1, "dt.stride(2) must be 1"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L396)

<a id="operand-5f0cbbe129bb15d"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.stride(3) == 0, "dt.stride(3) must be 0 (broadcasted)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L397)

<a id="operand-1ed490ddc2e7699"></a> `run_selective_state_update_mtp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `B`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L409)

<a id="operand-4e0245efeebeeb4"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.size(1) == ngroups, "B.size(1) must equal ngroups"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L412)

<a id="operand-87c481c3f311601"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.size(2) == dstate, "B.size(2) must equal dstate"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L413)

<a id="operand-ec4c2098152df84"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.size(0) == batch, "B.size(0) must equal batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L416)

<a id="operand-17f1a858016caa1"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.size(1) == ntokens_mtp, "B.size(1) must equal ntokens_mtp"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L417)

<a id="operand-e77e04d10e0b771"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.size(2) == ngroups, "B.size(2) must equal ngroups"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L418)

<a id="operand-6852e94c6ed14d9"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.size(3) == dstate, "B.size(3) must equal dstate"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L419)

<a id="operand-dda5ac171c11882"></a> `run_selective_state_update_mtp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `C`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L424)

<a id="operand-01bd9f7496d1c6c"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.size(1) == ngroups, "C.size(1) must equal ngroups"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L427)

<a id="operand-39929221b5bd1fe"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.size(2) == dstate, "C.size(2) must equal dstate"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L428)

<a id="operand-2fa3569cba1ae80"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.size(0) == batch, "C.size(0) must equal batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L431)

<a id="operand-53616412cac6f06"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.size(1) == ntokens_mtp, "C.size(1) must equal ntokens_mtp"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L432)

<a id="operand-c9067646b24ec14"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.size(2) == ngroups, "C.size(2) must equal ngroups"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L433)

<a id="operand-f5fa116eb58aeaf"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.size(3) == dstate, "C.size(3) must equal dstate"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L434)

<a id="operand-f0c09daa54e7712"></a> `run_selective_state_update_mtp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `z_tensor`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L441)

<a id="operand-bb4f128a5b05961"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z_tensor.size(1) == nheads, "z.size(1) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L444)

<a id="operand-8888496fcb8afa8"></a> `run_selective_state_update_mtp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L444)

<a id="operand-77db32da9f04a1e"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z_tensor.size(2) == dim, "z.size(2) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L445)

<a id="operand-02718e2c46674ae"></a> `run_selective_state_update_mtp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L445)

<a id="operand-ff073f2c242a811"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z_tensor.size(0) == batch, "z.size(0) must equal batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L448)

<a id="operand-fecb53ff890e69e"></a> `run_selective_state_update_mtp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L448)

<a id="operand-9484676723303e7"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z_tensor.size(1) == ntokens_mtp, "z.size(1) must equal ntokens_mtp"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L449)

<a id="operand-795c24d45529b0b"></a> `run_selective_state_update_mtp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L449)

<a id="operand-0846d85fd154166"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z_tensor.size(2) == nheads, "z.size(2) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L450)

<a id="operand-404cf811c4bb936"></a> `run_selective_state_update_mtp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L450)

<a id="operand-33cba416ffc3589"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z_tensor.size(3) == dim, "z.size(3) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L451)

<a id="operand-32577df344af498"></a> `run_selective_state_update_mtp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `3`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L451)

<a id="operand-3328f33f5964200"></a> `run_selective_state_update_mtp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `output`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L459)

<a id="operand-7484674bda3feea"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `output.size(1) == nheads, "out.size(1) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L463)

<a id="operand-e7c3030cec98268"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `output.size(2) == dim, "out.size(2) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L464)

<a id="operand-026b20f939a0afa"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `output.size(0) == batch, "out.size(0) must equal batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L467)

<a id="operand-7498e42e0acbbec"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `output.size(1) == ntokens_mtp, "out.size(1) must equal ntokens_mtp"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L468)

<a id="operand-a1b979864ca400c"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `output.size(2) == nheads, "out.size(2) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L469)

<a id="operand-b6052a2de8ea77d"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `output.size(3) == dim, "out.size(3) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L470)

<a id="operand-3f4869493d883a5"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `cache_steps >= 0, "cache_steps must be non-negative, got ", cache_steps`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L497)

<a id="operand-8ae1b61e20c7630"></a> `run_selective_state_update_mtp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `dsbi`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L556)

<a id="operand-5a5db557ed12f9c"></a> `run_selective_state_update_mtp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `cs`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L563)

<a id="operand-0437e3028993952"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `cs.size(0) == batch + 1, "cu_seqlens.size(0) must equal n_sequences + 1 (", batch + 1, ")"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L566)

<a id="operand-10d012f67108811"></a> `run_selective_state_update_mtp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `nat`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L572)

<a id="operand-6a9e507b14c0ff9"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `nat.size(0) >= batch, "num_accepted_tokens.size(0) must be >= n_sequences (", batch, ")"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L575)

<a id="operand-99f5a04e7ae7ecc"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `state_batch_indices.has_value(), "state_batch_indices is required when num_accepted_tokens is provided"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L577)

<a id="operand-87aa3edd5770307"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `!(dst_state_batch_indices.has_value() && intermediate_states_buffer.has_value()), "dst_state_batch_indices and intermediate_states_buffer are mutually exclusive"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L581)

<a id="operand-3a09bd8b500a9f6"></a> `run_selective_state_update_mtp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `iscales`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L599)

<a id="operand-eaffabf1e3dff53"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `iscales.size(0) == batch, "intermediate_state_scales.size(0) must equal batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L602)

<a id="operand-3e247df46e5b433"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `iscales.size(1) == cache_steps, "intermediate_state_scales.size(1) must equal cache_steps"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L604)

<a id="operand-436734c14651706"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `iscales.size(2) == nheads, "intermediate_state_scales.size(2) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L606)

<a id="operand-9b97faffa3acf6a"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `iscales.size(3) == dim, "intermediate_state_scales.size(3) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L608)

<a id="operand-a2187c784598fa3"></a> `run_selective_state_update_mtp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `rs`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L614)

<a id="operand-51180d5628f6e83"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `rs.numel() == 1, "rand_seed must be a single-element tensor, got numel=", rs.numel()`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L615)

<a id="operand-d8659565b8cb6af"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `rs.dtype().code == kDLInt && rs.dtype().bits == 64, "rand_seed must be int64"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L617)

<a id="operand-555fad555569a5b"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `state_cache_size >= batch, "state.size(0) must be >= x.size(0)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L169)

<a id="operand-dad074fe9b11fb2"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `nheads % ngroups == 0, "nheads must be divisible by ngroups"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L170)

<a id="operand-b4765bc04c94acf"></a> `run_selective_state_update_stp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `x`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L173)

<a id="operand-bdbdcf064835fec"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `x.size(1) == nheads, "x.size(1) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L175)

<a id="operand-4859df447286627"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `x.size(2) == dim, "x.size(2) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L176)

<a id="operand-bc6db1f174c7642"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `x.stride(1) == dim, "x.stride(1) must equal dim, got ", x.stride(1), " expected ", dim`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L178)

<a id="operand-7d1039cf8259f86"></a> `run_selective_state_update_stp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `dt`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L182)

<a id="operand-4366b36f65614ef"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.size(0) == batch, "dt.size(0) must equal batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L184)

<a id="operand-c9aac6558f3365f"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.size(1) == nheads, "dt.size(1) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L185)

<a id="operand-8906541e4651eaa"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.size(2) == dim, "dt.size(2) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L186)

<a id="operand-577720ea440e782"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.stride(1) == 1, "dt.stride(1) must be 1, got ", dt.stride(1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L187)

<a id="operand-70e49ff8c7b33d5"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.stride(2) == 0, "dt.stride(2) must be 0 (broadcasted), got ", dt.stride(2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L188)

<a id="operand-23a9c876f26b9ab"></a> `run_selective_state_update_stp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `B`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L199)

<a id="operand-b54e4ddca2ae174"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.size(0) == batch, "B.size(0) must equal batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L201)

<a id="operand-d6ce51965b21fc0"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.size(1) == ngroups, "B.size(1) must equal ngroups"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L202)

<a id="operand-dcf06f245aff3d4"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.size(2) == dstate, "B.size(2) must equal dstate"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L203)

<a id="operand-5abe257488d31bf"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.stride(1) == dstate, "B.stride(1) must equal dstate, got ", B.stride(1), " expected ", dstate`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L205)

<a id="operand-ec67c20dce21b41"></a> `run_selective_state_update_stp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `C`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L209)

<a id="operand-ea7d65604cc88c9"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.size(0) == batch, "C.size(0) must equal batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L211)

<a id="operand-f1b3f47e5ebf61c"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.size(1) == ngroups, "C.size(1) must equal ngroups"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L212)

<a id="operand-cc72cc4b9bdc2c1"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.size(2) == dstate, "C.size(2) must equal dstate"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L213)

<a id="operand-4ad553eea96cd70"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.stride(1) == dstate, "C.stride(1) must equal dstate, got ", C.stride(1), " expected ", dstate`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L215)

<a id="operand-c4b57dbfbc567f0"></a> `run_selective_state_update_stp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `z_tensor`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L221)

<a id="operand-4a23e4558bab4cf"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z_tensor.size(0) == batch, "z.size(0) must equal batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L223)

<a id="operand-bff594d2f1f9e9d"></a> `run_selective_state_update_stp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L223)

<a id="operand-cf0a69f26122ce8"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z_tensor.size(1) == nheads, "z.size(1) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L224)

<a id="operand-d94a0172902cc9c"></a> `run_selective_state_update_stp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L224)

<a id="operand-01311c309d7e45d"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z_tensor.size(2) == dim, "z.size(2) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L225)

<a id="operand-bb07772a9d9e442"></a> `run_selective_state_update_stp`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L225)

<a id="operand-ba229edee81a5a3"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z_tensor.stride(1) == dim, "z.stride(1) must equal dim, got ", z_tensor.stride(1), " expected ", dim`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L227)

<a id="operand-b0b8c17e251d198"></a> `run_selective_state_update_stp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `output`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L234)

<a id="operand-0eb337c6b2936bd"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `output.size(0) == batch, "out.size(0) must equal batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L237)

<a id="operand-db03c17f80604e0"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `output.size(1) == nheads, "out.size(1) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L238)

<a id="operand-87f02fc74643371"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `output.size(2) == dim, "out.size(2) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L239)

<a id="operand-c9a2e30c4fd981a"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `output.stride(1) == dim, "out.stride(1) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L241)

<a id="operand-257978cd3f89d7c"></a> `run_selective_state_update_stp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `dsbi`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L288)

<a id="operand-75386d6963c0fbe"></a> `run_selective_state_update_stp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `rs`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L299)

<a id="operand-69cf9d97081f6bf"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `rs.numel() == 1, "rand_seed must be a single-element tensor, got numel=", rs.numel()`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L300)

<a id="operand-e5502270baca323"></a> `run_selective_state_update_stp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `rs.dtype().code == kDLInt && rs.dtype().bits == 64, "rand_seed must be int64"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L302)

<a id="operand-bd7dbbeab25ba38"></a> `saxpy`。把给定操作应用到范围内每个输入。实参 `thrust::device, thrust::make_counting_iterator(0), thrust::make_counting_iterator(size), saxpy_functor<View1, View2, View3>(A, X, Y, Z)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/range_view.cu#L162)

<a id="operand-9e4558d4a448ddd"></a> `saxpy_fast`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `X.begin(), X.end(), Y.begin(), Y.begin(), saxpy_functor(A)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L36)

<a id="operand-b85d4b403c88efe"></a> `saxpy_slow`。用给定值填充整个目标范围。实参 `temp.begin(), temp.end(), A`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L44)

<a id="operand-26532e93cbb1b9d"></a> `saxpy_slow`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `X.begin(), X.end(), temp.begin(), temp.begin(), cuda::std::multiplies<float>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L47)

<a id="operand-e85b55fbe5d5c7f"></a> `saxpy_slow`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `temp.begin(), temp.end(), Y.begin(), Y.begin(), cuda::std::plus<float>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L50)

<a id="operand-c54a4de0809734b"></a> `scan_horizontally`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `size_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/summed_area_table.cu#L65)

<a id="operand-610a524bc2335e1"></a> `scan_matrix_by_rows0`。做包含当前位置元素的前缀扫描。实参 `u.begin() + m * i, u.begin() + m * (i + 1), u.begin() + m * i`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/scan_matrix_by_rows.cu#L19)

<a id="operand-6f20b32fdb2bc19"></a> `scan_matrix_by_rows1`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/scan_matrix_by_rows.cu#L48)

<a id="operand-be1847b0af8ba38"></a> `scan_matrix_by_rows1`。按需对被解引用的底层值应用 unary 函子。实参 `which_row, thrust::counting_iterator<int>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/scan_matrix_by_rows.cu#L52)

<a id="operand-ae87a3c7a51c546"></a> `scan_matrix_by_rows1`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/scan_matrix_by_rows.cu#L52)

<a id="operand-7d6a4c76095de00"></a> `scatter`。按索引把输入各项写入输出。实参 `select_system(system1, system2, system3), first, last, map, output`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/scatter.inl#L105)

<a id="operand-2c0b2f33e19217e"></a> `scatter`。按原输入范围次序搬到目标起点。实参 `exec, first, last, thrust::make_permutation_iterator(output, map)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scatter.inl#L32)

<a id="operand-fc5bcaf546ab3db"></a> `seg_radix_sort`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `key_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L37)

<a id="operand-6b5656f296fa272"></a> `seg_radix_sort`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `value_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L38)

<a id="operand-d9878ede219beb6"></a> `seg_radix_sort`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `key_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L69)

<a id="operand-4477bd9eea3812b"></a> `seg_radix_sort`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `value_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L70)

<a id="operand-17b85a2bdff4070"></a> `segmented_radix_sort_reference`。按索引从源范围收集并依次写出。实参 `h_permutation.cbegin(), h_permutation.cend(), h_keys.cbegin(), result.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L330)

<a id="operand-2b8a32de2d86290"></a> `segmented_radix_sort_reference`。按索引从源范围收集并依次写出。实参 `h_permutation.cbegin(), h_permutation.cend(), thrust::make_zip_iterator(h_keys.cbegin(), h_values.cbegin()), thrust::make_zip_iterator(result.first.begin(), result.second.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L355)

<a id="operand-ab76ec3005b9214"></a> `select`。计算与给定值相等的元素数。实参 `flags.cbegin(), flags.cend(), true`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L100)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
