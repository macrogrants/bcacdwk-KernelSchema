# Dispatch 设计与提取方法（历史记录）

本目录记录当时的规则落地：每算子含 root 最多十份具体完整设计，其他配置参数、局部变化和组合记在当时的 `dispatch.md`；共同区域直接 `from`，plan 不容纳备选配置选路。

现行规则以 [common](../../schema_docs/0.common.md#选择条件与索引) 为准；提取方法见 [EXTRACT_SCHEMA](../../EXTRACT_SCHEMA.md)。后续格式试验仅作[历史资料](../README.md)。

## 当时落地

- [落地结果与四轮验收](concrete_design/README.md)
- [详细实施方案](concrete_design/PLAN.md)
- [用户约束与本轮范围](concrete_design/BRIEF.md)
- [当时的执行器对齐状态](https://github.com/bcacdwk/KernelSchema/blob/be4fc4880a7f31e8c9cfc5a75880a99096084ee8/schema_extract/EXECUTOR_ALIGNMENT.md)：该轮只改文字，代码、starter、旧实例与运行状态未迁移

当时由 common 定义所有作者共用的设计身份和记录规则，extract 的阶段提示负责源码识别与推进。六阶段保留，P2 先识别机制再选 root，P4 整理有限目录与变体，P5 只写选中代表，P6 独立审完整集合及正式记录。

## 前期研究材料

以下文件保留各轮当时的判断与证据，候选意见与落地结果均按各报告的时代和范围解释。

| 材料 | 内容 |
| --- | --- |
| [初始问题定义](00_problem.md) | 最初的职责混合与判断假设 |
| [MoE 证据](01_moe_evidence.md) | 初始显式配置与后续默认范围、组合矩阵、源码差异和成本边界 |
| [十算子对照](02_ten_operator_evidence.md) | 可合并特例、局部创新及整体协作反例 |
| [设计身份研究](03_design_identity.md) | 完整方案、范围、root 与来源关系的初期候选 |
| [共享与记录](04_sharing_and_records.md) | 整区复用的实际机会与局部说明试写 |
| [反例审计](05_adversarial_review.md) | 数值、在途访问、来源保证与记录边界 |
| [目录试写](06_case_trials.md) | MoE、FA4 早期候选目录，未迁移完整 YAML |
| [主代理前期审阅](REVIEW_NOTES.md) | 关键数据复核与当时的取舍 |
| [前次文档审阅](docs_review/README.md) | 上一轮 common 落地与独立演练 |

MoE 初始 60 份与后续 154 项计划的实现选择范围不同，不能作为同范围压缩对照；该轮未声称这批旧产物已经迁移或全部组合已验证。
