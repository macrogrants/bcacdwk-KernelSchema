# 从内部 MXFP4 的 case 找一次 launch

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="launch"></a>

## 计时列怎样对应同一 capture

固定 448ab852 的 performance/ncu/0.csv 第 4 行表头、第 5 行单位，第 6 行是 aka_capture_0 内的 mxf4_gemm_kernel；gpu__time_duration.sum 以 ns 记录。结合 CSV/JSON 身份、候选树、case、NVTX、process、context、stream、kernel 与几何定位，再逐行除以 1000，对同一 capture 的 duration_us。case 0 五个窗口各一个 launch，逐个对上样本。case 2 的第一个窗口需先加第 6、7 两行。原输入和具体时长只在已有权限下读取。采集 2025.4.1.0 来自同批 result 环境；原树只含 CSV/JSON。

同一认证树、case 与具名 launch；原 cubin 缺。[如何确认这一支真的运行](../../../../programming/cuda-cpp/b300-mxfp4-gemm.md#dispatch)

同一 case 的 ABI 与计时窗；正确性 record 与 profile 属两个过程。[同一份 payload 要配哪种 scale](../../../../programming/cuda-cpp/b300-mxfp4-gemm.md#input-contract)

<a id="missing-metrics"></a>

## 若要区分 DRAM 与计算应补什么

原表可读时长及部分 launch 资源，缺 DRAM read/write、SM sustained-elapsed、issue-active 与 eligible。若问题是该 case 的 DRAM，先在目标卡确认三个键可采，再用同候选、相同输入/验收和缓存策略取一个匹配的 launch 的读、写、时长。新记录带独立采集版本。其他公开 B300 的流量有独立归属。

独立方法对照；内部原 case 的缺键继续留空。[改宽 tile 后流量和耗时怎样变化](../2025.4.0.0/b300-bf16-gemm.md#gemm-hot)

<a id="other-operators"></a>

## 其余算子怎样判断有没有测窗

同批 44 题中 20 题证书、候选树与 NCU 同树，共 200 张 case CSV、1000 窗、1900 launch。505 个窗各一个 kernel，495 个窗有 2–7 个，窗口总数用各 kernel 时长求和；端到端耗时还要时间线。其余 22 题 sampled、2 题 performance waiver，另批四题各查自己的 validation 和 production adapter。

同一算子可按该题原 case CSV 回查同树计时。[bf16_grouped_gemm_masked](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#bf16-grouped-gemm-masked)

同一算子可按该题原 case CSV 回查同树计时。[bf16_nvfp4_gemm](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#bf16-nvfp4-gemm)

同一算子可按该题原 case CSV 回查同树计时。[dual_cache_latent_bf16](../../../../programming/cuda-cpp/attention-cache-contracts.md#dual-cache-latent-bf16)

同一算子可按该题原 case CSV 回查同树计时。[fmha_bf16](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-bf16)

同一算子可按该题原 case CSV 回查同树计时。[fmha_bf16_fp8](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-bf16-fp8)

同一算子可按该题原 case CSV 回查同树计时。[fmha_fp8](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-fp8)

同一算子可按该题原 case CSV 回查同树计时。[fmha_fp8_per_token_head](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-fp8-per-token-head)

同一算子可按该题原 case CSV 回查同树计时。[fmha_mxfp8_qkv](../../../../programming/cuda-cpp/attention-cache-contracts.md#fmha-mxfp8-qkv)

同一算子可按该题原 case CSV 回查同树计时。[fp8_mxfp4_grouped_gemm_masked](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#fp8-mxfp4-grouped-gemm-masked)

同一算子可按该题原 case CSV 回查同树计时。[fp8_scaled_fused_moe](../../../../programming/cuda-cpp/moe-routing-and-combine.md#fp8-scaled-fused-moe)

同一算子可按该题原 case CSV 回查同树计时。[fp8_scaled_grouped_gemm](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#fp8-scaled-grouped-gemm)

同一算子可按该题原 case CSV 回查同树计时。[gdn_conv_mtp_bf16_state_bf16](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-conv-mtp-bf16-state-bf16)

同一算子可按该题原 case CSV 回查同树计时。[gdn_decode_core_bf16_state_fp32](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-decode-core-bf16-state-fp32)

同一算子可按该题原 case CSV 回查同树计时。[gdn_postconv_mtp_bf16_state_bf16](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-postconv-mtp-bf16-state-bf16)

同一算子可按该题原 case CSV 回查同树计时。[gdn_prefill_bf16_state_bf16](../../../../programming/cuda-cpp/recurrent-state-contracts.md#gdn-prefill-bf16-state-bf16)

同一算子可按该题原 case CSV 回查同树计时。[mla_expanded_bf16](../../../../programming/cuda-cpp/attention-cache-contracts.md#mla-expanded-bf16)

同一算子可按该题原 case CSV 回查同树计时。[mla_expanded_fp8](../../../../programming/cuda-cpp/attention-cache-contracts.md#mla-expanded-fp8)

同一算子可按该题原 case CSV 回查同树计时。[mxfp8_gemm](../../../../programming/cuda-cpp/grouped-and-quantized-gemm.md#mxfp8-gemm)

同一算子可按该题原 case CSV 回查同树计时。[nvfp4_fused_moe](../../../../programming/cuda-cpp/moe-routing-and-combine.md#nvfp4-fused-moe)

<a id="kernel-name-decoding"></a>

## 同名与名字中暗示的 tile 如何复核

ATH 的 nvJet 命名笔记是作者解码 precision/tile/CGA/布局的方法。逐字段与实际 launch 的 grid、block、cluster 和数据合同核对。GB200 的峰值章限原卡；本例的 kernel 名为 mxf4_gemm_kernel。

[2025.4 归档的 launch 过滤与采集语义](https://archive.docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#profile)

编辑原证索引。[r11_b_private.tsv](../../../../../r11_b_private.tsv) · [r08_b_case_scope.tsv](../../../../../r08_b_case_scope.tsv) · [r12_a_case.tsv](../../../../../r12_a_case.tsv)
