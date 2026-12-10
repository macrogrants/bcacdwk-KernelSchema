# PORTABLE · 算法实参和分发对象（30）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-eebf23473dd2119"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_B.size(3) == ngroups, "old_B.size(3)=", old_B.size(3), " must equal ngroups=", ngroups`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L251)

<a id="operand-c15f63062d2ed05"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_B.size(4) == dstate, "old_B.size(4)=", old_B.size(4), " must equal dstate=", dstate`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L253)

<a id="operand-6245460a0247c56"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_B.stride(3) == dstate, "old_B.stride(3)=", old_B.stride(3), " must equal dstate=", dstate, " ((ngroups, dstate) must be contiguous)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L256)

<a id="operand-940cce9eb02b6f0"></a> `checkpointing_ssu`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `old_dt`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L260)

<a id="operand-93ca3dc7a7d5237"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_dt.size(0) == state_cache_size, "old_dt.size(0)=", old_dt.size(0), " must equal state_cache_size=", state_cache_size`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L262)

<a id="operand-943d79bddae97b9"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_dt.size(1) == 2, "old_dt.size(1) must be 2, got ", old_dt.size(1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L264)

<a id="operand-af966dbedf24613"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_dt.size(2) == nheads, "old_dt.size(2)=", old_dt.size(2), " must equal nheads=", nheads`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L265)

<a id="operand-c3ad0feec78b356"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_dt.size(3) == max_window, "old_dt.size(3)=", old_dt.size(3), " must equal max_window=", max_window`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L267)

<a id="operand-6086ad0635d556d"></a> `checkpointing_ssu`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `old_cumAdt`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L272)

<a id="operand-6d4a7a05c095aa1"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_cumAdt.size(0) == state_cache_size, "old_cumAdt.size(0)=", old_cumAdt.size(0), " must equal state_cache_size=", state_cache_size`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L274)

<a id="operand-b97d90409258431"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_cumAdt.size(1) == 2, "old_cumAdt.size(1) must be 2, got ", old_cumAdt.size(1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L277)

<a id="operand-0ae6ce674fe960e"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_cumAdt.size(2) == nheads, "old_cumAdt.size(2)=", old_cumAdt.size(2), " must equal nheads=", nheads`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L279)

<a id="operand-9aeeac877f31776"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_cumAdt.size(3) == max_window, "old_cumAdt.size(3)=", old_cumAdt.size(3), " must equal max_window=", max_window`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L281)

<a id="operand-d4895482f50e557"></a> `checkpointing_ssu`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `cache_buf_idx`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L285)

<a id="operand-b828d4cb3f2f35f"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `cache_buf_idx.size(0) == state_cache_size, "cache_buf_idx.size(0)=", cache_buf_idx.size(0), " must equal state_cache_size=", state_cache_size`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L287)

<a id="operand-c8e33ab7f9ac8d3"></a> `checkpointing_ssu`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `prev_num_accepted`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L292)

<a id="operand-f8bf9b8237ca964"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `prev_num_accepted.size(0) == state_cache_size, "prev_num_accepted.size(0)=", prev_num_accepted.size(0), " must equal state_cache_size=", state_cache_size`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L294)

<a id="operand-4a2a300536f5134"></a> `checkpointing_ssu`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `Dv`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L302)

<a id="operand-d483eac73eece56"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `Dv.size(0) == nheads, "D.size(0)=", Dv.size(0), " must equal nheads=", nheads`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L304)

<a id="operand-074bab801d6311b"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `Dv.size(1) == dim, "D.size(1)=", Dv.size(1), " must equal dim=", dim`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L305)

<a id="operand-43c285ab052d990"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `Dv.stride(0) == 1, "D.stride(0) must be 1 (tie_hdim), got ", Dv.stride(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L306)

<a id="operand-7170eae3f770651"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `Dv.stride(1) == 0, "D.stride(1) must be 0 (tie_hdim), got ", Dv.stride(1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L307)

<a id="operand-810daa51aecfbf6"></a> `checkpointing_ssu`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `db`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L313)

<a id="operand-c53f609322ce372"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `db.size(0) == nheads, "dt_bias.size(0)=", db.size(0), " must equal nheads=", nheads`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L315)

<a id="operand-2a3ef1a24dbcfc1"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `db.size(1) == dim, "dt_bias.size(1)=", db.size(1), " must equal dim=", dim`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L317)

<a id="operand-861c246e82630c4"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `db.stride(0) == 1, "dt_bias.stride(0) must be 1 (tie_hdim), got ", db.stride(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L318)

