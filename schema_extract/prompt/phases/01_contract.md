# P1：共享 Contract

本页完成第 1–3 段，为算子建立任务元数据与共享 Contract；建立 `root.yaml` 不代表已选定 root Design（代表在 P2 选择）。

## 准入与应读材料

输入含算子身份、固定实现入口、IO、输入构造、reference、数值验收材料、适用范围、可写路径与 `<wiki-directories>`；续修时另读当前 root 草稿与反馈。缺必需材料时先定位缺项与影响，继续不受影响部分，不假定来源已核实。

应读规范：[公共约定](../../../schema_docs/0.common.md)、[算法要求规范](../../../schema_docs/1.contract.algorithm_requirement.md)、[硬件和 Wiki 目录规则](../../../schema_docs/2.contract.hardware_specification.md)、[starter](../../../schema_template/starter.yaml)及[模板资料与创建规则](../../../schema_template/README.md#1-确认资料与范围)。固定源码沿任务说明、IO、输入构造、reference 与验收入口定向读取。

## worker：可写范围与操作

仅可写 `root.yaml` 的任务元数据、`CONTRACT.Algorithm_requirement` 及硬件区 `Device`、`Architecture`、`Execution`、`Feature`、`Stack.Language`、`Stack.Toolchain`、条件字段 `Stack.Template` 与 `Wiki`。首写直接在 Runner 预备的 `root.yaml`（由 `starter.yaml` 初始化）填授权字段，Design 暂留 starter；续修或维护在当前草稿上只改本次授权字段。

### 第 1 段：元数据

从任务要求与外部 IO 识别矩阵收缩、归约、状态递推及组合，初分独立轴与依赖；分清 reference、baseline 与固定实现，核实任务允许输入与实现支持范围。仅外部要求无法共用时才提拆算子，实现限制与设计数量不改任务身份。

按公共约定填 `META_DATA`：`Name` 与 `Describe` 描述计算任务（不含 tile、架构或分支）；`Source` 填本次固定实现入口 `repository@ref:path::function`（不伪造 ref，来源或入口缺失交 Supervisor 补齐）；`Version` 首稿为 1，后续内容修订按[版本规则](../../../schema_template/README.md#3-填写与修订)递增。root 的最终来源与承担范围待 P2 选定代表后复核。

已有非 root 草稿时，更正共享 `Name` 或 `Describe` 仍只改 `root.yaml`，Runner 会在候选事务内将规范化后的两字段同步到已有非 root 草稿并逐文件递增 `Version`（保留原稿、正文与来源）。reviewer 核对最终快照全部 YAML 的两字段并逐文件交 `artifact_evidence`；批准只覆盖 P1 共同前提，不批准未完成 Design。既有正文随后按受影响上下文复核，P5 不得自行修改两字段。

### 第 2 段：算法要求

在 `CONTRACT.Algorithm_requirement` 中沿任务说明、输入构造、reference 与验收入口写清输入输出、有效域、数学关系、边界、精度转换和副作用。核对调用 shape、布局、可选参数、读写与初始化区域，区分外部输出与内部 workspace，避免默认值域排除合法输入。

按各材料声明的作用核对范围：签名更宽、生成器只造部分调用或候选概括均不自动改变任务域，不能用候选支持范围补齐外部要求。材料不一致时定位到具体对象、缺省或约束，写明已确认事实与未定缺口；缺裁定依据则保留缺口并继续无关部分。

外部对象可为张量或 `None` 时，按[nullable 与 None](../../../schema_docs/1.contract.algorithm_requirement.md#nullable-与-none)填写并审阅，依据来源核对缺席与省略条件。

`Golden_reference.Source` 须定位固定参考入口，禁以设计源码冒充。参考与契约差异记 `Golden_reference.Gap` 及处理（不写测试进度）；缺参考入口按[参考入口规则](../../../schema_docs/1.contract.algorithm_requirement.md#golden_reference)交 Supervisor 固定（本页无写参考代码权限）。不编造来源或阈值，不以 `null` 通过验收。

逐输出对应验收材料与 Contract 全部输出，核对比较对象、相对误差基准（含 `relative_to`）、计算精度、阈值及非有限值处理；返回位置与有独立判据的状态输出分别核实，名称转换不丢声明。worker 与 reviewer 各自读声明取证；读材料不等于执行 GPU 验收。

`Golden_reference.Tolerance` 如实保留来源已声明的阈值、基准、完整公式或局部标签；验收 `.json` 声明 `relative_to` 时，即使写出完整公式仍须显式写出 `relative_to=<值>` 且不改已声明的 `atol`/`rtol`。未提供的组合公式、基准、计算精度、非有限值处理、归一化或检查路由按[验收来源记录](../../../schema_docs/1.contract.algorithm_requirement.md#固定实现提取中的验收记录)与[来源缺项](../roles/reviewer.md#来源缺项)写明限制，不从局部标签、reference 内部算术或默认值自推。计算与设计可定时保留限制继续；关键关系须靠猜测则阻塞具体范围，已知事实写错或遗漏则退修。

验收 `.json` 中每个声明 `tolerance.relative_to` 的具名输出，须在提案 `comparisons` 中逐条绑定（无此类 JSON 声明填 `[]`）：
- `output`：当前 `Golden_reference.Tolerance` 的精确键名（同名验收输出绑同名键）。
- `source_output`：解析后的验收输出身份（`input.state[<数字>]` 归并为 `input.state[*]`，其余用原输出名）。
- `evidence`：索引本次 `category="acceptance"` 的 `source_evidence`，且按[提交与证据](../operations/response.md)截取的实际引文须含该 `"relative_to"` 声明文本。

比较器代码和 Markdown 按普通来源证据独立核实，其他 Contract 事实写正文与 `conclusions`。

写完后应能不依赖 Design 理解标准答案；分块、映射、缓冲、执行顺序与候选数学改写留给 Design，不自行增加字段。

<a id="第-3-段硬件占位"></a>

### 第 3 段：设备、能力、实现栈与 Wiki 目录

读本次固定 scope、候选入口与 host，按序确定设备身份：
- 保留任务方已确认的 `Device` 与 `Stack`。
- 任务未选型号时，仅据固定来源中明确绑定本候选的实物记录补填（如同作业设备型号）；目录清单仅导航、编译 flag 仅指代码目标，均不能单独确认实物身份。仍无法确认则保留缺口，继续填有据的实现栈及其他内容。
- 来源为 catalog 时，核实批次标签与覆盖对象（如同批 `kernel_wiki/IMPORT.json`），沿题目录按实有文件逐查 `candidate/`、`performance/SELECTION.json`、`performance/ncu/result.json` 或 `performance/ACCEPTANCE.json`，核对选中 arm、候选树或逐文件摘要与作业身份。

按已确认设备，据冻结 DOC2 或 scope 匹配卡档填 `Architecture` 与同型号统一 `Feature`（如 B300 填 SM103；TMA、UMMA、双 CTA 等机制作用域与条件见 DOC2）。`Feature` 以机制小写名作键（如 `tcgen05.mma`），每项用一句英文写明能力边界；同设备可跨算子共享，候选实际指令及分支留 Design 取证。

沿候选加载/构建入口追到实际设备计算体。Python 编译内嵌 CUDA 或加载 `.cu` 时 `Stack.Language` 填 CUDA C++；用 CuTe DSL 与 `cute.compile` 则保留对应 DSL（对照、reference 与 host 包装只说明各自实现）。`Stack.Toolchain` 填实际编译器或 DSL 工具链：同候选同作业有精确版本（如 nvcc V13.1.115）照填，仅有工具名则只写名并在回执说明缺口，不挪用驱动、PyTorch CUDA 标签、profiler 或相邻题版本。材料与任务方已定设备或栈冲突时，指出两处出处、受影响字段与待确认条件。

`CONTRACT.Hardware_specification.Execution` 沿 DOC2 具名映射，最小登记材料或源码明确使用的执行层级、组成与资源作用域（供后续 worker/role 引用），并在所属单元摘要登记 `Storage.location` 需引用的存储名与范围（如 thread 的 `register`、CTA 的 `smem`；纯存储不成为执行者）。保留来源依据，不将单次 launch 配置写成设备上限；后续补单元或存储名回 P1 更新，不在 Design 另造。

填 `Wiki` 前先查本次目录清单，核对型号、栈与适用条件（如确认 B300 微测选 `/KernelSchema/gpu_wiki/microbench/nvidia/b300`；未定卡或栈选真实上级）。`Sota.Kernel` 与 `Sota.Schema` 固定为 `/KernelSchema/kernel_wiki`、`/KernelSchema/schema_wiki`。仅当任务或固定材料明确独立采用模板库时，成对填 `Stack.Template`（身份与版本）与 `Wiki.Programming.Template`（适用目录）；否则两叶均省略。

在回执 `contract` 与 `coverage` 结论中分别引用设备、计算体、构建入口与同作业环境来源；有缺项时在 `coverage` 写清缺项、影响与实际查过的材料。采用冻结 DOC2 条款时在结论注明条款；`source_evidence` 须取本次 `source_root` 原文。P1 helper 在常规 `--read-only --skip-hardware` 外另校硬件字段与 Wiki 目录，并以 `hardware_gaps` 列出仍为 starter 占位的项。

非硬件资料不足或源码与要求不一致时，按[缺项边界](../../../EXTRACT_SCHEMA.md#来源缺项与验收边界)保留事实、定位字段与恢复条件；明确转录错误可纠正，真实外部要求变更沿任务边界处理，不为当前实现缩小 Contract。硬件占位与 GPU 豁免仅适用于本次固定实现提取。

## reviewer：放行门槛

按[当前文档验收](../roles/reviewer.md)先通读当前元数据与 Contract，再对照固定材料独立核验；Design 草稿（未完成不构成 P1 失败）和 root 代表选择留后续批准，但本阶段未完成草稿须继续撰写，不得经维护复核直接批准。

- 独立对照清单与来源核实设备、卡档、执行/存储名和 Wiki，区分共有 Feature 与候选选路；复查计算体、构建工具、同作业版本与独立模板库配对。逐项核对 helper 所列缺项：已有证据却照抄 starter、移植别题版本或擅改任务指定值则返回 revise 并定位原文；真实缺口记 `coverage`，可放行其余有据内容。
- 外部数学、有效域、全部输出、边界、精度转换与副作用可独立理解，未将实现限制或 Design 选择混作算法前提；算法区字段、输出与 tolerance 对应、符号/属性引用、shape 轴及范围须在 P1 完成，不留到 P3。
- reference 可实际定位，各输出判据或验收来源记录齐全，已知阈值、基准与检查未遗漏或替换。
- 来源缺口及不影响当前提取的理由有据且未用作数值保证；实现覆盖不足与源码缺陷如实保留。

## 回执与下一位

按[提交与证据](../operations/response.md)提交提案：`contract` 与 `coverage` 总结共享 Contract、实现覆盖、逐输出验收对应及硬件实证/缺口，并按上文填 `comparisons`；缺项或待修问题记 `issues`；`handoff` 简短保留下一位需要的已定前提、关键入口与未决项（必填性与限额以 `invocation.handoff_requirement` 为准）。

放行后进入 [P2](02_dispatch_draft.md)，由新 worker 与 reviewer 独立建立理解。
