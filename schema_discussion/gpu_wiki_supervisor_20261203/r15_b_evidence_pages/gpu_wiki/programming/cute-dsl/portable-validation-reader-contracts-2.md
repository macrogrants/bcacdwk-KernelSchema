# PORTABLE · 调用与编译的必要条件（2）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-5d216b8891480b"></a> `sparse_block_size_q != q_subtile_factor * m_block_size`。当 `sparse_block_size_q` 不等于 `q_subtile_factor * m_block_size` 成立时，拒绝或抛错。 [block_sparsity.py 第 600 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L600)

<a id="read-6eb25906adcf46"></a> `sparse_block_size_q != subtile_factor * m_block_size`。当 `sparse_block_size_q` 不等于 `subtile_factor * m_block_size` 成立时，拒绝或抛错。 [block_sparsity.py 第 366 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L366)

<a id="read-caea4f721277ca"></a> `storage_dtype is not None and backward_impl is not _ffpa_attn_backward_sm80`。当 （`storage_dtype` 对象不同于 `None`） 且 （`backward_impl` 对象不同于 `_ffpa_attn_backward_sm80`） 成立时，拒绝或抛错。 [__init__.py 第 627 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L627)

<a id="read-bd575fcb9a3ddb"></a> `t.dtype != torch.complex64`。当 `t.dtype` 不等于 `torch.complex64` 成立时，拒绝或抛错。 [complex.py 第 265 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/complex.py#L265)

<a id="read-375dabcbb86f87"></a> `t.dtype == torch.float64`。当 `t.dtype` 等于 `torch.float64` 成立时，转到局部返回分支。 [complex.py 第 263 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/complex.py#L263)

<a id="read-77a23860dc510c"></a> `tensor.device != device`。当 `tensor.device` 不等于 `device` 成立时，拒绝或抛错。 [block_sparsity.py 第 269 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L269)

<a id="read-8b338a5429e759"></a> `tensor.dtype != torch.int32`。当 `tensor.dtype` 不等于 `torch.int32` 成立时，拒绝或抛错。 [block_sparsity.py 第 267 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L267)

<a id="read-097baee9f3f95b"></a> `tensors.mask_block_cnt is None or tensors.mask_block_idx is None`。当 （`tensors.mask_block_cnt` 对象是 `None`） 或 （`tensors.mask_block_idx` 对象是 `None`） 成立时，拒绝或抛错。 [block_sparsity.py 第 418 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L418)

<a id="read-93add6d596fd60"></a> `tensors.mask_block_cnt is None or tensors.mask_block_idx is None`。当 （`tensors.mask_block_cnt` 对象是 `None`） 或 （`tensors.mask_block_idx` 对象是 `None`） 成立时，拒绝或抛错。 [block_sparsity.py 第 233 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L233)

<a id="read-fe2dfb962d7d00"></a> `tensors.mask_block_idx is None`。当 `tensors.mask_block_idx` 对象是 `None` 成立时，拒绝或抛错。 [block_sparsity.py 第 324 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L324)

<a id="read-f8149b729d04e9"></a> `tensors.mask_block_idx is None`。当 `tensors.mask_block_idx` 对象是 `None` 成立时，拒绝或抛错。 [block_sparsity.py 第 138 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L138)

<a id="read-1a720ded34b908"></a> `torch_dtype is None`。当 `torch_dtype` 对象是 `None` 成立时，拒绝或抛错。 [utils.py 第 119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L119)

<a id="read-29a04c6b82b2f0"></a> `workspace_buffer.dtype not in (torch.int8, torch.uint8)`。当 `workspace_buffer.dtype` 不属于 `(torch.int8, torch.uint8)` 成立时，拒绝或抛错。 [utils.py 第 90 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L90)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
