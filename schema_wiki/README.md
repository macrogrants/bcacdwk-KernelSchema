# Schema Wiki

本目录按 [kernel_wiki/catalog.json](../kernel_wiki/catalog.json) 镜像 44 个算子目录，现收录 **18 个算子的 48 份完整设计**（其余 26 个目录以 `.gitkeep` 占位）。

**选用已有设计的顺序：**

1. 打开算子的 `dispatch.yaml`，先从 `designs` 选择完整节点；
2. 用 `root.yaml` 的共享 Contract 与目标节点的 `META_DATA.Dispatch.when` 核对 workload 与精确适用域（仅当目录只有 `root` 且省略 `META_DATA.Dispatch` 时，默认覆盖整个 Contract）；
3. 再查 `changes`（相对基线的局部变动）与 `coverage`（重叠域及缺口）。`code_selects` 仅用于查固定源码实际怎么选路，不等于可交付方案清单。[选择条件与索引](../schema_docs/0.common.md#选择条件与索引)

查算子源码、合同与性能证据 → [Kernel Wiki](../kernel_wiki/CATALOG.md)；另需独立的四题 Template 案例（如显式 FP32 初末态缓冲区的 `gdn_prefill`）→ [Template 案例](../schema_template/examples/README.md)。

## 现行收录算子（18 项 / 48 份设计）

| 分类 | 稳定 ID | 设计数 | 阅读入口 |
| --- | --- | ---: | --- |
| GEMM | `bf16_nvfp4_gemm` | 7 | [dispatch.yaml](aka-cuda-operators-20261030/operators/gemm/dense/bf16_nvfp4_gemm/dispatch.yaml) |
| GEMM | `fp8_scaled_grouped_gemm` | 2 | [dispatch.yaml](aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/dispatch.yaml) |
| GEMM | `fp8_mxfp4_grouped_gemm_masked` | 1 | [dispatch.yaml](aka-cuda-operators-20261030/operators/gemm/grouped_masked/fp8_mxfp4_grouped_gemm_masked/dispatch.yaml) · [尾行保留差异](#合同差异) |
| MoE | `bf16_fused_moe` | 1 | [dispatch.yaml](aka-cuda-operators-20261030/operators/moe/bf16_fused_moe/dispatch.yaml) |
| MoE | `fp8_scaled_fused_moe` | 3 | [dispatch.yaml](aka-cuda-operators-20261030/operators/moe/fp8_scaled_fused_moe/dispatch.yaml) |
| MoE | `nvfp4_fused_moe` | 3 | [dispatch.yaml](aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe/dispatch.yaml) |
| FMHA | `fmha_bf16` | 4 | [dispatch.yaml](aka-cuda-operators-20261030/operators/fmha/fmha_bf16/dispatch.yaml) |
| FMHA | `fmha_fp8_per_token_head` | 3 | [dispatch.yaml](aka-cuda-operators-20261030/operators/fmha/fmha_fp8_per_token_head/dispatch.yaml) |
| FMHA | `fmha_mxfp8_qkv` | 3 | [dispatch.yaml](aka-cuda-operators-20261030/operators/fmha/fmha_mxfp8_qkv/dispatch.yaml) |
| MLA | `mla_absorbed_fp8` | 3 | [dispatch.yaml](aka-cuda-operators-20261030/operators/mla/mla_absorbed_fp8/dispatch.yaml) |
| MLA | `mla_expanded_fp8` | 1 | [dispatch.yaml](aka-cuda-operators-20261030/operators/mla/mla_expanded_fp8/dispatch.yaml) |
| MLA | `mla_nvfp4` | 1 | [dispatch.yaml](aka-cuda-operators-20261030/operators/mla/mla_nvfp4/dispatch.yaml) |
| 稀疏注意力 | `dual_cache_latent_bf16` | 4 | [dispatch.yaml](aka-cuda-operators-20261030/operators/sparse_attention/dual_cache_latent_bf16/dispatch.yaml) |
| 稀疏注意力 | `paged_indexed_latent_fp8` | 3 | [dispatch.yaml](aka-cuda-operators-20261030/operators/sparse_attention/paged_indexed_latent_fp8/dispatch.yaml) |
| 稀疏注意力 | `paged_latent_mxfp8_nvfp4` | 2 | [dispatch.yaml](aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/dispatch.yaml) |
| 线性注意力 | `gdn_conv_mtp_bf16_state_bf16` | 3 | [dispatch.yaml](aka-cuda-operators-20261030/operators/linear_attention/gdn_conv_mtp_bf16_state_bf16/dispatch.yaml) |
| 线性注意力 | `gdn_prefill_bf16_state_bf16` | 2 | [dispatch.yaml](aka-cuda-operators-20261030/operators/linear_attention/gdn_prefill_bf16_state_bf16/dispatch.yaml) |
| 线性注意力 | `kda_raw_prefill_state_bf16` | 2 | [dispatch.yaml](aka-cuda-operators-20261030/operators/linear_attention/kda_raw_prefill_state_bf16/dispatch.yaml) |

## 环境、版本与证据边界

- **目标设备与资料入口：** 18 个 `root.yaml` 的目标设备均为 NVIDIA B300（SM103），候选均以 CUDA C++ 实现；Wiki 指向硬件、CUDA C++、PTX、SASS、B300 微测及 SM103 分析工具目录，Sota 案例从 `/KernelSchema/kernel_wiki` 与 `/KernelSchema/schema_wiki` 查找。
- **编译器与采集版本不得跨题补推：** 16 题的同候选回执记录 `nvcc 13.1.115`，`kda_raw_prefill_state_bf16` 与 `paged_latent_mxfp8_nvfp4` 两题仅确认使用 `nvcc`；采集表覆盖的 12 题可查 `Nsight Compute 2025.4.1.0`，其余 6 题按平台目录与实际采集版本核对。
- **具体边界查现行节点与同候选证据：** 源码绑定以节点 `META_DATA.Source` 为准；外部比较器、来源同步、性能例外及历史报告中的设备名与工况，均以对应 `dispatch.yaml`、节点 YAML 和原始记录为准。

### 合同差异

`fp8_mxfp4_grouped_gemm_masked` 的合同要求保留有效前缀以外的 `d` 尾行。固定候选按 16 行对齐写回，当 `masked_m[e]` 不是 16 的倍数时可能覆写尾行。[设计适用域](aka-cuda-operators-20261030/operators/gemm/grouped_masked/fp8_mxfp4_grouped_gemm_masked/root.yaml) · [候选覆盖范围](aka-cuda-operators-20261030/operators/gemm/grouped_masked/fp8_mxfp4_grouped_gemm_masked/dispatch.yaml)

## 迁移前凭据与历史入口

经现行 Extract 新发布的目录以 `published: true`（或另目录 `export` 对应记录与目标 `.extraction/receipt.json`，见 [EXTRACT_SCHEMA.md](../EXTRACT_SCHEMA.md)）为准。本目录现有 18 题 `.extraction/` 下的 `current.json` 与 `receipt.json` 均为**迁移前历史凭据**，对应旧版 YAML 与旧 `dispatch.md`（15 题以 `current.json` 为迁移前清单，仅 `bf16_nvfp4_gemm`、`fp8_scaled_fused_moe`、`fmha_bf16` 三题沿用原 `receipt.json`），其中历史哈希与审批**不自动证明现行 `dispatch.yaml` 与当前 YAML 字节**。

查阅过往批次清单、迁移修订与历史交付记录：

- 公开历史与证据边界：[PUBLIC_HISTORY.md](../schema_discussion/main_integration_20261122/PUBLIC_HISTORY.md) · [FINAL_REPORT.md](../schema_discussion/main_integration_20261122/FINAL_REPORT.md)
- 迁移前批次索引：[原六项索引](../schema_discussion/schema_audit_and_cleanup_20261119/CURRENT_SCHEMA_INDEX.json) · [后十二项九题迁移前修订清单](../schema_discussion/extract_schema_review_20261121/CURRENT_SCHEMA_INDEX.json) · [原十二项交付摘要](../schema_discussion/extract_twelve_20261119/DELIVERY_INDEX.json)
- 旧结果与总档案：[历史材料档案](../schema_discussion/archive/README.md)

## Catalog 输出目录

全部 44 个输出路径按 [kernel_wiki/catalog.json](../kernel_wiki/catalog.json) 的 `paths.readme` 父目录镜像，新提取写入对应算子目录（操作见 [EXTRACT_SCHEMA.md](../EXTRACT_SCHEMA.md) 与 [Supervisor 手册](../schema_extract/README.md#输入与输出)）：

| 分类 | 输出目录 | 算子数 |
| --- | --- | ---: |
| GEMM | [gemm](aka-cuda-operators-20261030/operators/gemm/)（dense / grouped / grouped_masked） | 15 |
| MoE | [moe](aka-cuda-operators-20261030/operators/moe/) | 5 |
| FMHA | [fmha](aka-cuda-operators-20261030/operators/fmha/) | 8 |
| MLA | [mla](aka-cuda-operators-20261030/operators/mla/) | 4 |
| 稀疏注意力 | [sparse_attention](aka-cuda-operators-20261030/operators/sparse_attention/) | 4 |
| 线性注意力 | [linear_attention](aka-cuda-operators-20261030/operators/linear_attention/) | 8 |
