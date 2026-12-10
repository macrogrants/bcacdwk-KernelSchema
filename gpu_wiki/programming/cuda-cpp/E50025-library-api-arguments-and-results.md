# E50025　库操作的形状、容量与返回值

普通与 Llama 3.1 RoPE、logits/probs 采样、FP4/FP8 量化在下文按实际 FlashInfer 入口与样本形状列出。

调用设备库前把 shape、stride、capacity、累加型、输出及 workspace 参数落实到同一接口。workspace 查询得到的字节是给该 shape、dtype、算法和设备的预算；实际调用再检查 status。host reference 计算期望值，设备输出需在所属 stream 完成后读取。

适用条件为 CUDA C++，按公开 API 版本与真正调用点区分声明与执行。

<a id="contract"></a>

## 输入和验证

分组、batch 和 split-K 共享矩阵形式但有不同 offset/归约范围。把旧 C 与 D 分开存一次、再以 C/D 共享存储复试，使用事前备份可验证 epilogue 真正读写的对象。

<a id="fi-trace-gqa-ragged-h32-kv8-d128"></a>

## gqa_ragged_h32_kv8_d128

固定入口 `flashinfer.prefill.BatchPrefillWithRaggedKVCacheWrapper.run`（FlashInfer 0cb2bc9b）。先完成 plan 的索引与布局设置，再调用 wrapper.run。return_lse=False 返回注意力输出，为 True 时返回 (output, lse)。

```python
def run(
    q, k, v, *args, q_scale=None, k_scale=None, v_scale=None, o_scale=None, out=None, lse=None,
    return_lse=False, enable_pdl=None, kv_cache_sf=None,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 num_qo_heads=32，num_kv_heads=8，head_dim=128，len_indptr 可变（Length of indptr arrays (batch_size + 1)），total_q 可变（Total number of query tokens），total_kv 可变（Total key-value tokens across all sequences）。 约束为 `total_q == qo_indptr[-1].item()`、`total_kv == kv_indptr[-1].item()`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [total_q, num_qo_heads, head_dim] · bfloat16 |
| 输入 | k | [total_kv, num_kv_heads, head_dim] · bfloat16 |
| 输入 | v | [total_kv, num_kv_heads, head_dim] · bfloat16 |
| 输入 | qo_indptr | [len_indptr] · unknown · 快照可省 · Query offsets for each sequence. Set during plan(), not run(). |
| 输入 | kv_indptr | [len_indptr] · unknown · 快照可省 · Key-value offsets for each sequence. Set during plan(), not run(). |
| 输入 | sm_scale | shape:null · float32 · 快照可省 · Softmax scale. Default is (1/sqrt(head_dim)). Set during plan(), not run(). · plan 阶段的 float 缩放系数 |
| 输入 | return_lse | shape:null · int32 · 快照可省 · Bool: also return LSE. · 调用形参 bool |
| 输出 | output | [total_q, num_qo_heads, head_dim] · bfloat16 · Attention output tensor. |
| 输出 | lse | [total_q, num_qo_heads] · float32 · 快照可省 · The 2-based log-sum-exp of attention logits. |

<a id="fi-trace-llama31-rope-h32-kv8-d128"></a>

## llama31_rope_h32_kv8_d128

固定入口 `flashinfer.rope.apply_llama31_rope`（FlashInfer 0cb2bc9b）。用 indptr 划分 ragged 序列，再加该序列的 offsets。Llama 3.1 的频带过渡还取 low_freq_factor、high_freq_factor、old_context_len。返回旋转后的 Q、K 两个张量。

```python
def apply_llama31_rope(
    q, k, indptr, offsets, rotary_dim=None, interleave=False, rope_scale=8, rope_theta=500000.0,
    low_freq_factor=1, high_freq_factor=4, old_context_len=8192,
):
    ...
```

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 nnz 可变（Total number of tokens across the batch），batch_size 可变（Number of sequences in the batch），num_q_heads=32，num_k_heads=8，head_dim=128，batch_size_plus_1 可变（batch_size + 1）。 约束为 `batch_size_plus_1 == batch_size + 1`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输入 | k | [nnz, num_k_heads, head_dim] · bfloat16 |
| 输入 | indptr | [batch_size_plus_1] · int32 · Ragged batch indptr, shape (batch_size + 1). |
| 输入 | offsets | [batch_size] · int32 · Per-sequence starting position offset. |
| 输入 | rotary_dim | shape:null · int32 · 快照可省 · If None, uses head_dim. Rotate only the first `rotary_dim` dims. · 调用形参 Optional[int] |
| 输入 | interleave | shape:null · int32 · 快照可省 · Bool: interleaved (True) vs half-split (False) rotation. · 调用形参 bool |
| 输入 | rope_scale | shape:null · float32 · 快照可省 · Scale factor. · 调用形参 float |
| 输入 | rope_theta | shape:null · float32 · 快照可省 · Theta value. · 调用形参 float |
| 输入 | low_freq_factor | shape:null · float32 · 快照可省 · Llama 3.1 low-frequency scaling factor. · 调用形参 float |
| 输入 | high_freq_factor | shape:null · float32 · 快照可省 · Llama 3.1 high-frequency scaling factor. · 调用形参 float |
| 输入 | old_context_len | shape:null · int32 · 快照可省 · Original pretraining context length. · 调用形参 int |
| 输出 | q_rope | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输出 | k_rope | [nnz, num_k_heads, head_dim] · bfloat16 |

<a id="fi-trace-llama31-rope-inplace-h32-kv8-d128"></a>

## llama31_rope_inplace_h32_kv8_d128

固定入口 `flashinfer.rope.apply_llama31_rope_inplace`（FlashInfer 0cb2bc9b）。用 indptr 划分 ragged 序列，再加该序列的 offsets。Llama 3.1 的频带过渡还取 low_freq_factor、high_freq_factor、old_context_len。写回传入的 Q 与 K，Python 返回 None。

```python
def apply_llama31_rope_inplace(
    q, k, indptr, offsets, rotary_dim=None, interleave=False, rope_scale=8, rope_theta=500000.0,
    low_freq_factor=1, high_freq_factor=4, old_context_len=8192,
):
    ...