<a id="operand-a1daa606ed56550"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `db.stride(1) == 0, "dt_bias.stride(1) must be 0 (tie_hdim), got ", db.stride(1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L320)

<a id="operand-bd2d147eb0fd449"></a> `checkpointing_ssu`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `zv`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L327)

<a id="operand-a891c6692bfb226"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `zv.size(0) == 1, "varlen: z.size(0)=", zv.size(0), " must be 1"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L330)

<a id="operand-89ae17eddcb2e04"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `zv.size(1) == total_tokens, "varlen: z.size(1)=", zv.size(1), " must equal x.size(1)=", total_tokens`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L331)

<a id="operand-bdc459e5dede26f"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `zv.size(0) == batch, "z.size(0)=", zv.size(0), " must equal batch=", batch`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L334)

<a id="operand-35fa0ff135ec06e"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `zv.size(1) == npredicted, "z.size(1)=", zv.size(1), " must equal npredicted=", npredicted`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L335)

<a id="operand-b025ccf9647f765"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `zv.size(2) == nheads, "z.size(2)=", zv.size(2), " must equal nheads=", nheads`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L338)

<a id="operand-dcf17a0bbb0f8f9"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `zv.size(3) == dim, "z.size(3)=", zv.size(3), " must equal dim=", dim`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L339)

<a id="operand-ca9a0f1c707573f"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `zv.stride(2) == dim, "z.stride(2)=", zv.stride(2), " must equal dim=", dim, " ((nheads, dim) must be contiguous)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L341)

<a id="operand-338c8c2108dc2cf"></a> `checkpointing_ssu`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `sbi`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L348)

<a id="operand-4174a9e544835aa"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `sbi.size(0) == batch, "state_batch_indices.size(0)=", sbi.size(0), " must equal batch=", batch`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L350)

<a id="operand-5b92eb51928de42"></a> `checkpointing_ssu`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `ss`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L360)

<a id="operand-fe17a819ddf61fc"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `ss.size(0) == state_cache_size, "state_scale.size(0)=", ss.size(0), " must equal state_cache_size=", state_cache_size`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L362)

<a id="operand-6fd70ea0e01a241"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `ss.size(1) == nheads, "state_scale.size(1)=", ss.size(1), " must equal nheads=", nheads`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L364)

<a id="operand-23b11ffa77f3b20"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `ss.size(2) == dim, "state_scale.size(2)=", ss.size(2), " must equal dim=", dim`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L366)

<a id="operand-3bf0afdb402b2b2"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `ss.stride(2) == 1, "state_scale.stride(2) must be 1, got ", ss.stride(2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L368)

<a id="operand-d8618c919b7286c"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `ss.stride(1) == dim, "state_scale.stride(1)=", ss.stride(1), " must equal dim=", dim, " ((nheads, dim) must be contiguous)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L369)

<a id="operand-becbf85eb703dea"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.dtype() == input_dtype, "B.dtype must match x.dtype"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L381)

<a id="operand-d8d071f34bd9771"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.dtype() == input_dtype, "C.dtype must match x.dtype"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L382)

<a id="operand-d0d777511de6fb8"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `output.dtype() == input_dtype, "output.dtype must match x.dtype"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L383)

<a id="operand-e91fafbd6abc3d2"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_x.dtype() == input_dtype, "old_x.dtype must match x.dtype"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L384)

<a id="operand-c5473ec30a445c6"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_B.dtype() == input_dtype, "old_B.dtype must match x.dtype"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L385)

<a id="operand-5b52b8f26fe67c0"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z.value().dtype() == input_dtype, "z.dtype must match x.dtype"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L387)

<a id="operand-7e184f8d827f9da"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `D.value().dtype() == dt_bias.value().dtype(), "D.dtype must equal dt_bias.dtype (kernel uses a single weight_t)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L390)

<a id="operand-5a78c323a9c3da4"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_dt.dtype().code == kDLFloat && old_dt.dtype().bits == 32, "old_dt must be float32"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L395)

<a id="operand-6740f0267b967a2"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `old_cumAdt.dtype().code == kDLFloat && old_cumAdt.dtype().bits == 32, "old_cumAdt must be float32"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L397)

<a id="operand-24f5da6918176b9"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `cache_buf_idx.dtype().code == kDLInt && cache_buf_idx.dtype().bits == 32, "cache_buf_idx must be int32"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L400)

<a id="operand-4a8abb6c66d8f40"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `prev_num_accepted.dtype().code == kDLInt && prev_num_accepted.dtype().bits == 32, "prev_num_accepted must be int32"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L402)

