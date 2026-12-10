# 编写和检查 schema YAML

本目录含作者骨架（[starter.yaml](starter.yaml)、[dispatch.yaml](dispatch.yaml)）、检查与绘图入口 [check_yaml.py](check_yaml.py) 及[只读 Python API](tools/README.md#只读-python-api)：

- **手工新建或修订**：从 [1 确认资料与范围](#1-确认资料与范围) 起步；字段规则见 [schema_docs](../schema_docs/0.common.md)，任务方法见[提取](../EXTRACT_SCHEMA.md)、[新建设计](../DESIGN_SCHEMA.md)、[优化设计](../OPTIMIZE_SCHEMA.md)、[实现 schema](../IMPLEMENT_SCHEMA.md)。
- **检查已有设计、导出视图或交接**：跳到 [4 检查与处理反馈](#4-检查与处理反馈)、[微流水线图](#微流水线图)和 [5 交付](#5-交付)；实现前材料见 [IMPLEMENT_SCHEMA.md §1](../IMPLEMENT_SCHEMA.md#1-确认任务设计与实现起点)。
- **看案例**：[四个案例](examples/README.md)收录 9 份独立审阅的设计、索引、同名 PNG、来源和验证范围。

## 填写与检查

### 1 确认资料与范围

确认任务给定的输入输出、数学定义、固定参考入口、误差判据、目标设备与实现栈，以及 workload 和优化目标。

- **Contract 起点**：新建与优化以任务方给定或确认的 Contract 为前提——已有 `root.yaml` 直接沿用，尚无则按已确认资料如实填入；未定或冲突时向任务方确认，遵守[修改权限](../README.md#2-schema-是什么)（Planner 与 Coder 不自行设定、缩小任务或放宽验收）。固定实现提取按固定材料建立共享 Contract。
- **资料不足**：说明缺项与影响，继续可确定部分，不编造参考入口、硬件保证、实验结果或设计定义。条件省略与允许缺口见[算法验收记录](../schema_docs/1.contract.algorithm_requirement.md#固定实现提取中的验收记录)、[硬件条件字段](../schema_docs/2.contract.hardware_specification.md#条件字段)和[数学缺项](../schema_docs/3.design.math_reshape.md#引用与缺项)。
- **提取的 P1 硬件与 Wiki**：依已确认设备、匹配资料及同候选源码与构建记录填硬件、实现栈与 Wiki。Extract 阶段检查单独核对 Wiki，其余部分可用 `--read-only --skip-hardware` 检查。[P1 共享 Contract](../schema_extract/prompt/phases/01_contract.md) · [Supervisor 手册](../schema_extract/README.md) · [阶段检查](../schema_extract/tools/README.md#规范化与检查)

### 2 创建文件或进入已有任务

- **自动入口与受限角色**：自动入口自建新任务输出叶目录，勿预建或预复制模板（见 [Supervisor 手册](../schema_extract/README.md#开始一次试用)与[独立入口](../README.md#独立-design--implement--optimize--workflow)）。受限角色只操作本次授权的文件与字段，不将下方手工示例视为写权限。
- **已有任务**：直接打开任务目录修订或增补派生节点，保留已确认的 `root.yaml`（含共享 Contract）与 `dispatch.yaml`。
- **手工新建**：新建独立目录，复制 [starter.yaml](starter.yaml) 与[索引模板](dispatch.yaml)，从 `Version: 1` 起步：

```sh
mkdir -p path/to/task
cp -n schema_template/starter.yaml path/to/task/root.yaml
cp -n schema_template/dispatch.yaml path/to/task/dispatch.yaml
```

替换占位：

1. 替换模板中的 `null` 为实际设计与来源，改写 `dispatch.yaml` 的标量复制示例（[索引规则](../schema_docs/0.common.md#选择条件与索引)）。
2. `Wiki.Sota.Kernel` 与 `Wiki.Sota.Schema` 保留固定根目录（`/KernelSchema/kernel_wiki`、`/KernelSchema/schema_wiki`），其余 Wiki 叶收窄到对应设备、栈与工具目录。
3. 无分块的单 worktile step 写 `Partition: {}` 并省略 `Worktile_order`，不必照 starter 虚设分块轴；最小写法见 [minimal/root.yaml](tools/tests/fixtures/minimal/root.yaml) 与 [DOC4 工作分解](../schema_docs/4.design.work_schedule.md#工作分解)。

**多节点约定**：含 `root` 最多 10 份完整设计。仅 `root` 保存 `CONTRACT`；其他 `<id>.yaml` / `<id>.yml` 省略 `CONTRACT`，填与 `root` 一致的 `Name / Describe`、本地 `Source? / Version / Dispatch` 及必要 `REALIZATION`。三 `DESIGN` 区各写完整本地定义或 `{from: id}`（引用同任务同名整区，引用图无环）。参数、局部变化与组合按 common 记入索引，不产生隐式 patch。

### 3 填写与修订

按任务方法完成三层 Design 与必要 `REALIZATION`，覆盖有效范围内的全部输出、尾块、空工作和数值分支。决定只写一次，说明落在已有字段，类型与引用按对应 DOC 填写。

- **只改当前节点的共享区**：先将 `{from: id}` 完整本地化再改，不在 `from` 旁加覆盖字段，也不改 provider 迁就单节点。
- **改共用定义**：改后沿实际引用复核全部受影响节点（引入定义在使用节点上下文绑定；provider 的元数据、`when`、`Version` 与 `REALIZATION` 不随区传播）。重命名时同步属性引用、动作、事件、交接与 `REALIZATION` 定位。
- **版本与有效身份**：数据内容变化按[版本规则](../schema_docs/0.common.md#单份-plan-与元数据)递增实际改动文件的 `Version`（工具规范化不递增）。有效身份由 `root`、自身及三区引用链的 raw 摘要（`source_files`）与各区 `origins`（`provider / chain`）共同决定；版本号相同不证明有效设计未变。

### 4 检查与处理反馈

需 Python 3.10+ 与 PyYAML（见 [tools](tools/README.md)）。在仓库根目录传入 `dispatch.yaml` 或任一实际节点即可检查整目录：

```sh
python3 -B schema_template/check_yaml.py path/to/task/root.yaml
python3 -B schema_template/check_yaml.py path/to/task/dispatch.yaml --read-only
```

目录内除 `dispatch.yaml` 外，直属 `.yaml / .yml` 须全部登记在索引中；备份放目录外。

**常用模式与选项：**

- **默认模式（规范化并校验）**：规范化索引（仅排版，保留拼写、值、顺序和同文档引用）及全部节点（另修大小写、引号、普通说明末句号并同步定义与引用）。无变化时不写盘也不改 mtime；写回重读后检查字段、预算、`from`、关联与索引，warning 按类列出修改。
- **`--read-only`**：内存中预览规范化并检查候选，不写 YAML 或 PNG；修改与候选行号标为未写入，有未应用差异时返回 `1`。
- **`--skip-hardware`**：跳过硬件区规则、预算及依赖硬件的关系并保留原值，其余仍检查；**不隐含 `--read-only`**（避免写回须同时传入）。
- **`--all`**：仅扩展 `--graph` 分析的节点范围，普通目录检查本就覆盖整目录。

**路径核对与写回安全：**

- **Wiki 与仓库定位**：普通检查与 `--standalone` 均从当前 `KernelSchema` checkout 查找各 Wiki 叶的 `/KernelSchema/<仓内目录>`（目录内容可更新，两项 Sota 同时核对固定根目录；见 [DOC2 引用格式](../schema_docs/2.contract.hardware_specification.md#引用格式)）。源码与证据引用保留真实空格和括号，本地可识别仓库与修订时核对路径；短名 `KernelSchema` 仅在工作树 `origin` 指向 GitHub `bcacdwk/KernelSchema` 时生效，同名 fork 用完整仓库地址。索引核对设计 ID、直接父边与展开后基线对象。
- **源保真与失败保护**：保真核对必要引号、合法换行、精确数值与 anchor/alias/merge；YAML 注释须移入正式字段。遇无法恢复的损坏、名称碰撞或歧义则报错并停止写回（不合并重名或猜测语义）；预算与校验错误可伴随已完成的安全修正。写回保留权限并核对原文摘要，拒改 symlink。

**退出码与报错定位**：`0` 全部通过；`1` 为结构、关系、预算、未应用的只读规范化差异或有限样本反例；`2` 为参数、环境、容量、写入或展开未完成。warning 不算失败。写回后诊断指向实际文件位置；引用区错误同时给出 consumer 路径、provider 原文、引用位置和完整链。

**有效草稿与独立阅读视图（只读）：**

```sh
python3 -B schema_template/check_yaml.py path/to/task/node.yaml --show-effective
python3 -B schema_template/check_yaml.py path/to/view/node.yaml --standalone
```

以下两种模式须传入实际节点文件（不可传 `dispatch.yaml`）：

- `--show-effective` 输出含 `validation: not_run` 的 JSON，给出 `effective_yaml`、`origins`、`source_files` 与 `effective_identity`；成功仅表示可展开。
- `--standalone` 校验自含完整 Contract 与全部本地 Design 的单文件及可确定本地仓库定位，不读兄弟 YAML 或 `dispatch.yaml`，用自身来源身份。
- **交付独立视图**：1）完整检查创作目录；2）将 `--show-effective` 的 `effective_yaml` 另存到创作目录外，随交付保留 `origins`、`source_files` 与 `effective_identity`；3）对另存文件跑 `--standalone` 复核。

### 5 交付

- **任务目录**：交付全部完整节点与唯一 `dispatch.yaml`。核对各设计范围、独特价值、必要定义与改动基线；固定源码和实验记录的 `ref`（commit 或不可变 tag）并复核受影响节点；确认 Wiki 指向当前 checkout 可查阅目录。独立视图按第 4 节另存并保留 provenance（实现前清单见 [IMPLEMENT_SCHEMA.md §1](../IMPLEMENT_SCHEMA.md#1-确认任务设计与实现起点)）。
- **交接上下文**：workload、优化目标与计量范围保留在原任务材料或交接说明（不在 YAML 自增字段），同时写明检查命令、实际结果、来源身份及未决缺口。固定实现提取如实交代已知硬件事实与验收缺口并走独立审阅；其他任务按各自验收执行。

## 微流水线图

按需展开或绘图（首行为可直接运行的只读示例）：

```sh
python3 -B schema_template/check_yaml.py schema_template/examples/gdn_prefill/root.yaml --read-only --graph check --set 'chunk_count(0)=2' --worktiles 1
python3 -B schema_template/check_yaml.py path/to/task/root.yaml --graph png --set '<param>=<int>' --worktiles 2
```

- **参数与模式**：传入实际节点（加 `--all` 分析全部当前节点）。`--worktiles` 指定代表 worker 的本地工作份数（默认 `1`）；`--set` 为执行到的循环端点、`if` 条件和被调用 `Event` 参数补齐未绑定整数（含括号须加 shell 引号）。`--graph check` 仅做有限检查、不要求 Graphviz；`--graph png` 需 `dot` 生成同目录同名 PNG，不可与 `--read-only` 合用。
- **PNG 发布与保护**：所选节点全部分析完成且来源摘要未变才发布 PNG；缺值、未知条件或超容返回 `2`，以上情形及前置检查、来源复核、渲染失败均保留旧图。完整样本发现环时生成标红诊断图并返回 `1`。PNG 内嵌 raw 摘要、来源链、`effective_identity` 与样本；普通检查和 `--all` 不清理旧图。
- **展开与判定**：按有序 `for/if` 展开所选样本和 step 内代表 worker 的局部事件依赖，建立 `issue→done`、pipe 发起/serial 推进、`async_ordered` 累积完成和显式 `Waiting` 四种时点边（同名 noun 不建数据边）。Flow 先做静态核对，再按 `start_after`、`ready`、`wait_at` 实参检查被调用 Event（未调用者无需取值）。缺前驱、成员错误与越过声明窗口分别判定，不能从已生成动作倒推更小窗口。

## 校验边界

- **检查器覆盖**：字段与具名标识、共享 Contract、整区引用、可确定的符号/属性关系、提交与交接、事件签名、成员及已知存储数量冲突。普通检查不求值开放表达式；有限图遇无法求值表达式报告未完成。
- **仍需审阅或实测**：数学正确性、公式和正文语义、设计范围与独特价值、组合相容性、证据真实性，以及整体存储安全、活性和性能。目录存在仅证明入口可查，资料适用条件和 `unknown:` 缺口仍须审阅。维护回归用合成任务；真实案例参数与覆盖见[示例索引](examples/README.md)。
