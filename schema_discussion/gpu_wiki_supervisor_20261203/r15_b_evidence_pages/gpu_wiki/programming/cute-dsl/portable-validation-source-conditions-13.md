# PORTABLE · 输入与测试条件（13）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a660e39039898"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；arch // 10 == 9`。断言要求 以下条件不成立（`is_split_kv`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L684)

<a id="rule-4ad143ab41bcd"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；arch // 10 in [10, 11]；非（qv is not None）；use_dedicated_hd256_kernel`。断言要求 `learnable_sink` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L890)

<a id="rule-40c8d392989f7"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；arch // 10 in [10, 11]；非（qv is not None）；use_dedicated_hd256_kernel`。断言要求 `softcap` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L887)

<a id="rule-a37895b99f5e7"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；arch // 10 in [10, 11]；非（qv is not None）；use_dedicated_hd256_kernel`。断言要求 以下条件不成立（`use_block_sparsity`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L888)

<a id="rule-628f8e043aa54"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；arch // 10 in [10, 11]；非（qv is not None）；use_dedicated_hd256_kernel`。断言要求 （`seqused_q` 对象是 `None`） 且 （`seqused_k` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L892)

<a id="rule-2073bd5949dc1"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；arch // 10 in [10, 11]；非（qv is not None）；use_dedicated_hd256_kernel；page_table is not None`。断言要求 `max_seqlen_k % page_size` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L895)

<a id="rule-9ad9aecc92f60"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；arch // 10 in [10, 11]；非（qv is not None）；use_dedicated_hd256_kernel；page_table is not None`。断言要求 `page_table.shape[1]` 等于 `max_seqlen_k // page_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L899)

<a id="rule-71911f17f4fa8"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；arch // 10 in [10, 11]；非（qv is not None）；use_dedicated_hd256_kernel；page_table is not None`。断言要求 `page_table.stride(0)` 等于 `page_table.shape[1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L906)

<a id="rule-6093f2138d41e"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；非（arch // 10 in [10, 11]）；arch // 10 == 12`。断言要求 `page_table` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L956)

<a id="rule-5bb0410cc137a"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；非（arch // 10 in [10, 11]）；arch // 10 == 12`。断言要求 `page_table` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L735)

<a id="rule-58a44a65e674d"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；非（arch // 10 in [10, 11]）；arch // 10 == 12`。断言要求 以下条件不成立（`is_split_kv`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L957)

<a id="rule-0878eac01b4be"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；非（arch // 10 in [10, 11]）；arch // 10 == 12`。断言要求 以下条件不成立（`is_split_kv`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L736)

<a id="rule-7a6a519ed06d7"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；非（arch // 10 in [10, 11]）；arch // 10 == 12`。断言要求 以下条件不成立（`use_block_sparsity`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L955)

<a id="rule-5bb2eac7cb46f"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；非（arch // 10 == 9）；非（arch // 10 in [10, 11]）；arch // 10 == 12`。断言要求 以下条件不成立（`use_block_sparsity`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L734)

<a id="rule-3873704c3d5f7"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；page_table is None`。断言要求 `k.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L357)

<a id="rule-8a0103e1b73cc"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；page_table is None`。断言要求 `k.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L232)

<a id="rule-37826055f5634"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；page_table is None`。断言要求 `v.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L380)

<a id="rule-d3217e45f6381"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；page_table is None`。断言要求 `v.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L358)

<a id="rule-34dcfc890e82e"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；page_table is None`。断言要求 `v.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L233)

<a id="rule-c6b8325d1eeaa"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；page_table is None`。断言要求 （`k` 对象是 `None`） 或 （`k.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L379)

<a id="rule-db5ed1d2b0a38"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；非（page_table is None）`。断言要求 `k.shape` 等于 `(num_pages, page_size, num_head_kv, head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L360)

<a id="rule-bbde515ac8c19"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；非（page_table is None）`。断言要求 `k.shape` 等于 `(num_pages, page_size, num_head_kv, head_dim)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L235)

<a id="rule-ea1f2fad2586a"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；非（page_table is None）`。断言要求 `v.shape` 等于 `(num_pages, page_size, num_head_kv, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L383)

