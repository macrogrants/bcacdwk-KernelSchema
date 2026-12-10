# 设计新算子的 schema

本流程供 Planner 从任务方给定或已确认的 Contract 出发，结合实际 workload、优化目标和硬件条件，形成可交给 Coder 实现的一套具体已选 Design；已有设计及实现反馈的迭代见[优化流程](OPTIMIZE_SCHEMA.md)。

**先决定计算方式，再决定工作组织，最后落实微流水线。** 每层先推导、写入并自检，再进入下一层，不一次填完三区后补理由。初版聚焦上层方向与收益代价；方向未定时只粗估下游可行性，不精调分块和流水。简单任务同样走此路径，不为凑形式增加改写、step 或专职角色。

逐层收束属于 Planner 自检，不要求先证明最优，也不增加审批：

- 路线已选且计算与所需能力有依据时，写明数值误差、实际并发驻留或性能的待验证条件及影响，继续下推；
- 路线未定时，先完成候选比较；
- 缺少决定语义或可实现性的关键依据时，先补足依据，只推进不依赖它的工作；
- 已有证据推翻当前方案，或下层发现上游前提有问题时，返回最早受影响的决定修正，再依次复查下游，保留未受影响部分。

## 独立自动化入口

```sh
python3 schema_design/design_schema.py --task path/to/task.md --out path/to/new-design
```

宿主固定 Task 与资料的原字节和来源、生成 `input/wiki-directories.md`、发现近邻，并在收稿后执行规范化与严格重读校验。有可用近邻且调用余量大于 1 时，Planner 先选至多三个互补近邻（无适用近邻也可直接设计），再在候选目录内逐层写入 YAML 与 `dispatch.yaml`，仅按具体诊断在有限额度内修稿。CLI 参数、连接限制、产物与交接见[独立 Design 说明](schema_design/README.md)。

本入口只消费已有固定验收参考、案例与误差判据，不生成 oracle，也不设独立 Reviewer 或效果验收。缺少 eval 包、但 Task 已明确语义、固定验收参考入口与误差判据时仍可完成设计；阻断必要决定的缺项经 `missing[]` 如实返回。

## 1 接收 Contract，建立设计起点

