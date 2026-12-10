# E50009　GDN、KDA 的状态更新和写回

prefill 消费一段 token 和可选初始状态，decode 从上一步状态继续，MTP 对同一请求有多个预测位置。把状态按实际 slot 映射交给下一次调用；核对并行输出之外还要比较最后的 recurrent state、卷积历史缓冲及未分配 slot。以两段相接和一次处理全段做对照，交换两个请求的 slot 可暴露跨序列污染。

适用条件为 CUDA C++，按 prefill/decode、状态 dtype 和布局区分。

<a id="contract"></a>

## 输入和验证

状态的 K-last 与 V-last 在方形维度上会有相同 shape。用不对称元素填充，按 row/column 的 stride 和 dtype 解读，明确定义入口是更新给定 state 还是交回新 tensor。可变长度按每个序列边界重置，padding 不产生有效更新。

<a id="layout-nvidia-h20-3e-12-8-8"></a>

## 固定序列长度和变长请求如何选参

同一 B 只改 T；同样的请求数与总 token 数只改长度分布。表中为 cuLA 原生实现的换算 µs，没有把另一种前端的排名当成硬件结论。某个变长分布用时间更长时，下一步在相同划分下检查末波与每组 tile 数。

<a id="detail-3"></a>

| 作者 GPU / CUDA | 算子和测窗 | 固定条件 | T 或分布 → µs |
| --- | --- | --- | --- |
| NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=1 | 512 → 449.000；1024 → 445.000；4096 → 531.000；8192 → 984.000；16384 → 1883.000 |
| NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=2 | 512 → 460.000；1024 → 452.000；4096 → 990.000；8192 → 1899.000；16384 → 3766.000 |
| NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=4096 | uniform [409..415] avg=409 → 573.000；random [24..1201] avg=409 → 567.000；skewed [227..2053] avg=409 → 565.000 |
| NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=4096 | uniform [204..220] avg=204 → 622.000；random [5..787] avg=204 → 606.000；skewed [107..2063] avg=204 → 586.000 |
| NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=8192 | uniform [819..821] avg=819 → 1004.000；random [48..2401] avg=819 → 1024.000；skewed [455..4097] avg=819 → 1028.000 |
| NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=8192 | uniform [409..421] avg=409 → 1052.000；random [9..1574] avg=409 → 1056.000；skewed [215..4107] avg=409 → 1061.000 |
| NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=16384 | uniform [1638..1642] avg=1638 → 1915.000；random [95..4802] avg=1638 → 1916.000；skewed [910..8194] avg=1638 → 1916.000 |
| NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=16384 | uniform [819..823] avg=819 → 1913.000；random [19..3147] avg=819 → 1937.000；skewed [431..8195] avg=819 → 1918.000 |
| NVIDIA GB200 / 12.9 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=1 | 1024 → 71.000；4096 → 157.000；8192 → 293.000；16384 → 563.000 |
| NVIDIA GB200 / 12.9 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=2 | 1024 → 62.000；4096 → 176.000；8192 → 328.000；16384 → 632.000 |
| NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=5 | 1020 → 85.000；2045 → 112.000；4095 → 164.000；8190 → 265.000；16380 → 465.000；32765 → 860.000 |
| NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=8 | 1024 → 85.000；2048 → 113.000；4096 → 158.000；8192 → 243.000；16384 → 412.000；32768 → 759.000 |
| NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=10 | 1020 → 106.000；2040 → 135.000；4090 → 182.000；8190 → 267.000；16380 → 441.000；32760 → 791.000 |
| NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=12 | 1020 → 119.000；2040 → 146.000；4092 → 192.000；8184 → 278.000；16380 → 456.000；32760 → 796.000 |
| NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=16 | 1024 → 124.000；2048 → 151.000；4096 → 189.000；8192 → 270.000；16384 → 426.000；32768 → 743.000 |
| NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=20 | 1020 → 164.000；2040 → 193.000；4080 → 236.000；8180 → 320.000；16380 → 483.000；32760 → 806.000 |
| NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=25 | 1000 → 194.000；2025 → 223.000；4075 → 262.000；8175 → 350.000；16375 → 522.000；32750 → 836.000 |
| NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=1 | 512 → 604.000；1024 → 571.000；4096 → 564.000；8192 → 1026.000；16384 → 1965.000 |
| NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=2 | 512 → 555.000；1024 → 562.000；4096 → 1034.000；8192 → 1978.000；16384 → 3877.000 |
| NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=4096 | uniform [409..415] avg=409 → 600.000；random [24..1201] avg=409 → 587.000；skewed [227..2053] avg=409 → 590.000 |
| NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=4096 | uniform [204..220] avg=204 → 649.000；random [5..787] avg=204 → 634.000；skewed [107..2063] avg=204 → 608.000 |
| NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=8192 | uniform [819..821] avg=819 → 1045.000；random [48..2401] avg=819 → 1070.000；skewed [455..4097] avg=819 → 1068.000 |
| NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=8192 | uniform [409..421] avg=409 → 1095.000；random [9..1574] avg=409 → 1097.000；skewed [215..4107] avg=409 → 1101.000 |
| NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=16384 | uniform [1638..1642] avg=1638 → 1988.000；random [95..4802] avg=1638 → 1990.000；skewed [910..8194] avg=1638 → 2000.000 |
| NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=16384 | uniform [819..823] avg=819 → 1998.000；random [19..3147] avg=819 → 2023.000；skewed [431..8195] avg=819 → 2001.000 |
| NVIDIA GB200 / 13.0 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=1 | 1024 → 73.000；4096 → 157.000；8192 → 292.000；16384 → 563.000 |
| NVIDIA GB200 / 13.0 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=2 | 1024 → 68.000；4096 → 176.000；8192 → 327.000；16384 → 632.000 |
| NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=5 | 1020 → 95.000；2045 → 112.000；4095 → 164.000；8190 → 266.000；16380 → 464.000；32765 → 860.000 |
| NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=8 | 1024 → 96.000；2048 → 111.000；4096 → 157.000；8192 → 241.000；16384 → 412.000；32768 → 757.000 |
| NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=10 | 1020 → 105.000；2040 → 133.000；4090 → 180.000；8190 → 266.000；16380 → 440.000；32760 → 789.000 |
| NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=12 | 1020 → 118.000；2040 → 142.000；4092 → 189.000；8184 → 280.000；16380 → 454.000；32760 → 795.000 |
| NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=16 | 1024 → 121.000；2048 → 149.000；4096 → 188.000；8192 → 267.000；16384 → 424.000；32768 → 742.000 |
| NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=20 | 1020 → 162.000；2040 → 191.000；4080 → 235.000；8180 → 319.000；16380 → 481.000；32760 → 804.000 |
| NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=25 | 1000 → 193.000；2025 → 223.000；4075 → 260.000；8175 → 349.000；16375 → 520.000；32750 → 834.000 |
| NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=1 | 512 → 300.000；1024 → 294.000；4096 → 556.000；8192 → 1027.000；16384 → 1969.000 |
| NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=2 | 512 → 294.000；1024 → 312.000；4096 → 1030.000；8192 → 1975.000；16384 → 3870.000 |
| NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=4096 | uniform [409..415] avg=409 → 593.000；random [24..1201] avg=409 → 587.000；skewed [227..2053] avg=409 → 583.000 |
| NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=4096 | uniform [204..220] avg=204 → 652.000；random [5..787] avg=204 → 632.000；skewed [107..2063] avg=204 → 617.000 |
| NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=8192 | uniform [819..821] avg=819 → 1046.000；random [48..2401] avg=819 → 1061.000；skewed [455..4097] avg=819 → 1068.000 |
| NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=8192 | uniform [409..421] avg=409 → 1110.000；random [9..1574] avg=409 → 1101.000；skewed [215..4107] avg=409 → 1099.000 |
| NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=16384 | uniform [1638..1642] avg=1638 → 1989.000；random [95..4802] avg=1638 → 1998.000；skewed [910..8194] avg=1638 → 1995.000 |
| NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=16384 | uniform [819..823] avg=819 → 2007.000；random [19..3147] avg=819 → 2029.000；skewed [431..8195] avg=819 → 2006.000 |
| NVIDIA GB300 / 12.9 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=1 | 1024 → 51.000；4096 → 156.000；8192 → 293.000；16384 → 568.000 |
| NVIDIA GB300 / 12.9 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=2 | 1024 → 58.000；4096 → 173.000；8192 → 327.000；16384 → 636.000 |
| NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=5 | 1020 → 73.000；2045 → 102.000；4095 → 152.000；8190 → 252.000；16380 → 454.000；32765 → 855.000 |
| NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=8 | 1024 → 73.000；2048 → 98.000；4096 → 143.000；8192 → 229.000；16384 → 403.000；32768 → 755.000 |
| NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=10 | 1020 → 91.000；2040 → 119.000；4090 → 164.000；8190 → 249.000；16380 → 423.000；32760 → 772.000 |
| NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=12 | 1020 → 104.000；2040 → 127.000；4092 → 176.000；8184 → 259.000；16380 → 434.000；32760 → 779.000 |
| NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=16 | 1024 → 103.000；2048 → 133.000；4096 → 170.000；8192 → 247.000；16384 → 408.000；32768 → 732.000 |
| NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=20 | 1020 → 140.000；2040 → 169.000；4080 → 214.000；8180 → 295.000；16380 → 455.000；32760 → 787.000 |
| NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=25 | 1000 → 166.000；2025 → 196.000；4075 → 234.000；8175 → 322.000；16375 → 490.000；32750 → 813.000 |

