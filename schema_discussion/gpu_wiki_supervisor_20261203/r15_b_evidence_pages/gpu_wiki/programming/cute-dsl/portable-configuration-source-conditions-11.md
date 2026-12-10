# PORTABLE · 内核配置如何取值（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1b2bccae96443"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。块配置 `m_block_size` 取 `80 if not causal else 64`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L810)

<a id="rule-905ddbeb9ad90"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。块配置 `n_block_size` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L811)

<a id="rule-fa6487e2ab96b"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。流水级数 `num_stages_PdS` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L814)

<a id="rule-aa1f403409c8c"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。流水级数 `num_stages_Q` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L812)

<a id="rule-5e0bec22a0a4e"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。流水级数 `num_stages_dO` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L813)

<a id="rule-bfda10a6730ff"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。线程数 `num_threads_post_dKV` 取 `cfg.num_wg * 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1523)

<a id="rule-496131e829f36"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。线程数 `num_threads_post_dQ` 取 `128 if dQ_single_wg else cfg.num_wg * 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1522)

<a id="rule-f253573e7effe"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9 and use_block_sparsity`。块配置 `m_block_size` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1094)

<a id="rule-3a6027d179f39"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9 and use_block_sparsity`。块配置 `m_block_size` 取 `64`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L888)

<a id="rule-7cf6e3a407b5e"></a> `_flash_attn_bwd`。分支 `arch // 10 not in [9, 12]`。线程数 `num_threads` 取 `384`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1646)

<a id="rule-1c39723956663"></a> `_flash_attn_bwd`。分支 `arch // 10 not in [9, 12]`。线程数 `num_threads` 取 `384`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1270)

<a id="rule-f9d4b2c62b647"></a> `_flash_attn_bwd`。分支 `compile_key not in _flash_attn_bwd.compile_cache；非（arch // 10 in [8, 12]）；非（arch // 10 == 9）；use_dedicated_hd256_kernel`。tile 配置 `dkdv_tile_mn` 取 `(128, 64)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1869)

<a id="rule-03188f9035d37"></a> `_flash_attn_bwd`。分支 `compile_key not in _flash_attn_bwd.compile_cache；非（arch // 10 in [8, 12]）；非（arch // 10 == 9）；use_dedicated_hd256_kernel`。tile 配置 `dq_tile_mn` 取 `(128, 128)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1868)

<a id="rule-a2e0a1b300516"></a> `_flash_attn_bwd`。分支 `dKV_postprocess；非（cu_seqlens_k is None）`。cluster 配置 `cluster_tile_n` 取 `cluster_size * n_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1604)

<a id="rule-cf712d81c2d41"></a> `_flash_attn_bwd`。分支 `dKV_postprocess；非（cu_seqlens_k is None）`。cluster 配置 `cluster_tile_n` 取 `cluster_size * n_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1229)

<a id="rule-738394c2cbf0d"></a> `_flash_attn_bwd`。分支 `dKV_postprocess；非（cu_seqlens_k is None）`。cluster 配置 `cluster_tile_n` 取 `cluster_size * n_block_size`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1041)

<a id="rule-efea436c42251"></a> `_flash_attn_bwd`。分支 `not use_dedicated_hd256_kernel；arch // 10 == 9`。线程数 `num_threads_post_dKV` 取 `cfg.num_wg * 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1985)

<a id="rule-a27e7b6fbc913"></a> `_flash_attn_bwd`。分支 `not use_dedicated_hd256_kernel；arch // 10 == 9`。线程数 `num_threads_post_dQ` 取 `128 if dQ_single_wg else cfg.num_wg * 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1984)

<a id="rule-74b928d435652"></a> `_flash_attn_bwd`。分支 `not use_dedicated_hd256_kernel；非（arch // 10 == 9）`。线程数 `num_threads_post_dKV` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1988)

<a id="rule-fdecbc4d4bd44"></a> `_flash_attn_bwd`。分支 `not use_dedicated_hd256_kernel；非（arch // 10 == 9）`。线程数 `num_threads_post_dQ` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1987)

<a id="rule-e6debcedfae90"></a> `_flash_attn_bwd`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1508)

<a id="rule-75ddc254a6921"></a> `_flash_attn_bwd`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1150)

<a id="rule-808a3f64dad72"></a> `_flash_attn_bwd`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L947)

<a id="rule-47f909b0b13dc"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；arch // 10 == 9`。cluster 配置 `cluster_size` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1408)

<a id="rule-ef51e43d46645"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；arch // 10 == 9`。cluster 配置 `cluster_size` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1044)