```

声明返回 `None`。

快照轴为 nnz 可变（Total number of tokens across the batch），batch_size 可变（Number of sequences in the batch），num_q_heads=32，num_k_heads=8，head_dim=128，batch_size_plus_1 可变（batch_size + 1）。 约束为 `batch_size_plus_1 == batch_size + 1`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输入 | k | [nnz, num_k_heads, head_dim] · bfloat16 |
| 输入 | indptr | [batch_size_plus_1] · int32 · Ragged batch indptr, shape (batch_size + 1). |
| 输入 | offsets | [batch_size] · int32 · Per-sequence starting position offset. |
| 输入 | rotary_dim | shape:null · int32 · 快照可省 · If None, uses head_dim. Rotate only the first `rotary_dim` dims. · 调用形参 Optional[int] |
| 输入 | interleave | shape:null · int32 · 快照可省 · Bool: interleaved (True) vs half-split (False) rotation. · 调用形参 bool |
| 输入 | rope_scale | shape:null · float32 · 快照可省 · Scale factor. · 调用形参 float |
| 输入 | rope_theta | shape:null · float32 · 快照可省 · Theta value. · 调用形参 float |
| 输入 | low_freq_factor | shape:null · float32 · 快照可省 · Llama 3.1 low-frequency scaling factor. · 调用形参 float |
| 输入 | high_freq_factor | shape:null · float32 · 快照可省 · Llama 3.1 high-frequency scaling factor. · 调用形参 float |
| 输入 | old_context_len | shape:null · int32 · 快照可省 · Original pretraining context length. · 调用形参 int |
| 输出 | q | [nnz, num_q_heads, head_dim] · bfloat16 · Updated q (in-place). |
| 输出 | k | [nnz, num_k_heads, head_dim] · bfloat16 · Updated k (in-place). |

<a id="fi-trace-rope-h32-kv8-d128"></a>

## rope_h32_kv8_d128

固定入口 `flashinfer.rope.apply_rope`（FlashInfer 0cb2bc9b）。用 indptr 划分 ragged 序列，再加该序列的 offsets。普通 RoPE 的旋转频率取 rope_scale 和 rope_theta。返回旋转后的 Q、K 两个张量。

```python
def apply_rope(q, k, indptr, offsets, rotary_dim=None, interleave=False, rope_scale=1, rope_theta=10000.0):
    ...
```

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 nnz 可变（Total number of tokens across the batch），batch_size 可变（Number of sequences in the batch），num_q_heads=32，num_k_heads=8，head_dim=128，batch_size_plus_1 可变（batch_size + 1）。 约束为 `batch_size_plus_1 == batch_size + 1`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输入 | k | [nnz, num_k_heads, head_dim] · bfloat16 |
| 输入 | indptr | [batch_size_plus_1] · int32 · Ragged batch indptr, shape (batch_size + 1). |
| 输入 | offsets | [batch_size] · int32 · Per-sequence starting position offset. |
| 输入 | rotary_dim | shape:null · int32 · 快照可省 · If None, uses head_dim. Rotate only the first `rotary_dim` dims. · 调用形参 Optional[int] |
| 输入 | interleave | shape:null · int32 · 快照可省 · Bool: interleaved (True) vs half-split (False) rotation. · 调用形参 bool |
| 输入 | rope_scale | shape:null · float32 · 快照可省 · Scale factor. · 调用形参 float |
| 输入 | rope_theta | shape:null · float32 · 快照可省 · Theta value. · 调用形参 float |
| 输出 | q_rope | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输出 | k_rope | [nnz, num_k_heads, head_dim] · bfloat16 |

<a id="fi-trace-rope-inplace-h32-kv8-d128"></a>

## rope_inplace_h32_kv8_d128

固定入口 `flashinfer.rope.apply_rope_inplace`（FlashInfer 0cb2bc9b）。用 indptr 划分 ragged 序列，再加该序列的 offsets。普通 RoPE 的旋转频率取 rope_scale 和 rope_theta。写回传入的 Q 与 K，Python 返回 None。

```python
def apply_rope_inplace(q, k, indptr, offsets, rotary_dim=None, interleave=False, rope_scale=1, rope_theta=10000.0):
    ...
```

声明返回 `None`。

快照轴为 nnz 可变（Total number of tokens across the batch），batch_size 可变（Number of sequences in the batch），num_q_heads=32，num_k_heads=8，head_dim=128，batch_size_plus_1 可变（batch_size + 1）。 约束为 `batch_size_plus_1 == batch_size + 1`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输入 | k | [nnz, num_k_heads, head_dim] · bfloat16 |
| 输入 | indptr | [batch_size_plus_1] · int32 · Ragged batch indptr, shape (batch_size + 1). |
| 输入 | offsets | [batch_size] · int32 · Per-sequence starting position offset. |
| 输入 | rotary_dim | shape:null · int32 · 快照可省 · If None, uses head_dim. Rotate only the first `rotary_dim` dims. · 调用形参 Optional[int] |
| 输入 | interleave | shape:null · int32 · 快照可省 · Bool: interleaved (True) vs half-split (False) rotation. · 调用形参 bool |
| 输入 | rope_scale | shape:null · float32 · 快照可省 · Scale factor. · 调用形参 float |
| 输入 | rope_theta | shape:null · float32 · 快照可省 · Theta value. · 调用形参 float |
| 输出 | q | [nnz, num_q_heads, head_dim] · bfloat16 · Updated q (in-place). |
| 输出 | k | [nnz, num_k_heads, head_dim] · bfloat16 · Updated k (in-place). |

<a id="fi-trace-llama31-rope-pos-ids-h32-kv8-d128"></a>

## llama31_rope_pos_ids_h32_kv8_d128

固定入口 `flashinfer.rope.apply_llama31_rope_pos_ids`（FlashInfer 0cb2bc9b）。传入每 token 的 pos_ids。Llama 3.1 的频带过渡还取 low_freq_factor、high_freq_factor、old_context_len。返回旋转后的 Q、K 两个张量。

```python
def apply_llama31_rope_pos_ids(
    q, k, pos_ids, rotary_dim=None, interleave=False, rope_scale=8, rope_theta=500000.0,
    low_freq_factor=1, high_freq_factor=4, old_context_len=8192,
):
    ...
```

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 nnz 可变（Total number of tokens across the batch），num_q_heads=32，num_k_heads=8，head_dim=128。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输入 | k | [nnz, num_k_heads, head_dim] · bfloat16 |
| 输入 | pos_ids | [nnz] · int32 · Per-token position index. |
| 输入 | rotary_dim | shape:null · int32 · 快照可省 · 调用形参 Optional[int] |
| 输入 | interleave | shape:null · int32 · 快照可省 · 调用形参 bool |
| 输入 | rope_scale | shape:null · float32 · 快照可省 · 调用形参 float |
| 输入 | rope_theta | shape:null · float32 · 快照可省 · 调用形参 float |
| 输入 | low_freq_factor | shape:null · float32 · 快照可省 · Llama 3.1 low-frequency scaling factor. · 调用形参 float |
| 输入 | high_freq_factor | shape:null · float32 · 快照可省 · Llama 3.1 high-frequency scaling factor. · 调用形参 float |
| 输入 | old_context_len | shape:null · int32 · 快照可省 · Original pretraining context length. · 调用形参 int |
| 输出 | q_rope | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输出 | k_rope | [nnz, num_k_heads, head_dim] · bfloat16 |

<a id="fi-trace-llama31-rope-pos-ids-inplace-h32-kv8-d128"></a>

## llama31_rope_pos_ids_inplace_h32_kv8_d128

固定入口 `flashinfer.rope.apply_llama31_rope_pos_ids_inplace`（FlashInfer 0cb2bc9b）。传入每 token 的 pos_ids。Llama 3.1 的频带过渡还取 low_freq_factor、high_freq_factor、old_context_len。写回传入的 Q 与 K，Python 返回 None。

```python
def apply_llama31_rope_pos_ids_inplace(
    q, k, pos_ids, rotary_dim=None, interleave=False, rope_scale=8, rope_theta=500000.0,
    low_freq_factor=1, high_freq_factor=4, old_context_len=8192,
):
    ...
