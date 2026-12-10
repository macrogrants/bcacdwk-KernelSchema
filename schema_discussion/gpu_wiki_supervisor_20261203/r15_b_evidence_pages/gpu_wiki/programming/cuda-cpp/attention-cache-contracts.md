# 注意力的页表、量化与输出合同



<a id="dual-cache-latent-bf16"></a>

## dual_cache_latent_bf16

按 sparse indices 在滑窗/压缩 KV cache 中选有效条目；score mask、可选 sink 与输出缩放一起核；top-k 的生成属于题外。 调用定位到 solution.py 第 178 行；_run→self.ext.run@123。参考位置 reference.py:12。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-dual-cache-latent-bf16"></a>

**输入和输出控制。** 固定一个有效索引，再给一个被屏蔽的索引；分别改变这两项对应的 cache 行，只有有效项应改变输出。带 sink 时把它的指数加入 softmax 分母，而该额外项不带 V。

此题参考 返回 `out`。传参顺序为 `query, swa_kv_cache, workspace_buffer, sparse_indices, compressed_kv_cache, sparse_topk_lens, seq_lens, out, bmm1_scale, bmm2_scale, sinks, kv_layout, cum_seq_lens_q, max_q_len, enable_pdl, swa_topk_lens, extra_sparse_indices, extra_sparse_topk_lens`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/dual_cache_latent_bf16`，参考 `reference.py` 第 12–83 行，SHA-256 `dd588cce19fb401fab8471a734912da09187e22ba970b71af90e88466f9ae15c`。

候选正常入口 `candidate/solution.py`:178，连接到 `_run→self.ext.run@123`。构建入口 `solution.py:16`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#dual-cache-latent-bf16)

<a id="dual-cache-latent-fp8"></a>

## dual_cache_latent_fp8

按 sparse indices 在滑窗/压缩 KV cache 中选有效条目；score mask、可选 sink 与输出缩放一起核；top-k 的生成属于题外。 调用定位到 solution.py 第 40 行；run_cake_dsv4@94。参考位置 reference.py:12。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-dual-cache-latent-fp8"></a>

**输入和输出控制。** 固定一个有效索引，再给一个被屏蔽的索引；分别改变这两项对应的 cache 行，只有有效项应改变输出。带 sink 时把它的指数加入 softmax 分母，而该额外项不带 V。

此题参考 返回 `out`。传参顺序为 `query, swa_kv_cache, workspace_buffer, sparse_indices, compressed_kv_cache, sparse_topk_lens, seq_lens, out, bmm1_scale, bmm2_scale, sinks, kv_layout, cum_seq_lens_q, max_q_len, enable_pdl, swa_topk_lens, extra_sparse_indices, extra_sparse_topk_lens`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/dual_cache_latent_fp8`，参考 `reference.py` 第 12–83 行，SHA-256 `de3ea54d01738076952d7232fa84d563558af2e8b4a9feb6972bd7def1d44d93`。

候选正常入口 `candidate/solution.py`:40，连接到 `run_cake_dsv4@94；_target_arch@73；_selected_workspace_bytes@72；torch.empty_like@66；seq_lens.numel@78；workspace_buffer.is_contiguous@86；torch.empty@92；workspace_buffer.numel@87；workspace_buffer.element_size@87；workspace_buffer.data_ptr@88`。构建入口 `build.py:48`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="fmha-bf16"></a>

## fmha_bf16

按页表与 cu_seqlens_q 找当前请求的 K/V 和 Q，扩展相应 KV head，按 causal/window、可选 sinks 与 scale 求 softmax 和输出；同时核 LSE/原位输出合同。 调用定位到 solution.py 第 1450 行；self._fast_cache.get@1513。参考位置 reference.py:75。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-fmha-bf16"></a>

**输入和输出控制。** 用一条请求含两个有效 KV、第二条只含一个的合成页表，给不同物理页的 V 不同值。逐请求按有效长度求 softmax，检查另一请求的页没有进入分母。此参考在写 LSE 时除以 ln 2，输出对应 log2；验证需用相同底数。