<a id="gdn-conv-mtp-bf16-state-bf16"></a>

## gdn_conv_mtp_bf16_state_bf16

卷积历史以 accepted−1 为偏移恢复，更新卷积缓存与 QKV，再进入 postconv 递推。最终状态存为 BF16；对照需要保留旧卷积槽。

<a id="gdn-conv-mtp-bf16-state-fp32"></a>

## gdn_conv_mtp_bf16_state_fp32

卷积历史以 accepted−1 为偏移恢复，更新卷积缓存与 QKV，再进入 postconv 递推。最终状态存为 FP32；对照需要保留旧卷积槽。

<a id="gdn-decode-core-bf16-state-fp32"></a>

## gdn_decode_core_bf16_state_fp32

单步更新卷积历史与 FP32 recurrent state，给不同 slot 放不同初值，同时验 gate、输出、下一步能读到的 state。原位写指定输出，返回 None。

<a id="gdn-postconv-mtp-bf16-state-bf16"></a>

## gdn_postconv_mtp_bf16_state_bf16

输入已经过卷积。该参考筛 1–8 个有效 token、正 accepted 和正的源 slot，再按 step 只写正目标 slot；state 以 BF16 保存。返回输出 tensor。

<a id="gdn-postconv-mtp-bf16-state-fp32"></a>

