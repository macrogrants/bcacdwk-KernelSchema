# PORTABLE · 输入与测试条件（12）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3c5a26ba9844b"></a> `_flash_attn_bwd`。分支 `cu_seqlens_k is None`。断言要求 `k.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L901)

<a id="rule-10fba3313bea6"></a> `_flash_attn_bwd`。分支 `cu_seqlens_k is None`。断言要求 `v.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1466)

<a id="rule-318f1a5d537b6"></a> `_flash_attn_bwd`。分支 `cu_seqlens_k is None`。断言要求 `v.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1108)

<a id="rule-9fb877702f47e"></a> `_flash_attn_bwd`。分支 `cu_seqlens_k is None`。断言要求 `v.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L902)

<a id="rule-98b334db51762"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `cu_seqlens_q.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1475)

<a id="rule-9a871b16c90fb"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `cu_seqlens_q.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1117)

<a id="rule-f83eb51f25a8a"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `cu_seqlens_q.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L911)

<a id="rule-add43f444a6b8"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `dout.shape` 等于 `(total_q, num_head, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1480)

<a id="rule-e876b56a66ded"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `dout.shape` 等于 `(total_q, num_head, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1122)

<a id="rule-3ed7308398bcd"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `dout.shape` 等于 `(total_q, num_head, head_dim_v)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L916)

<a id="rule-2741cc17fb1e6"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `lse.shape` 等于 `(num_head, total_q)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1481)

<a id="rule-37794dd4dab5b"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `lse.shape` 等于 `(num_head, total_q)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1123)

<a id="rule-65bacd5ef1524"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `lse.shape` 等于 `(num_head, total_q)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L917)

<a id="rule-f3687ba97dd05"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `out.shape` 等于 `(total_q, num_head, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1479)

<a id="rule-038d6e5b820cf"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `out.shape` 等于 `(total_q, num_head, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1121)

<a id="rule-4193b8f840153"></a> `_flash_attn_bwd`。分支 `cu_seqlens_q is not None`。断言要求 `out.shape` 等于 `(total_q, num_head, head_dim_v)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L915)

<a id="rule-098cf6bb64345"></a> `_flash_attn_bwd`。分支 `not is_fake_mode()`。断言要求 `all((t is None or t.is_cuda for t in (q, k, v, out, dout, lse, cu_seqlens_q, cu_seqlens_k)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1500)

<a id="rule-79130a4fed6fd"></a> `_flash_attn_bwd`。分支 `not is_fake_mode()`。断言要求 `all((t is None or t.is_cuda for t in (q, k, v, out, dout, lse, cu_seqlens_q, cu_seqlens_k)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1142)

<a id="rule-92ece178bcc95"></a> `_flash_attn_bwd`。分支 `score_mod is not None`。断言要求 `score_mod_bwd` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1522)

<a id="rule-856060498e862"></a> `_flash_attn_bwd`。分支 `score_mod is not None`。断言要求 `score_mod_bwd` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1157)

<a id="rule-cb383b92eac19"></a> `_flash_attn_bwd`。分支 `score_mod is not None`。断言要求 `score_mod_bwd` 对象不同于 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L959)

<a id="rule-037151a0c21c5"></a> `_flash_attn_bwd`。分支 `score_mod is not None`。断言要求 `softcap` 等于 `0.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1158)

<a id="rule-2fef33fc3cb66"></a> `_flash_attn_bwd`。分支 `score_mod is not None`。断言要求 `softcap` 等于 `0.0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L962)

<a id="rule-67dd1005e036c"></a> `_flash_attn_bwd`。分支 `score_mod is not None`。断言要求 （`cu_seqlens_q` 对象是 `None`） 且 （`cu_seqlens_k` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1523)

<a id="rule-594a0ac953f0b"></a> `_flash_attn_bwd`。分支 `score_mod is not None`。断言要求 （`cu_seqlens_q` 对象是 `None`） 且 （`cu_seqlens_k` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1159)

<a id="rule-b6e80b237769d"></a> `_flash_attn_bwd`。分支 `score_mod is not None`。断言要求 （`cu_seqlens_q` 对象是 `None`） 且 （`cu_seqlens_k` 对象是 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L965)

<a id="rule-af8498569a146"></a> `_flash_attn_bwd`。分支 `softcap != 0.0`。断言要求 （`score_mod` 对象是 `None`） 且 （`score_mod_bwd` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1516)

<a id="rule-6d397c898a039"></a> `_flash_attn_bwd`。分支 `t is not None`。断言要求 `t.dtype` 等于 `torch.int32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1495)

