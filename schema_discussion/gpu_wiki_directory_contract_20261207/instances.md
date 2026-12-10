# 现行 YAML 的 Wiki 目录对账

以 `8449967cfccdfaff38993e7434d4f5291a0bb480` 为修改前基线。仓内活跃且已跟踪的 88 份 YAML 包含 26 个直接声明 Wiki 的 root、36 个继承节点、25 个 dispatch 和 1 个纯算法片段。22 个 B300 目标 root 及其 35 个派生设计占其中 57 份。独立 Triton 案例占 2 份，通用 starter 与两个合成夹具各占 1 份。审计范围以已跟踪 YAML 为分母。执行期冻结目录、提取回执、资料原件和既有讨论档案均按原始字节留存。

## 覆盖

直接叶按写有 Wiki 的 root 计数。有效叶按交付节点取得的完整 Contract 计数。派生节点通过 `ResolvedTask.effective_document` 展开，starter 和独立的 review_eval 输入直接检查其自有 Contract。全部 202 个直接叶与 490 个有效叶均通过 `validate_hardware_wiki` 解析，实际使用 44 个不同目录。两个 B300 目标集合计 176 个直接叶和 456 个有效叶。所有目录值以及各节点版本见逐项清单。[instances.json](instances.json)

| 范围 | root + 派生 | 原直接 null / pending | 现直接目录 | 原有效 null / pending | 现有效目录 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 题库 | 18 + 30 | 108 / 0 | 144 | 288 / 0 | 384 |
| 四题模板 | 4 + 5 | 0 / 32 | 32 | 0 / 72 | 72 |
| 独立 Triton 示例 | 1 + 1 | 0 / 6 | 8 | 0 / 12 | 16 |
| 通用 starter | 1 + 0 | 6 / 0 | 6 | 6 / 0 | 6 |
| minimal 合成任务 | 1 + 0 | 0 / 6 | 6 | 0 / 6 | 6 |
| review_eval 合成任务 | 1 + 0 | 0 / 6 | 6 | 0 / 6 | 6 |

## 目录选择

所有 YAML 值以 `/KernelSchema/` 开头。下表的相对路径均从仓根读取。目录导航与每个案例的可执行正确性参考、固定源码、采集设备名或实测工具版本分别记录。逐个 root 的完整路径、语言依据和 Profile 选择条件保存在清单的 `roots` 数组中。[instances.json](instances.json)

| Wiki 叶 | 选择条件及真实目录 |
| --- | --- |
| Hardware | 已确认 22 个题库与模板目标为 NVIDIA B300，均用 `gpu_wiki/hardware/nvidia`，其中 B300 条目名为 E10001。该目录按卡收录文件。vector_add 的环境记录为 NVIDIA L20D/SM103，使用同一 NVIDIA 硬件总目录。三个通用/合成输入使用 `gpu_wiki/hardware`。 |
| Programming.Language | 18 个题库算子的 CUDA C++ 来自各题 `candidate` 的 CUDA 文件或 Python 内嵌 CUDA 源。它们使用 `gpu_wiki/programming/cuda-cpp`。四题的 `Stack.Language` 为 CuTe DSL 4.6.1，使用 `gpu_wiki/programming/cute-dsl`。vector_add 的 Triton 3.7.1 语言摘录在 `schema_workflow/examples/vector_add`。通用/合成输入使用 `gpu_wiki/programming`。 |
| Programming.Template | 23 个真实 root 的实现均无独立模板库绑定。四题通过 `Language` 表达 CuTe DSL。通用/合成输入也无独立模板，均省略该叶。 |
| Programming.Virtual_ISA、Programming.Machine_ISA | 23 个真实 root 均走 NVIDIA CUDA 后端，具备 PTX 与 SASS 层，分别指向 `gpu_wiki/programming/ptx`、`gpu_wiki/programming/sass`。其余三个输入没有已选 ISA，省略两叶。 |
| Microbench | 22 个 B300 目标使用 `gpu_wiki/microbench/nvidia/b300`。独立 vector_add 保留实机标签 L20D，在 `gpu_wiki/microbench/nvidia` 按实机条件查阅。三个通用/合成输入使用 `gpu_wiki/microbench`。 |
| Sota.Kernel | 18 个题库算子进入 `kernel_wiki/aka-cuda-operators-20261030/operators` 下的具名问题目录，4 个模板案例进入 `kernel_wiki/aka-four-problems-20261019` 下的具名问题目录。这些目录收录问题、实现与其他资料。vector_add 和三个通用/合成输入均使用 `kernel_wiki` 总目录。 |
| Sota.Schema | 22 个真实 B300 root 均使用 `schema_wiki/aka-cuda-operators-20261030/operators` 下的相关算子族，见下表。每个选中的分类均含多个真实设计。独立 vector_add 与三个通用/合成输入使用 `schema_wiki` 总目录。 |
| Profile | 18 题与 E40002 采集表的 20 个算子按名称比对，其中 12 项同名且各有 10 个 case，各题原始 `performance/ncu/result.json` 的 `environment.ncu` 也报告采集端 Version 2025.4.1.0，绑定 `gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0`。6 个未匹配题、4 个 CuTe DSL 模板和独立 vector_add 使用 `gpu_wiki/profile/nsight-compute/nvidia-sm103` 平台目录。其余三个输入使用 `gpu_wiki/profile`。 |