<a id="operand-c076108beae421d"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `sbi_dt.code == kDLInt && (sbi_dt.bits == 32 &#124;&#124; sbi_dt.bits == 64), "state_batch_indices must be int32 or int64"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L407)

<a id="operand-4d40368d98ae010"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `ss_dt.code == kDLFloat && ss_dt.bits == 32, "state_scale must be float32"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L412)

<a id="operand-5fc9dab07c1440a"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `state_scale.has_value(), "Quantized state.dtype (int8/fp8_e4m3fn) requires a state_scale tensor " "of shape (state_cache_size, nheads, dim) and dtype float32"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L424)

<a id="operand-5abf8004b377a36"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `d_split == 1, "Quantized state.dtype (int8/fp8_e4m3fn) requires d_split=1 (got d_split=", d_split, "); the M-shard-per-warp replay layout needs D_PER_CTA / 4 >= 16."`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L430)

<a id="operand-d6e454260d53d04"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `!state_scale.has_value(), "state_scale must be None for non-quantized state.dtype " "(allowed quantized dtypes: {int8, fp8_e4m3fn})"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L435)

<a id="operand-70e2572697c8b5a"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `d_split == 1 &#124;&#124; d_split == 2, "d_split=", d_split, " must be one of {1, 2} (d_split=4 is deferred to v12.x)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L448)

<a id="operand-66c80503d9385c8"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dim % d_split == 0, "dim=", dim, " must be divisible by d_split=", d_split`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L450)

<a id="operand-8fc29324445a996"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dim / d_split >= 32, "d_split=", d_split, " gives D_PER_CTA=", dim / d_split, " < 32 (output MMA m16n8 atom floor with _1×4 warp layout)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L451)

<a id="operand-8a9020d6c527003"></a> `checkpointing_ssu`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `rs`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L501)

<a id="operand-050c178bf86c64c"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `rs.numel() == 1, "rand_seed must be single-element, got numel=", rs.numel()`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L502)

<a id="operand-8106cabdcb9ca94"></a> `checkpointing_ssu`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `rs.dtype().code == kDLInt && rs.dtype().bits == 64, "rand_seed must be int64"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/checkpointing_ssu.cu#L503)

<a id="operand-78467e6303e924f"></a> `clear`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `count == 0 && "clearing leaking allocator data?"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_allocator.h#L50)

<a id="operand-f568eef1b4c9bc0"></a> `cluster_reduce_multirow`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L501)

<a id="operand-d802cf3eec62126"></a> `commDeregister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `CommCheck(comm, "ncclCommRegister", "comm")`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L172)

<a id="operand-99198dd43d07eed"></a> `compare_exchange_strong`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.local.pass.cpp#L34)

<a id="operand-a54447a0f76d744"></a> `compare_exchange_weak`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.local.pass.cpp#L25)

<a id="operand-8cc34ad92638a0f"></a> `complex<::cuda::std::common_type_t<T0, T1>> operator*`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L65)

<a id="operand-7b282cc7724af51"></a> `complex<::cuda::std::common_type_t<T0, T1>> operator*`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L72)

<a id="operand-ad7959585ba1030"></a> `complex<::cuda::std::common_type_t<T0, T1>> operator*`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L79)

<a id="operand-59745d0bb037278"></a> `complex<::cuda::std::common_type_t<T0, T1>> operator+`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L30)

<a id="operand-43e472c8d7a320a"></a> `complex<::cuda::std::common_type_t<T0, T1>> operator+`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L37)

<a id="operand-bdb7efeba3f45c0"></a> `complex<::cuda::std::common_type_t<T0, T1>> operator-`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L44)

<a id="operand-6cb97dc215184f9"></a> `complex<::cuda::std::common_type_t<T0, T1>> operator-`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L51)

<a id="operand-83983012bc7e2be"></a> `complex<::cuda::std::common_type_t<T0, T1>> operator-`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L58)

<a id="operand-46f13835197e176"></a> `complex<::cuda::std::common_type_t<T0, T1>> operator/`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L86)

<a id="operand-e0453d235f93826"></a> `complex<::cuda::std::common_type_t<T0, T1>> operator/`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L107)

<a id="operand-7c11332ab901cfe"></a> `complex<::cuda::std::common_type_t<T0, T1>> operator/`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L114)

<a id="operand-ce128e9ff9b1899"></a> `complex<::cuda::std::common_type_t<T0, T1>> polar`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/arithmetic.h#L191)

<a id="operand-62f02a78e8008f6"></a> `complex<::cuda::std::common_type_t<T0, T1>> pow`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/cpow.h#L27)

<a id="operand-5ed7b788116b7da"></a> `complex<::cuda::std::common_type_t<T0, T1>> pow`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/cpow.h#L34)

<a id="operand-1f7b18dc2d67df5"></a> `complex<ValueType> acosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `ValueType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/catrig.h#L789)

<a id="operand-4a0181e4993206e"></a> `complex<ValueType> exp`。计算自然指数。实参 `z.real()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/cexp.h#L172)