<a id="rule-e65eec9f0814c"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；arch // 10 == 9`。线程数 `num_threads` 取 `(cfg.num_wg + 1) * 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1406)

<a id="rule-f89919c79a6a3"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；arch // 10 == 9`。线程数 `num_threads` 取 `(cfg.num_wg + 1) * 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1042)

<a id="rule-f0362232834fa"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；非（arch // 10 == 9）`。cluster 配置 `cluster_size` 取 `2 if head_dim >= 128 and (not disable_2cta) else 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1428)

<a id="rule-819fc776f6d3b"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；非（arch // 10 == 9）`。cluster 配置 `cluster_size` 取 `2 if head_dim >= 128 and (not disable_2cta) else 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1064)

<a id="rule-5f356a1a6aec0"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；非（arch // 10 == 9）`。坐标布局 `AtomLayoutMdQ` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1421)

<a id="rule-226e8f5deb528"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；非（arch // 10 == 9）`。坐标布局 `AtomLayoutMdQ` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1057)

<a id="rule-855d19e276d7d"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；非（arch // 10 == 9）`。坐标布局 `AtomLayoutNdKV` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1422)

<a id="rule-8a540989eee01"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；非（arch // 10 == 9）`。坐标布局 `AtomLayoutNdKV` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1058)

<a id="rule-3e17a2b0cd23a"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；非（arch // 10 == 9）`。块配置 `m_block_size` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1417)

<a id="rule-cef2377a1a43b"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；非（arch // 10 == 9）`。块配置 `m_block_size` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1053)

<a id="rule-3e1af81f9c6a6"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；非（arch // 10 == 9）`。块配置 `n_block_size` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1418)

<a id="rule-3c0857cce3074"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 12）；非（arch // 10 == 9）`。块配置 `n_block_size` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1054)

<a id="rule-436f331768f8f"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 9）`。cluster 配置 `cluster_size` 取 `2 if head_dim >= 128 and (not disable_2cta) else 1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L846)

<a id="rule-9e59e8097d0c6"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 9）`。坐标布局 `AtomLayoutMdQ` 取 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L838)

<a id="rule-ae17897c85f9c"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 9）`。坐标布局 `AtomLayoutNdKV` 取 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L839)

<a id="rule-b5dc88bb1c72f"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 9）`。块配置 `m_block_size` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L834)

<a id="rule-678d3a2fe4433"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 9）`。块配置 `n_block_size` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L835)

<a id="rule-f17852f9599ef"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 9）`。线程数 `num_threads_post_dKV` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1526)

<a id="rule-d435eea2978d9"></a> `_flash_attn_bwd`。分支 `非（arch // 10 == 9）`。线程数 `num_threads_post_dQ` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1525)

<a id="rule-0c98e1a82ebcf"></a> `_flash_attn_bwd_sparse_mla`。几何形状 `q_shape` 取 `q.shape if q is not None else qv.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2056)

<a id="rule-585863afb1253"></a> `_flash_attn_bwd_sparse_mla`。分支 `cu_seqlens_q is None`。几何形状 `p_shape` 取 `(batch_size, seqlen_q, nheads, gather_kv_length)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2087)

<a id="rule-44daf96362985"></a> `_flash_attn_bwd_sparse_mla`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim) if qv is None or q is None else 1.0 / math.sqrt(head_dim + head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2068)

<a id="rule-b968c8fec43e7"></a> `_flash_attn_bwd_sparse_mla`。分支 `非（cu_seqlens_q is None）`。几何形状 `p_shape` 取 `(total_q, nheads, gather_kv_length)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2092)

<a id="rule-4078a73c988cf"></a> `_flash_attn_fwd`。tile 配置 `(tile_m, tile_n)` 取 `(fwd_cfg.m_block_size, fwd_cfg.n_block_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L543)

<a id="rule-1b49265058ef4"></a> `_flash_attn_fwd`。tile 配置 `(tile_m, tile_n)` 取 `(fwd_cfg.m_block_size, fwd_cfg.n_block_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L474)

<a id="rule-df21ea57f0d51"></a> `_flash_attn_fwd`。tile 配置 `q_subtile_factor` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L643)

<a id="rule-3b9d9954207c2"></a> `_flash_attn_fwd`。tile 配置 `q_subtile_factor` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L570)

<a id="rule-60091dd399300"></a> `_flash_attn_fwd`。tile 配置 `q_subtile_factor` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L468)

<a id="rule-445d595c08a85"></a> `_flash_attn_fwd`。几何形状 `lse_shape` 取 `(batch_size, num_head, seqlen_q) if cu_seqlens_q is None else (num_head, total_q)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L425)