<a id="rule-6f871b4e3b4a3"></a> `_flash_attn_bwd`。分支 `t is not None`。断言要求 `t.dtype` 等于 `torch.int32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1137)

<a id="rule-eb5b06ff8fdf6"></a> `_flash_attn_bwd`。分支 `t is not None`。断言要求 `t.dtype` 等于 `torch.int32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L935)

<a id="rule-798ca09396b00"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `cu_seqlens_k.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1470)

<a id="rule-7948ee0975be2"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `cu_seqlens_k.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1112)

<a id="rule-ca792b17c6ce0"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `cu_seqlens_k.shape` 等于 `(batch_size + 1,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L906)

<a id="rule-f462ac0ee387e"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `k.shape` 等于 `(total_k, num_head_kv, head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1468)

<a id="rule-dc8d8c6eb3920"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `k.shape` 等于 `(total_k, num_head_kv, head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1110)

<a id="rule-f301dbd28899c"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `k.shape` 等于 `(total_k, num_head_kv, head_dim)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L904)

<a id="rule-72119e316ba41"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `v.shape` 等于 `(total_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1469)

<a id="rule-c9ecbf736d400"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `v.shape` 等于 `(total_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1111)

<a id="rule-450286aaa9c96"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_k is None）`。断言要求 `v.shape` 等于 `(total_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L905)

<a id="rule-f8e19b2b0b12a"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_q is not None）`。断言要求 `dout.shape` 等于 `(batch_size, seqlen_q, num_head, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1484)

<a id="rule-4df7e8e4da522"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_q is not None）`。断言要求 `dout.shape` 等于 `(batch_size, seqlen_q, num_head, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1126)

<a id="rule-f5ae39f6c6c49"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_q is not None）`。断言要求 `dout.shape` 等于 `(batch_size, seqlen_q, num_head, head_dim_v)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L922)

<a id="rule-48ea88449513d"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_q is not None）`。断言要求 `lse.shape` 等于 `(batch_size, num_head, seqlen_q)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1485)

<a id="rule-b2e06954df6e1"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_q is not None）`。断言要求 `lse.shape` 等于 `(batch_size, num_head, seqlen_q)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1127)

<a id="rule-3b889c515ccaa"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_q is not None）`。断言要求 `lse.shape` 等于 `(batch_size, num_head, seqlen_q)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L923)

<a id="rule-82dd0d8ce1c77"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_q is not None）`。断言要求 `out.shape` 等于 `(batch_size, seqlen_q, num_head, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1483)

<a id="rule-9430be8d38409"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_q is not None）`。断言要求 `out.shape` 等于 `(batch_size, seqlen_q, num_head, head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1125)

<a id="rule-4e1f151a230d8"></a> `_flash_attn_bwd`。分支 `非（cu_seqlens_q is not None）`。断言要求 `out.shape` 等于 `(batch_size, seqlen_q, num_head, head_dim_v)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L921)

<a id="rule-1b3fbc809fe09"></a> `_flash_attn_bwd_sparse_mla`。断言要求 `arch // 10` 属于 `[10, 11]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2053)

<a id="rule-755a46cc63f85"></a> `_flash_attn_bwd_sparse_mla`。断言要求 `deterministic` 对象是 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2063)

<a id="rule-11bf447e95485"></a> `_flash_attn_bwd_sparse_mla`。断言要求 `gather_kv_indices` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2054)

<a id="rule-8a541d6d82d9a"></a> `_flash_attn_bwd_sparse_mla`。断言要求 `gather_kv_length % 128` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2062)

<a id="rule-d8a0210c3de1c"></a> `_flash_attn_bwd_sparse_mla`。断言要求 `learnable_sink` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2064)

<a id="rule-62a31ab34e4a8"></a> `_flash_attn_bwd_sparse_mla`。断言要求 `varlen_q` 等于 `varlen_k`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2105)

<a id="rule-ffdf7a75570aa"></a> `_flash_attn_bwd_sparse_mla`。断言要求 （`nheads_kv` 等于 `1`） 且 （`qhead_per_kvhead` 等于 `128`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2061)