```

声明返回 `None`。

快照轴为 nnz 可变（Total number of tokens across the batch），num_q_heads=32，num_k_heads=8，head_dim=128。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输入 | k | [nnz, num_k_heads, head_dim] · bfloat16 |
| 输入 | pos_ids | [nnz] · int32 · Per-token position index. |
| 输入 | rotary_dim | shape:null · int32 · 快照可省 · 调用形参 Optional[int] |
| 输入 | interleave | shape:null · int32 · 快照可省 · 调用形参 bool |
| 输入 | rope_scale | shape:null · float32 · 快照可省 · 调用形参 float |
| 输入 | rope_theta | shape:null · float32 · 快照可省 · 调用形参 float |
| 输入 | low_freq_factor | shape:null · float32 · 快照可省 · Llama 3.1 low-frequency scaling factor. · 调用形参 float |
| 输入 | high_freq_factor | shape:null · float32 · 快照可省 · Llama 3.1 high-frequency scaling factor. · 调用形参 float |
| 输入 | old_context_len | shape:null · int32 · 快照可省 · Original pretraining context length. · 调用形参 int |
| 输出 | q | [nnz, num_q_heads, head_dim] · bfloat16 · Updated q (in-place). |
| 输出 | k | [nnz, num_k_heads, head_dim] · bfloat16 · Updated k (in-place). |

<a id="fi-trace-rope-pos-ids-h32-kv8-d128"></a>

## rope_pos_ids_h32_kv8_d128

固定入口 `flashinfer.rope.apply_rope_pos_ids`（FlashInfer 0cb2bc9b）。传入每 token 的 pos_ids。普通 RoPE 的旋转频率取 rope_scale 和 rope_theta。返回旋转后的 Q、K 两个张量。

```python
def apply_rope_pos_ids(q, k, pos_ids, rotary_dim=None, interleave=False, rope_scale=1, rope_theta=10000.0):
    ...
```

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 nnz 可变（Total number of tokens across the batch），num_q_heads=32，num_k_heads=8，head_dim=128。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输入 | k | [nnz, num_k_heads, head_dim] · bfloat16 |
| 输入 | pos_ids | [nnz] · int32 · Per-token position index. |
| 输入 | rotary_dim | shape:null · int32 · 快照可省 · 调用形参 Optional[int] |
| 输入 | interleave | shape:null · int32 · 快照可省 · 调用形参 bool |
| 输入 | rope_scale | shape:null · float32 · 快照可省 · 调用形参 float |
| 输入 | rope_theta | shape:null · float32 · 快照可省 · 调用形参 float |
| 输出 | q_rope | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输出 | k_rope | [nnz, num_k_heads, head_dim] · bfloat16 |

<a id="fi-trace-rope-pos-ids-inplace-h32-kv8-d128"></a>

## rope_pos_ids_inplace_h32_kv8_d128

固定入口 `flashinfer.rope.apply_rope_pos_ids_inplace`（FlashInfer 0cb2bc9b）。传入每 token 的 pos_ids。普通 RoPE 的旋转频率取 rope_scale 和 rope_theta。写回传入的 Q 与 K，Python 返回 None。

```python
def apply_rope_pos_ids_inplace(q, k, pos_ids, rotary_dim=None, interleave=False, rope_scale=1, rope_theta=10000.0):
    ...
```

声明返回 `None`。

快照轴为 nnz 可变（Total number of tokens across the batch），num_q_heads=32，num_k_heads=8，head_dim=128。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [nnz, num_q_heads, head_dim] · bfloat16 |
| 输入 | k | [nnz, num_k_heads, head_dim] · bfloat16 |
| 输入 | pos_ids | [nnz] · int32 · Per-token position index. |
| 输入 | rotary_dim | shape:null · int32 · 快照可省 · 调用形参 Optional[int] |
| 输入 | interleave | shape:null · int32 · 快照可省 · 调用形参 bool |
| 输入 | rope_scale | shape:null · float32 · 快照可省 · 调用形参 float |
| 输入 | rope_theta | shape:null · float32 · 快照可省 · 调用形参 float |
| 输出 | q | [nnz, num_q_heads, head_dim] · bfloat16 · Updated q (in-place). |
| 输出 | k | [nnz, num_k_heads, head_dim] · bfloat16 · Updated k (in-place). |

<a id="fi-trace-rope-cos-sin-cache-d128"></a>

## rope_cos_sin_cache_d128

固定入口 `flashinfer.rope.apply_rope_with_cos_sin_cache`（FlashInfer 0cb2bc9b）。positions 选取 cos/sin 缓存行，head_size 将展平的 Q/K 按头拆开。返回旋转后的 Q、K 两个张量。

```python
def apply_rope_with_cos_sin_cache(positions, query, key, head_size, cos_sin_cache, is_neox=True):
    ...
```

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 nnz 可变（Total number of tokens across the batch），num_q_heads_x_head_size=4096（num_q_heads * head_size (flattened query dimension)），num_k_heads_x_head_size=1024（num_k_heads * head_size (flattened key dimension)），head_size=128，max_seq_len 可变（cos_sin_cache length (max supported position)），rotary_dim=128（Rotary dimension (cos+sin concatenated along last axis)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | positions | [nnz] · int32 · Per-token position index. |
| 输入 | query | [nnz, num_q_heads_x_head_size] · bfloat16 · Flattened query tensor (nnz, num_q_heads * head_size). |
| 输入 | key | [nnz, num_k_heads_x_head_size] · bfloat16 · Flattened key tensor (nnz, num_k_heads * head_size). |
| 输入 | head_size | shape:null · int32 · Head dimension. · 调用形参 int |
| 输入 | cos_sin_cache | [max_seq_len, rotary_dim] · float32 · Precomputed cos+sin cache; cos first half, sin second half. |
| 输入 | is_neox | shape:null · int32 · 快照可省 · Bool: Neox (True) vs interleaved (False). · 调用形参 bool |
| 输出 | query_out | [nnz, num_q_heads_x_head_size] · bfloat16 |
| 输出 | key_out | [nnz, num_k_heads_x_head_size] · bfloat16 |

<a id="fi-trace-rope-cos-sin-cache-inplace-d128"></a>

## rope_cos_sin_cache_inplace_d128

固定入口 `flashinfer.rope.apply_rope_with_cos_sin_cache_inplace`（FlashInfer 0cb2bc9b）。positions 选取 cos/sin 缓存行，head_size 将展平的 Q/K 按头拆开。写回传入的 Q 与 K，Python 返回 None。

```python
def apply_rope_with_cos_sin_cache_inplace(positions, query, key, head_size, cos_sin_cache, is_neox=True):
    ...