此题参考 返回 `returned(x)`。传参顺序为 `query, kv_cache, workspace_buffer, block_tables, seq_lens, max_q_len, max_kv_len, bmm1_scale, bmm2_scale, batch_size, cum_seq_lens_q, cum_seq_lens_kv, window_left, out, out_dtype, o_sf_scale, o_sf_vec_size, kv_layout, enable_pdl, sinks, kv_cache_sf, skip_softmax_threshold_scale_factor, uses_shared_paged_kv_idx, causal, lse, return_lse, multi_ctas_kv_counter_buffer, use_fp16_softmax, uses_spcompress, backend`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_bf16`，参考 `reference.py` 第 75–89 行，SHA-256 `82e9e56868635b38fc1a50bde9ec72d755ef9a5ffa0cbc3a5d3bc8b7b0ad87c4`。

候选正常入口 `candidate/solution.py`:1450，连接到 `self._fast_cache.get@1513；self._dispatch_cache.get@1557；self._plan@1602；self._workspace@1709；self._fast_entry@1814；self._raw_stream@1818；self._launch@1819；self._forward_slow@1464；self._slot_cache.get@1482；self._cnt.data_ptr@1706；self._register_slot@1824；self._ext_run@1490；self._gcache.get@1516；self._lib.fmha_is_capturing@1522；self._lib.fmha_graph_launch@1524`。构建入口 `solution.py:44`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fmha-bf16)

<a id="fmha-bf16-fp8"></a>

## fmha_bf16_fp8

按页表与 cu_seqlens_q 找当前请求的 K/V 和 Q，扩展相应 KV head，按 causal/window、可选 sinks 与 scale 求 softmax 和输出；同时核 LSE/原位输出合同。 调用定位到 solution.py 第 274 行；self._general@393。参考位置 reference.py:75。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-fmha-bf16-fp8"></a>

**输入和输出控制。** 用一条请求含两个有效 KV、第二条只含一个的合成页表，给不同物理页的 V 不同值。逐请求按有效长度求 softmax，检查另一请求的页没有进入分母。此参考在写 LSE 时除以 ln 2，输出对应 log2；验证需用相同底数。

此题参考 返回 `returned(x)`。传参顺序为 `query, kv_cache, workspace_buffer, block_tables, seq_lens, max_seq_len, bmm1_scale, bmm2_scale, window_left, out, out_dtype, o_sf_scale, o_sf_vec_size, sinks, kv_layout, enable_pdl, backend, q_len_per_req, o_scale, mask, max_q_len, cum_seq_lens_q, skip_softmax_threshold_scale_factor, kv_cache_sf, uses_shared_paged_kv_idx, lse, return_lse, bmm1_scale_log2, multi_ctas_kv_counter_buffer, enable_block_sparse_attention, cp_world, cp_rank, causal_seqlens_kv_global, bf16q_fp8kv_transform_mode, request_order, request_order_plan`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_bf16_fp8`，参考 `reference.py` 第 75–89 行，SHA-256 `217af5c55f3b490a4d97144d9d361315e55eea6709e126fb4802b747bd03b3b5`。

候选正常入口 `candidate/solution.py`:274，连接到 `self._general@393；self._mirror_for@378；self._bind_fast@392；_REPLAY@347；self._pick_scratch@373；_FMHA@379；query.dim@365；locals@392`。构建入口 `solution.py:3`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fmha-bf16-fp8)

<a id="fmha-fp16"></a>

## fmha_fp16

按页表与 cu_seqlens_q 找当前请求的 K/V 和 Q，扩展相应 KV head，按 causal/window、可选 sinks 与 scale 求 softmax 和输出；同时核 LSE/原位输出合同。 调用定位到 solution.py 第 33 行；self._ext.fmha_compat_context@257。参考位置 reference.py:75。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-fmha-fp16"></a>

**输入和输出控制。** 用一条请求含两个有效 KV、第二条只含一个的合成页表，给不同物理页的 V 不同值。逐请求按有效长度求 softmax，检查另一请求的页没有进入分母。此参考在写 LSE 时除以 ln 2，输出对应 log2；验证需用相同底数。

