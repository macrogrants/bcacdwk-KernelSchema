# 四题包的 CuTe DSL 入口和验收层次



<a id="fa4-prefill"></a>

## fa4_prefill

完整 causal prefill：按页表和行的 query 起点构造因果 mask；按头 softmax 后乘 V。HND 与 query/KV 头整除是本题门禁。 调用定位到 solution.py 第 38 行；cum_seq_lens_q.numel@75。参考位置 fa4_prefill/reference.py:11。2133621f 固定四题包，baseline、selected、production 各有自己的入口按「按四题包自己的 validation/production 区分」回读原件。

<a id="acceptance-fa4-prefill"></a>

**输入和输出控制。** 令两个 query head 共享一个 KV head，按页表重建 KV，并让同一序列前后两个 query 的因果边界不同。分别核两个输出头的可见位置。

此题参考 返回 `out`。传参顺序为 `query, kv_cache, workspace_buffer, block_tables, seq_lens, max_q_len, max_kv_len, bmm1_scale, bmm2_scale, batch_size, cum_seq_lens_q, cum_seq_lens_kv, window_left, sinks, o_sf_scale, out`。固定原包 `kernel_wiki/aka-four-problems-20261019/fa4_prefill`，参考 `reference.py` 第 11–118 行，SHA-256 `b6842e635ec218338a8523c18a077112951bf50927e4d3b45bb1c7199eddc95b`。

候选正常入口 `aka_solution/solution.py`:38，连接到 `cum_seq_lens_q.numel@75；flash_attn.cute.interface._flash_attn_fwd@95；seq_lens.numel@73`。构建入口 `flash_attn/cute/cute_dsl_ptxas.py:2`。验收为 原包 validation。这个入口的执行证据限于该批原验收。

<a id="fa4-decode"></a>

## fa4_decode

页式 causal decode 依 seq_lens 和 head 映射限定可见 KV，使用原 bmm1/bmm2 scale；NCU production adapter 与归档 seed 路径独立。 调用定位到 solution.py 第 10 行；qoder_greenfield_decode_attention.run@26。参考位置 fa4_decode/reference.py:11。2133621f 固定四题包，baseline、selected、production 各有自己的入口按「按四题包自己的 validation/production 区分」回读原件。

<a id="acceptance-fa4-decode"></a>

**输入和输出控制。** 两条请求使用不同长度并交换页序，用原 bmm1/bmm2 scale 求参考，分别验证窗口外 token 被屏蔽以及各请求写到正确的 out。

此题参考 返回 `out`。传参顺序为 `query, kv_cache, workspace_buffer, block_tables, seq_lens, max_seq_len, bmm1_scale, bmm2_scale, window_left, sinks, o_sf_scale, out, q_len_per_req`。固定原包 `kernel_wiki/aka-four-problems-20261019/fa4_decode`，参考 `reference.py` 第 11–88 行，SHA-256 `8784ff4064dd7ebaa36313af7e762398bd5e1d8783a931eb7f86614959b6e419`。

候选正常入口 `aka_solution/solution.py`:10，连接到 `qoder_greenfield_decode_attention.run@26`。验收为 原包 validation。这个入口的执行证据限于该批原验收。

<a id="qsa-prefill"></a>

## qsa_prefill

按稀疏索引读取候选 KV，先屏蔽无效项再 softmax；验收是 BF16 FIT v3 的 eager 版本。graph replay 另需处理 ticket/tbase 生命周期。 调用定位到 solution.py 第 5 行；qwen38_core_qsa_cutedsl.operator.run@7。参考位置 qsa_prefill/reference.py:10。2133621f 固定四题包，baseline、selected、production 各有自己的入口按「按四题包自己的 validation/production 区分」回读原件。

<a id="acceptance-qsa-prefill"></a>

**输入和输出控制。** 给同一请求两条有效稀疏下标和一个无效下标，先 mask 再归一。重放 graph 前复位 ticket/tbase 并检验输出更新，保留 eager 测试的证据层级。

此题参考 返回 `out`。传参顺序为 `q, k_cache, v_cache, logical_indices, block_table, token_to_req, use_prefill_config, output_gate, out`。固定原包 `kernel_wiki/aka-four-problems-20261019/qsa_prefill`，参考 `reference.py` 第 10–71 行，SHA-256 `6a24dc52bf35356605932a1fcc09d4258130bcfe21173d3d0b37630ef73f36d4`。

候选正常入口 `aka_solution/solution.py`:5，连接到 `qwen38_core_qsa_cutedsl.operator.run@7`。验收为 原包 validation。这个入口的执行证据限于该批原验收。

<a id="gdn-prefill"></a>

## gdn_prefill

M64 kernel 在完整 64-token 块数为奇数时仍可能需要中性 padding；旧修复把 static_tma_full_chunks 的判据限定 T 可被 128 整除，以保持 final_state。 调用定位到 solution.py 第 812 行；torch.inference_mode@811。参考位置 gdn_prefill/reference.py:274。2133621f 固定四题包，baseline、selected、production 各有自己的入口按「按四题包自己的 validation/production 区分」回读原件。

[返回 GPU Wiki 目录](../../README.md#by-problem)

<a id="acceptance-gdn-prefill"></a>

**输入和输出控制。** 令两条序列带不同 initial_state，按 cu_seqlens 逐条做递推。先比较所有 token，再比较 final_state；含尾块的输入尤其容易揭出 padding 改写了最后状态。

此题参考 返回 `(output, output_state)`。传参顺序为 `q, k, v, alpha, beta, initial_state, cu_seqlens, scale, output, output_state`。固定原包 `kernel_wiki/aka-four-problems-20261019/gdn_prefill`，参考 `reference.py` 第 274–284 行，SHA-256 `b3a3709e85627c59286b913f2b6b9d62e66fe114b0534e98286070c606b7d2f7`。

候选正常入口 `aka_solution/solution.py`:812，连接到 `torch.inference_mode@811；chunk_gated_delta_rule_sm100@812；cu_seqlens.to@812`。验收为 原包 validation。这个入口的执行证据限于该批原验收。
