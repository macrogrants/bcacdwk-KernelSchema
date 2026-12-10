# E50003　paged KV、latent cache 和有效 token

逐请求按 cu_seqlens_q 切 Q，用该请求的 KV 长度屏蔽尾页，逻辑位置 k 先取 page_table[request,k//page_size]，再取页内 k%page_size。GQA 把相邻的一组 Q heads 映到一个 KV head；总头数应整除。两个请求用相同逻辑 k、不同物理页并给 V 不同常数，就能检测批间串页。零 logits 时输出等于可见 V 的平均。

适用条件为 CUDA C++，分页 FMHA/MLA，不同接口的布局、索引和 scale 独立确认。

<a id="contract"></a>

## 输入和验证

FlashMLA 的一种 FP8 latent cache 每行 656 B。前 512 B 为 E4M3 NoPE，随后 16 B 为四个 FP32 scale，各管连续 128 项；末尾 128 B 为 64 个 BF16 RoPE 分量。只改第二个 scale 应仅影响 NoPE 第 128–255 项。稀疏 top-k 索引由入口提供时，还要屏蔽无效索引并按实际有效数归一。

<a id="kv-cache"></a>

## FlashMLA 的 sparse decode 会怎样解释一行 656 B cache

这版的 dense decode 为 SM90、MQA、BF16；sparse decode 为 SM90/SM100、MQA、FP8；dense prefill 列 SM100/MHA，sparse prefill 列 SM90/SM100/MQA。文档中的 MQA 是 K 维 576、V 维 512 的模式。打开 FP8 cache 时，一行前 512 B 是 512 个 E4M3 的 NoPE 值，随后 16 B 保存四个 FP32 scale，各管连续 128 项，最后 128 B 是 64 个仍为 BF16 的 RoPE 分量。验证时可只改第二个 scale：NoPE 第 128–255 项受影响，最后的 RoPE 区不应改变。

<a id="dual-cache-latent-bf16"></a>

## dual_cache_latent_bf16

BF16 存储的 Q 与两份 cache 在参考中采用 FP32 运算，落 BF16 out。输入是已经选好的稀疏位置，RoPE、生成 top-k、写 cache、最终 output projection 不在这个算子边界。返回输出 tensor。

<a id="dual-cache-latent-fp8"></a>

## dual_cache_latent_fp8

Q 和两份 cache 都要求 E4M3；query 最后维 512，head 数在 8/16/32/64/128 中选。该参考只接连续的三维 HND cache、int32 索引/长度；额外稀疏索引分支被禁用。返回输出 tensor。

<a id="mla-absorbed-fp8"></a>

## mla_absorbed_fp8

吸收表示的参考采用右下对齐的 causal 边界：第 i 个 query 可见 j≤K长−Q长+i。V 使用所存 K 的前 512 个分量；这一题的 LSE 原口径与按 log2 返回的 expanded 题分开。

<a id="mla-expanded-bf16"></a>

## mla_expanded_bf16

前向消费 expanded 的 BF16 Q/K/V 表示；用本题页表重建有效 KV，再按本接口位置写回输出及 LSE。不能传入 latent+RoPE 的 absorbed 布局。

<a id="mla-expanded-fp8"></a>

## mla_expanded_fp8

expanded 表示保留各自的 FP8 输入和 bmm scale。提供 LSE 时参考将自然对数转成 log2 后写回；只比较主输出会漏掉底数差异。

<a id="paged-indexed-latent-fp8"></a>

## paged_indexed_latent_fp8

核给定页表、有效长度及稀疏 top-k 长度。消费原 E4M3 值与两项标量 scale；workspace 与多 CTA 计数缓冲属于调用 ABI。返回输出 tensor。

<a id="paged-latent-mxfp8-nvfp4"></a>

## paged_latent_mxfp8_nvfp4

主/附加 cache 各按给定索引取实际量化行，独立字节解码后用 FP32 参考。返回 out 之外还带 LSE；只交还一个 tensor 会破坏调用约定。

<a id="fi-trace-merge-state-h32-d128"></a>

## merge_state_h32_d128

固定入口 `flashinfer.cascade.merge_state`（FlashInfer 0cb2bc9b）。

```python
def merge_state(v_a, s_a, v_b, s_b):
    ...
```

该工况记录 Merge two attention (V, S) states for cascade/speculative attention.

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 seq_len 可变（Number of query tokens），num_heads=32，head_dim=128。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | v_a | [seq_len, num_heads, head_dim] · bfloat16 · Attention output from KV segment A. |
| 输入 | s_a | [seq_len, num_heads] · float32 · Logsumexp (base-2) from KV segment A. |
| 输入 | v_b | [seq_len, num_heads, head_dim] · bfloat16 · Attention output from KV segment B. |
| 输入 | s_b | [seq_len, num_heads] · float32 · Logsumexp (base-2) from KV segment B. |
| 输出 | v_merged | [seq_len, num_heads, head_dim] · bfloat16 |
| 输出 | s_merged | [seq_len, num_heads] · float32 |

<a id="fi-trace-merge-state-in-place-h32-d128"></a>

## merge_state_in_place_h32_d128

固定入口 `flashinfer.cascade.merge_state_in_place`（FlashInfer 0cb2bc9b）。mask 可省略，或传入按位置的连续 bool 向量。只合并选中位置的 v、s。Python 返回 None。

```python
def merge_state_in_place(v, s, v_other, s_other, mask=None):
    ...
```

两行均令 BF16 V=2、V_other=4，连续 FP32 S=0、S_other=1（以 2 为底），连续 mask=[真,假]。第一行合并为 (2+2×4)/3，BF16 写回 **3.328125**，S 写回 log₂3≈**1.5849625**。第二行仍为 2 和 0。全假 mask 下两行均跳过。四个数据张量进入 C++ 时都要求在 CUDA 上且整体连续。Python 先把 S、S_other 转为 FP32，原 S 已是 FP32 时与内核共用存储。若传 BF16 S，内核改的是 FP32 临时副本，原 S 仍为零，V 的选中行照常改写。

mask 单独只核设备、rank 和长度，内核用 `uint8_t* mask` 读取 `mask[pos]`。从连续 bool 存储 [真,真,假,假] 取 `[::2]`，逻辑值为 [真,假]，传给内核却会按开头两字节 [真,真] 选中两行。对切片调用 `.contiguous()` 再传即可按逻辑值选行。这是固定版源码的地址规则。[Python dtype 转换](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cascade.py#L109-L154) · [CUDA 绑定](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cascade.cu#L60-L101) · [设备读写](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L87-L115)

快照轴为 seq_len 可变（Number of query tokens），num_heads=32，head_dim=128。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | v | [seq_len, num_heads, head_dim] · bfloat16 · Attention output (updated in-place with merged result). |
| 输入 | s | [seq_len, num_heads] · float32 · Logsumexp (base-2) (updated in-place). |
| 输入 | v_other | [seq_len, num_heads, head_dim] · bfloat16 · Other attention output to merge in. |
| 输入 | s_other | [seq_len, num_heads] · float32 · Other logsumexp (base-2) to merge in. |
| 输入 | mask | [seq_len] · unknown · 快照可省 · Boolean mask; if set, only merge where mask is True. |
| 输出 | v | [seq_len, num_heads, head_dim] · bfloat16 · Updated v (in-place). |
| 输出 | s | [seq_len, num_heads] · float32 · Updated s (in-place). |

<a id="fi-trace-merge-states-h32-d128"></a>

## merge_states_h32_d128

固定入口 `flashinfer.cascade.merge_states`（FlashInfer 0cb2bc9b）。

```python
def merge_states(v, s):
    ...
```

该工况记录 Merge multiple (num_states) attention (V, S) states.

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 seq_len 可变（Number of query tokens），num_states 可变（Number of KV segments to merge），num_heads=32，head_dim=128。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | v | [seq_len, num_states, num_heads, head_dim] · bfloat16 · Attention outputs from all KV segments. |
| 输入 | s | [seq_len, num_states, num_heads] · float32 · Logsumexp (base-2) values from all KV segments. |
| 输出 | v_merged | [seq_len, num_heads, head_dim] · bfloat16 |
| 输出 | s_merged | [seq_len, num_heads] · float32 |

<a id="fi-trace-gqa-paged-decode-h32-kv8-d128-ps16"></a>

## gqa_paged_decode_h32_kv8_d128_ps16

固定入口 `flashinfer.decode.BatchDecodeWithPagedKVCacheWrapper.run`（FlashInfer 0cb2bc9b）。先完成 plan 的索引与布局设置，再调用 wrapper.run。return_lse=False 返回注意力输出，为 True 时返回 (output, lse)。

```python
def run(
    q, paged_kv_cache, *args, q_scale=None, k_scale=None, v_scale=None, out=None, lse=None,
    return_lse=False, enable_pdl=None, window_left=None, sinks=None, q_len_per_req=None,
    skip_softmax_threshold_scale_factor=None, kv_cache_sf=None,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变（Total number of query tokens），num_qo_heads=32，num_kv_heads=8，head_dim=128，num_pages 可变，page_size=16，len_indptr 可变（Length of kv_indptr array），num_kv_indices 可变（Total number of KV page indices）。 约束为 `len_indptr == batch_size + 1`、`num_kv_indices == kv_indptr[-1].item()`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [batch_size, num_qo_heads, head_dim] · bfloat16 |
| 输入 | k_cache | [num_pages, page_size, num_kv_heads, head_dim] · bfloat16 |
| 输入 | v_cache | [num_pages, page_size, num_kv_heads, head_dim] · bfloat16 |
| 输入 | kv_indptr | [len_indptr] · unknown · 快照可省 · KV page offsets for each sequence. Set during plan(), not run(). |
| 输入 | kv_indices | [num_kv_indices] · unknown · 快照可省 · Page IDs for KV cache lookups. Set during plan(), not run(). |
| 输入 | sm_scale | shape:null · float32 · 快照可省 · Softmax scale. Default is (1/sqrt(head_dim)). Set during plan(), not run(). · plan 阶段的 float 缩放系数 |
| 输入 | return_lse | shape:null · int32 · 快照可省 · Bool: also return LSE. · 调用形参 bool |
| 输出 | output | [batch_size, num_qo_heads, head_dim] · bfloat16 |
| 输出 | lse | [batch_size, num_qo_heads] · float32 · 快照可省 · The 2-based log-sum-exp of attention logits. |

<a id="fi-trace-gqa-paged-decode-h32-kv8-d128-ps16-cudagraph"></a>

## gqa_paged_decode_h32_kv8_d128_ps16（CUDA Graph）

固定入口 `flashinfer.decode.BatchDecodeWithPagedKVCacheWrapper.run`（FlashInfer 0cb2bc9b）。先完成 plan 的索引与布局设置，再调用 wrapper.run。return_lse=False 返回注意力输出，为 True 时返回 (output, lse)。

```python
def run(
    q, paged_kv_cache, *args, q_scale=None, k_scale=None, v_scale=None, out=None, lse=None,
    return_lse=False, enable_pdl=None, window_left=None, sinks=None, q_len_per_req=None,
    skip_softmax_threshold_scale_factor=None, kv_cache_sf=None,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变（Total number of query tokens），num_qo_heads=32，num_kv_heads=8，head_dim=128，num_pages 可变，page_size=16，len_indptr 可变（Length of kv_indptr array），num_kv_indices 可变（Total number of KV page indices）。 约束为 `len_indptr == batch_size + 1`、`num_kv_indices == kv_indptr[-1].item()`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [batch_size, num_qo_heads, head_dim] · bfloat16 |
| 输入 | k_cache | [num_pages, page_size, num_kv_heads, head_dim] · bfloat16 |
| 输入 | v_cache | [num_pages, page_size, num_kv_heads, head_dim] · bfloat16 |
| 输入 | kv_indptr | [len_indptr] · unknown · 快照可省 · KV page offsets for each sequence. Set during plan(), not run(). |
| 输入 | kv_indices | [num_kv_indices] · unknown · 快照可省 · Page IDs for KV cache lookups. Set during plan(), not run(). |
| 输入 | sm_scale | shape:null · float32 · 快照可省 · Softmax scale. Default is (1/sqrt(head_dim)). Set during plan(), not run(). · plan 阶段的 float 缩放系数 |
| 输出 | output | [batch_size, num_qo_heads, head_dim] · bfloat16 |
| 输出 | lse | [batch_size, num_qo_heads] · float32 · The 2-based log-sum-exp of attention logits. |

<a id="fi-trace-gqa-paged-decode-h32-kv8-d128-ps64"></a>

## gqa_paged_decode_h32_kv8_d128_ps64

固定入口 `flashinfer.decode.BatchDecodeWithPagedKVCacheWrapper.run`（FlashInfer 0cb2bc9b）。先完成 plan 的索引与布局设置，再调用 wrapper.run。return_lse=False 返回注意力输出，为 True 时返回 (output, lse)。

```python
def run(
    q, paged_kv_cache, *args, q_scale=None, k_scale=None, v_scale=None, out=None, lse=None,
    return_lse=False, enable_pdl=None, window_left=None, sinks=None, q_len_per_req=None,
    skip_softmax_threshold_scale_factor=None, kv_cache_sf=None,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变（Total number of query tokens），num_qo_heads=32，num_kv_heads=8，head_dim=128，num_pages 可变，page_size=64，len_indptr 可变（Length of kv_indptr array），num_kv_indices 可变（Total number of KV page indices）。 约束为 `len_indptr == batch_size + 1`、`num_kv_indices == kv_indptr[-1].item()`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [batch_size, num_qo_heads, head_dim] · bfloat16 |
| 输入 | k_cache | [num_pages, page_size, num_kv_heads, head_dim] · bfloat16 |
| 输入 | v_cache | [num_pages, page_size, num_kv_heads, head_dim] · bfloat16 |
| 输入 | kv_indptr | [len_indptr] · unknown · 快照可省 · KV page offsets for each sequence. Set during plan(), not run(). |
| 输入 | kv_indices | [num_kv_indices] · unknown · 快照可省 · Page IDs for KV cache lookups. Set during plan(), not run(). |
| 输入 | sm_scale | shape:null · float32 · 快照可省 · Softmax scale. Default is (1/sqrt(head_dim)). Set during plan(), not run(). · plan 阶段的 float 缩放系数 |
| 输入 | return_lse | shape:null · int32 · 快照可省 · Bool: also return LSE. · 调用形参 bool |
| 输出 | output | [batch_size, num_qo_heads, head_dim] · bfloat16 |
| 输出 | lse | [batch_size, num_qo_heads] · float32 · 快照可省 · The 2-based log-sum-exp of attention logits. |

<a id="fi-trace-gqa-paged-prefill-h32-kv8-d128-ps16"></a>

## gqa_paged_prefill_h32_kv8_d128_ps16

固定入口 `flashinfer.prefill.BatchPrefillWithPagedKVCacheWrapper.run`（FlashInfer 0cb2bc9b）。先完成 plan 的索引与布局设置，再调用 wrapper.run。return_lse=False 返回注意力输出，为 True 时返回 (output, lse)。

```python
def run(
    q, paged_kv_cache, *args, q_scale=None, k_scale=None, v_scale=None, out=None, lse=None,
    return_lse=False, enable_pdl=None, window_left=None, sinks=None, kv_cache_sf=None,
    skip_softmax_threshold_scale_factor=None,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 num_qo_heads=32，num_kv_heads=8，head_dim=128，page_size=16，len_indptr 可变（Length of indptr arrays (batch_size + 1)），total_q 可变（Total number of query tokens），num_kv_indices 可变（Total number of KV page indices），num_pages 可变。 约束为 `total_q == qo_indptr[-1].item()`、`num_kv_indices == kv_indptr[-1].item()`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [total_q, num_qo_heads, head_dim] · bfloat16 |
| 输入 | k_cache | [num_pages, page_size, num_kv_heads, head_dim] · bfloat16 |
| 输入 | v_cache | [num_pages, page_size, num_kv_heads, head_dim] · bfloat16 |
| 输入 | qo_indptr | [len_indptr] · unknown · 快照可省 · Query offsets for each sequence. Set during plan(), not run(). |
| 输入 | kv_indptr | [len_indptr] · unknown · 快照可省 · KV page offsets for each sequence. Set during plan(), not run(). |
| 输入 | kv_indices | [num_kv_indices] · unknown · 快照可省 · Page IDs for KV cache lookups. Set during plan(), not run(). |
| 输入 | sm_scale | shape:null · float32 · 快照可省 · Softmax scale. Default is (1/sqrt(head_dim)). Set during plan(), not run(). · plan 阶段的 float 缩放系数 |
| 输入 | return_lse | shape:null · int32 · 快照可省 · Bool: also return LSE. · 调用形参 bool |
| 输出 | output | [total_q, num_qo_heads, head_dim] · bfloat16 |
| 输出 | lse | [total_q, num_qo_heads] · float32 · 快照可省 · The 2-based log-sum-exp of attention logits. |

<a id="fi-trace-concat-mla-k-h128-nope128-rope64-d192"></a>

## concat_mla_k_h128_nope128_rope64_d192

固定入口 `flashinfer.concat_ops.concat_mla_k`（FlashInfer 0cb2bc9b）。写入调用者提供的 k，Python 返回 None。

```python
def concat_mla_k(k, k_nope, k_rope):
    ...
```

声明返回 `None`。

快照轴为 num_tokens 可变，num_heads=128，nope_dim=128，rope_dim=64，total_dim=192（nope_dim + rope_dim），num_heads_broadcast=1（Always 1 (k_rope is shared across heads)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | k | [num_tokens, num_heads, total_dim] · bfloat16 · Output buffer (mutated in place). |
| 输入 | k_nope | [num_tokens, num_heads, nope_dim] · bfloat16 |
| 输入 | k_rope | [num_tokens, num_heads_broadcast, rope_dim] · bfloat16 · Shared across heads (broadcast dim = 1). |
| 输出 | k | [num_tokens, num_heads, total_dim] · bfloat16 · Concatenated [k_nope ‖ k_rope] (in-place). |

<a id="fi-trace-mla-paged-decode-h16-ckv512-kpe64-ps1"></a>

## mla_paged_decode_h16_ckv512_kpe64_ps1

固定入口 `flashinfer.mla._core.BatchMLAPagedAttentionWrapper.run`（FlashInfer 0cb2bc9b）。先完成 plan 的索引与布局设置，再调用 wrapper.run。return_lse=False 返回注意力输出，为 True 时返回 (output, lse)。

```python
def run(
    q_nope, q_pe, ckv_cache, kpe_cache, out=None, lse=None, return_lse=False, profiler_buffer=None,
    kv_len=None, page_table=None, return_lse_base_on_e=False, o_scale=None, *, ckv_scale=None,
    kpe_scale=None,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变，num_qo_heads=16（Number of query heads after tensor parallel split），head_dim_ckv=512，head_dim_kpe=64，page_size=1，num_pages 可变（Total number of allocated pages in the KV cache），len_indptr 可变（Length of kv_indptr array），num_kv_indices 可变（Total number of KV page indices）。 约束为 `len_indptr == batch_size + 1`、`num_kv_indices == kv_indptr[-1].item()`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q_nope | [batch_size, num_qo_heads, head_dim_ckv] · bfloat16 · Query tensor without positional encoding component. |
| 输入 | q_pe | [batch_size, num_qo_heads, head_dim_kpe] · bfloat16 · Query positional encoding component. |
| 输入 | ckv_cache | [num_pages, page_size, head_dim_ckv] · bfloat16 · Compressed key-value cache. |
| 输入 | kpe_cache | [num_pages, page_size, head_dim_kpe] · bfloat16 · Key positional encoding cache. |
| 输入 | kv_indptr | [len_indptr] · unknown · 快照可省 · KV page offsets for each sequence. Set during plan(), not run(). |
| 输入 | kv_indices | [num_kv_indices] · unknown · 快照可省 · Page indices for KV cache lookups. Set during plan(), not run(). |
| 输入 | sm_scale | shape:null · float32 · 快照可省 · Softmax scale. Default is (1/sqrt(128 + 64) = 1/sqrt(192)), based on head dimensions before matrix absorption. Set during plan(), not run(). · plan 阶段的 float 缩放系数 |
| 输入 | ckv_scale | shape:null · float32 · 快照可省 · Per-tensor dequantization scale for the compressed-KV cache when kv_data_type is FP8 (real = quantized * ckv_scale). Required together with kpe_scale for the FP8 KV cache path on the fa3 backend. Set during run(), not plan(). · 调用形参 Optional[float] |
| 输入 | kpe_scale | shape:null · float32 · 快照可省 · Per-tensor dequantization scale for the rope-K cache when kv_data_type is FP8 (real = quantized * kpe_scale). Required together with ckv_scale for the FP8 KV cache path on the fa3 backend. Set during run(), not plan(). · 调用形参 Optional[float] |
| 输入 | return_lse | shape:null · int32 · 快照可省 · Bool: also return LSE. · 调用形参 bool |
| 输出 | output | [batch_size, num_qo_heads, head_dim_ckv] · bfloat16 |
| 输出 | lse | [batch_size, num_qo_heads] · float32 · 快照可省 · The 2-based log-sum-exp of attention logits. |

<a id="fi-trace-mla-paged-decode-h16-ckv512-kpe64-ps64"></a>

## mla_paged_decode_h16_ckv512_kpe64_ps64

固定入口 `flashinfer.mla._core.BatchMLAPagedAttentionWrapper.run`（FlashInfer 0cb2bc9b）。先完成 plan 的索引与布局设置，再调用 wrapper.run。return_lse=False 返回注意力输出，为 True 时返回 (output, lse)。

```python
def run(
    q_nope, q_pe, ckv_cache, kpe_cache, out=None, lse=None, return_lse=False, profiler_buffer=None,
    kv_len=None, page_table=None, return_lse_base_on_e=False, o_scale=None, *, ckv_scale=None,
    kpe_scale=None,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变，num_qo_heads=16（Number of query heads after tensor parallel split），head_dim_ckv=512，head_dim_kpe=64，page_size=64，num_pages 可变（Total number of allocated pages in the KV cache），len_indptr 可变（Length of kv_indptr array），num_kv_indices 可变（Total number of KV page indices）。 约束为 `len_indptr == batch_size + 1`、`num_kv_indices == kv_indptr[-1].item()`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q_nope | [batch_size, num_qo_heads, head_dim_ckv] · bfloat16 · Query tensor without positional encoding component. |
| 输入 | q_pe | [batch_size, num_qo_heads, head_dim_kpe] · bfloat16 · Query positional encoding component. |
| 输入 | ckv_cache | [num_pages, page_size, head_dim_ckv] · bfloat16 · Compressed key-value cache. |
| 输入 | kpe_cache | [num_pages, page_size, head_dim_kpe] · bfloat16 · Key positional encoding cache. |
| 输入 | kv_indptr | [len_indptr] · unknown · 快照可省 · KV page offsets for each sequence. Set during plan(), not run(). |
| 输入 | kv_indices | [num_kv_indices] · unknown · 快照可省 · Page indices for KV cache lookups. Set during plan(), not run(). |
| 输入 | sm_scale | shape:null · float32 · 快照可省 · Softmax scale. Default is (1/sqrt(128 + 64) = 1/sqrt(192)), based on head dimensions before matrix absorption. Set during plan(), not run(). · plan 阶段的 float 缩放系数 |
| 输入 | ckv_scale | shape:null · float32 · 快照可省 · Per-tensor dequantization scale for the compressed-KV cache when kv_data_type is FP8 (real = quantized * ckv_scale). Required together with kpe_scale for the FP8 KV cache path on the fa3 backend. Set during run(), not plan(). · 调用形参 Optional[float] |
| 输入 | kpe_scale | shape:null · float32 · 快照可省 · Per-tensor dequantization scale for the rope-K cache when kv_data_type is FP8 (real = quantized * kpe_scale). Required together with ckv_scale for the FP8 KV cache path on the fa3 backend. Set during run(), not plan(). · 调用形参 Optional[float] |
| 输入 | return_lse | shape:null · int32 · 快照可省 · Bool: also return LSE. · 调用形参 bool |
| 输出 | output | [batch_size, num_qo_heads, head_dim_ckv] · bfloat16 |
| 输出 | lse | [batch_size, num_qo_heads] · float32 · 快照可省 · The 2-based log-sum-exp of attention logits. |

<a id="fi-trace-trtllm-batch-decode-mla-h128-d-qk576-ckv512-kpe64-nope512-ps64"></a>

## trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64

固定入口 `flashinfer.mla._core.trtllm_batch_decode_with_kv_cache_mla`（FlashInfer 0cb2bc9b）。

```python
def trtllm_batch_decode_with_kv_cache_mla(
    query, kv_cache, workspace_buffer, qk_nope_head_dim, kv_lora_rank, qk_rope_head_dim,
    block_tables, seq_lens, max_seq_len, sparse_mla_top_k=0, out=None, bmm1_scale=1.0,
    bmm2_scale=1.0, sinks=None, skip_softmax_threshold_scale_factor=None, enable_pdl=None,
    backend='auto', is_var_seq=True, uses_shared_paged_kv_idx=True, lse=None, return_lse=False,
    cute_dsl_impl='auto', kv_scale_format='auto', cum_seq_lens_q=None, max_q_len=None,
):
    ...
```

该工况记录 SM100+ TRT-LLM MLA paged decode. Query is concatenated [Q_nope, Q_pe] with head_dim_qk = kv_lora_rank + qk_rope_head_dim; KV cache is [ckv ‖ kpe]. Output dim equals kv_lora_rank.

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变，q_len_per_request 可变（Query length per request (MTP depth)），num_heads=128，head_dim_qk=576，kv_lora_rank=512，qk_rope_head_dim=64，qk_nope_head_dim=512，num_pages 可变，kv_pad_dim 固定（未记值）（Always 1; backwards-compat singleton dim in the rank-4 kv_cache layout），page_size=64，max_pages_per_seq 可变，workspace_size 可变（Workspace buffer length in bytes）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | query | [batch_size, q_len_per_request, num_heads, head_dim_qk] · float16 · Concatenated [Q_nope, Q_pe] query. |
| 输入 | kv_cache | [num_pages, kv_pad_dim, page_size, head_dim_qk] · float16 · Paged KV cache [ckv ‖ kpe]. The kernel accepts both the 3D [num_pages, page_size, head_dim_qk] layout and the rank-4 [num_pages, 1, page_size, head_dim_qk] layout for backwards compatibility; this template models the rank-4 form. |
| 输入 | workspace_buffer | [workspace_size] · int8 · Workspace scratch (flat byte buffer). |
| 输入 | qk_nope_head_dim | shape:null · int32 · 调用形参 int |
| 输入 | kv_lora_rank | shape:null · int32 · 调用形参 int |
| 输入 | qk_rope_head_dim | shape:null · int32 · 调用形参 int |
| 输入 | block_tables | [batch_size, max_pages_per_seq] · int32 · Page table mapping per sequence. |
| 输入 | seq_lens | [batch_size] · int32 |
| 输入 | max_seq_len | shape:null · int32 · 调用形参 int |
| 输入 | bmm1_scale | shape:null · float32 · 快照可省 · Fused scale applied after Q @ K^T (includes 1/sqrt(head_dim_qk)). · TRTLLM-GEN 接受 FP32 设备张量或 float。CuteDSL/XQA 后端取 float，SM120/121 sparse v32/GLM 的 bmm2_scale 固定 1.0 |
| 输入 | bmm2_scale | shape:null · float32 · 快照可省 · Scale applied after softmax @ V. · TRTLLM-GEN 接受 FP32 设备张量或 float。CuteDSL/XQA 后端取 float，SM120/121 sparse v32/GLM 的 bmm2_scale 固定 1.0 |
| 输入 | skip_softmax_threshold_scale_factor | shape:null · float32 · 快照可省 · Threshold for skip-softmax sparsity (None disables). · 调用形参 Optional[float] |
| 输出 | output | [batch_size, q_len_per_request, num_heads, kv_lora_rank] · float16 |

<a id="fi-trace-xqa-batch-decode-mla-h128-d-qk576-ckv512-kpe64-nope512-ps64"></a>

## xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64

固定入口 `flashinfer.mla._core.xqa_batch_decode_with_kv_cache_mla`（FlashInfer 0cb2bc9b）。

```python
def xqa_batch_decode_with_kv_cache_mla(
    query, kv_cache, workspace_buffer, qk_nope_head_dim, kv_lora_rank, qk_rope_head_dim,
    block_tables, seq_lens, max_seq_len, out=None, bmm1_scale=1.0, bmm2_scale=1.0, sinks=None,
    enable_pdl=None,
):
    ...
```

该工况记录 SM120+ XQA MLA paged decode wrapper. Same math as trtllm_batch_decode_with_kv_cache_mla: Q is concatenated [Q_nope, Q_pe] with head_dim_qk = kv_lora_rank + qk_rope_head_dim; KV cache is [ckv ‖ kpe]. Output dim equals kv_lora_rank. The XQA MLA kernel requires FP8 e4m3 Q/KV; the reference accepts dequantized float inputs for correctness comparison.

声明返回 `Tensor`。

快照轴为 batch_size 可变，q_len_per_request 可变（Query length per request (must be 1)），num_heads=128，head_dim_qk=576，kv_lora_rank=512，qk_rope_head_dim=64，qk_nope_head_dim=512，num_pages 可变，kv_pad_dim 固定（未记值）（Always 1; backwards-compat singleton dim in the rank-4 kv_cache layout），page_size=64，max_pages_per_seq 可变，workspace_size 可变（Workspace buffer length in bytes）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | query | [batch_size, q_len_per_request, num_heads, head_dim_qk] · float8_e4m3fn |
| 输入 | kv_cache | [num_pages, kv_pad_dim, page_size, head_dim_qk] · float8_e4m3fn |
| 输入 | workspace_buffer | [workspace_size] · int8 |
| 输入 | qk_nope_head_dim | shape:null · int32 · 调用形参 int |
| 输入 | kv_lora_rank | shape:null · int32 · 调用形参 int |
| 输入 | qk_rope_head_dim | shape:null · int32 · 调用形参 int |
| 输入 | block_tables | [batch_size, max_pages_per_seq] · int32 |
| 输入 | seq_lens | [batch_size] · int32 |
| 输入 | max_seq_len | shape:null · int32 · 调用形参 int |
| 输入 | bmm1_scale | shape:null · float32 · 快照可省 · 静态 float 或 FP8 路径的动态 FP32 设备张量。张量传递的是全局乘数 |
| 输入 | bmm2_scale | shape:null · float32 · 快照可省 · 静态 float 或 FP8 路径的动态 FP32 设备张量。张量传递的是全局乘数 |
| 输出 | output | [batch_size, q_len_per_request, num_heads, kv_lora_rank] · float8_e4m3fn |

<a id="fi-trace-append-paged-kv-cache-kv8-d128"></a>

## append_paged_kv_cache_kv8_d128

固定入口 `flashinfer.page.append_paged_kv_cache`（FlashInfer 0cb2bc9b）。写入调用者提供的 paged_kv_cache，Python 返回 None。

```python
def append_paged_kv_cache(
    append_key, append_value, batch_indices, positions, paged_kv_cache, kv_indices, kv_indptr,
    kv_last_page_len, kv_layout='NHD',
):
    ...
```

声明返回 `None`。

快照轴为 nnz_kv 可变（Total K/V tokens to append），num_kv_heads=8，head_dim=128，num_pages 可变，page_size 固定（未记值），batch_size 可变，batch_size_plus_1 可变（batch_size + 1），num_kv_indices 可变（Flat length of kv_indices）。 约束为 `batch_size_plus_1 == batch_size + 1`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | append_key | [nnz_kv, num_kv_heads, head_dim] · bfloat16 |
| 输入 | append_value | [nnz_kv, num_kv_heads, head_dim] · bfloat16 |
| 输入 | batch_indices | [nnz_kv] · int32 · Per-token batch index. |
| 输入 | positions | [nnz_kv] · int32 · Per-token absolute position. |
| 输入 | paged_kv_cache | [num_pages, page_size, num_kv_heads, head_dim] · unknown · Paged KV cache (tuple or single tensor). |
| 输入 | kv_indices | [num_kv_indices] · int32 |
| 输入 | kv_indptr | [batch_size_plus_1] · int32 |
| 输入 | kv_last_page_len | [batch_size] · int32 |
| 输出 | paged_kv_cache | [num_pages, page_size, num_kv_heads, head_dim] · bfloat16 · Updated paged KV cache (in-place). |

<a id="fi-trace-mla-rope-quantize-fp8-h128-kv64-rope64"></a>

## mla_rope_quantize_fp8_h128_kv64_rope64

固定入口 `flashinfer.rope.mla_rope_quantize_fp8`（FlashInfer 0cb2bc9b）。

```python
def mla_rope_quantize_fp8(
    q_rope, k_rope, q_nope, k_nope, cos_sin_cache, pos_ids, is_neox=True, quantize_dtype=None,
    quant_scale_q=1.0, quant_scale_kv=1.0, q_rope_out=None, k_rope_out=None, q_nope_out=None,
    k_nope_out=None, enable_pdl=False,
):
    ...
```

该工况记录 DeepSeek-MLA variant of rope_quantize_fp8. Identical math — the MLA wrapper passes rank-2 K tensors (num_k_heads=1 collapsed).

声明返回 `Tuple[Tensor, Tensor, Tensor, Tensor]`。

快照轴为 nnz 可变（Total number of tokens across the batch），num_q_heads=128，rope_dim=64（Rotary dimension），no_rope_dim 可变（Non-rotary dimension (can be 0 if no nope branch)），max_seq_len 可变（cos_sin_cache length），rotary_dim=64。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q_rope | [nnz, num_q_heads, rope_dim] · bfloat16 · Query rotary part (fp16/bf16). |
| 输入 | k_rope | [nnz, rope_dim] · bfloat16 · Key rotary part. MLA passes a 2D [nnz, rope_dim] tensor (num_k_heads=1 rank-compressed). |
| 输入 | q_nope | [nnz, num_q_heads, no_rope_dim] · bfloat16 · 快照可省 · Query non-rotary part; None allowed. |
| 输入 | k_nope | [nnz, no_rope_dim] · bfloat16 · 快照可省 · Key non-rotary part. MLA passes a 2D [nnz, no_rope_dim] tensor. |
| 输入 | cos_sin_cache | [max_seq_len, rotary_dim] · float32 · Cos concatenated with sin along the last axis. |
| 输入 | pos_ids | [nnz] · int64 |
| 输入 | is_neox | shape:null · int32 · 快照可省 · Bool: Neox half-split (True) vs interleaved (False). · 调用形参 bool |
| 输入 | quant_scale_q | shape:null · float32 · 快照可省 · 调用形参 float |
| 输入 | quant_scale_kv | shape:null · float32 · 快照可省 · 调用形参 float |
| 输出 | q_rope_out | [nnz, num_q_heads, rope_dim] · float8_e4m3fn |
| 输出 | k_rope_out | [nnz, rope_dim] · float8_e4m3fn |
| 输出 | q_nope_out | [nnz, num_q_heads, no_rope_dim] · float8_e4m3fn |
| 输出 | k_nope_out | [nnz, no_rope_dim] · float8_e4m3fn |

<a id="fi-trace-mla-rope-quantize-fp8-h128-rope64"></a>

## mla_rope_quantize_fp8_h128_rope64

固定入口 `flashinfer.rope.mla_rope_quantize_fp8`（FlashInfer 0cb2bc9b）。

```python
def mla_rope_quantize_fp8(
    q_rope, k_rope, q_nope, k_nope, cos_sin_cache, pos_ids, is_neox=True, quantize_dtype=None,
    quant_scale_q=1.0, quant_scale_kv=1.0, q_rope_out=None, k_rope_out=None, q_nope_out=None,
    k_nope_out=None, enable_pdl=False,
):
    ...
```

该工况记录 DeepSeek-MLA variant of rope_quantize_fp8. Identical math — the MLA wrapper passes rank-2 K tensors (num_k_heads=1 collapsed).

声明返回 `Tuple[Tensor, Tensor, Tensor, Tensor]`。

快照轴为 nnz 可变（Total number of tokens across the batch），num_q_heads=128，rope_dim=64（Rotary dimension），no_rope_dim 可变（Non-rotary dimension (can be 0 if no nope branch)），max_seq_len 可变（cos_sin_cache length），rotary_dim=64。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q_rope | [nnz, num_q_heads, rope_dim] · bfloat16 · Query rotary part (fp16/bf16). |
| 输入 | k_rope | [nnz, rope_dim] · bfloat16 · Key rotary part. MLA passes a 2D [nnz, rope_dim] tensor (num_k_heads=1 rank-compressed). |
| 输入 | q_nope | [nnz, num_q_heads, no_rope_dim] · bfloat16 · 快照可省 · Query non-rotary part; None allowed. |
| 输入 | k_nope | [nnz, no_rope_dim] · bfloat16 · 快照可省 · Key non-rotary part. MLA passes a 2D [nnz, no_rope_dim] tensor. |
| 输入 | cos_sin_cache | [max_seq_len, rotary_dim] · float32 · Cos concatenated with sin along the last axis. |
| 输入 | pos_ids | [nnz] · int64 |
| 输入 | is_neox | shape:null · int32 · 快照可省 · Bool: Neox half-split (True) vs interleaved (False). · 调用形参 bool |
| 输入 | quant_scale_q | shape:null · float32 · 快照可省 · 调用形参 float |
| 输入 | quant_scale_kv | shape:null · float32 · 快照可省 · 调用形参 float |
| 输出 | q_rope_out | [nnz, num_q_heads, rope_dim] · float8_e4m3fn |
| 输出 | k_rope_out | [nnz, rope_dim] · float8_e4m3fn |
| 输出 | q_nope_out | [nnz, num_q_heads, no_rope_dim] · float8_e4m3fn |
| 输出 | k_nope_out | [nnz, no_rope_dim] · float8_e4m3fn |

<a id="fi-trace-rope-quantize-fp8-append-paged-kv-cache-h8-kv2-rope64-ps16"></a>

## rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16

固定入口 `flashinfer.rope.rope_quantize_fp8_append_paged_kv_cache`（FlashInfer 0cb2bc9b）。

```python
def rope_quantize_fp8_append_paged_kv_cache(
    q_rope, k_rope, q_nope, k_nope, v, cos_sin_cache, pos_ids, paged_kv_cache, kv_indices,
    kv_indptr, batch_indices, positions, is_neox=True, quantize_dtype=None, quant_scale_q=1.0,
    quant_scale_kv=1.0, page_size=16, kv_layout='NHD', q_rope_out=None, q_nope_out=None,
    enable_pdl=False,
):
    ...
```

该工况记录 Fused RoPE + FP8 quantize + append-K/V-to-paged-KV-cache. Returns quantized Q (for attention) and mutates the provided paged KV cache with quantized K and V. Shared by MLA, GQA and MHA; layout distinction is made by the shape of k_rope (2-D for MLA, 3-D otherwise) and the optional v tensor.

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 nnz 可变（Total number of tokens across the batch），num_q_heads=8，num_k_heads=2，rope_dim=64，no_rope_dim 可变，head_dim 可变（Full KV head_dim (nope + rope); unset for MLA），max_seq_len 可变，rotary_dim=64，num_pages 可变，page_size=16，batch_size 可变，batch_size_plus_1 可变，num_kv_indices 可变。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q_rope | [nnz, num_q_heads, rope_dim] · bfloat16 |
| 输入 | k_rope | [nnz, num_k_heads, rope_dim] · bfloat16 |
| 输入 | q_nope | [nnz, num_q_heads, no_rope_dim] · bfloat16 · 快照可省 |
| 输入 | k_nope | [nnz, num_k_heads, no_rope_dim] · bfloat16 · 快照可省 |
| 输入 | v | [nnz, num_k_heads, head_dim] · bfloat16 · 快照可省 · GQA/MHA value tensor (None for MLA). |
| 输入 | cos_sin_cache | [max_seq_len, rotary_dim] · float32 |
| 输入 | pos_ids | [nnz] · int32 |
| 输入 | k_cache | [num_pages, page_size, num_k_heads, head_dim] · float8_e4m3fn · Paged K cache from the paged_kv_cache tuple. |
| 输入 | v_cache | [num_pages, page_size, num_k_heads, head_dim] · float8_e4m3fn · Paged V cache from the paged_kv_cache tuple. |
| 输入 | kv_indices | [num_kv_indices] · int32 |
| 输入 | kv_indptr | [batch_size_plus_1] · int32 |
| 输入 | batch_indices | [nnz] · int32 |
| 输入 | positions | [nnz] · int32 |
| 输入 | is_neox | shape:null · int32 · 快照可省 · 调用形参 bool |
| 输入 | quant_scale_q | shape:null · float32 · 快照可省 · 调用形参 float |
| 输入 | quant_scale_kv | shape:null · float32 · 快照可省 · 调用形参 float |
| 输出 | q_rope_out | [nnz, num_q_heads, rope_dim] · float8_e4m3fn |
| 输出 | q_nope_out | [nnz, num_q_heads, no_rope_dim] · float8_e4m3fn |

<a id="fi-trace-single-decode-h32-kv8-d128"></a>

## single_decode_h32_kv8_d128

固定入口 `flashinfer.decode.single_decode_with_kv_cache`（FlashInfer 0cb2bc9b）。

```python
def single_decode_with_kv_cache(
    q, k, v, kv_layout='NHD', pos_encoding_mode='NONE', use_tensor_cores=False, q_scale=None,
    k_scale=None, v_scale=None, window_left=-1, logits_soft_cap=None, sm_scale=None,
    rope_scale=None, rope_theta=None, return_lse=False,
):
    ...
```

该工况记录 Single-request decode. Q has no batch dim ([num_qo_heads, head_dim]); K and V are contiguous ([kv_len, num_kv_heads, head_dim]). No paging, no plan().

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 num_qo_heads=32，num_kv_heads=8，head_dim=128，kv_len 可变（Length of the K/V context）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [num_qo_heads, head_dim] · bfloat16 |
| 输入 | k | [kv_len, num_kv_heads, head_dim] · bfloat16 · Key cache, shape varies with kv_layout (default NHD). |
| 输入 | v | [kv_len, num_kv_heads, head_dim] · bfloat16 · Value cache, shape varies with kv_layout (default NHD). |
| 输出 | output | [num_qo_heads, head_dim] · bfloat16 |

<a id="fi-trace-single-prefill-h32-kv8-d128"></a>

## single_prefill_h32_kv8_d128

固定入口 `flashinfer.prefill.single_prefill_with_kv_cache`（FlashInfer 0cb2bc9b）。

```python
def single_prefill_with_kv_cache(
    q, k, v, scale_q=None, scale_k=None, scale_v=None, o_dtype=None, custom_mask=None,
    packed_custom_mask=None, causal=False, kv_layout='NHD', pos_encoding_mode='NONE',
    use_fp16_qk_reduction=False, sm_scale=None, window_left=-1, logits_soft_cap=None,
    rope_scale=None, rope_theta=None, backend='auto', return_lse=False, kv_cache_sf=None,
    k_scale=None, v_scale=None,
):
    ...
```

该工况记录 Single-request prefill. Q is [qo_len, H, D]; K, V are contiguous [kv_len, Hkv, D]. No paging, no plan(). Optional causal mask and custom_mask.

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 num_qo_heads=32，num_kv_heads=8，head_dim=128，qo_len 可变（Length of the query sequence），kv_len 可变（Length of the K/V sequence）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [qo_len, num_qo_heads, head_dim] · bfloat16 |
| 输入 | k | [kv_len, num_kv_heads, head_dim] · bfloat16 |
| 输入 | v | [kv_len, num_kv_heads, head_dim] · bfloat16 |
| 输出 | output | [qo_len, num_qo_heads, head_dim] · bfloat16 |

<a id="fi-trace-xqa-batch-decode-h8-kv16-d128-ps2"></a>

## xqa_batch_decode_h8_kv16_d128_ps2

固定入口 `flashinfer.decode.xqa_batch_decode_with_kv_cache`（FlashInfer 0cb2bc9b）。

```python
def xqa_batch_decode_with_kv_cache(
    query, kv_cache, workspace_buffer, block_tables, seq_lens, max_seq_len, bmm1_scale=1.0,
    bmm2_scale=1.0, window_left=-1, out=None, sinks=None, kv_layout='NHD', enable_pdl=None,
    q_len_per_req=1, o_scale=1.0, mask=None, kv_cache_sf=None,
):
    ...
```

该工况记录 SM100+/SM120+ XQA paged decode wrapper (batch). Accepts both the 5-D interleaved [num_pages, kv_cache_dim, num_kv_heads, page_size, head_dim] tensor and a (k_cache, v_cache) tuple (NHD). Semantics match the regular XQA kernel but at the batch-wrapper API level (sglang/vllm's trtllm-gen XQA entry point).

声明返回 `Tensor`。

快照轴为 num_tokens 可变（Total query tokens across the batch），num_heads=8，num_kv_heads=16，head_dim=128，page_size=2，num_pages 可变，kv_cache_dim=2（1 for interleaved (K,V) single tensor; 2 for separate K/V halves），batch_size 可变，max_pages_per_seq 可变（Maximum number of pages per sequence (block_tables width)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | query | [num_tokens, num_heads, head_dim] · bfloat16 |
| 输入 | kv_cache | [num_pages, kv_cache_dim, num_kv_heads, page_size, head_dim] · bfloat16 · Paged KV cache (5-D HND or 2-tuple NHD). |
| 输入 | block_tables | [batch_size, max_pages_per_seq] · int32 |
| 输入 | seq_lens | [batch_size] · int32 |
| 输入 | max_seq_len | shape:null · int32 · 调用形参 int |
| 输入 | bmm1_scale | shape:null · float32 · 快照可省 · Scale applied after Q @ K^T. · float 或 FP32 设备张量，作为该次矩阵乘的全局乘数 |
| 输入 | bmm2_scale | shape:null · float32 · 快照可省 · Scale applied after softmax @ V. · float 或 FP32 设备张量，作为该次矩阵乘的全局乘数 |
| 输出 | output | [num_tokens, num_heads, head_dim] · bfloat16 |

<a id="fi-trace-xqa-mla-h1-ckv128-kpe1-ps64"></a>

## xqa_mla_h1_ckv128_kpe1_ps64

固定入口 `flashinfer.xqa.xqa_mla`（FlashInfer 0cb2bc9b）。写入调用者提供的 output，Python 返回 None。

```python
def xqa_mla(
    q, k_cache, v_cache, page_table, seq_lens, output, workspace_buffer, semaphores, page_size,
    q_scale=1.0, kv_scale=1.0, sm_count=None, enable_pdl=None,
):
    ...
```

声明返回 `None`。

快照轴为 batch_size 可变，beam_width 固定（未记值），num_heads_qo=1，head_dim_ckv=128，head_dim_qk 固定（未记值），num_kv_heads 固定（未记值），num_pages 可变，page_size=64，max_pages_per_seq 可变，workspace_size 可变，num_semaphores 可变。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [batch_size, beam_width, num_heads_qo, head_dim_qk] · float8_e4m3fn |
| 输入 | k_cache | [num_pages, page_size, num_kv_heads, head_dim_qk] · float8_e4m3fn |
| 输入 | v_cache | [num_pages, page_size, num_kv_heads, head_dim_qk] · float8_e4m3fn |
| 输入 | page_table | [batch_size, max_pages_per_seq] · int32 |
| 输入 | seq_lens | [batch_size, beam_width] · int32 |
| 输入 | output | [batch_size, beam_width, num_heads_qo, head_dim_ckv] · unknown |
| 输入 | workspace_buffer | [workspace_size] · uint8 |
| 输入 | semaphores | [num_semaphores] · uint32 |
| 输入 | page_size | shape:null · int32 · 调用形参 int |
| 输出 | output | [batch_size, beam_width, num_heads_qo, head_dim_ckv] · float8_e4m3fn |

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E50003-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。谓词中的变量沿用所列接口或特化的参数名。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

## 相关条目

[BF16/FP16 与逐 token/head FP8 FMHA 的可见输出](E50002-fmha-normalization-and-outputs.md) · [attention 后端选择和 split-KV 合并](E50008-attention-backends-and-split-kv.md) · [DSL 的 GDN 与 QSA 状态和稀疏地址](../cute-dsl/E70009-recurrent-and-sparse-operators.md)
