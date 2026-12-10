# R3 B · 外部反馈起步后，普通资料如何到达两轮 Optimize

R2 的外部 Implement 结果声明了可读的 `scope.json`。首轮 Optimize 读到了原文。Workflow 将外部反馈和 Optimize 修复意见给新 Implement，后者将原文保存在 `inputs/feedback`，它自己的新反馈却写 `materials=[]`，再下一轮 Optimize 已无原文。另两次把旧材料目录移走和给 JSON 追加一个空格，都未使现有独立 Optimize 报材料错误。R4 需要修这两条实收路径。明确没有附件的旧反馈、Task 本身固有的链接、候选代码与 Schema 身份仍按各自原协议处理。 [R2 整链探针](fit02_consumer_probe.py) · [结果](fit02_consumer.md#主机生产接口怎样联通怎样丢材料) · [共同计划](实施计划.md)

## 新建时只加一个已有拼法的选项

| 从什么输入开始 | 普通资料的去向 | 保持的约束 |
| --- | --- | --- |
| Task → Design → Implement → Optimize | `--reference` 仍可重复。普通包先到 Design、每版新 Implement；后续 Optimize 从这次 Implement 反馈接收固定副本。 | 完整 Schema 近邻只给 Design。原 `test_references_reach_design_and_only_materials_reach_implement` 还应通过，其中要求常规 Optimize 子 argv **没有** `--reference`。 |
| Task + Schema → Implement → Optimize | 同一 Workflow flag 可传普通文件或自足目录；现有首建 Implement 组参已能交付，取消 parser 的整类排斥即可。 | 按 Workflow 原来的直接文件分类。识别出完整 Schema 近邻却无 Design 时精确指出该入口只接普通件；旧式或冲突的 dispatch 继续按已有诊断。 |
| Task + Schema + kernel + 外部 feedback → Optimize → 新 Implement → Optimize | 独立 Optimize 新建增加可重复 `--reference`。Workflow **仅外部首轮**把本次显式普通件传给 Optimize，另从当前外部反馈的真实声明核收附件。两者的固定副本都能沿原 `--reference` 交每个新建 Implement；它发出的当前版本 `feedback.materials[]` 已足够下一轮 Optimize 使用。 | 仍需真实 `--feedback`；无 kernel 的严格 `design_gap` 特例继续核实。外部 keep/repair 进 v001 新 Implement，首次 revise 可直接进 v002。之后同版 repair 是 `--resume … --feedback …`，不加 reference，不重设预算。 |
| 独立调用 Optimize、再独立调用 Implement | 同样能在首个 Optimize 选择材料。根据其 `input/manifest.json` 取已验固定根，手工在**新建** Implement 命令中重复 `--reference <固定根>`、以 `--feedback <Optimize/result.json>` 传本轮意见；新 Implement 的 `result.json` 交下一次 Optimize。 | Task 已锁定也可操作。原长程 Workflow 自动交根。独立 Implement resume 只可增加修复反馈或按原规则恢复已拒请求；Optimize 本来只接受新目录。 |

如果手里只有一个未冻结的新 Task，原来就在 Task 内显式链接本地自足附件的办法已可贯通。只做这条文档改动不能解决固定 Task、已有 Schema 或已有外部结果。把一页 Wiki 塞进 `--feedback` 则混淆普通依据与候选诊断。以 A 的普通 UTF-8 摘录为使用例，也接过去的 `environment.json`、自足源码或有相对链接的完整目录。准备者选同卡/栈或报告采集版、原文与一行含单位的原表。读者在自己收到的快照中按 manifest 找正文。 [A 的选段接口和例子](fit03_a_design.md) · [Workflow 三起点及限额](../../schema_workflow/README.md) · [独立 Implement 已有接口](../../schema_implement/implement_kernel.py)

## R4 实现落点及取舍

**1. 收材料应识别这一次反馈。** `schema_optimize/tools/runner.py` 的 parser 已有对 `reference` 逐路径规范化、out 重叠检查的 CLI 支持，公开给 Optimize 即可。`read_feedback` 现调用 `Inputs.closure` 后遍历所有已登记 JSON，甚至包括先前 preparation 收的文件。分清显式反馈（以及指到某次尝试的 result 的 `feedback`）与其普通材料。以**原反馈文件的所在目录**解析已声明的 `materials[].path`，从它的固定 JSON 得名单。已有真实例子是 `attempts/02/feedback.json` 中的 `../../inputs/reference/000`。显式给 raw feedback 和给 result→feedback 都要能工作，多份 `--feedback` 依次适用。只认这次显式指到的反馈，不从别的 attempt、旧 state、Task 里的资料 JSON、request/response 的任意同名属性或 `inputs` 整目录猜出额外持久来源。对普通反馈与其 request/response/notes 的现有相对闭包保留。补充文件不进入 `feedback_evidence` 的候选 JSON 集合，不能提供 design_gap、schema/kernel 或当前测量。 [原读取、检查和内联顺序](../../schema_optimize/tools/runner.py) · [真实声明生产处](../../schema_implement/implement_kernel.py)

**2. 复用快照与已有绑定格式。** 每个显式或由上述反馈声明的普通包冻结到本次 Optimize `input/reference/NNN/` 一类独立目录。单文件保留原名，目录保留完整相对拓扑。`Inputs.tree/file` 已有前后字节核对、文件清单、来源和额度；`Inputs.text`、`Run.call` 仍按原 16 MiB 请求/64 MiB 输入、工具权限和冻结输入写保护处理。可将 `coder.snapshot_reference` 中对普通包的**已冻结内容**检查抽出一小段给两个宿主公用，保留原 Implement 接口和正例。Optimize 接入时复用 `input_path`/普通文件检查、CLI 原有的 out/输入范围；经反馈间接取得的根也不可与这次 out 重叠。按原普通包规则核对 JSON/Markdown 的本地链接和候选绑定；不随普通包再跑一遍允许向外扩展的通用 `closure`，也不把 `origin` 当成要打开的地址。链接检查基于固定树；取文件前维持现有 symlink、认证路径等限制。既有 Task 和 Schema 闭包原样保全。 [Optimize 输入树](../../schema_optimize/tools/runner.py) · [Implement 单文件/目录/相对链接正反例](../../schema_implement/tools/tests/test_implement.py)

对于来自 Implement 反馈的 `materials`，缺字段或 `[]` 是合法旧输入。对其中已明确声明的包，在 writer 前以**捕获到的本地副本**计算完整 `{相对名: SHA256}`，逐项对照 `files`，再用已有 `files_digest(files)` 对照 `sha256`（排序键、紧凑 JSON、ASCII escaping）。生产者给两者；已识别的这类声明若结构不全，报告具体缺项。对照实际目录成员后再比摘要，保留 `a/facts.json`、`b/facts.json`，不能用 basename 挑第一个，也不能只按声明中的路径拼接打开。整包缺失、成员少/多、归一名不同、改字节、总摘要不符，返回 `incomplete/needs_input`，notes 指原反馈与具体相对成员，`calls_used=0,decision=null`；采集中本身变化沿用 `input_changed`。没有依据从 `origin` 重建丢件。只有确认适用的该类声明才必须实存；普通资料中的 E 号、locator 或惯用的可选 `path` 不被全局升级为硬门槛。 [两端相同摘要算法](../../schema_implement/tools/coder.py) · [原有错误绑定与旧反馈](../../schema_optimize/tools/tests/test_optimize.py)

同路径重复传一次只交一份。若显式原件与反馈冻结副本不同，必须**分别先验**，然后才可按同一来源身份及完整文件映射相同合并，保留两条来源线索。不同来源同名或同名异字节分根保留，不能用其一替另一条失败声明作证；不能按裸 SHA 抹去范围/出处，也不要求同名的异来源文本相同。一个自足文件和其独立冻结单文件目录能具有同一 `{文件名: SHA}`。若 `Inputs.file` 的旧 source 已登记，还要保证最终传递的根完整，原本应计的 source / prompt 正文可靠去重。`origin` 是申报的出处；真正已对照的是发送者固定清单与这次拿到的字节。非空 `cases` 或实际 job 另由本次候选证据提供。

**3. Workflow 跨版只交普通资料的固定根。** 利用 Optimize 现成的 `input/manifest.json.bindings` 在其中登记分组的相对 `snapshot` 与映射摘要，以及需要区分的原来源（沿用现有 `files/sha256/origin` 的含义）。只有经检验的资料才登记。和 A 一致，正式文档仍只有一种 `--reference`；不新增公共 Schema 字段、result 字段、服务或 sidecar 协议。相比重新从原反馈追目录，manifest 中的一组根可直接喂给现有 Implement，既保全相对名，也能在人工 standalone 手递时使用。Workflow 的 `consume` 仅在成功的**外部起始** Optimize 探取这些根。校验路径在该子运行 `input` 下、无 symlink、目录摘要与 manifest 匹配，把路径及摘要记入已有 `artifacts` 检查，并把这组根随本次 Workflow 状态原子留用。每个新建 Implement 传这组已验根一次，内含外部起点显式给过的材料；其余起点沿 `config.material_references`（旧 state 继续用现有回退）。现有输入摘要/分类检查仍检查用户显式给的原件；keep/repair 首建和直接 revise 的 `version` 序列都能从本次状态取根，调用 `plan` 持久化后可在原边界恢复。旧版无此绑定的运行沿原路，没有声明时不要求补目录。只在原子消费可信 child 结果后交给后续，失败/中断/写作重试不登记新材料。 [组参与状态落盘及恢复](../../schema_workflow/workflow.py) · [已有预算及恢复回归](../../schema_workflow/tools/tests/test_workflow.py)

外部 keep/repair 首次 Implement 的 `--feedback` 继续携旧反馈和 Optimize 意见；`freeze_feedback` 还会按 path 再开外部旧目录。避免把同一条声明的**第二份未验副本**送进 Coder。可以对确由本次反馈声明的包验证刚冻结的副本；有同来源同清单的已验 `reference` 时优先使用这组字节，保留原反馈原文和实际诊断。若中途改了旧目录，只能使用已经绑定的固定字节，或在此明确拒收。普通 `--feedback` 继续解决相对 request/response/notes。新增的同版 repair feedback 可随这条诊断提供范围内的佐证，不能追加为固定 `reference_paths` 或污染下一版本，不得换原材料。特别注意 `revise` 新版只传新的 Optimize 意见和固定资料，**不得为取旧材料就把旧 kernel/Schema 的整份评测当作新版证据**。 [外部 keep/repair、revise 两种真实组参](../../schema_workflow/workflow.py) · [旧反馈递归补文件](../../schema_implement/tools/coder.py)

**范围取舍。** 新建入口支持固定 Task 无从改写时的选材；用 Workflow/Optimize 的私有快照交根可让 standalone 继续按已有 flag 人工传。若选择让独立 Implement 只凭 Optimize 的 `result.json` 自动收资料，需给 public result 增加描述或另加自动发现，收益只在少打几个手工参数，本轮无此必要。将外部 `materials` 的源路径直接灌入原配置虽减少快照分组，但混淆显式分类检查、依赖外部 mutable 目录、且 standalone 得不到已验的可搬目录。临时修改 Task 或每轮重新抓整 Wiki 则丢失冻结身份与选点范围。普通目录保持拓扑只应用于明确交付的材料；其余 Optimize 扁平 manifest、Design 近邻 `SELECT_SCHEMA`、DOC 主动读取核对和 writer 权限不用改。维持原 `--reference` 入口、独立手递说明和源级校验已覆盖这轮需求。

## R4 回归与 R5 隔离交接

| 场景 | 检查点 |
| --- | --- |
| 外部有声明材料，caller 另给 A 的切片 | 先用真实 Implement `initialize/feedback/result` 生成绑定；以 vector_add 的完整 Task/Schema/kernel 运行真实 Workflow→外部 Optimize→新 Implement→Optimize，在现有 writer/transport 边替换模型/远端。分别走首个 keep/repair 与首个 revise，再做一次同版 repair 后的新版。对比每轮 source、固定实际文件、逐项 SHA、整映射与 prompt；既有 `environment.json`、语言资料、有内部相对链接目录、单个 `.py` 仍读到，后续 Optimize 子 argv 无额外 ref。未实测的夹具 `cases=[]`、`job=null`、静态 `N=513` 分派缺陷给 `repair`。若用 fake transport 验新候选，明确标为假 transport；旧 case/job 不可被算入新的候选。 |
| 三起点、旧数据和重试 | 只替换 `test_reference_requires_the_design_start` 中旧起点的禁令，新增“普通资料允许/近邻仍专属 Design”双向断言。保留真实 `test_real_workflow_implement_and_optimize_preserve_reference_materials` 两个正常/修正 422 执行，以及只接受原 job、有限 calls、已完成不重放、resume 拒换资料的测试。旧 state 无新增键/无 `material_references` 能按已有配置继续；普通无材料旧反馈和真实无 kernel design_gap 能继续。 |
| 缺包、混包、改字节 | 用相同反馈和 kernel，逐次去整个根、去一个成员、增加一个成员、改一字节、只改聚合 SHA，均在作者前明确不可用。两层同 basename / 两个不同源的同名包正例均读对。显式/反馈双来源重复且一致可复用；一份错误仍须失败。旧 attempt、Task 或普通附件中放另一个同名或形似 `materials/diagnosis` 的对象，不让它满足当前声明或无 kernel 例外。外部 O→I 间换旧 `materials.path`，无二次错误字节泄进 Coder。 |
| 新角色初读和负例 | 按共同计划 R5 用全新上下文，第一人从正常入口选资料，第二人只得到真实收取后的工作窗（不提供原仓/标准答案），先提交首读、引用的具体 snapshot 和据此产生的实施/Optimize 决定。用文档示例以外的 `fmha_fp8/2` 往返原行；和不同设备或 Graph 计时比时，要分别写输入、卡、采集工具版本、采集范围和单位。补一个本次窗缺 DRAM 分子的任务，具独立卡的 B300 E40001 的字节即使存在也不能计算另一卡/另一窗带宽。有独立静态证据仍可给 repair；若缺项确实阻断唯一决定，列出字段、所缺同窗观测和影响。本采集既不授予更改 CONTRACT，也不会让候选自动通过。 |

在 R4 同步 `OPTIMIZE_SCHEMA.md` §1 与 `schema_optimize/prompt/optimize.md` 的接榜位置，指出按 manifest 从 `source` 对到 `snapshot`，用附带的设备、栈/采集版本、对象、单位和测窗决定可否用原文。只受限于一项比较时可继续其他判断。`schema_optimize/README.md`、`schema_workflow/README.md` 和根 README 的原排斥条款改为新首建语义，链 A 的唯一选段例。R4 B 维护 Workflow/Optimize 生产代码和回归及如需调整的 `coder.py`，A 单独维护 Design 和 Implement 正式方法/提示。[A 分工](fit03_a_design.md#正式入口中的具体落点) · [三类现有反馈决定](../../OPTIMIZE_SCHEMA.md)

R3 只审现行生产实现与回归，未跑模型、GPU 或修改产品。复核 21 个既有 CPU 用例，测试名筛选如下。使用本机已有的 pytest、PyYAML、jsonschema 以及正式 SDK 的本地安装；SDK transport、writer 均为测试替身。

```sh
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPATH=/tmp/schema-b32-standard-real-20261121/fixed-sdk:/opt/venv/python3.13.12/lib/python3.13/site-packages \
/tmp/verify-fixed-budget-65d427c9-6xx0ycw0-venv/bin/python -B -m pytest -q -p no:cacheprovider \
  schema_workflow/tools/tests/test_workflow.py schema_optimize/tools/tests/test_optimize.py schema_implement/tools/tests/test_implement.py \
  -k 'real_workflow_implement_and_optimize_preserve_reference_materials or reference_requires_the_design_start or fixed_materials_reach_each_new_version_without_readding_on_repair or three_starts_complete_and_do_not_replay or relative_feedback_closure or no_kernel_only or wrong_feedback_binding or keep_preserves_binary or reference_boundary or fixed_references_are_separate or complete_reference_directory'
```
