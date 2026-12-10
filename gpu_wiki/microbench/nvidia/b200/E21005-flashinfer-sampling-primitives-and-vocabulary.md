# E21005 B200 上 FlashInfer 的采样原语与词表规模

B200 上从 logits 采样、从概率采样和先重归一化是不同操作。FlashInfer 0.6.2 的结果按相同 batch、词表、k/p 和后端配对；5 次热身、30 次迭代、seed=42，中位 ms 是单操作窗。

**怎样配对相同 batch/词表下的 top-k、top-p 及组合？**

<a id="measurement-conditions"></a>

## 设备、计时与输入

各表均来自 NVIDIA B200、FlashInfer 0.6.2，每工况 5 次热身、30 次迭代、种子 42，采样后端默认启用 CUPTI。时间取 30 次迭代的中位数（ms），附标准差（ms）及作者按问题规模计算的 TFLOP/s 或 TB/s（有用字节不直接等于实际 HBM 读写量）。从概率采样、从 logits 采样、掩码、重归一化与取索引的输出语义各不相同；原脚本将多种访存主导采样操作的 FLOP 分子设为 0，同形状的时长与逻辑字节率仍可比较。

<a id="softmax"></a>

## softmax

共同 CSV 参数为 input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · softmax_llama | vocab_size=32000，temperature=1.0，batch_size=32，refcheck=False | 0.012064 | 0.000155321802 | 0 | 0.679045093 |
| cuda · softmax_llama3_temp | vocab_size=128256，temperature=0.8，batch_size=64，refcheck=False | 0.035552 | 0.000397030119 | 0 | 1.84707111 |

<a id="sampling-from-probs"></a>

## sampling_from_probs

共同 CSV 参数为 input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · sampling_from_probs_llama | vocab_size=32000，batch_size=32，refcheck=False | 0.0135365 | 0.000160648422 | 0 | 0.302598752 |
| cuda · sampling_from_probs_llama3 | vocab_size=128256，batch_size=64，refcheck=False | 0.042753 | 0.000350136634 | 0 | 0.767988024 |

<a id="sampling-from-logits"></a>

## sampling_from_logits

参数按各行各自的输入读取。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · sampling_from_logits_llama | vocab_size=32000，batch_size=32，input_dtype=float32，refcheck=False | 0.0161925 | 0.000132206085 | 0 | 0.252964521 |
| cuda · sampling_from_logits_llama3 | vocab_size=128256，batch_size=64，input_dtype=bfloat16，refcheck=False | 0.0778400000 | 0.000284854951 | 0 | 0.210907297 |

<a id="top-k-sampling-from-probs"></a>

## top_k_sampling_from_probs

共同 CSV 参数为 batch_size=32，input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · top_k_sampling_k50 | top_k=50，vocab_size=32000，refcheck=False | 0.1495995 | 0.000193520143 | 0 | 0.0273806263 |
| cuda · top_k_sampling_k100 | top_k=100，vocab_size=128256，refcheck=False | 0.498001 | 0.00177543581 | 0 | 0.0329655884 |

<a id="top-p-sampling-from-probs"></a>

## top_p_sampling_from_probs

共同 CSV 参数为 batch_size=32，input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · top_p_sampling_p09 | vocab_size=32000，top_p=0.9，refcheck=False | 0.022912 | 0.000223449037 | 0 | 0.178776536 |
| cuda · top_p_sampling_p095 | vocab_size=128256，top_p=0.95，refcheck=False | 0.071664 | 0.000484692805 | 0 | 0.229081491 |

<a id="top-k-top-p-sampling-from-probs"></a>

## top_k_top_p_sampling_from_probs

共同 CSV 参数为 top_k=50，vocab_size=32000，top_p=0.9，filter_apply_order=top_k_first，batch_size=32，input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · top_k_top_p_probs | refcheck=False | 0.0435680000 | 0.000130049755 | 0 | 0.0940168931 |