<a id="rule-a0f8963c69b94"></a> `_flash_attn_bwd_sparse_mla`。断言要求 （`seqused_q` 对象是 `None`） 且 （`seqused_k` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2065)

<a id="rule-e9baae77b12b0"></a> `_flash_attn_fwd`。抛出 `NotImplementedError` 的分支条件为 `(非（softcap is not None）) and (score_mod is not None) and (arch // 10 == 8)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L610)

<a id="rule-727941a3a6cd9"></a> `_flash_attn_fwd`。抛出 `NotImplementedError` 的分支条件为 （`is_fp8`） 且 （`requires_grad`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L466)

<a id="rule-40003dd25a1b4"></a> `_flash_attn_fwd`。抛出 `NotImplementedError` 的分支条件为 （`mask_mod` 对象不同于 `None`） 且 （`is_varlen`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L550)

<a id="rule-48b5f37351278"></a> `_flash_attn_fwd`。抛出 `NotImplementedError` 的分支条件为 （`mask_mod` 对象不同于 `None`） 且 （`is_varlen`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L448)

<a id="rule-6793a8251a2a6"></a> `_flash_attn_fwd`。抛出 `NotImplementedError` 的分支条件为 （`use_block_sparsity`） 且 （`is_split_kv`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L563)

<a id="rule-c3e5ad45bbbdc"></a> `_flash_attn_fwd`。抛出 `NotImplementedError` 的分支条件为 （`use_block_sparsity`） 且 （`is_split_kv`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L461)

<a id="rule-a3283ddb1a095"></a> `_flash_attn_fwd`。抛出 `NotImplementedError` 的分支条件为 （`use_block_sparsity`） 且 （`is_varlen`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L556)

<a id="rule-cd333e6a3d8a5"></a> `_flash_attn_fwd`。抛出 `NotImplementedError` 的分支条件为 （`use_block_sparsity`） 且 （`is_varlen`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L454)

<a id="rule-3a9c01fd5248a"></a> `_flash_attn_fwd`。抛出 `ValueError` 的分支条件为 `(compile_key not in _flash_attn_fwd.compile_cache) and (非（arch // 10 == 8）) and (非（arch // 10 == 9）) and (非（arch // 10 in [10, 11]）) and (非（arch // 10 == 12）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L976)

<a id="rule-ff64bbaef105b"></a> `_flash_attn_fwd`。抛出 `ValueError` 的分支条件为 `(compile_key not in _flash_attn_fwd.compile_cache) and (非（arch // 10 == 8）) and (非（arch // 10 == 9）) and (非（arch // 10 in [10, 11]）) and (非（arch // 10 == 12）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L755)

<a id="rule-5edd0010bc367"></a> `_flash_attn_fwd`。抛出 `ValueError` 的分支条件为 `(compile_key not in _flash_attn_fwd.compile_cache) and (非（arch // 10 == 9）) and (非（arch // 10 in [10, 11]）)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L636)

<a id="rule-415f88263a24c"></a> `_flash_attn_fwd`。抛出 `ValueError` 的分支条件为 （`block_sparse_tensors` 对象不同于 `None`） 且 （`seqlen_q` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L573)

<a id="rule-59fb6b09798c2"></a> `_flash_attn_fwd`。抛出 `ValueError` 的分支条件为 （`block_sparse_tensors` 对象不同于 `None`） 且 （`seqlen_q` 对象是 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L471)

<a id="rule-b60b810e15014"></a> `_flash_attn_fwd`。断言要求 `all((t is None or t.is_cuda for t in (q, k, v, cu_seqlens_q, cu_seqlens_k, seqused_q, seqused_k, page_table, learnable_sink)))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L270)

<a id="rule-488c1d0f827f6"></a> `_flash_attn_fwd`。断言要求 `arch // 10` 属于 `[8, 9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L447)

<a id="rule-c9d6da209ae79"></a> `_flash_attn_fwd`。断言要求 `arch // 10` 属于 `[8, 9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L409)

<a id="rule-37b95747f4b21"></a> `_flash_attn_fwd`。断言要求 `arch // 10` 属于 `[9, 10, 11]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L338)

<a id="rule-7d9683235806f"></a> `_flash_attn_fwd`。断言要求 `head_dim % alignment` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L287)