## gdn_postconv_mtp_bf16_state_fp32

输入已经过卷积。该参考筛 1–8 个有效 token、正 accepted 和正的源 slot，再按 step 只写正目标 slot；state 以 FP32 保存。返回输出 tensor。

<a id="gdn-prefill-bf16-state-bf16"></a>

## gdn_prefill_bf16_state_bf16

按 cu_seqlens 的每段从 initial_state 递推，use_qk_l2norm_in_kernel 控制 Q/K 归一；返回的 final state 由 output_final_state 控制，存储精度是 BF16。

<a id="gdn-prefill-bf16-state-fp32"></a>

## gdn_prefill_bf16_state_fp32

按 cu_seqlens 的每段从 initial_state 递推，use_qk_l2norm_in_kernel 控制 Q/K 归一；返回的 final state 由 output_final_state 控制，存储精度是 FP32。

<a id="kda-raw-prefill-state-bf16"></a>

## kda_raw_prefill_state_bf16

以未经前处理的 gate 开始，核 output 与原位更新的 initial_state；启用 checkpoint_every_n_tokens 时还应验每次保存的位置和数值。

<a id="fi-trace-gdn-decode-qk4-v8-d128"></a>

## gdn_decode_qk4_v8_d128

固定入口 `flashinfer.gdn_decode.gated_delta_rule_decode`（FlashInfer 0cb2bc9b）。返回 (output, state)，第二项是写回后的 state。