此题参考 返回 `returned(x)`。传参顺序为 `query, kv_cache, workspace_buffer, block_tables, seq_lens, max_q_len, max_kv_len, bmm1_scale, bmm2_scale, batch_size, cum_seq_lens_q, cum_seq_lens_kv, window_left, out, out_dtype, o_sf_scale, o_sf_vec_size, kv_layout, enable_pdl, sinks, kv_cache_sf, skip_softmax_threshold_scale_factor, uses_shared_paged_kv_idx, causal, lse, return_lse, multi_ctas_kv_counter_buffer, use_fp16_softmax, uses_spcompress, backend`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_fp16`，参考 `reference.py` 第 75–89 行，SHA-256 `e921e016144e966aa6d4043ff80dcf558effc895b05524135d9a411bf243809d`。

候选正常入口 `candidate/solution.py`:33，连接到 `self._ext.fmha_compat_context@257；_runtime._run_smallm@111；_runtime._run_hd256_context@194；_runtime._run_context@234；_build.build_compat@256；torch.empty@78；query.is_contiguous@90；out.is_contiguous@91；block_tables.is_contiguous@102；seq_lens.is_contiguous@103；runner@151；TypeError@68；key_cache.stride@96；value_cache.stride@96；query.stride@223`。构建入口 `build.py:29`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="fmha-fp8"></a>

## fmha_fp8

按页表与 cu_seqlens_q 找当前请求的 K/V 和 Q，扩展相应 KV head，按 causal/window、可选 sinks 与 scale 求 softmax 和输出；同时核 LSE/原位输出合同。 调用定位到 solution.py 第 92 行；self._run@146。参考位置 reference.py:75。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-fmha-fp8"></a>

**输入和输出控制。** 用一条请求含两个有效 KV、第二条只含一个的合成页表，给不同物理页的 V 不同值。逐请求按有效长度求 softmax，检查另一请求的页没有进入分母。此参考在写 LSE 时除以 ln 2，输出对应 log2；验证需用相同底数。

此题参考 返回 `returned(x)`。传参顺序为 `query, kv_cache, workspace_buffer, block_tables, seq_lens, max_q_len, max_kv_len, bmm1_scale, bmm2_scale, batch_size, cum_seq_lens_q, cum_seq_lens_kv, window_left, out, out_dtype, o_sf_scale, o_sf_vec_size, kv_layout, enable_pdl, sinks, kv_cache_sf, skip_softmax_threshold_scale_factor, uses_shared_paged_kv_idx, causal, lse, return_lse, multi_ctas_kv_counter_buffer, use_fp16_softmax, uses_spcompress, backend`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_fp8`，参考 `reference.py` 第 75–89 行，SHA-256 `64ebd793770e58a628d63c8feae466cf59a0595c2f86d506c88712e4c79c591d`。

候选正常入口 `candidate/solution.py`:92，连接到 `self._run@146；self._prepare_call@160；self._stream@146；torch.cuda.current_device@167`。构建入口 `solution.py:51`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fmha-fp8)

<a id="fmha-fp8-per-token-head"></a>

## fmha_fp8_per_token_head

按页表与 cu_seqlens_q 找当前请求的 K/V 和 Q，扩展相应 KV head，按 causal/window、可选 sinks 与 scale 求 softmax 和输出；同时核 LSE/原位输出合同。 调用定位到 solution.py 第 1787 行；self._cache.get@1836。参考位置 reference.py:71。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-fmha-fp8-per-token-head"></a>

**输入和输出控制。** 用一条请求含两个有效 KV、第二条只含一个的合成页表，给不同物理页的 V 不同值。逐请求按有效长度求 softmax，检查另一请求的页没有进入分母。此参考在写 LSE 时除以 ln 2，输出对应 log2；验证需用相同底数。

此题参考 返回 `returned(x)`。传参顺序为 `q, k, v, out, cu_seqlens_q, max_seqlen_q, seqused_k, max_seqlen_k, softmax_scale, causal, window_size, block_table, softcap, q_descale, k_descale, v_descale, seq_threshold_3D, num_par_softmax_segments, softmax_segm_output, softmax_segm_max, softmax_segm_expsum, alibi_slopes, output_scale, qq_bias, sinks, mm_prefix_range, rswa_prefix_lens, rswa_window, use_alibi_sqrt, kv_quant_mode, k_scale_cache, v_scale_cache, chunk_lookback, use_td, mm_prefix_clamp_sliding_window`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_fp8_per_token_head`，参考 `reference.py` 第 71–85 行，SHA-256 `6872edc1a2356cdf01fb82a1b5de90058f7ca6353c46acc2c0a0a02eb7ed1633`。

候选正常入口 `candidate/solution.py`:1787，连接到 `self._cache.get@1836；self._plan@1886；_ext.fmha_run@1881；self._cache.clear@1890；self._pf_call@1893；_ext.fmha_capture@1884；self._capture_pf@1852；q.data_ptr@1835；out.data_ptr@1835；_fastreplay@1872；h.replay@1825；gr.replay@1858；torch.cuda.is_current_stream_capturing@1883`。构建入口 `solution.py:437`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fmha-fp8-per-token-head)

<a id="fmha-mxfp8-qkv"></a>

## fmha_mxfp8_qkv

按 Q/K/V 各自的 scale 排布解码 MXFP8，处理页式 KV、attention 输出及 LSE；P 量化路径由 reference 的 attention_p 决定。 调用定位到 solution.py 第 213 行；_stream_handle@253。参考位置 reference.py:120。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-fmha-mxfp8-qkv"></a>

**输入和输出控制。** 分开给 Q、K、V 的 K32 scale，不共用 Q/K 与 V 的页表。固定 Q/K、只改变 V 的 scale 时应先检查输出随 V 改变；LSE 由 logits 决定。输出由传入的 tensor 接收。

此题参考 原位写缓冲区，返回 None。传参顺序为 `q_tensor, k_tensor, v_tensor, o_tensor, lse_tensor, sinks, seq_q_lens, seq_kv_lens, scale_softmax, current_stream, sf_q, sf_k, sf_v, amax_o, descale_q, descale_k, descale_v, scale_o, workspace, block_table, block_table_v, gate, sf_o`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_mxfp8_qkv`，参考 `reference.py` 第 120–127 行，SHA-256 `2c73df377da920874d4c199e5e7ed8e9563d5641748125680c1f3e61bea81456`。