```

声明返回 `None`。

快照轴为 nnz 可变（Total number of tokens across the batch），num_q_heads_x_head_size=4096（num_q_heads * head_size (flattened query dimension)），num_k_heads_x_head_size=1024（num_k_heads * head_size (flattened key dimension)），head_size=128，max_seq_len 可变（cos_sin_cache length (max supported position)），rotary_dim=128（Rotary dimension (cos+sin concatenated along last axis)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | positions | [nnz] · int32 · Per-token position index. |
| 输入 | query | [nnz, num_q_heads_x_head_size] · bfloat16 · Flattened query tensor (nnz, num_q_heads * head_size). |
| 输入 | key | [nnz, num_k_heads_x_head_size] · bfloat16 · Flattened key tensor (nnz, num_k_heads * head_size). |
| 输入 | head_size | shape:null · int32 · Head dimension. · 调用形参 int |
| 输入 | cos_sin_cache | [max_seq_len, rotary_dim] · float32 · Precomputed cos+sin cache; cos first half, sin second half. |
| 输入 | is_neox | shape:null · int32 · 快照可省 · Bool: Neox (True) vs interleaved (False). · 调用形参 bool |
| 输出 | query | [nnz, num_q_heads_x_head_size] · bfloat16 · Updated query (in-place). |
| 输出 | key | [nnz, num_k_heads_x_head_size] · bfloat16 · Updated key (in-place). |

<a id="fi-trace-rope-quantize-fp8-h128-kv64-rope64"></a>

## rope_quantize_fp8_h128_kv64_rope64

固定入口 `flashinfer.rope.rope_quantize_fp8`（FlashInfer 0cb2bc9b）。

```python
def rope_quantize_fp8(
    q_rope, k_rope, q_nope, k_nope, cos_sin_cache, pos_ids, is_neox=True, quantize_dtype=None,
    quant_scale_q=1.0, quant_scale_kv=1.0, q_rope_out=None, k_rope_out=None, q_nope_out=None,
    k_nope_out=None, enable_pdl=False,
):
    ...
```

该工况记录 Fused RoPE + per-tensor FP8 quantize. Applies rotary embedding to the rotary half of Q/K and emits FP8 (e4m3 by default) Q/K for both rotary and non-rotary branches for the GQA/MHA layout.

声明返回 `Tuple[Tensor, Tensor, Tensor, Tensor]`。

快照轴为 nnz 可变（Total number of tokens across the batch），num_q_heads=128，num_k_heads=64（Number of K/V heads for the GQA/MHA path），rope_dim=64（Rotary dimension），no_rope_dim 可变（Non-rotary dimension (can be 0 if no nope branch)），max_seq_len 可变（cos_sin_cache length），rotary_dim=64。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q_rope | [nnz, num_q_heads, rope_dim] · bfloat16 · Query rotary part (fp16/bf16). |
| 输入 | k_rope | [nnz, num_k_heads, rope_dim] · bfloat16 · Key rotary part. |
| 输入 | q_nope | [nnz, num_q_heads, no_rope_dim] · bfloat16 · 快照可省 · Query non-rotary part; None allowed. |
| 输入 | k_nope | [nnz, num_k_heads, no_rope_dim] · bfloat16 · 快照可省 · Key non-rotary part; None allowed. |
| 输入 | cos_sin_cache | [max_seq_len, rotary_dim] · float32 · Cos concatenated with sin along the last axis. |
| 输入 | pos_ids | [nnz] · int32 |
| 输入 | is_neox | shape:null · int32 · 快照可省 · Bool: Neox half-split (True) vs interleaved (False). · 调用形参 bool |
| 输入 | quant_scale_q | shape:null · float32 · 快照可省 · 调用形参 float |
| 输入 | quant_scale_kv | shape:null · float32 · 快照可省 · 调用形参 float |
| 输出 | q_rope_out | [nnz, num_q_heads, rope_dim] · float8_e4m3fn |
| 输出 | k_rope_out | [nnz, num_k_heads, rope_dim] · float8_e4m3fn |
| 输出 | q_nope_out | [nnz, num_q_heads, no_rope_dim] · float8_e4m3fn |
| 输出 | k_nope_out | [nnz, num_k_heads, no_rope_dim] · float8_e4m3fn |

<a id="fi-trace-rope-quantize-fp8-h8-kv2-rope64"></a>

## rope_quantize_fp8_h8_kv2_rope64

固定入口 `flashinfer.rope.rope_quantize_fp8`（FlashInfer 0cb2bc9b）。

```python
def rope_quantize_fp8(
    q_rope, k_rope, q_nope, k_nope, cos_sin_cache, pos_ids, is_neox=True, quantize_dtype=None,
    quant_scale_q=1.0, quant_scale_kv=1.0, q_rope_out=None, k_rope_out=None, q_nope_out=None,
    k_nope_out=None, enable_pdl=False,
):
    ...
```

该工况记录 Fused RoPE + per-tensor FP8 quantize. Applies rotary embedding to the rotary half of Q/K and emits FP8 (e4m3 by default) Q/K for both rotary and non-rotary branches for the GQA/MHA layout.

声明返回 `Tuple[Tensor, Tensor, Tensor, Tensor]`。

快照轴为 nnz 可变（Total number of tokens across the batch），num_q_heads=8，num_k_heads=2（Number of K/V heads for the GQA/MHA path），rope_dim=64（Rotary dimension），no_rope_dim 可变（Non-rotary dimension (can be 0 if no nope branch)），max_seq_len 可变（cos_sin_cache length），rotary_dim=64。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q_rope | [nnz, num_q_heads, rope_dim] · bfloat16 · Query rotary part (fp16/bf16). |
| 输入 | k_rope | [nnz, num_k_heads, rope_dim] · bfloat16 · Key rotary part. |
| 输入 | q_nope | [nnz, num_q_heads, no_rope_dim] · bfloat16 · 快照可省 · Query non-rotary part; None allowed. |
| 输入 | k_nope | [nnz, num_k_heads, no_rope_dim] · bfloat16 · 快照可省 · Key non-rotary part; None allowed. |
| 输入 | cos_sin_cache | [max_seq_len, rotary_dim] · float32 · Cos concatenated with sin along the last axis. |
| 输入 | pos_ids | [nnz] · int32 |
| 输入 | is_neox | shape:null · int32 · 快照可省 · Bool: Neox half-split (True) vs interleaved (False). · 调用形参 bool |
| 输入 | quant_scale_q | shape:null · float32 · 快照可省 · 调用形参 float |
| 输入 | quant_scale_kv | shape:null · float32 · 快照可省 · 调用形参 float |
| 输出 | q_rope_out | [nnz, num_q_heads, rope_dim] · float8_e4m3fn |
| 输出 | k_rope_out | [nnz, num_k_heads, rope_dim] · float8_e4m3fn |
| 输出 | q_nope_out | [nnz, num_q_heads, no_rope_dim] · float8_e4m3fn |
| 输出 | k_nope_out | [nnz, num_k_heads, no_rope_dim] · float8_e4m3fn |

<a id="fi-trace-xqa-h1-kv16-d8-ps2"></a>

## xqa_h1_kv16_d8_ps2

固定入口 `flashinfer.xqa.xqa`（FlashInfer 0cb2bc9b）。写入调用者提供的 output，Python 返回 None。

```python
def xqa(
    q, k_cache, v_cache, page_table, seq_lens, output, workspace_buffer, semaphores, num_kv_heads,
    page_size, sinks=None, q_scale=1.0, kv_scale=1.0, sliding_win_size=0, kv_layout='NHD',
    sm_count=None, enable_pdl=None, rcp_out_scale=1.0, q_seq_len=1, mask=None, *, k_sf_cache=None,
    v_sf_cache=None,
):
    ...