E40002 记录的采集设备是 NVIDIA L20D，CC 10.3。选定 B300 为这些任务的目标名称，仅改变目标 Device 字段。判断应用条件时仍须依据每条数据的设备、软件、采集版本、case 与分支。仓内资料区分 B300 平台与记录未披露完整 OEM SKU 的 L20D 实机。[NVIDIA 硬件](../../gpu_wiki/hardware/nvidia/) · [B300 微测](../../gpu_wiki/microbench/nvidia/b300/) · [SM103 采集版本](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/) · [E40002 采集表](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-times.tsv)

## 逐 root

表中 Profile 为已匹配的采集端版本、SM103 平台目录或通用工具目录。版本列对比当前数据与本次基线。23 个既有真实 root 的数据版本各递增一次。通用 starter 用于创建 Version 1 新方案，minimal 与 review_eval 的输入按合成任务初始 Version 1 运行。所有 36 个派生 YAML 与 25 个 dispatch 都与基线字节一致。22 个目标 root 的正确性参考与 57 个目标设计的自有源码定位均逐个比对。[版本规则](../../schema_docs/0.common.md)

| root | 派生 | 版本 | 语言 | 设计案例目录（算子族） | Profile |
| --- | ---: | ---: | --- | --- | --- |
| [fmha_bf16](../../schema_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_bf16/root.yaml) | 3 | 4 → 5 | CUDA C++ | fmha | 2025.4.1.0 |
| [fmha_fp8_per_token_head](../../schema_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_fp8_per_token_head/root.yaml) | 2 | 5 → 6 | CUDA C++ | fmha | 2025.4.1.0 |
| [fmha_mxfp8_qkv](../../schema_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_mxfp8_qkv/root.yaml) | 2 | 8 → 9 | CUDA C++ | fmha | 2025.4.1.0 |
| [bf16_nvfp4_gemm](../../schema_wiki/aka-cuda-operators-20261030/operators/gemm/dense/bf16_nvfp4_gemm/root.yaml) | 6 | 2 → 3 | CUDA C++ | gemm | 2025.4.1.0 |
| [fp8_scaled_grouped_gemm](../../schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/root.yaml) | 1 | 6 → 7 | CUDA C++ | gemm | 2025.4.1.0 |
| [fp8_mxfp4_grouped_gemm_masked](../../schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped_masked/fp8_mxfp4_grouped_gemm_masked/root.yaml) | 0 | 5 → 6 | CUDA C++ | gemm | 2025.4.1.0 |
| [gdn_conv_mtp_bf16_state_bf16](../../schema_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_conv_mtp_bf16_state_bf16/root.yaml) | 2 | 3 → 4 | CUDA C++ | linear_attention | 2025.4.1.0 |
| [gdn_prefill_bf16_state_bf16](../../schema_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_prefill_bf16_state_bf16/root.yaml) | 1 | 3 → 4 | CUDA C++ | linear_attention | 2025.4.1.0 |
| [kda_raw_prefill_state_bf16](../../schema_wiki/aka-cuda-operators-20261030/operators/linear_attention/kda_raw_prefill_state_bf16/root.yaml) | 1 | 4 → 5 | CUDA C++ | linear_attention | SM103 |
| [mla_absorbed_fp8](../../schema_wiki/aka-cuda-operators-20261030/operators/mla/mla_absorbed_fp8/root.yaml) | 2 | 5 → 6 | CUDA C++ | mla | SM103 |
| [mla_expanded_fp8](../../schema_wiki/aka-cuda-operators-20261030/operators/mla/mla_expanded_fp8/root.yaml) | 0 | 6 → 7 | CUDA C++ | mla | 2025.4.1.0 |
| [mla_nvfp4](../../schema_wiki/aka-cuda-operators-20261030/operators/mla/mla_nvfp4/root.yaml) | 0 | 3 → 4 | CUDA C++ | mla | SM103 |
| [bf16_fused_moe](../../schema_wiki/aka-cuda-operators-20261030/operators/moe/bf16_fused_moe/root.yaml) | 0 | 5 → 6 | CUDA C++ | moe | SM103 |
| [fp8_scaled_fused_moe](../../schema_wiki/aka-cuda-operators-20261030/operators/moe/fp8_scaled_fused_moe/root.yaml) | 2 | 3 → 4 | CUDA C++ | moe | 2025.4.1.0 |
| [nvfp4_fused_moe](../../schema_wiki/aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe/root.yaml) | 2 | 5 → 6 | CUDA C++ | moe | 2025.4.1.0 |
| [dual_cache_latent_bf16](../../schema_wiki/aka-cuda-operators-20261030/operators/sparse_attention/dual_cache_latent_bf16/root.yaml) | 3 | 5 → 6 | CUDA C++ | sparse_attention | 2025.4.1.0 |
| [paged_indexed_latent_fp8](../../schema_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_indexed_latent_fp8/root.yaml) | 2 | 5 → 6 | CUDA C++ | sparse_attention | SM103 |
| [paged_latent_mxfp8_nvfp4](../../schema_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/root.yaml) | 1 | 4 → 5 | CUDA C++ | sparse_attention | SM103 |
| [fa4_decode](../../schema_template/examples/fa4_decode/root.yaml) | 3 | 11 → 12 | CuTe DSL 4.6.1 | fmha | SM103 |
| [fa4_prefill](../../schema_template/examples/fa4_prefill/root.yaml) | 2 | 8 → 9 | CuTe DSL 4.6.1 | fmha | SM103 |
| [gdn_prefill](../../schema_template/examples/gdn_prefill/root.yaml) | 0 | 9 → 10 | CuTe DSL 4.6.1 | linear_attention | SM103 |
| [qsa_prefill](../../schema_template/examples/qsa_prefill/root.yaml) | 0 | 12 → 13 | CuTe DSL 4.6.1 | sparse_attention | SM103 |
| [vector_add](../../schema_workflow/examples/vector_add/schema/root.yaml) | 1 | 2 → 3 | Triton 3.7.1 | schema_wiki | SM103 |
| [通用 starter](../../schema_template/starter.yaml) | 0 | 1 | 待选 | schema_wiki | profile |
| [minimal 合成任务](../../schema_template/tools/tests/fixtures/minimal/root.yaml) | 0 | 1 | Test language 1 | schema_wiki | profile |
| [review_eval 合成任务](../../schema_extract/tools/tests/fixtures/review_eval/base.yaml) | 0 | 1 | Test language 1 | schema_wiki | profile |