候选正常入口 `candidate/solution.py`:213，连接到 `_stream_handle@253；fwd@254；_extension@248；q_tensor.size@242`。构建入口 `solution.py:4`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fmha-mxfp8-qkv)

<a id="fmha-nvfp4-kv"></a>

## fmha_nvfp4_kv

KV 按各自 scale 和 V 的布局解包 NVFP4，按请求重建 K/V；对 mask 后的 logits 归一，再累计 V。 调用定位到 solution.py 第 33 行；self._ext.fmha_compat_context@191。参考位置 reference.py:106。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-fmha-nvfp4-kv"></a>

**输入和输出控制。** 用一条请求含两个有效 KV、第二条只含一个的合成页表，给不同物理页的 V 不同值。逐请求按有效长度求 softmax，检查另一请求的页没有进入分母。此参考在写 LSE 时除以 ln 2，输出对应 log2；验证需用相同底数。

此题参考 返回 `returned(x)`。传参顺序为 `query, kv_cache, workspace_buffer, block_tables, seq_lens, max_q_len, max_kv_len, bmm1_scale, bmm2_scale, batch_size, cum_seq_lens_q, cum_seq_lens_kv, window_left, out, out_dtype, o_sf_scale, o_sf_vec_size, kv_layout, enable_pdl, sinks, kv_cache_sf, skip_softmax_threshold_scale_factor, uses_shared_paged_kv_idx, causal, lse, return_lse, multi_ctas_kv_counter_buffer, use_fp16_softmax, uses_spcompress, backend`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_nvfp4_kv`，参考 `reference.py` 第 106–122 行，SHA-256 `4cbbc7cea3b2ca128805a7922ca2e9a55a9c01916c379cec9e0710885e8f5cc2`。

候选正常入口 `candidate/solution.py`:33，连接到 `self._ext.fmha_compat_context@191；torch.empty@78；runner@115；TypeError@68；lse.is_contiguous@104；t.is_contiguous@93`。构建入口 `build.py:29`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="fmha-nvfp4-qkpv"></a>

## fmha_nvfp4_qkpv

独立解包 E2M1，按 NVFP4 缩放。QK、概率转换与 PV 分开核精度，最终与 buffer 内容比较。 调用定位到 solution.py 第 22 行；_runtime.minimax_h3_varlen_nvfp4_attention@35。参考位置 reference.py:77。内部合同自述，原有权读者按「用户接受该题的性能豁免」回读原件。

<a id="acceptance-fmha-nvfp4-qkpv"></a>

**输入和输出控制。** 用两个相近 logits 和幅值不同的 V。参考在给定 pv_mode 下独立处理概率的转换与 PV；先比较 softmax 的归一化，再核最后写回的 out。

此题参考 返回 `out`。传参顺序为 `query, key, value, cu_seqlens`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_nvfp4_qkpv`，参考 `reference.py` 第 77–83 行，SHA-256 `496651ef387f1cc821a57319c103a979f6b738d04610e985fb24b87fd1ca8e24`。

候选正常入口 `candidate/solution.py`:22，连接到 `_runtime.minimax_h3_varlen_nvfp4_attention@35`。构建入口 `build.py:29`。验收为 accepted_by_user_with_performance_waiver。这个入口的执行证据限于该批原验收。

<a id="mla-absorbed-fp8"></a>

## mla_absorbed_fp8

