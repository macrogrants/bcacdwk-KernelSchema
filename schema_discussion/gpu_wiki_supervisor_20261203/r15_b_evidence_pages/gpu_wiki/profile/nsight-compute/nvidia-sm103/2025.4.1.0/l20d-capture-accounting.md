# 十个 shape 的五次采集怎样对上一个验收结果

仅供已有内部算子包访问权的读者。20 项有结果的算子共 200 份 CSV、1,000 窗、1,900 次 launch。按算子、case 和原行比对窗口行数；原始输入、时长和部署信息在原包。其余冻结问题根据各自的验收而定。

<a id="bf16-grouped-gemm-masked"></a>

### `bf16_grouped_gemm_masked`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped_masked/bf16_grouped_gemm_masked/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#bf16-grouped-gemm-masked)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 2, 3, 4, 5, 6, 7, 8, 9` | 5 / 0 | 5 | `6,7,8,9,10` |

<a id="bf16-nvfp4-gemm"></a>

### `bf16_nvfp4_gemm`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/bf16_nvfp4_gemm/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#bf16-nvfp4-gemm)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 3` | 5 / 0 | 5 | `6,7,8,9,10` |
| `2, 4, 5, 6, 7, 8, 9` | 0 / 5 | 10 | `6-7,8-9,10-11,12-13,14-15` |

<a id="dual-cache-latent-bf16"></a>

### `dual_cache_latent_bf16`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/sparse_attention/dual_cache_latent_bf16/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/attention-cache-contracts.md#dual-cache-latent-bf16)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 2, 7, 8` | 5 / 0 | 5 | `6,7,8,9,10` |
| `3, 4, 5, 6` | 0 / 5 | 10 | `6-7,8-9,10-11,12-13,14-15` |
| `9` | 0 / 5 | 15 | `6-8,9-11,12-14,15-17,18-20` |

<a id="fmha-bf16"></a>

### `fmha_bf16`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_bf16/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-bf16)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 3, 6, 7, 8` | 5 / 0 | 5 | `6,7,8,9,10` |
| `2, 4, 5, 9` | 0 / 5 | 10 | `6-7,8-9,10-11,12-13,14-15` |

<a id="fmha-bf16-fp8"></a>

### `fmha_bf16_fp8`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_bf16_fp8/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-bf16-fp8)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 2, 3, 4, 5, 6, 7, 8` | 0 / 5 | 10 | `6-7,8-9,10-11,12-13,14-15` |
| `9` | 0 / 5 | 15 | `6-8,9-11,12-14,15-17,18-20` |

<a id="fmha-fp8"></a>

### `fmha_fp8`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_fp8/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-fp8)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 4, 6, 7` | 5 / 0 | 5 | `6,7,8,9,10` |
| `2, 3, 5, 8, 9` | 0 / 5 | 10 | `6-7,8-9,10-11,12-13,14-15` |

<a id="fmha-fp8-per-token-head"></a>

### `fmha_fp8_per_token_head`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_fp8_per_token_head/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-fp8-per-token-head)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 7, 9` | 5 / 0 | 5 | `6,7,8,9,10` |
| `2, 3, 4, 5, 6, 8` | 0 / 5 | 10 | `6-7,8-9,10-11,12-13,14-15` |

<a id="fmha-mxfp8-qkv"></a>

### `fmha_mxfp8_qkv`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_mxfp8_qkv/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-mxfp8-qkv)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 4, 6, 7` | 5 / 0 | 5 | `6,7,8,9,10` |
| `2, 3, 8` | 0 / 5 | 15 | `6-8,9-11,12-14,15-17,18-20` |
| `5` | 0 / 5 | 25 | `6-10,11-15,16-20,21-25,26-30` |
| `9` | 0 / 5 | 20 | `6-9,10-13,14-17,18-21,22-25` |

<a id="fp8-mxfp4-grouped-gemm-masked"></a>

### `fp8_mxfp4_grouped_gemm_masked`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped_masked/fp8_mxfp4_grouped_gemm_masked/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#fp8-mxfp4-grouped-gemm-masked)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 2, 3, 4, 5, 6, 7, 8, 9` | 5 / 0 | 5 | `6,7,8,9,10` |

<a id="fp8-scaled-fused-moe"></a>

### `fp8_scaled_fused_moe`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/moe/fp8_scaled_fused_moe/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/moe-routing-and-combine.md#fp8-scaled-fused-moe)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1` | 0 / 5 | 20 | `6-9,10-13,14-17,18-21,22-25` |
| `2, 3, 4, 5, 6, 8, 9` | 0 / 5 | 30 | `6-11,12-17,18-23,24-29,30-35` |
| `7` | 0 / 5 | 25 | `6-10,11-15,16-20,21-25,26-30` |

