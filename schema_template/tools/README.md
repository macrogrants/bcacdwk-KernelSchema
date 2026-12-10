# Template 工具

日常编写与检查使用 [check_yaml.py](../check_yaml.py)，操作步骤见[模板说明 §4](../README.md#4-检查与处理反馈)。本目录提供实现当前 DOC0–6 的只读校验与规范化规划库；文件写回与 PNG 发布仅由 CLI 执行。正式案例、Extract Runner 和 GPU 任务不纳入本包维护回归。

## 回归与修改

需要 Python 3.10+ 和 PyYAML，生成 PNG 另需 Graphviz `dot`。从仓库根目录安装并运行合成回归：

```sh
python3 -m pip install -r schema_template/tools/requirements.txt
python3 -B -m unittest discover -s schema_template/tools/tests -t schema_template -v
```

合成回归覆盖源码解析、规范化与引用同步、结构与文本预算、静态关系、事件图、只读接口及文件发布安全。校验规则只表达可机械核对的设计约束，不把有限图求值器的范围变成额外的 schema 语法限制。

| 模块 | 职责 |
| --- | --- |
| `yaml_source.py` | 精确值、源节点与位置、anchor/alias/merge、原文摘要；按需启用的窄范围缺引号及文本、int/bool 类型恢复 |
| `rules/structure.py` | 当前字段结构；同源导出 `CANONICAL_FIELDS / STRING_FIELDS / CANONICAL_VALUES` 与纯 int/bool 叶的 `LITERAL_TYPES`，不维护旧字段别名 |
| `normalization.py` | 规划全任务定义、消费者作用域及字段/名称/引用同步，返回经源保真核对的候选 |
| `yaml_format.py` | 应用授权源编辑与保守句末句号清理，统一引号和布局，核对源图、精确值与幂等性 |
| `text_policy.py`、`rules/` | 按 raw 定义检查文本预算、字段、声明、符号、硬件、调度和流水线关系 |
| `design_resolution.py` | 解析整区 `from` DAG 与使用节点绑定，构造独立 raw/effective 视图与来源身份 |
| `schema.py` | 组合只读规范化和候选校验，并在文件 API 中核对固定源码路径与当前 checkout 的 Wiki 目录 |
| `wiki_catalog.py` | 从当前 checkout 生成 DOC2 导航目录清单 |
| `pipeline_syntax.py`、`pipeline/` | 动作、控制流与事件语法；有限样本展开、依赖图、渲染与 PNG 发布 |

**规则约定与布局：**

- 字段规则接收 `(value, path, errors)`，关联规则接收 `CheckContext`。路径由 `field_path` 拼接以保留特殊具名键，缺项传 `missing=True`。规则函数不读文件、不打印、不决定退出码；字符数与行数预算只在代码中维护，不在作者文档重抄整表。
- `Storage` 具名条目采用固定两行 flow mapping：首行写条目名及 `meaning / depth / location / shape`，次行缩进两格写 `dtype / total_size / member / view`；缺失的可选键直接略去，不随内容长短改变分组。多行正文、整条 alias 及超出 YAML 简单键范围的名称保留必要写法，并优先保持锚点先定义后使用；其他映射与正文布局不受此限。

## 只读 Python API

以 `schema_template` 为导入根调用 `tools`。`validate_*` 只检查严格读取或已传入的规范快照，不自动修复或改写内容；需要规范化时先显式调用规划入口，再决定校验候选或交给 CLI 写回。

| API | 输入与结果 |
| --- | --- |
| `yaml_source.load(path, name)`、`loads(text, name, *, path=...)` | 严格返回 `Document`，不自动修复、不执行自定义标签 |
| `normalization.load_for_normalization(path, name, *, skip_hardware=False)`、`loads_for_normalization(text, name, *, path=..., skip_hardware=False)` | 显式源恢复；返回 `LoadedDocument(document, source_sha256, corrections)`，摘要始终对应恢复前的原文 |
| `normalization.normalize_documents(files, documents, *, canonical_fields=None, skip_hardware=False)` | 两份映射的键须相同，可仅含节点或另含 `dispatch`。传入 `Document` 或 `LoadedDocument`，在内存中返回 `NormalizedTask` |
| `schema.normalize_directory(directory, *, skip_hardware=False)` | 读取整套任务并返回同一规范化计划，不写文件 |
| `schema.task_files(directory)`、`schema.directory_files(directory)` | 传入目录 `Path`。前者返回实际节点 ID 到路径的映射，后者另要求并纳入 `"dispatch": directory / "dispatch.yaml"` |
| `schema.read_directory(directory, *, include_dispatch=False)` | 严格读取一次，返回同键的 `(files, documents)`。默认只读节点，适用于无索引草稿；`include_dispatch=True` 读取完整目录清单 |
| `schema.validate_documents(files, documents, *, notices=None, source_hashes=None, skip_hardware=False)` | 在内存中校验快照（含 Wiki 路径形状和两项 Sota 的固定根目录），返回 `ResolvedTask`。有索引时在内存中检查字段、节点、父边和基线对象 |
| `schema.validate_file(filename, ...)`、`schema.validate_resolved_file(filename, ...)`、`schema.validate_directory(directory, ...)` | 共同关键字参数为 `notices=None, source_hashes=None, skip_hardware=False`。前两者接受索引或任一实际节点，分别返回 `(directory, effective_task)`、`(directory, ResolvedTask)`；后者接受目录并返回 `effective_task`。三者都严格读取完整目录，核验索引与展开节点 |
| `schema.validate_dispatch(document, selected, effective=None)` | 检查已读索引。传入本次选定的完整节点 ID 及可见的展开节点。草稿允许尚未交付的节点暂缓对象核验，最终目录传全部节点。通过时返回 `None`，失败抛 `SchemaError` |
| `schema.validate_local_repositories(files, documents, *, skip_hardware=False)` | 核对输入节点中的源码引用与可识别的本地修订，并按模板 checkout 检查 Wiki 的实际目录 |
| `schema.validate_hardware_wiki(hardware, *, checkout=None)` | 传入一个 `Hardware_specification` 映射，单独校验 Wiki 结构、两项 Sota 的固定根目录、与 `Stack.Template` 的成对关系、目录语法和存在性。返回字段名到绝对 `Path` 的映射，如 `Programming.Virtual_ISA`。从复制的规则集运行时可显式传入实际 KernelSchema checkout 的绝对路径 |
| `schema.wiki_directory(value, *, checkout=None)` | 解析单个 DOC2 导航路径。有效时返回仓内真实目录的绝对 `Path`，格式错误、文件、缺失目录或 Git 管理目录及其别名返回 `None` |
| `schema.validate_standalone_file(filename, *, notices=None, source_hashes=None, skip_hardware=False)` | 只读校验自带 Contract 与全部本地 Design 的单文件，保留节点 ID，不读兄弟 YAML 或 dispatch |
| `schema.resolve_directory(directory)`、`effective_yaml(resolved, node)` | 展开草稿与独立阅读视图；展开成功不代表通过完整校验 |
| `rules.validate_algorithm(algorithm)` | 零 I/O 检查算法区的结构、关系与值预算，返回诊断列表 |
| `text_policy.check_document(document, *, skip_hardware=False)`、`check_values(value, path='root', *, scope='document', skip_hardware=False)` | raw 源/值预算与样式诊断；勿传入展开副本重复计数，单独检查算法映射时传 `scope='algorithm'`，索引映射传 `scope='dispatch'` 做字段与双限检查 |
| `yaml_format.format_document(document, *, skip_hardware=False, corrections=None, edits=())` | 仅返回保真候选字符串，不规划跨文件同步，也不写文件 |
| `pipeline.configuration(parameters, worktiles=1)`、`pipeline.analyze(plan, config)` | 按显式整数样本分析已校验的 effective 设计；零 I/O 返回各 step 的 `StepGraph`，完整环记入 `cycle`，未完成展开或确定引用错误抛出异常 |

**快照摘要、来源身份与 `ResolvedTask`：** 完整目录校验会把所有节点及 `dispatch` 的摘要填入调用者的 `source_hashes` 字典；`ResolvedTask.source_files / source_hashes` 只列节点。`ResolvedTask` 同时保留 raw 与 effective 副本、provider 及完整引用链：`source_manifest(node)` 按真实文件名列 `root`、自身与三区实际来源链，`effective_identity(node)` 绑定这些字节及来源关系。共享区在每个使用节点的有效上下文中分别校验，诊断回指真实 provider 与引用位置。独立阅读视图保存在创作目录之外并携带 provenance，不作为 raw 节点读回。

**`NormalizedTask` 预览与写回前提：** 包含 `files / documents / candidates / source_hashes / corrections`。`documents` 为整套最终候选，`candidates` 仅含发生变化的文本；`source_hashes` 记录磁盘原始字节摘要，落盘前比较不得用候选 `Document.source_sha256` 替代。候选行号对应未落盘文本，展示须注明预览状态；`corrections` 在写回成功后才能报为已应用。

**源解析保真与类型恢复边界：** `Document.source_sha256` 与 `positions` 对应实际解析的 UTF-8 文本，其余源节点信息用于保真核对。小数解析为 `Decimal`，日期和 `on/off/yes` 保持字符串。类型恢复仅在所有用途都要求同一已知类型时调整引号：纯文本字段保留非 null 原始字面量，纯 int/bool 叶去掉可直接解析的包裹引号；union、null、显式 tag、带转义的引号字符串及混用 alias 保持原类型；重复键、递归 alias、非法标签和多文档输入直接拒绝。

**有限事件图、成员坐标与求值上限：**

- **单 step 构图与 Event 收集**：入口为 `pipeline.build_step(step, definition, worker, parameters, worktiles=1, *, dynamic_worktiles=False, event_calls=(), member_regions=None)`。`event_calls` 元素为 `(本 step 的 Event 调用字符串, 来源字段路径)`，如 `('ready(2)', 'DESIGN.Work_schedule.Flow.Launch[1].start_after')`。`analyze` 自动收集 `Flow.Launch[].start_after` 与 `Flow.Handoff.*.ready/wait_at`，`StepGraph.events` 只记录实际调用解析出的事件集合，未调用的 Event 仅做静态核对。缺少样本参数或表达式无法求值抛 `ExpansionError`，调用落到缺失动作抛 `GraphError`。事件图只含各 step 内部局部边，不跨 step 连边。
- **成员坐标与 `Waiting` 窗口**：`analyze` 自动传入 `Mapping.Member`（直接调 `build_step` 时传 `member_regions`）；仅可证明宽度为 1 的半开区域绑定成员数学坐标，多元素或未知区域不猜代表值。局部循环索引按词法作用域遮蔽同名坐标，范围端点仍取外层值。动作展开、等待窗口和 Event 解析均保留成员上下文：`Waiting` 综合两端声明域枚举索引上下文，在当前目标成员求值地址表达式，并对每个显式前驱及其所选成员独立检查窗口与动作存在性（移位越界只跳过对应前驱实例，其余有效前驱照常向目标累加边）；Event 调用显式实参优先。
- **求值器上限**：有限求值器支持整数异或 `^` 与左移 `<<`（位移量限 `0..40`，求值结果绝对值上限 `10^12`）；这些限制不收窄 schema 本身的开放整数表达式。

## CLI 与发布边界

日常选项与退出码口径见[模板说明 §4](../README.md#4-检查与处理反馈)。CLI 按以下顺序处理整目录：恢复可证明的源 → 规划规范化 → 核候选保真 → 安全写回并严格重读 → 校验字段、预算、`from`、关联、索引及所请求的有限图。名称碰撞、YAML 损坏或无法证明安全的共享引用改动会阻止生成可写候选。`--read-only`、`--standalone` 与 `--show-effective` 全程只读；图、有效视图与独立视图均须传实际节点。

- **诊断汇总与 PNG 发布前提**：warning 通过 `Diagnostic.severity` 或 `notices` 返回，规范化改动按 `field / identifier+reference / quote / period / layout` 五类汇总；`--read-only` 下存在未应用差异时返回 `1`。请求的所有节点都完成图分析且来源摘要未变才写入同名 PNG；中途失败或来源漂移均保留旧图。
- **写回与回滚机制**：有变化的文件在任务目录的私有子目录暂存，先核常规原文件及硬链接能力并按原权限准备候选。每次写入前复核全目录，原子移走目标名上实际存在的文件，比较 inode、权限、mtime 与计划摘要，再用硬链接占用空闲原名。失败时按相同方式移走现件，确认是本次安装后归还原 inode。普通编辑器原子保存引发的竞争返回退出码 `2` 并保留作者新稿；若恢复期间原名又被占用，保留现名和私有目录中留件，诊断列出原名及每份留件路径，核实后重跑。无变化时保留原 inode 和 mtime。
- **文件系统前提与未覆盖场景**：排版要求父目录稳定、暂存由本进程控制、文件系统支持同卷原子改名与无覆盖硬链接。移走与安装之间文件名可短暂缺席，多文件逐个提交；已打开 fd 上的原地写入、同 UID 外部修改私有目录及断电超出保证范围。

## 硬件占位豁免

传入 `skip_hardware=True` 或 CLI `--skip-hardware` 时，显式跳过 `CONTRACT.Hardware_specification` 的结构、预算及依赖硬件的关联检查。规范化原样保留该区的值，不恢复文本类型，也不改写硬件登记名称，仅可统一源布局。其余分区、成员语法、索引与动作照常校验；文件所在目录不自动触发豁免，避免写回须同时加 `--read-only`。

跳过其他硬件字段时，仍可调用 `validate_hardware_wiki` 单独核对 Wiki。默认解析根由模板工具自身定位，任务目录、进程 cwd 和任务仓库的 Git 配置不参与 Wiki 路径解析。