```

声明返回 `None`。

快照轴为 batch_size 可变，beam_width=1，num_heads_qo=1，num_kv_heads=16，head_dim=8，num_pages 可变，page_size=2，max_pages_per_seq 可变，workspace_size 可变，num_semaphores 可变。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [batch_size, beam_width, num_heads_qo, head_dim] · bfloat16 |
| 输入 | k_cache | [num_pages, page_size, num_kv_heads, head_dim] · bfloat16 |
| 输入 | v_cache | [num_pages, page_size, num_kv_heads, head_dim] · bfloat16 |
| 输入 | page_table | [batch_size, max_pages_per_seq] · int32 |
| 输入 | seq_lens | [batch_size, beam_width] · uint32 |
| 输入 | output | [batch_size, beam_width, num_heads_qo, head_dim] · bfloat16 |
| 输入 | workspace_buffer | [workspace_size] · uint8 |
| 输入 | semaphores | [num_semaphores] · uint32 |
| 输入 | num_kv_heads | shape:null · int32 · 调用形参 int |
| 输入 | page_size | shape:null · int32 · 调用形参 int |
| 输出 | output | [batch_size, beam_width, num_heads_qo, head_dim] · bfloat16 |

<a id="fi-trace-fp4-quantize-k4096"></a>

## fp4_quantize_k4096

固定入口 `flashinfer.quantization.fp4_quantization.fp4_quantize`（FlashInfer 0cb2bc9b）。

```python
def fp4_quantize(
    input, global_scale=None, sf_vec_size=16, sf_use_ue8m0=False, is_sf_swizzled_layout=True,
    is_sf_8x4_layout=False, is_global_scale_inversed=False, enable_pdl=None, backend='cuda',
):
    ...
```

该工况记录 Generic FP4 quantization: bf16/fp16 input → packed FP4 e2m1fn + block scales.

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 M 可变（Number of rows），K=4096（Number of input columns），K_packed 可变（Packed column dimension (K/2 for FP4, two values per uint8)），num_scale_elems 可变（Total number of scale factor elements (layout-dependent)），one 可变（Placeholder for shape [1] scalar tensors）。 约束为 `K_packed == K // 2`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | input | [M, K] · bfloat16 · Input tensor, fp16/bf16/fp8_e4m3fn. |
| 输入 | global_scale | [one] · float32 · 快照可省 · Optional per-tensor global scale (shape [1]). |
| 输入 | sf_vec_size | shape:null · int32 · 快照可省 · Scale-factor vector size (16 for NVFP4, 32 for MXFP4). · 调用形参 int |
| 输出 | quantized | [M, K_packed] · uint8 · Packed FP4 output (two e2m1fn values per byte). |
| 输出 | scales | [num_scale_elems] · uint8 · Block scale factors packed as uint8 bytes (layout-dependent shape). |

<a id="fi-trace-mxfp4-quantize-k4096"></a>

## mxfp4_quantize_k4096

固定入口 `flashinfer.quantization.fp4_quantization.mxfp4_quantize`（FlashInfer 0cb2bc9b）。

```python
def mxfp4_quantize(a, backend='cuda', enable_pdl=None):
    ...
```

该工况记录 MXFP4 quantization (sf_vec_size=32, UE8M0 scales). No global scale.

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 M 可变（Number of rows），K=4096（Number of input columns），K_packed 可变（Packed column dimension (K/2 for FP4, two values per uint8)），num_scale_elems 可变（Total number of scale factor elements (layout-dependent)），one 可变（Placeholder for shape [1] scalar tensors）。 约束为 `K_packed == K // 2`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | a | [M, K] · bfloat16 · Input tensor, fp16/bf16. |
| 输出 | quantized | [M, K_packed] · uint8 · Packed FP4 output. |
| 输出 | scales | [num_scale_elems] · uint8 · UE8M0 block scale factors (1 byte per 32-element block). |

<a id="fi-trace-nvfp4-quantize-k4096"></a>

## nvfp4_quantize_k4096

固定入口 `flashinfer.quantization.fp4_quantization.nvfp4_quantize`（FlashInfer 0cb2bc9b）。默认返回 (a_fp4, a_sf)。开启 per_token_activation 时还返回 per_token_scale。

```python
def nvfp4_quantize(
    a, a_global_sf, sfLayout=SfLayout.layout_128x4, do_shuffle=False, sf_vec_size=16,
    enable_pdl=None, backend='cuda', per_token_activation=False, expanded_idx_to_permuted_idx=None,
):
    ...
```

快照轴为 M 可变（Number of rows），K=4096（Number of input columns），K_packed 可变（Packed column dimension (K/2 for FP4, two values per uint8)），num_scale_elems 可变（Total number of scale factor elements (layout-dependent)），one 可变（Placeholder for shape [1] scalar tensors）。 约束为 `K_packed == K // 2`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | a | [M, K] · bfloat16 · Input tensor, fp16/bf16/fp8_e4m3fn. |
| 输入 | a_global_sf | [one] · float32 · Global scale factor, shape [1]. |
| 输入 | sf_vec_size | shape:null · int32 · 快照可省 · Scale-factor vector size (fixed at 16 for NVFP4). · 此快照未记录 shape |
| 输出 | quantized | [M, K_packed] · uint8 · Packed FP4 output. |
| 输出 | scales | [num_scale_elems] · uint8 · Block scale factors packed as uint8 bytes (layout-dependent shape). |

<a id="fi-trace-fp4-quantize-k7168"></a>

## fp4_quantize_k7168

固定入口 `flashinfer.quantization.fp4_quantization.fp4_quantize`（FlashInfer 0cb2bc9b）。

```python
def fp4_quantize(
    input, global_scale=None, sf_vec_size=16, sf_use_ue8m0=False, is_sf_swizzled_layout=True,
    is_sf_8x4_layout=False, is_global_scale_inversed=False, enable_pdl=None, backend='cuda',
):
    ...
```