<a id="rule-253d61f7d40a5"></a> `_flash_attn_fwd`。几何形状 `lse_shape` 取 `(batch_size, num_head, seqlen_q) if cu_seqlens_q is None else (num_head, total_q)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L302)

<a id="rule-f29f2471bc0de"></a> `_flash_attn_fwd`。几何形状 `q_batch_seqlen_shape` 取 `(batch_size, seqlen_q) if cu_seqlens_q is None else (total_q,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L469)

<a id="rule-8cda22eff21d6"></a> `_flash_attn_fwd`。几何形状 `q_batch_seqlen_shape` 取 `(batch_size, seqlen_q) if cu_seqlens_q is None else (total_q,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L424)

<a id="rule-6c169a7ed7a84"></a> `_flash_attn_fwd`。几何形状 `q_batch_seqlen_shape` 取 `(batch_size, seqlen_q) if cu_seqlens_q is None else (total_q,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L299)

<a id="rule-6d28f59c9e322"></a> `_flash_attn_fwd`。几何形状 `q_shape` 取 `q.shape if q is not None else qv.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L355)

<a id="rule-ac5520875b0b0"></a> `_flash_attn_fwd`。块配置 `block_sparse_broadcast_pattern` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L641)

<a id="rule-5030ff618fa7e"></a> `_flash_attn_fwd`。块配置 `block_sparse_broadcast_pattern` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L568)

<a id="rule-599ef0a050cc4"></a> `_flash_attn_fwd`。块配置 `block_sparse_broadcast_pattern` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L466)

<a id="rule-26ad02b2124fa"></a> `_flash_attn_fwd`。块配置 `m_block_size_effective` 取 `q_stage * tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L561)

<a id="rule-724da3780af1e"></a> `_flash_attn_fwd`。块配置 `m_block_size_effective` 取 `q_stage * tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L494)

<a id="rule-40f7458c9086f"></a> `_flash_attn_fwd`。块配置 `normalized_block_sparse_tensors` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L642)

<a id="rule-c66ca5b075fc3"></a> `_flash_attn_fwd`。块配置 `normalized_block_sparse_tensors` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L569)

<a id="rule-306fa31414577"></a> `_flash_attn_fwd`。块配置 `normalized_block_sparse_tensors` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L467)

<a id="rule-fe89996159414"></a> `_flash_attn_fwd`。块配置 `num_m_blocks` 取 `(seqlen_q_packgqa + m_block_size_effective - 1) // m_block_size_effective`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L563)

<a id="rule-3c5700d5cbd93"></a> `_flash_attn_fwd`。块配置 `num_m_blocks` 取 `(seqlen_q_packgqa + m_block_size_effective - 1) // m_block_size_effective`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L496)

<a id="rule-549ba11aec3de"></a> `_flash_attn_fwd`。块配置 `num_n_blocks` 取 `(seqlen_k_loaded + tile_n - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L565)

<a id="rule-8c805c1b590b7"></a> `_flash_attn_fwd`。块配置 `num_n_blocks` 取 `(seqlen_k_loaded + tile_n - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L498)

<a id="rule-f392f0e09779f"></a> `_flash_attn_fwd`。块配置 `total_mblocks` 取 `batch_size * num_head_kv * num_m_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L564)

<a id="rule-f023eda1cb81c"></a> `_flash_attn_fwd`。块配置 `total_mblocks` 取 `batch_size * num_head_kv * num_m_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L497)

<a id="rule-2186873aa7a0d"></a> `_flash_attn_fwd`。对齐要求 `alignment` 取 `16 // q.element_size()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L411)

<a id="rule-227a7691b5b9b"></a> `_flash_attn_fwd`。对齐要求 `alignment` 取 `16 // q.element_size()`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L286)

<a id="rule-4a261ced6f9b6"></a> `_flash_attn_fwd`。对齐要求 `alignment` 取 `16 // v.element_size()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L449)

<a id="rule-47405e03d1ed4"></a> `_flash_attn_fwd`。数据类型 `out_torch_dtype` 取 `torch.bfloat16 if is_fp8 else q_dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L467)

<a id="rule-cc2277626f339"></a> `_flash_attn_fwd`。数据类型 `q_dtype` 取 `q.dtype if q is not None else qv.dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L413)

<a id="rule-810026988732a"></a> `_flash_attn_fwd`。分支 `arch // 10 == 9；head_dim == head_dim_v == 128 and (not causal) and (not local) and (not use_block_sparsity)`。块配置 `n_block_size` 取 `192`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L373)