<a id="top-k-top-p-sampling-from-logits"></a>

## top_k_top_p_sampling_from_logits

共同 CSV 参数为 top_k=50，vocab_size=32000，top_p=0.9，filter_apply_order=top_k_first，batch_size=32，input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · top_k_top_p_logits | refcheck=False | 0.050304 | 0.000163212271 | 0 | 0.0814274809 |

<a id="min-p-sampling-from-probs"></a>

## min_p_sampling_from_probs

共同 CSV 参数为 batch_size=32，input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · min_p_sampling_p01 | vocab_size=32000，min_p=0.1，refcheck=False | 0.0127045 | 0.000104465539 | 0 | 0.322415522 |
| cuda · min_p_sampling_p005 | vocab_size=128256，min_p=0.05，refcheck=False | 0.041808 | 0.000171568480 | 0 | 0.392673555 |

<a id="top-k-renorm-probs"></a>

## top_k_renorm_probs

共同 CSV 参数为 top_k=50，vocab_size=32000，batch_size=32，input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · top_k_renorm | refcheck=False | 0.023552 | 0.000161192845 | 0 | 0.347826087 |

<a id="top-p-renorm-probs"></a>

## top_p_renorm_probs

共同 CSV 参数为 vocab_size=32000，top_p=0.9，batch_size=32，input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · top_p_renorm | refcheck=False | 0.08048 | 0.000157178738 | 0 | 0.101789264 |

<a id="top-k-mask-logits"></a>

## top_k_mask_logits

共同 CSV 参数为 top_k=50，vocab_size=32000，batch_size=32，input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · top_k_mask | refcheck=False | 0.020448 | 0.000107837821 | 0 | 0.400625978 |

<a id="chain-speculative-sampling"></a>

## chain_speculative_sampling

共同 CSV 参数为 input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · chain_spec_sampling_5 | vocab_size=32000，num_speculate_tokens=5，batch_size=16，refcheck=False | 0.027168 | 0.000452438106 | 0 | 0.829241461 |
| cuda · chain_spec_sampling_8 | vocab_size=128256，num_speculate_tokens=8，batch_size=32，refcheck=False | 0.078304 | 0.000417870002 | 0 | 3.56415366 |

<a id="top-k"></a>

## top_k

参数按各行各自的输入读取。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · top_k_radix | top_k=50，vocab_size=32000，batch_size=32，input_dtype=float32，refcheck=False | 0.0175520000 | 0.000147826043 | 0 | 0.234457612 |
| cuda · top_k_radix_large | top_k=100，vocab_size=128256，batch_size=64，input_dtype=bfloat16，refcheck=False | 0.038896 | 0.000198242469 | 0 | 0.423713698 |

<a id="top-k-page-table-transform"></a>

## top_k_page_table_transform

共同 CSV 参数为 top_k=64，max_len=4096，num_rows=16，batch_size=16，input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · top_k_page_table | refcheck=False | 0.0080005 | 0.000128967011 | 0 | 0.0660438723 |

<a id="top-k-ragged-transform"></a>

## top_k_ragged_transform

共同 CSV 参数为 top_k=64，max_len=4096，num_rows=16，batch_size=16，input_dtype=float32。

| 后端 | 同行变更／参考开关 | 中位 ms | 标准差 ms | TFLOP/s | TB/s |
| --- | --- | --- | --- | --- | --- |
| cuda · top_k_ragged | refcheck=False | 0.007424 | 0.000118584339 | 0 | 0.0358620690 |

## 相关实验与规格

[B200 上 FlashInfer 的 FP8 GEMM 与专家路由计时](E21003-flashinfer-fp8-gemm-and-moe-windows.md) · [B200 上 FlashInfer 的归一化、量化与 KV 写回](E21004-flashinfer-normalization-quantization-and-kv-writes.md) · [B200 的硬件规格与适用条件](../../../hardware/nvidia/E10002-b200-hardware-specifications.md)