<a id="rule-02f05c4e61453"></a> `_flash_attn_fwd`。断言要求 `head_dim_v % alignment` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L288)

<a id="rule-39f41167890f9"></a> `_flash_attn_fwd`。断言要求 `head_dim` 不超过 `256`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L285)

<a id="rule-267484dff9f2d"></a> `_flash_attn_fwd`。断言要求 `num_head % num_head_kv` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L448)

<a id="rule-e9403e6909c6b"></a> `_flash_attn_fwd`。断言要求 `num_head % num_head_kv` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L410)

<a id="rule-501bb8dc5956b"></a> `_flash_attn_fwd`。断言要求 `num_head % num_head_kv` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L284)

<a id="rule-1ab961d1b8978"></a> `_flash_attn_fwd`。断言要求 `present[a].dtype` 等于 `present[b].dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L411)

<a id="rule-f117455449f0b"></a> `_flash_attn_fwd`。断言要求 `q.dtype` 属于 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L379)

<a id="rule-b89d809bfe710"></a> `_flash_attn_fwd`。断言要求 `q.dtype` 属于 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L254)

<a id="rule-bdc92e01d786c"></a> `_flash_attn_fwd`。断言要求 `q.dtype` 等于 `k.dtype` 等于 `v.dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L380)

<a id="rule-d918637780de6"></a> `_flash_attn_fwd`。断言要求 `q.dtype` 等于 `k.dtype` 等于 `v.dtype`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L257)

<a id="rule-0cb7d37944764"></a> `_flash_attn_fwd`。断言要求 `v.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float8_e4m3fn, torch.float8_e5m2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L401)

<a id="rule-e9cc29dc377d4"></a> `_flash_attn_fwd`。断言要求 `v` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L353)

<a id="rule-7a6b91c05a525"></a> `_flash_attn_fwd`。断言要求 （`q` 对象不同于 `None`） 或 （`qv` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L352)

<a id="rule-b452d14f91d1a"></a> `_flash_attn_fwd`。断言要求 （`seqused_k` 对象是 `None`） 或 （`seqused_k.shape` 等于 `(batch_size,)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L398)

<a id="rule-acebce5b1ac44"></a> `_flash_attn_fwd`。断言要求 （`seqused_k` 对象是 `None`） 或 （`seqused_k.shape` 等于 `(batch_size,)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L376)

<a id="rule-8b8a752a2cf10"></a> `_flash_attn_fwd`。断言要求 （`seqused_k` 对象是 `None`） 或 （`seqused_k.shape` 等于 `(batch_size,)`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L251)

<a id="rule-f9a6df3106555"></a> `_flash_attn_fwd`。断言要求 （`seqused_q` 对象是 `None`） 或 （`seqused_q.shape` 等于 `(batch_size,)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L395)

<a id="rule-2a8ccc2afaaf5"></a> `_flash_attn_fwd`。断言要求 （`seqused_q` 对象是 `None`） 或 （`seqused_q.shape` 等于 `(batch_size,)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L373)

<a id="rule-7c7d0a4ba168f"></a> `_flash_attn_fwd`。断言要求 （`seqused_q` 对象是 `None`） 或 （`seqused_q.shape` 等于 `(batch_size,)`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L248)

<a id="rule-4274ff9369c12"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；arch // 10 == 8`。断言要求 `page_table` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L824)

<a id="rule-cb8400d933e54"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；arch // 10 == 8`。断言要求 `page_table` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L664)

<a id="rule-09e2d7954c986"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；arch // 10 == 8`。断言要求 以下条件不成立（`is_split_kv`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L825)

<a id="rule-710de90341bac"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；arch // 10 == 8`。断言要求 以下条件不成立（`is_split_kv`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L665)

<a id="rule-4aa1cec0e1cfb"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；arch // 10 == 9`。断言要求 `page_table` 对象是 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L564)

<a id="rule-231517a10aaab"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；arch // 10 == 9`。断言要求 以下条件不成立（`is_split_kv`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L565)

<a id="rule-36227ba340fe9"></a> `_flash_attn_fwd`。分支 `compile_key not in _flash_attn_fwd.compile_cache；非（arch // 10 == 8）；arch // 10 == 9`。断言要求 以下条件不成立（`is_split_kv`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L844)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