<a id="operand-7353805bb6f1703"></a> `complex<ValueType> tanh`。计算自然指数。实参 `ValueType(2) * z`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ctanh.h#L184)

<a id="operand-6daea967fa79483"></a> `complex<double> cexp`。计算自然指数。实参 `x`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/cexp.h#L118)

<a id="operand-b44041d5edd6ee1"></a> `complex<double> cexp`。计算自然指数。实参 `x`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/cexp.h#L163)

<a id="operand-c6e054caac144a6"></a> `complex<double> csinh`。计算自然指数。实参 `::cuda::std::fabs(x)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/csinh.h#L86)

<a id="operand-e177f9350c69f3b"></a> `complex<double> ctanh`。计算自然指数。实参 `-fabs(x)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ctanh.h#L152)

<a id="operand-ac78d551a162777"></a> `complex<float> ccoshf`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccoshf.h#L90)

<a id="operand-603a51beb3ea234"></a> `complex<float> cexpf`。计算自然指数。实参 `x`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/cexpf.h#L101)

<a id="operand-c4b383cb0afe966"></a> `complex<float> cexpf`。计算自然指数。实参 `x`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/cexpf.h#L145)

<a id="operand-d3f6c95ff79f171"></a> `compute_gate_to_smem`。计算自然指数。实参 `g_val, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L446)

<a id="operand-f06fa3fdb36c077"></a> `compute_gate_to_smem`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `-A_log_val * log2_v, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L449)

<a id="operand-0ee64159d3f890c"></a> `compute_gate_to_smem`。计算自然指数。实参 `g_val, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L451)

<a id="operand-e1e2fda1cf582dc"></a> `compute_segmented_problem_reference`。按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(std::size_t{0}), [offsets_it](std::size_t i) { return offsets_it[i + 1] - offsets_it[i]; }`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L316)

<a id="operand-804220771382ecb"></a> `compute_segmented_problem_reference`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `std::size_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L316)

<a id="operand-8d06ef8dcaec6e5"></a> `compute_segmented_problem_reference`。按需对被解引用的底层值应用 unary 函子。实参 `cuda::counting_iterator(std::size_t{0}), [offsets_it](std::size_t i) { return offsets_it[i + 1] - offsets_it[i]; }`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L339)

<a id="operand-d87551cb4a22f8f"></a> `compute_segmented_problem_reference`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `std::size_t{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce.cuh#L339)

<a id="operand-42d8af3b2a16cea"></a> `compute_subplaces`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `!"Internal error: unreachable code."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/place_partition.cuh#L206)

<a id="operand-8f0c00243cbeab9"></a> `concat_mla_k`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `k`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/concat_mla.cu#L39)

<a id="operand-0abc2693247e489"></a> `concat_mla_k`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `k_nope`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/concat_mla.cu#L40)

<a id="operand-7af2ac6da9580fa"></a> `concat_mla_k`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `k_rope`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/concat_mla.cu#L41)

<a id="operand-f943c1c9ade82bf"></a> `connectCollNet`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&heads, localRanks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L182)

<a id="operand-d03f28ad5201161"></a> `constexpr`。在断言启用情况下检查传入布尔条件。实参 `__lhs_begin <= __lhs_end, "lhs range is invalid"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ranges_overlap.h#L91)

<a id="operand-083d3203945d9b4"></a> `constexpr`。在断言启用情况下检查传入布尔条件。实参 `__rhs_begin <= __rhs_end, "rhs range is invalid"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ranges_overlap.h#L92)

<a id="operand-695ac29dd909de8"></a> `copy_if`。只将满足谓词的元素转入输出范围。实参 `select_system(system1, system2), first, last, result, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/copy_if.inl#L80)

<a id="operand-da409c019ce889c"></a> `copy_if`。只将满足谓词的元素转入输出范围。实参 `select_system(system1, system2, system3), first, last, stencil, result, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/copy_if.inl#L98)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