<a id="fp8-scaled-grouped-gemm"></a>

### `fp8_scaled_grouped_gemm`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#fp8-scaled-grouped-gemm)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 2, 3, 4, 5, 6, 7, 8, 9` | 5 / 0 | 5 | `6,7,8,9,10` |

<a id="gdn-conv-mtp-bf16-state-bf16"></a>

### `gdn_conv_mtp_bf16_state_bf16`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_conv_mtp_bf16_state_bf16/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-conv-mtp-bf16-state-bf16)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 5` | 5 / 0 | 5 | `6,7,8,9,10` |
| `1, 2, 3, 4, 6, 7, 8, 9` | 0 / 5 | 10 | `6-7,8-9,10-11,12-13,14-15` |

<a id="gdn-decode-core-bf16-state-fp32"></a>

### `gdn_decode_core_bf16_state_fp32`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_decode_core_bf16_state_fp32/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-decode-core-bf16-state-fp32)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 2, 3, 4, 5, 6, 7, 8, 9` | 0 / 5 | 10 | `6-7,8-9,10-11,12-13,14-15` |

<a id="gdn-postconv-mtp-bf16-state-bf16"></a>

### `gdn_postconv_mtp_bf16_state_bf16`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_postconv_mtp_bf16_state_bf16/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-postconv-mtp-bf16-state-bf16)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 2, 3, 4, 5, 6, 7, 8, 9` | 5 / 0 | 5 | `6,7,8,9,10` |

<a id="gdn-prefill-bf16-state-bf16"></a>

### `gdn_prefill_bf16_state_bf16`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_prefill_bf16_state_bf16/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-prefill-bf16-state-bf16)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 2, 3, 4, 5, 6, 7, 9` | 0 / 5 | 10 | `6-7,8-9,10-11,12-13,14-15` |
| `1, 8` | 0 / 5 | 15 | `6-8,9-11,12-14,15-17,18-20` |

<a id="mla-expanded-bf16"></a>

### `mla_expanded_bf16`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/mla/mla_expanded_bf16/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/attention-cache-contracts.md#mla-expanded-bf16)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 2, 3, 4, 5, 6, 7, 8, 9` | 5 / 0 | 5 | `6,7,8,9,10` |

<a id="mla-expanded-fp8"></a>

### `mla_expanded_fp8`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/mla/mla_expanded_fp8/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/attention-cache-contracts.md#mla-expanded-fp8)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 2, 3, 4, 5, 6, 7, 8, 9` | 5 / 0 | 5 | `6,7,8,9,10` |

<a id="mxfp4-gemm"></a>

### `mxfp4_gemm`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/b300-mxfp4-gemm.md#input-contract)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 6` | 5 / 0 | 5 | `6,7,8,9,10` |
| `2, 3, 4, 5, 7, 8, 9` | 0 / 5 | 10 | `6-7,8-9,10-11,12-13,14-15` |

<a id="mxfp8-gemm"></a>

### `mxfp8_gemm`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp8_gemm/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#mxfp8-gemm)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 3, 4, 6, 8` | 5 / 0 | 5 | `6,7,8,9,10` |
| `2, 5, 7, 9` | 0 / 5 | 10 | `6-7,8-9,10-11,12-13,14-15` |

<a id="nvfp4-fused-moe"></a>

### `nvfp4_fused_moe`

同批原目录 `kernel_wiki/aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe/performance/ncu`，十个 shape 各五个 capture，以同一窗内所有 launch 的 ns 求和后除以 1000，与该 shape 的 `samples_us` 逐次对。[输入和调用合同](../../../../programming/cuda-cpp/moe-routing-and-combine.md#nvfp4-fused-moe)。

| case 序号 | 每 case 的单／多 launch 窗 | 每 case 的 launch 数 | 每窗的 CSV 物理行（顺序同 capture） |
|---|---|---|---|
| `0, 1, 2` | 0 / 5 | 25 | `6-10,11-15,16-20,21-25,26-30` |
| `3, 4, 5, 6, 7` | 0 / 5 | 35 | `6-12,13-19,20-26,27-33,34-40` |
| `8, 9` | 5 / 0 | 5 | `6,7,8,9,10` |

[返回十个 shape 的五次采集怎样对上一个验收结果专题](b300-mxfp4-gemm.md#other-operators) · [GPU Wiki 目录](../../../../README.md)