已有 `root.yaml` 时直接读取给定 Contract。尚无 `root.yaml` 时，手工首写按[模板说明](schema_template/README.md#1-确认资料与范围)建目录并从模板起步，独立自动入口由宿主创建全新输出目录；将任务方已确认的算法要求、固定验收参考入口、误差判据及硬件环境如实填入 `root.yaml`。缺少固定验收参考入口时，按 [DOC 1](schema_docs/1.contract.algorithm_requirement.md#golden_reference) 由任务准备阶段补齐并固定版本，Design 不生成 oracle，也不以空值或虚构入口占位，缺项如实回报。若复用提取材料而 `Tolerance` 仅为未给完整公式的[验收来源记录](schema_docs/1.contract.algorithm_requirement.md#固定实现提取中的验收记录)，或前提缺漏、冲突，按[修改权限](README.md#2-schema-是什么)向任务方确认。

首写硬件规格时，`Architecture` 写已确认设备的家族或 SM，`Feature` 按该设备资料逐项写明同设备共享的能力与边界，`Language` 采用任务已选的设备端计算语言；若引用固定实现候选，核对其实际计算体与构建入口，工具链版本只采信同候选记录（未记录版本时可只写已知工具名）。隔离 Planner 查宿主提供的 `input/wiki-directories.md` 填 `Wiki`：`Wiki.Sota.Kernel` 固定填写 `/KernelSchema/kernel_wiki`，`Wiki.Sota.Schema` 固定填写 `/KernelSchema/schema_wiki`（隔离运行中宿主据此与显式近邻发现候选，供 Planner 选材并读取固定快照；持有 checkout 时可直接查阅两库）；其他目录按已确认卡型、栈与采集情况选择，范围仅确定到上级时填该上级目录（见 [DOC 2 目录格式](schema_docs/2.contract.hardware_specification.md#引用格式)）。

核对外部计算、全部输出与副作用、有效域、精度与验收要求及设备与已选实现栈边界：省略的输入 `range` 按 [DOC 1 默认值域](schema_docs/1.contract.algorithm_requirement.md#rangedefault-与空值)解释，默认计算精度与输入 dtype 按[数学约定](schema_docs/1.contract.algorithm_requirement.md#数学表达与参考精度)核对，硬件规则见 [DOC 2](schema_docs/2.contract.hardware_specification.md)。区分契约保证与未给出的输入分布、相关性或布局条件；不从案例或源码重定义任务，不缩小有效域或放宽误差迁就方案。

从原任务说明明确代表性 workload、优先 shape、优化目标、要求实现的范围与计量边界（随 Task 或交接保留，不在 `CONTRACT` 中自增字段）。先围绕主要 workload 逐层形成 `root` 的一套具体方案，不急于按 shape 拆节点（`root` 定位见 [common](schema_docs/0.common.md#文件与共享-contract)，配置取值与输入工作量差异见[差异规则](schema_docs/0.common.md#参数变化与结构变化)，创建或续写任务见[模板说明](schema_template/README.md#2-创建文件或进入已有任务)）。

围绕当前判断查资料：能力与容量看 `Wiki.Hardware`，相对代价看 `Wiki.Microbench`，已选栈能否表达所需保证看 `Wiki.Programming`；能力存在、资源够用与工具链支持分别核实。资料不足时按[缺项规则](schema_template/README.md#1-确认资料与范围)说明受影响的决定（条件字段见 [DOC 2](schema_docs/2.contract.hardware_specification.md#条件字段)）。查阅 `Wiki.Sota.Schema` 或 `Wiki.Sota.Kernel` 时，先核对任务域、环境、精度路径、来源限制与验收状态，只采用在本任务成立的决定与证据；案例提供候选，不规定唯一答案。

持有 checkout 的准备者可按设备、编程栈或工具采集版从 [GPU Wiki](gpu_wiki/README.md) 摘取原文、适用条件和必要表行，随 `--reference` 交给隔离 Planner，并在交接中指明所支撑的节点、Design 动作或 `REALIZATION.Require`；算子参考入口沿用任务方确认的固定源码（方法见[从 GPU Wiki 准备普通资料](schema_design/README.md#从-gpu-wiki-准备普通资料)）。

## 2 先完成数学改写

从 Contract 的计算建立直接求值的参照：识别独立轴、归约、递推、访问关系与中间量，明确哪些量物化，估计主要计算、传输和依赖成本。再联系硬件中充裕与稀缺的资源寻找改写机会：能否避免计算或物化，改变表示和结合顺序，缩短依赖链，让独立输出共享输入或中间结果，或把工作转移到更合适的计算单元；精度预算是否支持更便宜的数值路径。原有算子边界和数据表示也可以重组；进一步推导见 [DOC 3](schema_docs/3.design.math_reshape.md#设计着眼点)。

比较有理由的候选，按任务的计量边界把新增预处理、物化、辅助提交和合并一并计入，结合硬件代价判断瓶颈是否转移；缺少可靠数值时可用符号、范围或盈亏条件，不把有利假设当成普遍收益。此时只做筛选方向的执行粗估，据此选定主路线；没有值得采用的改写时保留 Contract 计算并说明判断，近似或求值顺序改变带来的精度取舍在本层决定。

**写入 `DESIGN.Math_reshape`。** 从输入写到全部输出，落实实际计算、数值路径、状态及逻辑寿命、物化决定和下游接口；未改写的计算引用 Contract。本层固定的常数或封闭定义式填入 `value`，留给下游选值的参数说明约束并按[绑定规则](schema_docs/3.design.math_reshape.md#引用与缺项)用 `bind:` 交接。数学账本按 [DOC 3 的口径](schema_docs/3.design.math_reshape.md#账本)记录相对基线的收益与代价；分块和局部执行造成的成本在后续层落实。

写入后核对数学关系和有限精度求值：结合契约输入范围与有效分支，检查中间量范围、累加/缩放/窄化/归约顺序及实际参与计算的掩码和补齐影响（输入有限、输出有界或保留 FP32 均不自动保证中间状态安全）。对能推翻方案的疑点先做推导或局部核对，不把可分析风险笼统推给实现验证；验收仍使用原 Contract 的[误差判据](schema_docs/1.contract.algorithm_requirement.md#误差判据)。输入到输出的关系、数值路径、边界与状态寿命明确且主路线有依据后，进入调度。

## 3 再完成分块与工作调度

以已确定的数学值和依赖为前提，决定一份可独立分配的工作：哪些轴切开，哪些保留为局部迭代，工作内复用什么，切分后产生的部分结果由谁合并。再确定 worker 的组成、工作数量、排列、分配与接续，方法见 [DOC 4](schema_docs/4.design.work_schedule.md#设计着眼点)。

把复用、并行度、负载均衡和交接成本放在一起比较：结合硬件规格、数据块的 `shape / dtype` 与同时存活状态粗估片上容量和实际并发驻留（不直接等同于提交的 `Worker_count`），检查工作数量、迭代长度差异与尾部空置。更大分块可能增加复用却降低并行度；切分归约可能增加工作，同时带来重复读取、部分结果与合并成本。先形成宏观工作组织，不展开逐线程布局、缓冲槽位或屏障编号。

**写入 `DESIGN.Work_schedule`。** 固定本层负责的分块参数及上游绑定，为全部数学计算（含辅助工作与合并）安排工作归属、worker 映射、排列分配、退出和 `Flow.Launch` 提交关系，明确 `Flow.Handoff` 的生产消费区域、存续及必要初值。

进入流水前，核对工作覆盖、分配与退出（含退出及回收局部资源前相关在途操作结束的要求）、合并执行者与交接关系，给出粗略资源预算，并将分块造成的重复计算、读取及交接开销带回整体成本比较。若分解无法提供合理并行度、复用不成立或新增开销抵消收益，先调整工作边界；涉及计算、状态或物化改变时回数学层修正。

## 4 最后完成微流水线

在已确定的 worktile、worker 和工作序列内，安排执行角色、动作、局部循环、数据发布和存储复用。先估计每轮主要执行资源的负载，再沿依赖判断哪些搬运或计算值得重叠；角色拆分和缓冲加深要连同同步、容量及驻留代价考虑。方法与语义见 [DOC 5](schema_docs/5.design.tile_pipeline.md#设计着眼点)。

**写入 `DESIGN.Tile_pipeline`。** 沿每个值的生产、全部消费和覆盖关系，声明 `Using_verb` 动作白名单、`Pipe`、`Waiting` 及必要的 `Storage / Index / Event`。首版先做到完整可实现；简单协作可用单个 `MAIN` role，有明确收益时再拆分角色、加深缓冲或分段发布。数学与工作边界沿用上游，不在动作契约中重选精度或算法。

写入后核对首轮、稳态、末轮、worker 退出收尾及跨工作接续：数据就绪（`Prepared`）不等于存储可覆盖（`Released`），一名消费者读完也不等于全部读者完成；确认声明窗口内的等待均有有效前驱、存储不过早覆盖。role 成员并集只统计承担已登记动作的执行者（不为闲置单元虚构 role）；将实际启动规模、角色寄存器预算与存储需求带回调度的容量、驻留与成本估算核对。局部安排不能满足上层条件时返回最早受影响层，保留未变设计。

## 5 完成交接、检查与交付

从 Coder 视角沿输入、计算值、工作实例和动作贯通读一遍，确认关键设计无需实现者补选。按 [DOC 6](schema_docs/6.realization.md#先做删除测试再判断强度)填写必要的 `REALIZATION`（`Require / Prefer / Forbid`），将上游尚未完整表达的原语保证、实际启动规模、资源分配预算及有成本依据的优先选择交接清楚；无新增信息时直接省略。实现条件须与 Contract 相容，不得新增输入限制或改换已选环境。

`root` 的主要计算、工作归属和协作清楚后，判断是否需要其他具有独特价值的完整方案并存（含 `root` 至多十份，见 [common 节点规则](schema_docs/0.common.md#派生节点与-dispatch)），逐层完成选定方案，相同整区直接 `from`；各节点在自身 YAML 中写定本次选择与 `META_DATA.Dispatch.when`（仅单 `root` 覆盖整个 Contract 时可省 `META_DATA.Dispatch`）。在 `dispatch.yaml` 中，将各完整节点登记到 `designs`（写 `method`、`workload` 及存在直接派生时的 `parents`）；相对基线的参数、局部变化或组合记入 `changes`；重叠、缺口及已研究但未展开的独立方案记入 `coverage`；仅在对应已有固定源码时于 `code_selects` 记录实际选路判断与去向。交付须覆盖全部必要合法域与分支，重叠域的实施优先顺序写在 Task 或交接（`root` 不隐式兜底，文件顺序和测试样本不替代选路或任务合法域）。[索引规则](schema_docs/0.common.md#选择条件与索引)

运行[模板检查入口](schema_template/README.md#4-检查与处理反馈)自动规范化并校验结构与关联；复核 warning 修改，按诊断精简超长正文并处理语义或引用问题，再人工核对数学、资源、依赖和跨区接口。中间稿可暂未完成下游，不为通过检查跳层补假占位；检查提前结束时说明已查范围与未执行部分，结构通过不代替设计正确性与实现验收。

按[模板交付规则](schema_template/README.md#5-交付)交付任务目录，并随原任务材料或本轮交接说明保留当前采用的 workload、优化目标与计量范围。向 Coder 明确本次所选主路线、实现范围与节点适用域、完整来源身份、检查结果，以及仍需验证的数值或性能假设（区分推导与实测）和触发退回哪一设计层的条件。关键决定尚未落实时，明确标为草稿并列出缺口；无需新增固定报告，收到实现证据后进入[优化流程](OPTIMIZE_SCHEMA.md)。