按页表恢复 KV、映射 query heads 后规约 logits 并加权累积 V；absorbed/expanded 的输入表示从本题入口取。 调用定位到 solution.py 第 96 行；ext.mla_v0_forward@198。参考位置 reference.py:83。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-mla-absorbed-fp8"></a>

**输入和输出控制。** 用一条请求含两个有效 KV、第二条只含一个的合成页表，给不同物理页的 V 不同值。逐请求按有效长度求 softmax，检查另一请求的页没有进入分母。对可选 LSE，按该题调用时的输出约定复核对数底。

此题参考 返回 `returned(x)`。传参顺序为 `query, kv_cache, workspace_buffer, qk_nope_head_dim, kv_lora_rank, qk_rope_head_dim, block_tables, seq_lens, max_seq_len, sparse_mla_top_k, out, bmm1_scale, bmm2_scale, sinks, skip_softmax_threshold_scale_factor, enable_pdl, backend, is_var_seq, uses_shared_paged_kv_idx, lse, return_lse, cute_dsl_impl, kv_scale_format, cum_seq_lens_q, max_q_len, multi_ctas_kv_counter_buffer, sparse_mla_top_k_lens, enable_dcp, cp_world, cp_rank, causal_seqlens_kv_global, use_fp16_softmax, return_lse_base`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/mla/mla_absorbed_fp8`，参考 `reference.py` 第 83–97 行，SHA-256 `b4a7a4be080e58d6df083df272b01e4ca270f933334991b580f5f3594484cd06`。

候选正常入口 `candidate/solution.py`:96，连接到 `ext.mla_v0_forward@198；ext.mla_v1_forward@160；_REPLAY@155；ext.mla_v1_fast_replay@179；_ext@158；_install_c_call@196`。构建入口 `solution.py:229`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="mla-expanded-bf16"></a>

## mla_expanded_bf16

按页表恢复 KV、映射 query heads 后规约 logits 并加权累积 V；absorbed/expanded 的输入表示从本题入口取。 调用定位到 solution.py 第 1735 行；_build_all@1789。参考位置 reference.py:78。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-mla-expanded-bf16"></a>

**输入和输出控制。** 用一条请求含两个有效 KV、第二条只含一个的合成页表，给不同物理页的 V 不同值。逐请求按有效长度求 softmax，检查另一请求的页没有进入分母。此参考在写 LSE 时除以 ln 2，输出对应 log2；验证需用相同底数。

此题参考 返回 `returned(x)`。传参顺序为 `query, key, value, workspace_buffer, seq_lens, max_q_len, max_kv_len, bmm1_scale, bmm2_scale, o_sf_scale, batch_size, window_left, cum_seq_lens_q, cum_seq_lens_kv, enable_pdl, is_causal, return_lse, attention_sinks, skip_softmax_threshold_scale_factor, out, lse, sage_attn_sfs, num_elts_per_sage_attn_blk, backend, q_seq_lens_cpu, kv_seq_lens_cpu, use_fp16_softmax, uses_spcompress, skip_all_rows_active_check`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/mla/mla_expanded_bf16`，参考 `reference.py` 第 78–92 行，SHA-256 `7adfd82e08c69bc3085002155bfdd04018d5d20ec5f6080b5dbdac8e3139f576`。

候选正常入口 `candidate/solution.py`:1735，连接到 `_build_all@1789；tc_launch@1822；_pick_engine@1792；_current_stream_ptr@1773；fn@1774；_FAST.get@1784；TypeError@1800；_SYNC_CACHE.get@1851；_drv_capture@1763；query.is_contiguous@1801；key.is_contiguous@1801；value.is_contiguous@1801；out.is_contiguous@1802；query.data_ptr@1831；key.data_ptr@1831`。构建入口 `solution.py:49`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#mla-expanded-bf16)

<a id="mla-expanded-fp8"></a>

## mla_expanded_fp8

按页表恢复 KV、映射 query heads 后规约 logits 并加权累积 V；absorbed/expanded 的输入表示从本题入口取。 调用定位到 solution.py 第 2082 行；_build@2114。参考位置 reference.py:78。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-mla-expanded-fp8"></a>

**输入和输出控制。** 用一条请求含两个有效 KV、第二条只含一个的合成页表，给不同物理页的 V 不同值。逐请求按有效长度求 softmax，检查另一请求的页没有进入分母。此参考在写 LSE 时除以 ln 2，输出对应 log2；验证需用相同底数。