该工况记录 Generic FP4 quantization: bf16/fp16 input → packed FP4 e2m1fn + block scales.

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 M 可变（Number of rows），K=7168（Number of input columns），K_packed 可变（Packed column dimension (K/2 for FP4, two values per uint8)），num_scale_elems 可变（Total number of scale factor elements (layout-dependent)），one 可变（Placeholder for shape [1] scalar tensors）。 约束为 `K_packed == K // 2`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | input | [M, K] · bfloat16 · Input tensor, fp16/bf16/fp8_e4m3fn. |
| 输入 | global_scale | [one] · float32 · 快照可省 · Optional per-tensor global scale (shape [1]). |
| 输入 | sf_vec_size | shape:null · int32 · 快照可省 · Scale-factor vector size (16 for NVFP4, 32 for MXFP4). · 调用形参 int |
| 输出 | quantized | [M, K_packed] · uint8 · Packed FP4 output (two e2m1fn values per byte). |
| 输出 | scales | [num_scale_elems] · uint8 · Block scale factors packed as uint8 bytes (layout-dependent shape). |

<a id="fi-trace-mxfp8-quantize-k4096"></a>

## mxfp8_quantize_k4096

固定入口 `flashinfer.quantization.fp8_quantization.mxfp8_quantize`（FlashInfer 0cb2bc9b）。

```python
def mxfp8_quantize(input, is_sf_swizzled_layout=True, alignment=32, enable_pdl=None, backend='cuda', sf_swizzle_layout=None):
    ...
```

该工况记录 MXFP8 quantization (block size 32, UE8M0 scales). Output is fp8_e4m3fn.

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 M 可变（Number of rows），K=4096（Number of input columns），num_scale_elems 可变（Total number of scale factor elements (layout-dependent)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | input | [M, K] · bfloat16 · Input tensor, fp16/bf16. |
| 输出 | quantized | [M, K] · float8_e4m3fn · MXFP8 quantized output. |
| 输出 | scales | [num_scale_elems] · uint8 · UE8M0 block scale factors (1 byte per 32-element block). |

<a id="fi-trace-chain-speculative-sampling-v32000"></a>

## chain_speculative_sampling_v32000

固定入口 `flashinfer.sampling.chain_speculative_sampling`（FlashInfer 0cb2bc9b）。

```python
def chain_speculative_sampling(
    draft_probs, draft_token_ids, target_probs, maybe_output_accepted_token_num=None,
    maybe_output_emitted_draft_token_num=None, deterministic=True, generator=None, seed=None,
    offset=None,
):
    ...
```

该工况记录 Chain speculative sampling: accept/reject draft tokens against target distribution and emit the accepted prefix + one sampled final token.

声明返回 `Tensor`。

快照轴为 batch_size 可变，num_speculative 可变（Draft tokens per step），num_speculative_plus_1 可变（num_speculative + 1 (target/output axis)），vocab_size=32000。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | draft_probs | [batch_size, num_speculative, vocab_size] · float32 |
| 输入 | draft_token_ids | [batch_size, num_speculative] · int32 |
| 输入 | target_probs | [batch_size, num_speculative_plus_1, vocab_size] · float32 |
| 输出 | accepted_token_ids | [batch_size, num_speculative_plus_1] · int32 |

<a id="fi-trace-min-p-sampling-v32000"></a>

## min_p_sampling_v32000

固定入口 `flashinfer.sampling.min_p_sampling_from_probs`（FlashInfer 0cb2bc9b）。未给 indices 时返回样本 ID 为 int32，给出 int32/int64 的 indices 时输出沿用其 dtype。return_valid=True 另返回 bool 有效标志。

```python
def min_p_sampling_from_probs(
    probs, min_p, indices=None, deterministic=True, generator=None, check_nan=False, seed=None,
    offset=None, return_valid=False,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变，vocab_size=32000，num_indices 可变（Length of optional indices tensor）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 |
| 输入 | min_p | shape:null · float32 · Min-p threshold (scalar or per-row tensor). · 共享 float，张量转 float32，也可传 (batch_size,) 逐行阈值 |
| 输入 | indices | [num_indices] · unknown · 快照可省 |
| 输出 | samples | [batch_size] · int32 |

<a id="fi-trace-sampling-from-logits-v32000"></a>

## sampling_from_logits_v32000

固定入口 `flashinfer.sampling.sampling_from_logits`（FlashInfer 0cb2bc9b）。未给 indices 时返回样本 ID 为 int32，给出 int32/int64 的 indices 时输出沿用其 dtype。

```python
def sampling_from_logits(logits, indices=None, deterministic=True, generator=None, check_nan=False, seed=None, offset=None):
    ...
```

声明返回 `Tensor`。

快照轴为 batch_size 可变，vocab_size=32000，num_indices 可变（Length of optional indices tensor）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | logits | [batch_size, vocab_size] · float32 |
| 输入 | indices | [num_indices] · unknown · 快照可省 |
| 输出 | samples | [batch_size] · int32 |

<a id="fi-trace-sampling-from-probs-v32000"></a>

## sampling_from_probs_v32000

固定入口 `flashinfer.sampling.sampling_from_probs`（FlashInfer 0cb2bc9b）。未给 indices 时返回样本 ID 为 int32，给出 int32/int64 的 indices 时输出沿用其 dtype。return_valid=True 另返回 bool 有效标志。

```python
def sampling_from_probs(probs, indices=None, deterministic=True, generator=None, check_nan=False, seed=None, offset=None, return_valid=False):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变，vocab_size=32000，num_indices 可变（Length of optional indices tensor）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 |
| 输入 | indices | [num_indices] · unknown · 快照可省 |
| 输出 | samples | [batch_size] · int32 |

<a id="fi-trace-top-k-top-p-sampling-from-logits-v32000"></a>

## top_k_top_p_sampling_from_logits_v32000

固定入口 `flashinfer.sampling.top_k_top_p_sampling_from_logits`（FlashInfer 0cb2bc9b）。filter_apply_order 默认为 top_k_first，先按 K 过滤再做 nucleus 采样，joint 使用联合过滤。未给 indices 时返回样本 ID 为 int32，给出 int32/int64 的 indices 时输出沿用其 dtype。

```python
def top_k_top_p_sampling_from_logits(
    logits, top_k, top_p, indices=None, filter_apply_order='top_k_first', deterministic=True,
    generator=None, check_nan=False, seed=None, offset=None,
):
    ...
```

声明返回 `Tensor`。

快照轴为 batch_size 可变，vocab_size=32000，num_indices 可变（Length of optional indices tensor）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | logits | [batch_size, vocab_size] · float32 |
| 输入 | top_k | shape:null · int32 · 共享 int，张量转 int32，也可传 (batch_size,) 逐行阈值 |
| 输入 | top_p | shape:null · float32 · 共享 float，张量转 float32，也可传 (batch_size,) 逐行阈值 |
| 输入 | indices | [num_indices] · unknown · 快照可省 |
| 输出 | samples | [batch_size] · int32 |