<a id="rule-38c3cab098057"></a> `_flash_attn_fwd`。分支 `arch // 10 in [10, 11] and head_dim != head_dim_v and (num_splits > 1)；num_n_blocks >= 64`。tile 配置 `tile_n` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L507)

<a id="rule-31c9c7d62b347"></a> `_flash_attn_fwd`。分支 `arch // 10 in [10, 11] and head_dim != head_dim_v and (num_splits > 1)；num_n_blocks >= 64`。块配置 `num_n_blocks` 取 `(seqlen_k_loaded + tile_n - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L508)

<a id="rule-5bd1349e3a237"></a> `_flash_attn_fwd`。分支 `arch // 10 in [10, 11] and head_dim != head_dim_v and (num_splits > 1)；num_n_blocks >= 64 and head_dim_v != 512`。tile 配置 `tile_n` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L574)

<a id="rule-d7f824eb43644"></a> `_flash_attn_fwd`。分支 `arch // 10 in [10, 11] and head_dim != head_dim_v and (num_splits > 1)；num_n_blocks >= 64 and head_dim_v != 512`。块配置 `num_n_blocks` 取 `(seqlen_k_loaded + tile_n - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L575)

<a id="rule-c132b90fd952b"></a> `_flash_attn_fwd`。分支 `arch // 10 in [8, 12]`。线程数 `num_threads` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L524)

<a id="rule-414beb1ecd5ab"></a> `_flash_attn_fwd`。分支 `arch // 10 in [8, 12]`。线程数 `num_threads` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L456)

<a id="rule-b3492dcd97bbc"></a> `_flash_attn_fwd`。分支 `num_splits < 1`。块配置 `m_block_size_effective` 取 `q_stage * m_block_size`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L393)

<a id="rule-a5271b29f9877"></a> `_flash_attn_fwd`。分支 `num_splits < 1`。块配置 `num_m_blocks` 取 `(seqlen_q_packgqa + m_block_size_effective - 1) // m_block_size_effective`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L406)

<a id="rule-5a45feb78d3cb"></a> `_flash_attn_fwd`。分支 `num_splits < 1`。块配置 `num_n_blocks` 取 `(seqlen_k_loaded + n_block_size - 1) // n_block_size`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L405)

<a id="rule-cfa505c0df230"></a> `_flash_attn_fwd`。分支 `num_splits < 1`。块配置 `total_mblocks` 取 `batch_size * num_head_kv * num_m_blocks`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L409)

<a id="rule-158728a02b323"></a> `_flash_attn_fwd`。分支 `qv is None`。几何形状 `lse_shape` 取 `(batch_size, num_head, seqlen_q) if cu_seqlens_q is None else (num_head, total_q)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L472)

<a id="rule-c934cbeb6a150"></a> `_flash_attn_fwd`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim) if qv is None or q is None else 1.0 / math.sqrt(head_dim + head_dim_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L453)

<a id="rule-59fa2175944f6"></a> `_flash_attn_fwd`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L415)

<a id="rule-fabe87957d6f5"></a> `_flash_attn_fwd`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L290)

<a id="rule-4806f1cb5d960"></a> `_flash_attn_fwd`。分支 `非（qv is None）`。几何形状 `lse_shape` 取 `(batch_size, seqlen_q, num_head) if cu_seqlens_q is None else (total_q, num_head)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L475)

<a id="rule-17bf1d0a8b868"></a> `_flash_attn_fwd_combine`。tile 配置 `tile_m` 取 `8 if k_block_size % 128 == 0 else 16 if k_block_size % 64 == 0 else 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2980)

<a id="rule-ef25104fbed26"></a> `_flash_attn_fwd_combine`。tile 配置 `tile_m` 取 `8 if k_block_size % 128 == 0 else 16 if k_block_size % 64 == 0 else 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1943)

<a id="rule-78252fd28f6d0"></a> `_flash_attn_fwd_combine`。块配置 `k_block_size` 取 `64 if head_dim <= 64 else 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2977)

<a id="rule-c67f81e5f2f81"></a> `_flash_attn_fwd_combine`。块配置 `k_block_size` 取 `64 if head_dim <= 64 else 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1940)

<a id="rule-df0589de49e12"></a> `_flash_attn_fwd_combine`。块配置 `k_block_size` 取 `64 if head_dim <= 64 else 128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1920)

<a id="rule-921a0b4e70323"></a> `_flash_attn_fwd_combine`。块配置 `m_block_size` 取 `8 if k_block_size % 128 == 0 else 16 if k_block_size % 64 == 0 else 32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1923)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