```python
def gated_delta_rule_decode(q, k, v, state, A_log, a, dt_bias, b, scale=None, output=None, use_qk_l2norm=True):
    ...
```

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 batch_size 可变（Number of sequences being decoded concurrently），seq_len=1（Sequence length (always 1 for single-token decode)），num_q_heads=4（Number of query heads (same as key heads in GVA mode)），num_k_heads=4（Number of key heads），num_v_heads=8（Number of value heads (GVA: more value heads than query heads)），head_size=128（Dimension of each attention head (K dimension in query/key space, V dimension in value space)）。 约束为 `num_v_heads >= num_q_heads`、`num_v_heads % num_q_heads == 0`、`num_k_heads == num_q_heads`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [batch_size, seq_len, num_q_heads, head_size] · bfloat16 · Query tensor for single token decode. |
| 输入 | k | [batch_size, seq_len, num_k_heads, head_size] · bfloat16 · Key tensor for single token decode. |
| 输入 | v | [batch_size, seq_len, num_v_heads, head_size] · bfloat16 · Value tensor for single token decode. |
| 输入 | state | [batch_size, num_v_heads, head_size, head_size] · float32 · 快照可省 · Recurrent state in k-last layout [B, H, V, K]. |
| 输入 | A_log | [num_v_heads] · float32 · Log decay parameter (learnable). Used to compute g = exp(-exp(A_log) * softplus(a + dt_bias)). |
| 输入 | a | [batch_size, seq_len, num_v_heads] · bfloat16 · Input-dependent decay from projection. |
| 输入 | dt_bias | [num_v_heads] · float32 · Decay bias (learnable). Added to 'a' before softplus. |
| 输入 | b | [batch_size, seq_len, num_v_heads] · bfloat16 · Update gate input from projection. beta = sigmoid(b). |
| 输入 | scale | shape:null · float32 · 快照可省 · Scale factor. Default is 1/sqrt(head_size). · 调用形参 Optional[float] |
| 输出 | output | [batch_size, seq_len, num_v_heads, head_size] · bfloat16 · Attention output. Shape follows num_v_heads in GVA mode. |
| 输出 | new_state | [batch_size, num_v_heads, head_size, head_size] · float32 · Updated recurrent state in k-last layout [B, H, V, K]. |

<a id="fi-trace-gdn-mtp-qk4-v8-d128"></a>

## gdn_mtp_qk4_v8_d128

固定入口 `flashinfer.gdn_decode.gated_delta_rule_mtp`（FlashInfer 0cb2bc9b）。返回 (output, initial_state)。这一修订的 disable_state_update=None 默认按 True 处理，保留原状态；显式传 False 才写回，负的 output_state_indices 跳过对应样本的写回。

```python
def gated_delta_rule_mtp(
    q, k, v, initial_state, initial_state_indices, A_log, a, dt_bias, b, scale=None, output=None,
    intermediate_states_buffer=None, ssm_state_indices=None, disable_state_update=None,
    use_qk_l2norm=True, output_state_indices=None,
):
    ...
```

声明返回 `Tuple[Tensor, Tensor]`。