<a id="fi-trace-top-k-mask-logits-v32000"></a>

## top_k_mask_logits_v32000

固定入口 `flashinfer.sampling.top_k_mask_logits`（FlashInfer 0cb2bc9b）。

```python
def top_k_mask_logits(logits, top_k):
    ...
```

该工况记录 Mask out-of-top-k logits to -inf.

声明返回 `Tensor`。

快照轴为 batch_size 可变，vocab_size=32000。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | logits | [batch_size, vocab_size] · float32 |
| 输入 | top_k | shape:null · int32 · 共享 int，张量转 int32，也可传 (batch_size,) 逐行阈值 |
| 输出 | masked_logits | [batch_size, vocab_size] · float32 |

<a id="fi-trace-top-k-renorm-probs-v128256"></a>

## top_k_renorm_probs_v128256

固定入口 `flashinfer.sampling.top_k_renorm_probs`（FlashInfer 0cb2bc9b）。

```python
def top_k_renorm_probs(probs, top_k):
    ...
```

该工况记录 Renormalise probabilities by top-k thresholding.

声明返回 `Tensor`。

快照轴为 batch_size 可变，vocab_size=128256。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 |
| 输入 | top_k | shape:null · int32 · 共享 int，张量转 int32，也可传 (batch_size,) 逐行阈值 |
| 输出 | renormalized | [batch_size, vocab_size] · float32 |

<a id="fi-trace-top-k-renorm-probs-v151936"></a>

## top_k_renorm_probs_v151936

固定入口 `flashinfer.sampling.top_k_renorm_probs`（FlashInfer 0cb2bc9b）。

```python
def top_k_renorm_probs(probs, top_k):
    ...
```

该工况记录 Renormalise probabilities by top-k thresholding.

声明返回 `Tensor`。

快照轴为 batch_size 可变，vocab_size=151936。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 |
| 输入 | top_k | shape:null · int32 · 共享 int，张量转 int32，也可传 (batch_size,) 逐行阈值 |
| 输出 | renormalized | [batch_size, vocab_size] · float32 |

<a id="fi-trace-top-k-renorm-probs-v32000"></a>

## top_k_renorm_probs_v32000

固定入口 `flashinfer.sampling.top_k_renorm_probs`（FlashInfer 0cb2bc9b）。

```python
def top_k_renorm_probs(probs, top_k):
    ...
```

该工况记录 Renormalise probabilities by top-k thresholding.

声明返回 `Tensor`。

快照轴为 batch_size 可变，vocab_size=32000。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 |
| 输入 | top_k | shape:null · int32 · 共享 int，张量转 int32，也可传 (batch_size,) 逐行阈值 |
| 输出 | renormalized | [batch_size, vocab_size] · float32 |

<a id="fi-trace-top-k-sampling-v128256"></a>

## top_k_sampling_v128256

固定入口 `flashinfer.sampling.top_k_sampling_from_probs`（FlashInfer 0cb2bc9b）。未给 indices 时返回样本 ID 为 int32，给出 int32/int64 的 indices 时输出沿用其 dtype。return_valid=True 另返回 bool 有效标志。