<a id="rule-aa0f6fe9cad07"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；非（page_table is None）`。断言要求 `v.shape` 等于 `(num_pages, page_size, num_head_kv, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L361)

<a id="rule-a5f4526e8d885"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；非（page_table is None）`。断言要求 `v.shape` 等于 `(num_pages, page_size, num_head_kv, head_dim_v)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L236)

<a id="rule-3e9eb01f1d79c"></a> `_flash_attn_fwd`。分支 `cu_seqlens_k is None；非（page_table is None）`。断言要求 （`k` 对象是 `None`） 或 （`k.shape` 等于 `(num_pages, page_size, num_head_kv, head_dim)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L382)

<a id="rule-294f9328a4c09"></a> `_flash_attn_fwd`。分支 `cu_seqlens_q is not None`。断言要求 `cu_seqlens_q.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L392)

<a id="rule-b3aeb1c541d85"></a> `_flash_attn_fwd`。分支 `cu_seqlens_q is not None`。断言要求 `cu_seqlens_q.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L370)

<a id="rule-345bcee5cc366"></a> `_flash_attn_fwd`。分支 `cu_seqlens_q is not None`。断言要求 `cu_seqlens_q.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L245)

<a id="rule-70edb76528a1e"></a> `_flash_attn_fwd`。分支 `is_fp8`。断言要求 `arch // 10` 等于 `10`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L510)

<a id="rule-bc2a1a5aef1a0"></a> `_flash_attn_fwd`。分支 `learnable_sink is not None`。断言要求 `learnable_sink.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L425)

<a id="rule-5f935439ca3bc"></a> `_flash_attn_fwd`。分支 `learnable_sink is not None`。断言要求 `learnable_sink.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L391)

<a id="rule-0106011e9b753"></a> `_flash_attn_fwd`。分支 `learnable_sink is not None`。断言要求 `learnable_sink.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L268)

<a id="rule-898689790bcb0"></a> `_flash_attn_fwd`。分支 `learnable_sink is not None`。断言要求 `learnable_sink.shape` 等于 `(num_head,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L424)

<a id="rule-49a1ebfad02a7"></a> `_flash_attn_fwd`。分支 `learnable_sink is not None`。断言要求 `learnable_sink.shape` 等于 `(num_head,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L390)

<a id="rule-0eb96d0f2e81d"></a> `_flash_attn_fwd`。分支 `learnable_sink is not None`。断言要求 `learnable_sink.shape` 等于 `(num_head,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L267)

<a id="rule-7b7c95ade78b5"></a> `_flash_attn_fwd`。分支 `not is_fake_mode()`。断言要求 `all((t is None or t.is_cuda for t in (q, k, v, cu_seqlens_q, cu_seqlens_k, seqused_q, seqused_k, page_table, learnable_sink)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L394)

<a id="rule-42a344f12a997"></a> `_flash_attn_fwd`。分支 `not is_fake_mode()`。断言要求 `all((t is None or t.is_cuda for t in (q, k, v, qv, q_descale, k_descale, v_descale, cu_seqlens_q, cu_seqlens_k, seqused_q, seqused_k, page_table, learnable_sink)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L428)

<a id="rule-1e82db3de9274"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `cu_seqlens_k` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L365)

<a id="rule-11def9f34fd63"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `cu_seqlens_k` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L343)

<a id="rule-3957b1745f025"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `cu_seqlens_k` 对象是 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L216)

<a id="rule-92c3a455d335d"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `page_table.dtype` 等于 `torch.int32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L366)

<a id="rule-eb5ab1d26ccda"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `page_table.dtype` 等于 `torch.int32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L344)

<a id="rule-97e1ad69921be"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `page_table.dtype` 等于 `torch.int32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L217)

<a id="rule-9075184aa855a"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `page_table.shape` 等于 `(batch_size, max_num_pages_per_seq)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L369)

<a id="rule-611dcc30bcaf7"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `page_table.shape` 等于 `(batch_size, max_num_pages_per_seq)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L347)

<a id="rule-2b9b4cd2b0d8d"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `page_table.shape` 等于 `(batch_size, max_num_pages_per_seq)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L222)

