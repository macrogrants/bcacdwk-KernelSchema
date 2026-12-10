# 四个 CuTe DSL 入口 · 原题、选择结果和生产测窗

四题包冻结在 2133621f，不与十月三十日的同名家族合并。用正常调用构造下面的单因素反例，核输出和持久状态；原 baseline、搜索种子和 production 采集程序各自在自己的版本和输入下作证。

**受众和回源。** 这是原算子包用户可用的合同摘要，人工输入可自行构造。下文参考位置相对 `kernel_wiki/aka-four-problems-20261019/`，固定树 `2133621fafed7bc619c3a9a890e64ee40e673d4b`。原输入、原始时长和部署字段仍在原权限位置。

<a id="fa4-prefill"></a> <a id="acceptance-fa4-prefill"></a> **`fa4_prefill`**。页式 causal prefill。HND 布局，query/KV 头数整除，并以 query 在各序列内的位置形成因果边界。 返回输出 tensor。 原包验收。

原包 `fa4_prefill/reference.py:11`，候选 `solution.py:38` → `cum_seq_lens_q.numel@75；flash_attn.cute.interface._flash_attn_fwd@95；seq_lens.numel@73`。

<a id="fa4-decode"></a> <a id="acceptance-fa4-decode"></a> **`fa4_decode`**。按每条 seq_lens、页表、head 映射和 bmm1/bmm2 scale 作单步 attention。production 采集适配器与原 seed 不是同一入口。 返回输出 tensor。 原包验收。

原包 `fa4_decode/reference.py:11`，候选 `solution.py:10` → `qoder_greenfield_decode_attention.run@26`。

<a id="qsa-prefill"></a> <a id="acceptance-qsa-prefill"></a> **`qsa_prefill`**。给定稀疏索引，先屏蔽无效项再做 softmax。原 BF16 FIT v3 验证在 eager 路径；capture/replay 还需单独复位 ticket/tbase 并复核输出。 返回输出 tensor。 原包验收。

原包 `qsa_prefill/reference.py:10`，候选 `solution.py:5` → `qwen38_core_qsa_cutedsl.operator.run@7`。

<a id="gdn-prefill"></a> <a id="acceptance-gdn-prefill"></a> **`gdn_prefill`**。已选 M64 kernel 的完整 64-token 块数为奇数时仍可能有无效尾块。static_tma_full_chunks 只在 T 可被 128 整除时成立；改动后必须检查 final_state。 原包验收。

原包 `gdn_prefill/reference.py:274`，候选 `solution.py:812` → `torch.inference_mode@811；chunk_gated_delta_rule_sm100@812；cu_seqlens.to@812`。

[按编程问题回目录](../../README.md#by-problem)