## BF16 MoE 的设备选择条件

`bf16_fused_moe/root.yaml` 的 `META_DATA.Dispatch.when` 原来限定“an SM100 device”。固定源码在 `solution.py` 的 `_build` 中读取设备的 major/minor 生成 `sm_{major}{minor}f`，CC 10.3 对应 `sm_103f`。运行时 `launch.cu` 在 `arch_major == 10` 时调用已有符号 `sm100_bf16_mega_moe`。本题按 `max(2, multi_processor_count - 2)` 配置持久网格，148 个 SM 对应 146 个 CTA。核对所用的源码修订为 `484902855fe7be82a74fe7c394503d1d7d222dbb`。[编译目标与网格配置](../../kernel_wiki/aka-cuda-operators-20261030/operators/moe/bf16_fused_moe/candidate/solution.py) · [运行时分支](../../kernel_wiki/aka-cuda-operators-20261030/operators/moe/bf16_fused_moe/candidate/launch.cu)

该谓词的设备子句已修为 `on a 148-SM device of compute capability 10.x with a persistent grid of 146 CTAs`。字段比对只允许此子句改变，另核对双 CTA cluster、每 CTA 独占一个 SM、输入范围和计数器前后置条件。该目录只含 1 个设计，原始和展开后的 root 均为修订 6，索引中的 `Reject non-major-10 devices` 与源码一致。本轮逐字段守恒检查将这一处谓词列为 Wiki、目标 Device 及版本以外唯一的实例数据修订。现行只读提取检查通过，2 个 YAML 的规范化预览均为零改动。[root](../../schema_wiki/aka-cuda-operators-20261030/operators/moe/bf16_fused_moe/root.yaml) · [dispatch](../../schema_wiki/aka-cuda-operators-20261030/operators/moe/bf16_fused_moe/dispatch.yaml) · [核对明细](instances.json)

## 模板检查与图元数据

从仓外以同一模板入口调用 CLI。四个 CuTe DSL 案例、vector_add 与 minimal 的普通只读整目录检查全部通过。review_eval/base.yaml 的 `--standalone` 检查通过。18 个题库目录以现行提取参数 `--read-only --skip-hardware` 分别通过，48 个有效设计另以 Wiki 专项接口核实目录。标准完整硬件检查对这 18 个题库 root 均报告既有的 `Architecture`、`Feature.mechanism`、`Stack.Language`、`Stack.Toolchain` 未填写。其中 5 个题库 root 的完整只读预览还各列出 1 个可规范化文件。每次检查的退出状态、规范化摘要与诊断均附后。starter 是空白作者模板，这次针对其六个 Wiki 叶做了专项验证。[CLI 结果](instances_checks.json)

九张 PNG 各自沿用原有样本与 Flow 说明，用生产图分析器重算基线与新节点并逐字节比较 Graphviz DOT。动作、事件、各步边界数、来源链和 DOT 全部一致。使用原有渲染更新 `KernelSchema` 文本块，分别核对 `source_sha256`、`source_manifest`、`effective_identity`。所有其他 PNG chunk（含像素数据）与当前基线逐字节相同。每图的 DOT 摘要、非元数据 chunk 摘要、当前源清单与有效身份记在 `figures` 数组中。[图对账](instances.json)