<a id="rule-faa9ba4b0c0f5"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `page_table.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L367)

<a id="rule-9f92e9da7b569"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `page_table.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L345)

<a id="rule-3125468ba5faa"></a> `_flash_attn_fwd`。分支 `page_table is not None`。断言要求 `page_table.stride(-1)` 等于 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L218)

<a id="rule-f66969c25a209"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 `arch // 10` 属于 `[10, 11]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L665)

<a id="rule-5d3d0b3ee1551"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 `head_dim_v` 等于 `512`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L668)

<a id="rule-5968442cc43fd"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 `learnable_sink` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L677)

<a id="rule-558e3df0e5e0b"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 `mask_mod` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L680)

<a id="rule-86daa5b0e7bc9"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 `qv.shape[-1]` 等于 `head_dim_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L667)

<a id="rule-c4d2c67b996b0"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 `score_mod` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L679)

<a id="rule-241a574bb44df"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 `softcap` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L678)

<a id="rule-c4b86d12f23f5"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 `tile_n` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L674)

<a id="rule-f0d7572ecd933"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 以下条件不成立（`is_split_kv`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L676)

<a id="rule-0debce5bd5ac8"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 以下条件不成立（`local`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L670)

<a id="rule-3cba489ce7419"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 （`q_descale` 对象是 `None`） 且 （`k_descale` 对象是 `None`） 且 （`v_descale` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L671)

<a id="rule-95822fc1e48e3"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 （`q` 对象是 `None`） 或 （`head_dim` 等于 `64`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L669)

<a id="rule-937e7139eaae6"></a> `_flash_attn_fwd`。分支 `qv is not None`。断言要求 （`q` 对象是 `None`） 或 （`qv.shape[:-1]` 等于 `q.shape[:-1]`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L666)

<a id="rule-9ed4819f35cb8"></a> `_flash_attn_fwd`。分支 `qv is not None；page_table is not None`。断言要求 `gather_kv_indices` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L683)

<a id="rule-8347f40f6ece7"></a> `_flash_attn_fwd`。分支 `qv is not None；sparse_kv`。断言要求 `gather_kv_indices.shape[:-1]` 等于 `qv.shape[:-2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L692)

<a id="rule-9b188844f0b23"></a> `_flash_attn_fwd`。分支 `qv is not None；sparse_kv`。断言要求 `gather_kv_length % 128` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L694)

<a id="rule-819aabbcf97bc"></a> `_flash_attn_fwd`。分支 `softcap is not None`。断言要求 `score_mod` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L606)

<a id="rule-aca3574a6afab"></a> `_flash_attn_fwd`。分支 `softcap is not None`。断言要求 `score_mod` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L538)

<a id="rule-112cdc8748839"></a> `_flash_attn_fwd`。分支 `softcap is not None`。断言要求 `score_mod` 对象是 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L436)

<a id="rule-a40394f723cc2"></a> `_flash_attn_fwd`。分支 `t is not None`。断言要求 `t.dtype` 等于 `torch.int32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L417)

<a id="rule-9a892365a89c5"></a> `_flash_attn_fwd`。分支 `t is not None`。断言要求 `t.dtype` 等于 `torch.int32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L383)

<a id="rule-feba70b6d4832"></a> `_flash_attn_fwd`。分支 `t is not None`。断言要求 `t.dtype` 等于 `torch.int32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L260)

<a id="rule-b97c938011b55"></a> `_flash_attn_fwd`。分支 `t is not None`。断言要求 `t.stride(0)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L420)

<a id="rule-352b06897a53b"></a> `_flash_attn_fwd`。分支 `t is not None`。断言要求 `t.stride(0)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L386)

<a id="rule-a998ee99f257d"></a> `_flash_attn_fwd`。分支 `t is not None`。断言要求 `t.stride(0)` 等于 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L263)

<a id="rule-5699056050bb9"></a> `_flash_attn_fwd`。分支 `use_block_sparsity；cu_seqlens_q is not None`。断言要求 `block_sparse_tensors.cu_total_m_blocks` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L636)