快照轴为 batch_size 可变（Number of sequences being verified concurrently），seq_len 可变（Number of tokens to process (T &gt; 1 for MTP)），num_q_heads=4（Number of query heads (same as key heads in GVA mode)），num_k_heads=4（Number of key heads），num_v_heads=8（Number of value heads (GVA: more value heads than query heads)），head_size=128（Dimension of each attention head (K dimension in query/key space, V dimension in value space)），pool_size 可变（Size of the state pool for efficient batching）。 约束为 `num_v_heads >= num_q_heads`、`num_v_heads % num_q_heads == 0`、`num_k_heads == num_q_heads`、`seq_len > 1`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [batch_size, seq_len, num_q_heads, head_size] · bfloat16 · Query tensor for multiple tokens. |
| 输入 | k | [batch_size, seq_len, num_k_heads, head_size] · bfloat16 · Key tensor for multiple tokens. |
| 输入 | v | [batch_size, seq_len, num_v_heads, head_size] · bfloat16 · Value tensor for multiple tokens. |
| 输入 | initial_state | [pool_size, num_v_heads, head_size, head_size] · float32 · Initial recurrent state pool in k-last layout [pool_size, H, V, K]. |
| 输入 | initial_state_indices | [batch_size] · int32 · Indices mapping each batch to its initial state in the pool. |
| 输入 | A_log | [num_v_heads] · float32 · Log decay parameter (learnable). Used to compute g = exp(-exp(A_log) * softplus(a + dt_bias)). |
| 输入 | a | [batch_size, seq_len, num_v_heads] · bfloat16 · Input-dependent decay from projection. |
| 输入 | dt_bias | [num_v_heads] · float32 · Decay bias (learnable). Added to 'a' before softplus. |
| 输入 | b | [batch_size, seq_len, num_v_heads] · bfloat16 · Update gate input from projection. beta = sigmoid(b). |
| 输入 | scale | shape:null · float32 · 快照可省 · Scale factor. Default is 1/sqrt(head_size). · 调用形参 Optional[float] |
| 输入 | intermediate_states_buffer | [pool_size, seq_len, num_v_heads, head_size, head_size] · unknown · 快照可省 · Optional buffer for caching intermediate states for potential rollback. |
| 输出 | output | [batch_size, seq_len, num_v_heads, head_size] · bfloat16 · Attention output for all T tokens. Shape follows num_v_heads in GVA mode. |
| 输出 | final_state | [pool_size, num_v_heads, head_size, head_size] · float32 · Updated recurrent state pool in k-last layout [pool_size, H, V, K]. |

<a id="fi-trace-gdn-prefill-qk4-v8-d128"></a>

## gdn_prefill_qk4_v8_d128

固定入口 `flashinfer.gdn_prefill.chunk_gated_delta_rule`（FlashInfer 0cb2bc9b）。output_final_state=False 只返回 output，开启后同时返回 output_state。

```python
def chunk_gated_delta_rule(
    q, k, v, g=None, beta=None, scale=None, initial_state=None, output_final_state=False,
    cu_seqlens=None, use_qk_l2norm_in_kernel=False, output=None, output_state=None,
    state_checkpoints=None, checkpoint_cu_starts=None, checkpoint_every_n_tokens=0, use_cp='auto',
):
    ...
```

声明返回 `Union[Tensor, Tuple[Tensor, Tensor]]`。

