# KernelSchema

本仓库设计一套描述 GPU kernel **流水线设计**的 schema：用结构化的 YAML 帮助 Agent 思考、表达和交流一个 kernel 要算什么、数学上怎么改写、工作怎么分配到硬件、微流水线怎样推进计算与复用资源，以及实现时必须遵守的条件。schema 位于所有 GPU 编程语言之上，由 Planner 填写、Coder 据此实现、人类专家审阅；YAML 最终供 Agent 和人阅读，不会被编译。

Kernel Schema 的核心出发点在于：压缩是智能的基础，对语义、数学与算法的压缩本身就对应着新的知识、关系和信息。正如真随机数以不可压缩性衡量最大熵，schema 旨在用精简凝练、可组合表达的结构，最大限度抽象一个 Kernel 的核心信息——即算子的压缩。

本页是全局导引：按当前需要选择[任务入口](#任务入口)推进写作或评测，或直接进入[依据检索与案例](#阅读入口)查硬件、算子与已有设计。字段语义由 `schema_docs` 定义，骨架与统一检查入口 `check_yaml.py` 在 `schema_template`。检查器自动规范化可确定的写法，但只落实可机械判定的结构与关联要求，不反向增加设计义务；案例也不代替规范。

## 任务入口

执行写作、提取或评测任务时，先按当前输入选入口，再沿问题查阅规范、源码或资料：

| 当前任务 | 入口 | 交付什么 |
| --- | --- | --- |
| 从固定 SOTA kernel 及相关材料离线提取 schema，或维护未交付提取 | [提取 schema](EXTRACT_SCHEMA.md) | 忠实于选定实现、可追溯的具体完整设计、变体目录与必要缺口说明 |
| Planner 按给定或已确认的 Contract 设计新算子 schema | [新建设计](DESIGN_SCHEMA.md) | 逐层完成的首版具体设计、必要目录记录及待验证判断 |
| Planner 根据已有 schema 与实现反馈迭代优化 | [优化设计](OPTIMIZE_SCHEMA.md) | 有依据的设计修订（或保留原设计的结论）、影响范围及下一轮验证要求 |
| Coder 根据选定 schema 从零实现，或修改、调优 kernel | [实现 schema](IMPLEMENT_SCHEMA.md) | 对应设计版本与来源身份的代码、验证结果及有据反馈 |

只查硬件规格、微测、算子证据或已有设计 → 直接进入 [GPU Wiki](gpu_wiki/README.md) · [Kernel Wiki](kernel_wiki/README.md) · [Schema Wiki](schema_wiki/README.md) · [Template 案例](schema_template/examples/README.md)（分组说明见[阅读入口](#阅读入口)）。

- **准备 Task 与 Contract：** `CONTRACT` 由任务方给定或确认（提取按固定来源建立）。新算子尚无 `root.yaml` 时，将明确的算法要求、**固定验收参考入口**、误差判据与硬件环境作为 Task 交给[新建设计](DESIGN_SCHEMA.md)，按[模板说明](schema_template/README.md#1-确认资料与范围)形成 Schema。代表性 workload、优化目标与计量范围随原任务材料或本轮交接说明保留，不在 YAML 中自增字段。
- **缺项由谁报告：** 已给出固定验收参考入口与误差判据、**仅缺 eval 包**时，仍可先完成 Design，后续由 Implement 具体报告缺项；**缺固定验收参考入口或误差判据**（或前提未定、冲突）时，由 Design 如实报告缺项，并继续推进不依赖该缺项的工作。Planner 与 Coder 不自行设定任务、生成 oracle 或放宽验收。
- **设计推进顺序：** 新建与优化均由 Planner 按“数学改写 → 工作调度 → 微流水线”逐层收束并写入；下层发现前提问题时，返回最早受影响的上层修正并复查受影响部分。分区职责与修改权限见[分区总览](#2-schema-是什么)。

**离线提取（Schema Extract）：** 唯一入口 `schema_extract/extract_yaml.py` 执行六阶段提取、独立审阅、按实际来源返回与 Runner 原子发布（默认 Claude Code `qwen3.8-max[1m]` / `max`，各阶段与角色独立会话；Codex 可显式指定）。Linux 环境与命令见 [Supervisor 手册](schema_extract/README.md#开始一次试用)，角色与权限见[执行协议](schema_extract/tools/README.md#运行恢复与维护)，输出目录见 [Schema Wiki](schema_wiki/README.md)。

- **交付凭据核对：** `ready` 仅表示当前 P6 终审通过；登记目录以 `published: true` 为准，另目录 `export` 以对应导出记录及目标 `.extraction/receipt.json` 为准；待发布或中断运行的排查与接续见[恢复与交付](schema_extract/README.md#恢复与交付)（`schema_wiki/` 现有 18 题目录下的 `.extraction/` 为迁移前旧凭据，见[凭据说明](schema_wiki/README.md#迁移前凭据与历史入口)）。

## 独立 Design / Implement / Optimize / Workflow

四个功能目录提供源码 checkout 脚本，直接从本仓库定位规范与提示文件（不提供独立 wheel 或公共 Python API，host 无需 torch、Triton、Bench 或 Ray）：

- [Design](schema_design/README.md)：从 Task 和可用近邻写完整 Schema；
- [Implement](schema_implement/README.md)：按固定 Schema 由自有 coder 实现 Python `Model`，凭固定 eval 与目标环境经正式 Agate SDK 全案例评测并在同设计内修复；
- [Optimize](schema_optimize/README.md)：读取完整 Schema、代码与真实反馈，决定 `keep`、`repair` 或 `revise`；
- [Workflow](schema_workflow/README.md)：串联上述三个同一入口，按三种起点有限迭代并保留最后可用配对（固定两分支示例见 [vector_add](schema_workflow/examples/vector_add/README.md)）。

**按需安装依赖（Python 3.11+）：** 基础依赖为 `PyYAML`、`jsonschema`；含远端评测的 Implement / Workflow 需额外安装可选 `implement`（`atrex-gateway-client>=0.14.37`，经正式发行渠道安装，配置见 [Implement](schema_implement/README.md)）；CPU 测试按需附加 `test`：

```sh
python3 -m pip install .                  # 基础依赖（检查、Design、Optimize）
python3 -m pip install '.[implement]'     # 额外安装 Agate SDK（Implement / 带评测 Workflow）
python3 -m pip install '.[test]'          # 可选 CPU 测试依赖
```

```sh
python3 schema_design/design_schema.py --task T/task.md --out R/design
python3 schema_implement/implement_kernel.py --task T/task.md --eval-task T/eval --schema S --gpu L20D --out R/implement
python3 schema_optimize/optimize_schema.py --task T/task.md --schema S --kernel K --feedback F --out R/optimize
python3 schema_workflow/workflow.py --task schema_workflow/examples/vector_add/task.md --eval-task schema_workflow/examples/vector_add/eval --reference schema_workflow/examples/vector_add/environment.json --reference schema_workflow/examples/vector_add/triton_3_7_1_language.json --gpu L20D --out .schema_workflow/runs/vector_add-new
```

**通用调用约定：**

- **参数与目录：** 默认沿现有 Claude CLI 连接配置使用 `qwen3.8-max[1m]` / `max`（`--timeout-s` 默认 3600 秒）；新建运行可用 `--model` / `--effort` / `--timeout-s` 覆盖，并可重复传入 `--reference` 普通参考资料（[从 GPU Wiki 准备普通资料](schema_design/README.md#从-gpu-wiki-准备普通资料)）。新运行的 `--out` 必须全新；详细参数与恢复边界见各模块页。
- **输出与退出码：** 运行初始化并落盘结果后，`stdout` 仅输出绝对 `result.json` 路径，退出码 `0/1/2` 对应 `complete / incomplete / interrupted`。启动前输入预检失败、运行目录锁冲突或非法恢复拒绝同样以 `2` 退出，但不输出新 `result.json` 路径。
- **结果边界：** 材料不足与未结清评测如实保留，Schema 写成不等于 kernel 已验证。

## 术语

- **Planner**：做设计的 Agent 或人，唯一能修改 Design 区，并填写 `REALIZATION` 的 `Require / Prefer / Forbid`。
- **Coder**：按 Contract 已选的实现栈把设计实现成代码的 Agent。
- **schema**：既指这套描述语言（分区与字段规则），也指针对某个计算任务填好的设计实例；一份完整 YAML 也叫 **plan**。每份 plan 表达一套具体已选设计，可以包含多次计算 kernel 提交；从任务的 `dispatch.yaml` 查设计与变体。[节点与索引规则](schema_docs/0.common.md#派生节点与-dispatch)。
- **template**：`schema_template` 提供待填写骨架与统一检查入口；内部机器规则检查字段、必填条件和可校验关系。
- **wiki / microbench**：完整的硬件资料、指令手册，以及吞吐与延时的实测结果；schema 只引用，不抄录。按卡型、指令、性能工具或编程问题查阅 [GPU Wiki](gpu_wiki/README.md)。

## 1 背景与动机

Kernel Agent 有两个普遍问题：**难以优化**——无法判断结果是否接近最优，长程任务高度依赖 LLM 自身的能力，很难突破平台期；**难以维护**——全部交给 Agent 后，人类专家无法观察、判断和介入，结果是黑盒，难以沉淀成可学习的 wiki。

根源是把**策略意图**和**代码实现**混在了一起。策略意图本质是数学问题：在给定的算法要求下，怎样最好地安排硬件资源、吞吐、内存与计算顺序；它是高层的、与具体 GPU 语言无关的，用结构化文本就能表达，也正是人类专家最擅长判断、最容易介入的 “taste”。代码实现则是 CuTe、CUDA、Triton 等语言的工程细节。两者混在一起时，每换一个策略就要推倒代码重来，Agent 因此过早收敛到局部最优。而好的流水线是 SOTA kernel 的必要条件：代码只能逼近一个设计的性能上限，不能凭空创造数据复用、并行度与流水重叠。

把两者分开，就要回答一个核心问题：

> 是否存在一个比源码明显更紧凑、更可解释，同时又保留绝大多数一阶性能因果的 **Pipeline IR**？

也就是说，这个中间表示能否成为性能的 “近似充分统计量”：同一流水线下，不同合格实现的性能差异相对可控；不同流水线之间的差异显著更大；据此就能判断候选方案的相对优劣；代码则可被验证为该流水线的一个 refinement。本仓库的 schema 就是这个 Pipeline IR 的候选。阶段性目标是：完备且唯一地表达主流 kernel（FA3/4、MoE、GEMM、MLA、GDN、KDA 等），人类能读懂并据此确定流水线，且词汇尽可能精简，不膨胀成又一门 DSL。

## 2 schema 是什么

**角色。** 两份 Contract 由任务方给定或确认（提取按固定来源建立），定义算法任务、硬件能力与已选实现环境，不随 Design 选择增删。Planner 在此基础上设计，唯一能改 Design 三区并填写 `REALIZATION` 的 `Require / Prefer / Forbid`；Coder 在固定的硬件、算法与设计下实现，仅可在 `REALIZATION.Feedback[]` 中追加针对 `Prefer` 且带真实实验证据的替代选择；人类专家随时介入把握方向，审阅 YAML 及目录中的设计记录，不介入代码。协作方式介于 vibe coding 与全自动 loop 之间。

**分区。** 一份完整有效 plan 分为 Contract、Design、Realization 三部分、共六个子区，依次对应 `schema_docs/1–6`；此外开头有一段 `META_DATA`（任务名、设计出处、完整设计身份与范围、修订号），不属于 Contract。共享 Contract 与 Design 的本地定义或整区引用遵循 [common](schema_docs/0.common.md#文件与共享-contract)。

| 区 | 子区 | 记录什么 | 修改权限 |
| --- | --- | --- | --- |
| Contract | [CONTRACT.Algorithm_requirement](schema_docs/1.contract.algorithm_requirement.md) | 算法要求：从外部看，算子必须满足的输入、输出、数学关系与验收判据 | 任务方给定或确认（提取按固定来源）；Planner 与 Coder 不可改 |
| Contract | [CONTRACT.Hardware_specification](schema_docs/2.contract.hardware_specification.md) | 目标设备的执行单元、核心能力与边界、已选实现栈和当前 checkout 的 Wiki 目录（`/KernelSchema/<仓内目录>`） | 同上 |
| Design | [DESIGN.Math_reshape](schema_docs/3.design.math_reshape.md) | 数学改写：结合硬件相对代价，对实际求值、精度路径与物化状态做的改写 | 仅 Planner 可改，Coder 遵守 |
| Design | [DESIGN.Work_schedule](schema_docs/4.design.work_schedule.md) | 工作调度：计算如何切成独立工作、映射到执行单元并安排排列、分配与交接 | 同上 |
| Design | [DESIGN.Tile_pipeline](schema_docs/5.design.tile_pipeline.md) | 微流水线：worker 内执行角色的动作、依赖、片上存储复用及跨工作接续 | 同上 |
| Realization | [REALIZATION](schema_docs/6.realization.md) | 实现交接：上游尚未表达的必要原语、预算兼容条件与有成本依据的优先选择 | Planner 填 `Require / Prefer / Forbid`；Coder 仅可追加 `Feedback[]` |

Design 三区按计算方式、工作组织和局部执行排列：`Math_reshape` 先定下有哪些量、计算依赖、哪些量跨迭代携带、哪些中间量物化，`Work_schedule` 与 `Tile_pipeline` 再分别表达宏观工作组织和局部执行约束。优化收益取决于具体任务与证据，不由所在层级决定。

通用 YAML 写法、元数据与任务组织见[公共约定](schema_docs/0.common.md)。

## 3 编写原则

1. **奥卡姆剃刀，less is more。** 删掉不影响设计理解的一切；判断标准是 “删掉它，读者会不会读错或漏掉设计”。
2. **一个决定只写一次，写在唯一合适的位置。** 下游直接引用，不重述、不改义；同一个对象在各区用同一个名字。
3. **定量、可核对。** 收益与代价写成能核对的事实（计算量、访存量、误差界等），不写 “更快”“优化访存” 这类口号。
4. **抓大放小。** Planner 必需的内容不能漏、不能错；设计决定在 Design 中表达，普通实现细节留给 Coder。
5. **有约束力的是具体决策，不是名称。** `persistent`、`CLC`、`online softmax` 这类名字只帮助理解，不能代替具体规则。

## 4 仓库结构与阅读顺序

```text
.
├── README.md            全局导引与任务分流
├── EXTRACT_SCHEMA.md    从固定源码与材料提取设计
├── DESIGN_SCHEMA.md     按给定或已确认的 Contract 逐层设计新算子
├── OPTIMIZE_SCHEMA.md   判断实现反馈，逐层迭代已有设计
├── IMPLEMENT_SCHEMA.md  将 schema 落实为 kernel，验证并反馈
├── schema_design/       Task、近邻选材与完整 Schema 写作
├── schema_optimize/     代码与实测反馈驱动的 keep / repair / revise
├── schema_implement/    自有 coder、同设计修复与正式 Agate 评测
├── schema_workflow/     同入口的有限编排、恢复与唯一 vector_add 示例
├── schema_extract/      六阶段与审阅提示、Runner 执行协议、恢复维护与发布
├── schema_template/     共用的 YAML 操作与检查
│   ├── README.md        创建、修订、检查与交付
│   ├── starter.yaml     当前字段的待填写骨架
│   ├── check_yaml.py    统一规范化、检查与按需绘图入口
│   ├── tools/           只读规则、有限图模块、维护说明与测试
│   └── examples/        四个案例、九份完整设计、变体目录与有限事件图
├── schema_docs/         公共约定与六个区的字段规则、设计指导及局部示例
│   ├── 0.common.md
│   ├── 1.contract.algorithm_requirement.md
│   ├── 2.contract.hardware_specification.md
│   ├── 3.design.math_reshape.md
│   ├── 4.design.work_schedule.md
│   ├── 5.design.tile_pipeline.md
│   └── 6.realization.md
├── gpu_wiki/            硬件规格、编程栈、微测与性能分析工具资料
├── kernel_wiki/         算子实现与证据库；README、分类索引与本地检索入口
│   ├── aka-cuda-operators-20261030/operators/  44 题主批次，按功能与稳定 ID 组织
│   └── aka-four-problems-20261019/            Template 四题固定来源快照
├── schema_wiki/         按 catalog 镜像的提取输出目录与导航
│   └── <batch>/operators/<family>/[<subcategory>/]<task>/
│                       未提取目录以 .gitkeep 占位；已发布目录含 root.yaml / <id>.yaml + dispatch.yaml
├── report/              技术报告 LaTeX 源、原生 TikZ 图与分发 PDF
└── schema_discussion/   历史档案、已关闭专题与过往实施记录
```

- `kernel_wiki` 保存任务与实现，`schema_wiki` 接收提取或撰写的设计；输出路径按 `kernel_wiki/catalog.json` 的 `paths.readme` 父目录镜像，具体操作见[输出目录导航](schema_wiki/README.md)。设计来源仍以 `META_DATA.Source` 等实际引用为准。
- 任务目录中的文件身份、共享 Contract 与派生关系见[公共约定](schema_docs/0.common.md#派生节点与-dispatch)。
- [独立 Implement](schema_implement/README.md) 消费固定参考、案例和比较器；构建、测试与测量以任务及正式 SDK 可表达的入口为准。

### 阅读入口

**执行任务：** 从上方[任务入口](#任务入口)开始，不需要先读完全部规范。创建、修订或检查 YAML 时进入[模板说明](schema_template/README.md)的对应小节；字段与设计问题由流程引向相应 DOC。

**系统学习：** 希望先理解整套表达时，按以下顺序阅读：

1. [公共约定](schema_docs/0.common.md)：共用写法、身份、引用与共享 Contract。
2. 按上方分区表依次读第 1–6 篇：先 Contract，再 Design，最后 Realization。各篇的“核心思想”与设计指导解释如何思考，字段表和结构轮廓用于查阅，局部片段解释具体用法，不组成完整算子。
3. 选择一个任务入口开展具体工作，按模板说明完成创建、检查与交付。

**依据检索与案例查阅：**

- **硬件与工具资料：** [GPU Wiki](gpu_wiki/README.md)（设备规格、编程栈、微测与性能分析工具）。
- **教学与模板案例（4 题 / 9 份设计）：** [Template 示例索引](schema_template/examples/README.md)，沿各案例 README、dispatch 和 YAML 阅读；源码与历史验证来自独立的[四题固定快照](kernel_wiki/aka-four-problems-20261019/README.md)（[来源索引](schema_discussion/template_examples_20261117/SOURCES.md)）。
- **44 题主批次与已收录设计：** [Kernel Wiki](kernel_wiki/README.md) 提供[分类总索引](kernel_wiki/CATALOG.md)、[精度／阶段／来源检索](kernel_wiki/FACETS.md)与[验证状态说明](kernel_wiki/EVIDENCE.md)；其已收录设计与输出目录见 [Schema Wiki](schema_wiki/README.md)（现收录 18 题 48 份设计）。四题快照与 44 题主批次的源码及验证证据互不混用；复用前核对实际源码身份与实验范围。

**报告与历史档案：** 编译或编辑技术报告见 [report/README.md](report/README.md)；已关闭专题与过往实施记录见 [Discussion 索引](schema_discussion/README.md)（含 2026-11-22 [独立模块实施与实测记录](schema_discussion/standalone_modules_20261122/EXECUTION.md)）及[历史材料档案](schema_discussion/archive/README.md)。

维护规范或检查器时，再读 [tools/README.md](schema_template/tools/README.md)。

## 5 现状与 TODO

**已有：** 四个任务入口、串联独立能力的 Workflow、公共约定与六分区文档、`schema_template` 骨架与检查器（含正反例测试）、4 个 Template 案例（9 份完整设计与有限图），以及 `kernel_wiki` 的 44 个算子和 `schema_wiki` 对应的 44 项目录（现已收录 18 题 48 份设计）。检查方法与校验边界见[模板说明](schema_template/README.md#校验边界)；文档中的局部示例仅用于解释 schema，不承担完整算子设计或性能验收。

统一入口的[微流水线图选项](schema_template/README.md#微流水线图)在其支持的协议内按展示规模展开各工作阶段的动作和依赖，检查重复动作、悬空引用、成员匹配与依赖环，并在请求的 YAML 旁生成同名 PNG。它不解析文字契约，也不证明跨工作阶段的活性或全部存储复用安全。

**TODO：**

- **执行器验证**：目标 Linux 运行环境见[开始试用](schema_extract/README.md#开始一次试用)，离线测试与 Reviewer 能力回归方法见[离线验证与能力回归](schema_extract/tools/README.md#离线验证与能力回归)；继续补充真实 CLI 与受控全链路的运行验证记录（与离线测试、正式算子提取分别记录）。
- **案例资料与来源缺口**：继续补齐设备与软件资料，并核实源码中未获保证的关系，具体边界见[示例索引](schema_template/examples/README.md)；数值及性能验收按相应任务执行。
- **更多转写与精简**：转写更多 SOTA kernel，收敛到最小交集原语。
- **检查器与评估器**：在现有结构、具名关系及有限工作阶段内依赖检查之上，继续完善资源记账、跨工作阶段与更大规模的合法性和活性分析，以及尽量保序的性能估算。
