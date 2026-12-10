# 从已有 kernel 提取 schema

一次提取以一个完整算子为单位，将固定实现整理为少量具体完整设计和规范的变体记录，保留数学与数值含义、工作组织、依赖、复用和适用范围。流程先建立共享 Contract，识别主要机制并选出真实代表，再完成正文、目录与独立终审。原实现的设计、代价与缺口按事实保留；提取不优化或修复 kernel。

本页说明提取方法与边界：各阶段职责见[阶段页](schema_extract/prompt/phases/01_contract.md)，独立审阅方法与[阶段覆盖边界](schema_extract/REVIEW.md#各阶段覆盖范围)见 [REVIEW.md](schema_extract/REVIEW.md)。唯一工具入口为 `schema_extract/extract_yaml.py`（按阶段、角色与 P5 节点建立独立会话）；命令、默认模型、冻结身份与运维操作见 [Supervisor 手册](schema_extract/README.md)，角色权限与 Runner 门禁见[执行协议](schema_extract/tools/README.md#运行恢复与维护)，正式输出目录见 [Schema Wiki](schema_wiki/README.md)。

## 提取顺序与交付

| 阶段 | 工作与产物 | 放行与下一步 |
| --- | --- | --- |
| [P1 共享 Contract](schema_extract/prompt/phases/01_contract.md) | 建立 root 的任务元数据、共享算法 Contract，以及有据的设备身份、架构、能力、执行层级、候选实现栈与 Wiki | 独立验收外部计算、有效域、全部输出与验收依据；尚不批准 root 代表选择 |
| [P2 机制识别与代表选择](schema_extract/prompt/phases/02_dispatch_draft.md) | 有界调查主要机制，选定具体 root 与拟完整代表，记录差异线索与未知边界 | 主要机制、具体 root、拟完整代表及记录去处经独立审定，影响选型的疑点已解决；含 root 不超过十份，进入 P3 |
| [P3 root 设计](schema_extract/prompt/phases/03_root.md) | 完成一套具体的数学、调度、流水线与必要 Realization，写实自身范围 | 完整 root 通过适用结构检查与独立全文审阅，进入 P4 |
| [P4 设计目录与变体记录](schema_extract/prompt/phases/04_dispatch_plan.md) | 沿 P2 已定取舍与真实 root 落实目录，为最多九个非 root 明确具体实例、差异、拟共享与待落实位置 | 独立核对完整 root、记录及写作安排是否支持已定判断；未来内容只获计划认可，按实际依赖进入 P5 |
| [P5 其他完整设计](schema_extract/prompt/phases/05_branch.md) | 每节点只写自身 YAML；相同整区引用已存在且已审的实际来源，其余新事实随既有交接汇集 | 独立审阅本节点有效全文与全部使用上下文；影响取舍或依赖的变化先返回对应阶段，无非 root 则跳过 |
| [P6 全算子终审](schema_extract/prompt/phases/06_final.md) | 新 reviewer 审阅全部完整设计、目录与新事实去向；按需由 worker 集中补记录或限域修稿 | 全目录检查与独立终审通过后达到 `ready`；无屏障时由 Runner 原子发布 |

**交付物与目录约定。** 正式交付包含 raw `root.yaml`、其他选定节点、英文 `dispatch.yaml` 和 `.extraction/receipt.json`。含 root 最多十份设计，每份须有独特的完整价值，在保留关键知识的前提下尽量少选；单 root 也交索引。唯一共享 Contract 与 root 的三个本地 Design 区都在 `root.yaml`，其他节点各区本地定义或整区 `from`；变化记录与选路见 [common 索引规则](schema_docs/0.common.md#选择条件与索引)。

**分工与恢复。** Supervisor 在授权目标内决定来源、输出、调用次数上限、恢复及限域维护请求；Runner 是运行状态、调用结算、checkpoint、合入与原子发布的唯一写者。worker 只写本次许可产物，reviewer 始终只读，阶段调用均不委派子代理（见[角色与会话](schema_extract/README.md#角色与会话)）。中断后按停止原因与调用结清状态恢复：显式 `resume` 会先复查未确认的取消终止，未结清范围保持 fence、不启动同范围新调用，原历史记录与已用次数均保留；任务、固定来源或语义规则改变须另建运行。`repair-runtime` 工具修复与未交付 run 的限域维护均不替代正常阶段和最终新的 P6，具体操作见[恢复与交付](schema_extract/README.md#恢复与交付)。

**终审与发布。** `ready` 仅表示当前 P6 终审通过，不等于已发布；无控制或维护屏障时由 Runner 自动核验并原子发布（`published: true`）。接手 `ready` 但 `published: false` 的运行时，按[恢复与交付](schema_extract/README.md#恢复与交付)和[发布协议](schema_extract/tools/README.md#发布与独立视图)核查屏障后重放发布，或在目标冲突时保留双方内容并用 `export` 另址交付。

## 七段内容的阅读导航

六阶段负责推进，七段 schema 内容负责表达。P5 复用 P3 的逐段方法，字段语义由 `schema_docs` 定义，文件操作见[模板说明](schema_template/README.md)。

| 段 | schema 内容 | 方法与规范 |
| --- | --- | --- |
| 1 | META_DATA | [P1 元数据](schema_extract/prompt/phases/01_contract.md#第-1-段元数据) · [公共约定](schema_docs/0.common.md) |
| 2 | CONTRACT.Algorithm_requirement | [P1 算法要求](schema_extract/prompt/phases/01_contract.md#第-2-段算法要求) · [算法规范](schema_docs/1.contract.algorithm_requirement.md) |
| 3 | CONTRACT.Hardware_specification | [P1 设备、实现栈与 Wiki](schema_extract/prompt/phases/01_contract.md#第-3-段设备能力实现栈与-wiki-目录) · [硬件规范](schema_docs/2.contract.hardware_specification.md) |
| 4 | DESIGN.Math_reshape | [P3 数学改写](schema_extract/prompt/phases/03_root.md#第-4-段数学改写) · [数学规范](schema_docs/3.design.math_reshape.md) |
| 5 | DESIGN.Work_schedule | [P3 工作调度](schema_extract/prompt/phases/03_root.md#第-5-段工作调度) · [调度规范](schema_docs/4.design.work_schedule.md) |
| 6 | DESIGN.Tile_pipeline | [P3 微流水线](schema_extract/prompt/phases/03_root.md#第-6-段微流水线) · [流水线规范](schema_docs/5.design.tile_pipeline.md) |
| 7 | REALIZATION | [P3 实现交接](schema_extract/prompt/phases/03_root.md#第-7-段实现交接) · [实现交接规范](schema_docs/6.realization.md) |

每段只保留影响计算、写入边界、调度与同步的事实，已有定义直接引用。P2 先建机制概览；写正文时围绕当前问题查源码，写清本段即保存，再按具体疑点回查，复杂段可跨函数、跨层、分轮完成。前提有误时修正唯一定义并复核真实使用者，返回分工见 [REVIEW](schema_extract/REVIEW.md#发现问题与批准)。

**规范化与规则边界。** 写作和审阅依据本任务冻结规则，按已有字段与合法扩展表达。阶段自检只调用本次固定的只读 helper 预览规范化反馈并处理诊断（人工运行[统一检查入口](schema_template/README.md#4-检查与处理反馈)时须显式加 `--read-only --skip-hardware`）；Runner 保存原稿后整体规范化候选、核验权限与来源并严格重读落地 raw，再交独立 reviewer（见[规范化与检查](schema_extract/tools/README.md#规范化与检查)）。规则确实不适配时，提供具体条款、反例和影响交 Supervisor 处理；旧稿和检查器通过不能替代规范依据（见 [REVIEW.md](schema_extract/REVIEW.md)）。

**独立审阅与阅读视图。** reviewer 独立阅读本阶段已完成的有效全文（含共享和未改内容），再核对固定源码；同一当前来源定义可读一次，每个使用节点的范围、绑定、数值、接口、寿命与本地 `REALIZATION` 仍全覆盖，历史批准和交接不补足正文。单文件[阅读视图](schema_docs/0.common.md#单文件阅读视图)与 raw 创作目录分开导出（操作见[手册](schema_extract/README.md#单文件阅读视图)）；`standalone` 完整检查来源目录与导出单文件，不接收运行 `selected_designs`，也不产生阶段批准。

## 来源、缺项与验收边界

分别核实输入构造、reference、baseline 与固定实现，来源固定到实际字节；设计证据保留文件、行号和短引文。已有 schema 仅辅助阅读，事实以源码为准，表达依本任务冻结规则。[来源与证据](schema_docs/0.common.md#来源与证据) · [运行冻结身份](schema_extract/README.md#输入与输出)

**硬件与 GPU 边界。** 固定实现提取不要求 GPU 正确性验收或实测，也不将其列为待办；已有测试与测量只按实际覆盖范围保留。P1 按[硬件与 Wiki 规则](schema_extract/prompt/phases/01_contract.md#第-3-段设备能力实现栈与-wiki-目录)从固定材料填写设备、架构、共有能力、执行/存储范围、候选实现栈及成对模板库与 Wiki。常规阶段检查使用 `--read-only --skip-hardware`，P1 另查已填硬件与 Wiki 目录，由独立 reviewer 复核来源；缺型号、卡档或编译记录时记录具体缺口并继续有据内容。上述豁免不改变普通设计、优化或实现任务的验收要求。[检查边界](schema_template/README.md#校验边界)

**来源缺项判定。** 缺项是否阻塞，取决于当前阶段是否必须猜测计算、数值或设计（细则见[来源缺项](schema_extract/REVIEW.md#来源缺项)）：

- 外部验收器给出完整比较公式时如实写出；若任务数学、IO、副作用与参考入口均可确定，仅缺外部验收器的完整公式、相对误差基准、归一化或检查路由（如只给出 `atol/rtol` 或 `relative_to` 等局部标签），则在对应 `Golden_reference.Tolerance` 保留[验收来源记录](schema_docs/1.contract.algorithm_requirement.md#固定实现提取中的验收记录)——写清已知项与缺失定义，注明不套用默认简写、不自推组合公式、不挪入 `Gap`——说明限制后可继续，P6 复核该缺口未被用作保证。
- 关键计算、数值或设计事实必须靠猜测时，阻塞具体范围；已知事实写错或遗漏则退修。可用材料仍须读取。

**源实现缺陷与批准边界。** 实现覆盖不足如实注明，不缩小共享 Contract 或虚构 fallback。有据的低层源缺陷可记录、归档并继续忠实提取，批准仍要求本阶段内容完整且符合规范（见[源实现缺陷与设计分流](schema_extract/REVIEW.md#源实现缺陷与设计分流)）。

提取批准不证明源 kernel 正确或已复现原验收器；产物后续用于新建设计、优化误差预算或实现验收时，仍须由任务方给出或确认完整判据。确实不同的外部任务才拆成不同算子；来源明确的转录错误可直接改正，真实外部任务或固定来源改变时按[定点返回](schema_extract/prompt/operations/reopen.md)交 Supervisor 另建运行。

## 框架问题分流

当前算子的实现差异、材料缺项与待修转录留在既有回执与问题记录。共享规范、检查器、资料或流程造成错误、遗漏或重复劳动时，先核实已有规则，再按[回执协议](schema_extract/tools/README.md#回执与短交接)提供稳定标识、可复查反例、最小改动及不改的影响；无合格发现则继续当前工作。

worker 与 reviewer 只在回执中提报候选，不写台账、不增设 schema 字段或固定报告文件。Supervisor 通过[维护入口](schema_extract/issues/README.md)按稳定标识与根因查重、记录决定并组织修复与验证；修复后是否续接或另建 run 按 [Supervisor 手册](schema_extract/README.md#恢复与交付)执行。