```python
def top_k_sampling_from_probs(
    probs, top_k, indices=None, deterministic=True, generator=None, check_nan=False, seed=None,
    offset=None, return_valid=False,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变（Number of sequences to sample from），vocab_size=128256（Vocabulary size）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 · Probability distributions (after softmax) |
| 输入 | top_k | [batch_size] · int32 · Number of top tokens to consider for sampling per sequence · 共享 int，张量转 int32，也可传 (batch_size,) 逐行阈值 |
| 输出 | samples | [batch_size] · int64 · Sampled token indices |

<a id="fi-trace-top-k-top-p-sampling-v128256"></a>

## top_k_top_p_sampling_v128256

固定入口 `flashinfer.sampling.top_k_top_p_sampling_from_probs`（FlashInfer 0cb2bc9b）。filter_apply_order 默认为 top_k_first，先按 K 过滤再做 nucleus 采样，joint 使用联合过滤。未给 indices 时返回样本 ID 为 int32，给出 int32/int64 的 indices 时输出沿用其 dtype。return_valid=True 另返回 bool 有效标志。

```python
def top_k_top_p_sampling_from_probs(
    probs, top_k, top_p, indices=None, filter_apply_order='top_k_first', deterministic=True,
    generator=None, check_nan=False, seed=None, offset=None, return_valid=False,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变（Number of sequences to sample from），vocab_size=128256（Vocabulary size）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 · Probability distributions (after softmax) |
| 输入 | top_k | [batch_size] · int32 · Number of top tokens to consider for sampling per sequence · 共享 int，张量转 int32，也可传 (batch_size,) 逐行阈值 |
| 输入 | top_p | [batch_size] · float32 · Cumulative probability threshold for nucleus sampling per sequence · 共享 float，张量转 float32，也可传 (batch_size,) 逐行阈值 |
| 输出 | samples | [batch_size] · int64 · Sampled token indices |

<a id="fi-trace-top-p-sampling-v128256"></a>

## top_p_sampling_v128256

固定入口 `flashinfer.sampling.top_p_sampling_from_probs`（FlashInfer 0cb2bc9b）。未给 indices 时返回样本 ID 为 int32，给出 int32/int64 的 indices 时输出沿用其 dtype。return_valid=True 另返回 bool 有效标志。

```python
def top_p_sampling_from_probs(
    probs, top_p, indices=None, deterministic=True, generator=None, check_nan=False, seed=None,
    offset=None, return_valid=False,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变（Number of sequences to sample from），vocab_size=128256（Vocabulary size）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 · Probability distributions (after softmax) |
| 输入 | top_p | [batch_size] · float32 · Cumulative probability threshold for nucleus sampling per sequence · 共享 float，张量转 float32，也可传 (batch_size,) 逐行阈值 |
| 输出 | samples | [batch_size] · int64 · Sampled token indices |

<a id="fi-trace-top-k-top-p-sampling-v151936"></a>

## top_k_top_p_sampling_v151936

固定入口 `flashinfer.sampling.top_k_top_p_sampling_from_probs`（FlashInfer 0cb2bc9b）。filter_apply_order 默认为 top_k_first，先按 K 过滤再做 nucleus 采样，joint 使用联合过滤。未给 indices 时返回样本 ID 为 int32，给出 int32/int64 的 indices 时输出沿用其 dtype。return_valid=True 另返回 bool 有效标志。

```python
def top_k_top_p_sampling_from_probs(
    probs, top_k, top_p, indices=None, filter_apply_order='top_k_first', deterministic=True,
    generator=None, check_nan=False, seed=None, offset=None, return_valid=False,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变（Number of sequences to sample from），vocab_size=151936（Vocabulary size）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 · Probability distributions (after softmax) |
| 输入 | top_k | [batch_size] · int32 · Number of top tokens to consider for sampling per sequence · 共享 int，张量转 int32，也可传 (batch_size,) 逐行阈值 |
| 输入 | top_p | [batch_size] · float32 · Cumulative probability threshold for nucleus sampling per sequence · 共享 float，张量转 float32，也可传 (batch_size,) 逐行阈值 |
| 输出 | samples | [batch_size] · int64 · Sampled token indices |

<a id="fi-trace-top-p-sampling-v151936"></a>

## top_p_sampling_v151936

固定入口 `flashinfer.sampling.top_p_sampling_from_probs`（FlashInfer 0cb2bc9b）。未给 indices 时返回样本 ID 为 int32，给出 int32/int64 的 indices 时输出沿用其 dtype。return_valid=True 另返回 bool 有效标志。

```python
def top_p_sampling_from_probs(
    probs, top_p, indices=None, deterministic=True, generator=None, check_nan=False, seed=None,
    offset=None, return_valid=False,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变（Number of sequences to sample from），vocab_size=151936（Vocabulary size）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 · Probability distributions (after softmax) |
| 输入 | top_p | [batch_size] · float32 · Cumulative probability threshold for nucleus sampling per sequence · 共享 float，张量转 float32，也可传 (batch_size,) 逐行阈值 |
| 输出 | samples | [batch_size] · int64 · Sampled token indices |

<a id="fi-trace-top-p-renorm-probs-v32000"></a>

## top_p_renorm_probs_v32000

固定入口 `flashinfer.sampling.top_p_renorm_probs`（FlashInfer 0cb2bc9b）。

```python
def top_p_renorm_probs(probs, top_p, is_deterministic=False):
    ...
```

该工况记录 Renormalise probabilities by top-p thresholding.

声明返回 `Tensor`。

快照轴为 batch_size 可变，vocab_size=32000。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 |
| 输入 | top_p | shape:null · float32 · 共享 float，张量转 float32，也可传 (batch_size,) 逐行阈值 |
| 输出 | renormalized | [batch_size, vocab_size] · float32 |

<a id="fi-trace-top-p-sampling-v32000"></a>

## top_p_sampling_v32000

固定入口 `flashinfer.sampling.top_p_sampling_from_probs`（FlashInfer 0cb2bc9b）。未给 indices 时返回样本 ID 为 int32，给出 int32/int64 的 indices 时输出沿用其 dtype。return_valid=True 另返回 bool 有效标志。

```python
def top_p_sampling_from_probs(
    probs, top_p, indices=None, deterministic=True, generator=None, check_nan=False, seed=None,
    offset=None, return_valid=False,
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 batch_size 可变（Number of sequences to sample from），vocab_size=32000（Vocabulary size）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | probs | [batch_size, vocab_size] · float32 · Probability distributions (after softmax) |
| 输入 | top_p | [batch_size] · unknown · Cumulative probability threshold for nucleus sampling per sequence · 共享 float，张量转 float32，也可传 (batch_size,) 逐行阈值 |
| 输出 | samples | [batch_size] · int64 · Sampled token indices |

<a id="fi-trace-gelu-and-mul-h16384"></a>

## gelu_and_mul_h16384

固定入口 `flashinfer.activation.gelu_and_mul`（FlashInfer 0cb2bc9b）。

```python
def gelu_and_mul(input, out=None, enable_pdl=None):
    ...
```

该工况记录 Fused GeLU (exact) + Mul: gelu(x[:H]) * x[H:].

声明返回 `Tensor`。

快照轴为 num_tokens 可变（Total number of tokens），hidden_size=16384（Gated input width (2 * output hidden size)），hidden_div_2 可变（Output hidden size, derived as hidden_size // 2）。 约束为 `hidden_size == 2 * hidden_div_2`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | input | [num_tokens, hidden_size] · bfloat16 · Gated input tensor of shape [num_tokens, hidden_size]. |
| 输出 | output | [num_tokens, hidden_div_2] · bfloat16 |

<a id="fi-trace-gelu-tanh-and-mul-h16384"></a>

## gelu_tanh_and_mul_h16384

固定入口 `flashinfer.activation.gelu_tanh_and_mul`（FlashInfer 0cb2bc9b）。

```python
def gelu_tanh_and_mul(input, out=None, enable_pdl=None):
    ...
```

该工况记录 Fused GeLU (tanh approx) + Mul: gelu_tanh(x[:H]) * x[H:]. Used in BERT/GPT FFN.

声明返回 `Tensor`。

快照轴为 num_tokens 可变（Total number of tokens），hidden_size=16384（Gated input width (2 * output hidden size)），hidden_div_2 可变（Output hidden size, derived as hidden_size // 2）。 约束为 `hidden_size == 2 * hidden_div_2`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | input | [num_tokens, hidden_size] · bfloat16 · Gated input tensor of shape [num_tokens, hidden_size]. |
| 输出 | output | [num_tokens, hidden_div_2] · bfloat16 |

<a id="fi-trace-silu-and-mul-h16384"></a>

## silu_and_mul_h16384

固定入口 `flashinfer.activation.silu_and_mul`（FlashInfer 0cb2bc9b）。

```python
def silu_and_mul(input, out=None, enable_pdl=None):
    ...
```

该工况记录 Fused SiLU + Mul: silu(x[:H]) * x[H:]. Used in LLaMA/Mistral FFN.

声明返回 `Tensor`。

快照轴为 num_tokens 可变（Total number of tokens (batch_size * seq_len)），hidden_size=16384（Gated input width (2 * output hidden size)），hidden_div_2 可变（Output hidden size, derived as hidden_size // 2）。 约束为 `hidden_size == 2 * hidden_div_2`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | input | [num_tokens, hidden_size] · bfloat16 · Gated input tensor of shape [num_tokens, hidden_size]. |
| 输出 | output | [num_tokens, hidden_div_2] · bfloat16 |

<a id="fi-trace-layernorm-h768"></a>

## layernorm_h768

固定入口 `flashinfer.norm.layernorm`（FlashInfer 0cb2bc9b）。

```python
def layernorm(input, gemma, beta, eps=1e-06):
    ...
```

该工况记录 Standard LayerNorm with gamma and beta. Epsilon fixed at 1e-6.

声明返回 `Tensor`。

快照轴为 batch_size 可变，hidden_size=768。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | hidden_states | [batch_size, hidden_size] · bfloat16 |
| 输入 | weight | [hidden_size] · float32 · Scale (gamma) tensor, float32. |
| 输入 | bias | [hidden_size] · float32 · Bias (beta) tensor, float32. |
| 输出 | output | [batch_size, hidden_size] · bfloat16 |

## 相关条目

[CUB 临时存储与集合算法调用](E50030-cub-temporary-storage-and-collectives.md) · [比较器、原位输出和浮点容差](E50022-numeric-oracles-and-observable-outputs.md)
