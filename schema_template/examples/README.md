# Template 案例

四例按 DOC0–6 从固定实现提取，共 9 份完整设计，各配同名 PNG。点案例 README 看源码入口、样本参数与源码限制，点索引看适用条件、实际选路和变体，共享 Contract 都在各 `root.yaml`。

| 案例入口 | 完整设计 | 主要区别 |
| --- | --- | --- |
| [FA4 prefill](fa4_prefill/README.md) · [索引](fa4_prefill/dispatch.yaml) | [root](fa4_prefill/root.yaml)、[packed_persistent](fa4_prefill/packed_persistent.yaml)、[split_kv](fa4_prefill/split_kv.yaml) | 静态每 CTA pair 单工作、跨工作常驻与提前输出释放、五路 KV partial 与独立 combine |
| [FA4 decode](fa4_decode/README.md) · [索引](fa4_decode/dispatch.yaml) | [root](fa4_decode/root.yaml)、[q4_cluster](fa4_decode/q4_cluster.yaml)、[q4_direct](fa4_decode/q4_direct.yaml)、[q1_global](fa4_decode/q1_global.yaml) | 独立 CTA/global combine、cluster 蝶形统计与 BF16 reduce-add、CTA 内直接输出，以及 Q1 双 softmax WG |
| [QSA prefill](qsa_prefill/README.md) · [索引](qsa_prefill/dispatch.yaml) | [root](qsa_prefill/root.yaml) | 行块 hash union 预处理、ticket 动态分配与跨工作 attention 流水 |
| [GDN prefill](gdn_prefill/README.md) · [索引](gdn_prefill/dispatch.yaml) | [root](gdn_prefill/root.yaml) | 四题快照（显式 FP32 初末态缓冲区）；多序列、64 行 value/state、64-token 成对 chunk 变换与片上递推 |

**共享引用与索引变体**：只有 FA4 prefill 的 `packed_persistent` 和 FA4 decode 的 `q1_global` 用 `{from: root}` 共享数学改写并在本节点绑定工作参数；其余 Design 区域均本地定义，四例均无已知直接派生声明。各 `dispatch.yaml` 另记录 GDN 单序列与内部 M128、FA4 decode compact 与 Q1 组合，以及 FA4 prefill 默认关闭、未展开的 CLC。

## 来源

- **现行 schema**：四例 `root.yaml` 目标设备统一记为 `NVIDIA B300`（`SM103`），实现栈为 `CuTe DSL 4.6.1`；各 `Wiki` 指向当前仓内可更新的 NVIDIA 硬件、B300 微测、CuTe DSL、PTX、SASS、SM103 分析工具目录，以及 `/KernelSchema/kernel_wiki` 与 `/KernelSchema/schema_wiki` 两个总库根目录。查阅资料时按实现栈与实际运行条件核对适用性。
- **固定源码与历史环境／验证记录**：源码固定为 [Kernel Wiki 四题快照](../../kernel_wiki/aka-four-problems-20261019/README.md)（`KernelSchema@3d64ad35900a0e6a66d6f93da34108fbceba0daf:kernel_wiki/aka-four-problems-20261019`）；逐题合同、host、核心 kernel、参考实现、源码 SHA-256 与历史验证凭据入口见 [SOURCES.md](../../schema_discussion/template_examples_20261117/SOURCES.md)。原始运行与验证环境记录为 `L20D / SM103`，不与现行 schema 中的 `NVIDIA B300` 或仓内可更新 Wiki 混同。
- **与 44 题主批次独立**：四题快照与 [Kernel Wiki](../../kernel_wiki/README.md) / [Schema Wiki](../../schema_wiki/README.md) 的 44 题主批次源码、ABI 与验证证据不可互换——例如本目录 `gdn_prefill` 要求显式传入 FP32 初末态缓冲区，而 44 题主批次 `gdn_prefill_bf16_state_bf16`（已有 schema）与 `gdn_prefill_bf16_state_fp32`（尚未建 schema）均为只读初态、可选返回新 FP32 终态。

## 检查与绘图

常规整目录检查、依赖与 CLI 选项见 [Template 检查入口](../README.md#4-检查与处理反馈)、[微流水线图](../README.md#微流水线图)和 [tools](../tools/README.md)。检查整套案例目录只需传入索引或任一节点，例如从仓库根目录只读检查 FA4 prefill：

```sh
python3 -B schema_template/check_yaml.py schema_template/examples/fa4_prefill/dispatch.yaml --read-only
```

**绘图与有限图检查必须逐节点执行**：不同节点的 `--set / --worktiles` 参数不同，不能用同一组 `--all` 参数统跑整套目录；请按各案例 README 给出的具体节点文件与参数运行（将 `--graph png` 换为 `--read-only --graph check` 可在不写盘、不依赖 Graphviz 时检查事件图）。

图像仅展示各 step 代表 worker 在给定样本下的局部事件依赖，不含实测时间比例，也不替代全输入域数值或 GPU 运行验证；具体调用前提与源码限制见各案例 README 和 `dispatch.yaml`。