<a id="rule-2201144861cda"></a> `_flash_attn_fwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `cu_seqlens_k.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L387)

<a id="rule-6885df25e3801"></a> `_flash_attn_fwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `cu_seqlens_k.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L365)

<a id="rule-324fa5bd1ff20"></a> `_flash_attn_fwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `cu_seqlens_k.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L240)

<a id="rule-c0e3d78450547"></a> `_flash_attn_fwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `k.shape` 等于 `(seqlen_k, num_head_kv, head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L363)

<a id="rule-64c572e10f8e7"></a> `_flash_attn_fwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `k.shape` 等于 `(seqlen_k, num_head_kv, head_dim)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L238)

<a id="rule-ca772d385ac08"></a> `_flash_attn_fwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `v.shape` 等于 `(seqlen_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L386)

<a id="rule-27fd97a9185a3"></a> `_flash_attn_fwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `v.shape` 等于 `(seqlen_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L364)

<a id="rule-c050a60ba9079"></a> `_flash_attn_fwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `v.shape` 等于 `(seqlen_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L239)

<a id="rule-5e920e66dae3f"></a> `_flash_attn_fwd`。分支 `非（cu_seqlens_k is None）`。断言要求 （`k` 对象是 `None`） 或 （`k.shape` 等于 `(seqlen_k, num_head_kv, head_dim)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L385)

<a id="rule-097dd095665f5"></a> `_flash_attn_fwd`。分支 `非（is_fp8）`。断言要求 （`q_descale` 对象是 `None`） 且 （`k_descale` 对象是 `None`） 且 （`v_descale` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L504)

<a id="rule-1f535c79fea6f"></a> `_flash_attn_fwd`。分支 `非（qv is not None）`。断言要求 `gather_kv_indices` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L712)

<a id="rule-f9c9611909c58"></a> `_flash_attn_fwd_combine`。抛出 `RuntimeError` 的分支条件为 （`compile_key` 不属于 `_flash_attn_fwd_combine.compile_cache`） 且 （以下条件不成立（`fa_combine.can_implement(dtype, dtype_partial, head_dim, m_block_size, k_block_size, log_max_splits, num_threads=256)`））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1993)

<a id="rule-5624a551572c8"></a> `_flash_attn_fwd_combine`。断言要求 `lse_partial.dim()` 属于 `[3, 4]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1881)

<a id="rule-2491c24a1f518"></a> `_flash_attn_fwd_combine`。断言要求 `lse_partial.dtype` 等于 `torch.float32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1885)

<a id="rule-d50f02e7a047c"></a> `_flash_attn_fwd_combine`。断言要求 `lse_partial.shape` 等于 `out_partial.shape[:-1]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1893)

<a id="rule-98000f490b47a"></a> `_flash_attn_fwd_combine`。断言要求 `lse_partial.stride(-2)` 等于 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1890)

<a id="rule-4de7f2ea49c57"></a> `_flash_attn_fwd_combine`。断言要求 `num_splits` 不超过 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2974)

<a id="rule-7074910ef64b7"></a> `_flash_attn_fwd_combine`。断言要求 `num_splits` 不超过 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1937)

<a id="rule-c29671209674b"></a> `_flash_attn_fwd_combine`。断言要求 `num_splits` 不超过 `256`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1917)

<a id="rule-f7a7984090f3e"></a> `_flash_attn_fwd_combine`。断言要求 `out.shape` 等于 `out_partial.shape[1:]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1899)

<a id="rule-d2d73b5343bc9"></a> `_flash_attn_fwd_combine`。断言要求 `out_partial.dim()` 属于 `[4, 5]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1880)

<a id="rule-9136a37d072f1"></a> `_flash_attn_fwd_combine`。断言要求 `out_partial.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2955)

<a id="rule-f6ee14d5db630"></a> `_flash_attn_fwd_combine`。断言要求 `out_partial.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1918)

<a id="rule-7d1479e333c09"></a> `_flash_attn_fwd_combine`。断言要求 `out_partial.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1882)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