快照轴为 total_seq_len 可变（Total number of tokens across all sequences in the batch），num_seqs 可变（Number of sequences in the batch），num_q_heads=4（Number of query heads (same as key heads in GVA mode)），num_k_heads=4（Number of key heads），num_v_heads=8（Number of value heads (GVA: more value heads than query heads)），head_size=128（Dimension of each attention head (K dimension in query/key space, V dimension in value space)），len_cu_seqlens 可变（Length of cu_seqlens array (num_seqs + 1)）。 约束为 `num_v_heads >= num_q_heads`、`num_v_heads % num_q_heads == 0`、`num_k_heads == num_q_heads`、`len_cu_seqlens == num_seqs + 1`、`total_seq_len == cu_seqlens[-1].item()`。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | q | [total_seq_len, num_q_heads, head_size] · bfloat16 · Query tensor. |
| 输入 | k | [total_seq_len, num_k_heads, head_size] · bfloat16 · Key tensor. |
| 输入 | v | [total_seq_len, num_v_heads, head_size] · bfloat16 · Value tensor. |
| 输入 | state | [num_seqs, num_v_heads, head_size, head_size] · unknown · 快照可省 · Recurrent state in k-last layout [N, H, V, K]. |
| 输入 | A_log | [num_v_heads] · unknown · 快照可省 · Log decay parameter (conceptual; not passed directly — precomputed into g). |
| 输入 | a | [total_seq_len, num_v_heads] · unknown · Precomputed gate values (g = exp(-exp(A_log) * softplus(a + dt_bias))). |
| 输入 | dt_bias | [num_v_heads] · unknown · 快照可省 · Decay bias (conceptual; not passed directly — precomputed into g). |
| 输入 | b | [total_seq_len, num_v_heads] · unknown · Update gate values (beta = sigmoid(b)). |
| 输入 | cu_seqlens | [len_cu_seqlens] · int64 · Cumulative sequence lengths for variable-length batching. |
| 输入 | scale | shape:null · float32 · 快照可省 · Scale factor. Default is 1/sqrt(head_size). · 调用形参 Optional[float] |
| 输出 | output | [total_seq_len, num_v_heads, head_size] · bfloat16 · Attention output. Shape follows num_v_heads in GVA mode. |
| 输出 | new_state | [num_seqs, num_v_heads, head_size, head_size] · float32 · Updated recurrent state in k-last layout [N, H, V, K]. |

<a id="detail-15"></a>

## Gated DeltaNet 解码为什么受制于状态读写

一条序列的一步先用门控衰减之前的矩阵状态，以 k 从旧状态取预测值，用 v 与预测的差、更新系数形成 rank-one 更新，再由 q 对更新后的状态读出。要保留该版 gate/scale 的顺序、dtype 与头分组，误把 state 更新前后倒置会改变输出。状态大小是各 (D_k,D_v,heads) 和批的乘积。旧 Qwen3-Next 示例列 36 个 GDN、12 个全 attention 层、512 专家与约 19 活跃，不能把“512K floats”当所有配置常数。原 80B/每 token 约 3B 激活以及竞赛 qk4_v8_d128_k_last 是不同输入身份。TFLA 内层再次分 tile；旧“decode 完成/prefill 在做”是当时工程状态。

<a id="detail-16"></a>

## 变长序列的 scatter 与 state 转置分别省什么

先依累计长度和 chunk 到 batch 的映射确定合法 token，再将结果 scatter 到原序列/状态槽，空段或末块需显式边界。chunk_o 以因果 bitmask 限制块内后续位置；向量化 cumsum 要处理尾部与前缀传递。若生产/消费的 stride 和 dtype 兼容，可用转置视图复用 state backing；只有真实索引匹配时才省一次物理转置。旧实现的编译选项与目标需单独对照。该作者的 varlen 例以 0x7fffffff 标无效 offset，声称特定 1D scatter 工况 +12%；这只在该 TMA descriptor 与其 OOB 规则下适用，不能作为写入任意非法指针的手段。16 个谓词为一组用于 causal mask，输入 [N,H,K,V] 与 decode 的 [N,H,V,K] 要按实际 strides 判别可否零复制。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E50009-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。谓词中的变量沿用所列接口或特化的参数名。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

## 相关条目

[DSL 的 GDN 与 QSA 状态和稀疏地址](../cute-dsl/E70009-recurrent-and-sparse-operators.md) · [SM120 的状态、copy 宽度和 TMA 代价](../cute-dsl/E70012-sm120-state-layout-and-copy-limits.md)