此题参考 返回 `returned(x)`。传参顺序为 `query, key, value, workspace_buffer, seq_lens, max_q_len, max_kv_len, bmm1_scale, bmm2_scale, o_sf_scale, batch_size, window_left, cum_seq_lens_q, cum_seq_lens_kv, enable_pdl, is_causal, return_lse, attention_sinks, skip_softmax_threshold_scale_factor, out, lse, sage_attn_sfs, num_elts_per_sage_attn_blk, backend, q_seq_lens_cpu, kv_seq_lens_cpu, use_fp16_softmax, uses_spcompress, skip_all_rows_active_check`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/mla/mla_expanded_fp8`，参考 `reference.py` 第 78–92 行，SHA-256 `a5c7c9e93e516d5e695d6286dc21528d3fb93128f43d2ce2e272d0b296b25c7a`。

候选正常入口 `candidate/solution.py`:2082，连接到 `_build@2114；ext.mla_launch@2134；q.reshape@2123；torch.empty@2129；o.reshape@2125；ls.reshape@2127`。构建入口 `solution.py:2040`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#mla-expanded-fp8)

<a id="mla-nvfp4"></a>

## mla_nvfp4

处理分块 KV 的 partial output/LSE，解包 FP4 后按段归一并合并。 调用定位到 solution.py 第 55 行；self.runner@56。参考位置 reference.py:135。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-mla-nvfp4"></a>

**输入和输出控制。** 用一条请求含两个有效 KV、第二条只含一个的合成页表，给不同物理页的 V 不同值。逐请求按有效长度求 softmax，检查另一请求的页没有进入分母。对可选 LSE，按该题调用时的输出约定复核对数底。

此题参考 返回 `returned(x)`。传参顺序为 ``。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/mla/mla_nvfp4`，参考 `reference.py` 第 135–148 行，SHA-256 `547b462abbe89be7718e0d19c9a49bcd5dc3e8c054bba257195b0b3479cd1ea3`。

候选正常入口 `candidate/solution.py`:55，连接到 `self.runner@56`。构建入口 `runtime.py:97`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="paged-indexed-latent-fp8"></a>

## paged_indexed_latent_fp8

用给定索引、页表与长度读取有效 KV，按 bmm1/bmm2 scale 与 softmax 生成输出，workspace/计数器按 ABI 处理。 调用定位到 solution.py 第 70 行；self._call@88。参考位置 reference.py:19。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-paged-indexed-latent-fp8"></a>

**输入和输出控制。** 固定一条请求的有效 KV 索引，改动另一页的值，再比较输出是否保持不变。另验 bmm1 与 bmm2 的缩放位置。

此题参考 返回 `out`。传参顺序为 `query, kv_cache, block_tables, seq_lens, sparse_mla_top_k_lens, bmm1_scale, bmm2_scale, workspace_buffer, multi_ctas_kv_counter_buffer, out`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_indexed_latent_fp8`，参考 `reference.py` 第 19–23 行，SHA-256 `4239cdce279965ba25c620485bf1fa36bc904bca0b1fee013039f5e6ccd1b40a`。

候选正常入口 `candidate/solution.py`:70，连接到 `self._call@88；torch.empty@85`。构建入口 `solution.py:31`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="paged-latent-mxfp8-nvfp4"></a>

## paged_latent_mxfp8_nvfp4

从主/附加 cache 的索引读 KV，解包 MXFP8/NVFP4 行，按行的 softmax 和 sink 归一，再写输出。 调用定位到 solution.py 第 42 行；_fwd→_EXT.forward@40。参考位置 reference.py:40。内部合同自述，原有权读者按「用户接受该题的性能豁免」回读原件。

[返回 GPU Wiki 目录](../../README.md#by-problem)

<a id="acceptance-paged-latent-mxfp8-nvfp4"></a>

**输入和输出控制。** 固定一个有效索引，再给一个被屏蔽的索引；分别改变这两项对应的 cache 行，只有有效项应改变输出。带 sink 时把它的指数加入 softmax 分母，而该额外项不带 V。

此题参考 返回 `(out, values[1])`。传参顺序为 `q, k_cache, indices, extra_k_cache, extra_indices, sm_scale, attn_sink, out`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4`，参考 `reference.py` 第 40–44 行，SHA-256 `b91868ffa39d1dc9578a1f7fa667b17a29cd0371c91fdd8c4098695035a9edcb`。

候选正常入口 `candidate/solution.py`:42，连接到 `_fwd→_EXT.forward@40`。验收为 accepted_by_user_with_performance_waiver。这个入口的执行证据限于该批原验收。
