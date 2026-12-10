# 独立 Design

从 Task 自动寻找互补 Schema 近邻并写出完整新 Schema；无适用近邻也可直接设计。方法见 [DESIGN_SCHEMA.md](../DESIGN_SCHEMA.md)，字段规范只读使用现有 [DOC](../schema_docs/0.common.md) 与 [Template](../schema_template/README.md)。

```sh
python3 schema_design/design_schema.py --task path/to/task.md --out path/to/new-design
```

默认 Claude CLI + `qwen3.8-max[1m]` + effort `max`；`--reference` 可重复，`--model / --effort` 可覆盖，`--max-calls` 默认 3，`--timeout-s` 默认 3600 秒（正有限值覆盖）。脚本按自身位置定位 checkout，可用绝对路径从其他 cwd 运行。按[根 README](../README.md#独立-design--implement--optimize--workflow)以 `pip install .` 统一安装项目依赖需 Python 3.11+（PyYAML 6、jsonschema 4）与已配置的 Claude CLI；自行安装 PyYAML 6 和 jsonschema 4 后直接从源码运行需 Python 3.10+。help/import 不读认证或启动模型。[从 GPU Wiki 准备普通资料](#从-gpu-wiki-准备普通资料)

## 输入、选材与写稿

**输入固定与近邻发现。** 宿主固定 Task 与绑定资料的原字节、原位置和摘要，并从当前 checkout 生成 `input/wiki-directories.md`（单次调用、选材失败后的首写和修稿均直接可读）。`--reference` 可传普通参考文件/目录，或显式近邻 Schema（凭直属单个 `root.yaml`/`root.yml` 与唯一 `dispatch.yaml` 识别，传其中文件也固定整目录）。首写 Contract 时，`Wiki.Sota.Kernel` 与 `Wiki.Sota.Schema` 固定填写 `/KernelSchema/kernel_wiki` 和 `/KernelSchema/schema_wiki`；隔离运行中，宿主从 `catalog`、两库与显式近邻发现候选。其他 Wiki 目录按设备、编程栈和采集情况填写；目录用于导航，判断仍须核对原文。[Wiki 目录与条件字段](../schema_docs/2.contract.hardware_specification.md#引用格式)

**选材与写稿。** 有可用近邻且调用余量大于 1 时，Planner 先选至多三个互补近邻，随后读取宿主固定的索引全文及完整 raw/effective/`from` 资料；无适用近邻也可直接设计。Planner 收到最小模板，在当次候选目录内通过仅限本次候选文件的 `Write/Edit` 逐层保存草稿，最终 JSON 只返回文件名。

**规范查阅与校验。** Planner 每次写作或修稿须按任务查阅相关 DOC 1–6 与 Template。宿主在每次写稿调用校验至少一条本次 DOC 1–6 正文读取凭证——成功 `Read` 或 `Grep(output_mode="content", -n=true)` 返回的带路径非空编号正文命中（文件列表、计数、无匹配和错误不计，且只记录命中路径与行数，不保存整段工具返回）。宿主收取完整文件，规范化并严格重读校验。本入口只消费已有验收材料，不生成 oracle，不运行 kernel。

## 输出、交接与停止条件

**交接门槛与手工传递。** 交接前确认 `status="complete"`、`result.json.schema` 非空，且对应 Schema 已通过宿主完整校验；坏稿保留供排查，不冒充成功。手工交给 Implement 时，按 `result.json` 所在目录解析相对路径 `schema` 与 `notes`，分别作为 `--schema` 与 `--feedback` 传入，并随首建附上所需普通 `--reference`（完整命令见 [vector_add 手工交接示例](../schema_workflow/examples/vector_add/README.md)）。

**目录与结果。** `--out` 必须是全新目录，不覆盖输入或保护资料。`input/` 保存固定材料与来源清单，`drafts/NN.json` 保存该次调用的模型答复、公开工具记录与诊断，`drafts/NN/` 保留原始候选（不被规范化覆盖），`schema/` 保存通过校验的新候选，`notes.md` 说明边界，`result.json` 含 `status, stop_reason, calls_used, schema, notes`（路径相对结果文件）。

**修稿、限额与退出。** 无新候选内容或最终决定的失败不自动重复相同调用；已有部分稿时，修稿复制到新候选目录继续。不截断任何材料：必需输入、请求或候选超过体积上限时明确失败，超限或不可读的可选参考记入 `notes.md` 并省略。初始化落盘后 stdout 仅一行绝对 `result.json` 路径，退出码 `0/1/2` 对应 `complete / incomplete / interrupted`（启动前失败约定见[根 README 通用调用约定](../README.md#独立-design--implement--optimize--workflow)）。无 resume；每次调用在启动前计数，超时回收进程组，未知进程不启动替代。

**环境与检查。** 保留原 HOME、Claude 配置目录及登录来源，仅将配置中的连接 env 补给子进程（进程环境优先）；禁用 hooks/MCP/插件，凭据不进入输入、prompt、摘要或产物。CLI 工具限制不是 OS 隔离承诺。CPU 检查：`python3 -m unittest discover -s schema_design/tools/tests -p 'test_*.py'`。

## 从 GPU Wiki 准备普通资料

持有 checkout 的准备者先确定本轮要核对什么，例如一条等待边是否成立，或哪种计时口径适用于本次采集。按具体设备、指令、报告采集版或已选编程栈进入原页，核对适用条件并按需带上原表头和数据行；随 `--reference` 提供相关原文和适用条件，并在交接中写明它支撑哪个决定。已有自足的语言文档、环境记录或手写说明可直接传入。[GPU Wiki](../gpu_wiki/README.md)

例如，从仓根取 L20D 的 Nsight Compute 2025.4.1.0 正文及 `fmha_fp8/0` 表行，先在同一提交按算子和 case 找到行号：

```sh
pin=dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2
dir=gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0
page=$dir/E40002-l20d-capture-medians.md
table=$dir/E40002-l20d-capture-times.tsv
outdir=$(mktemp -d)
git show "$pin:$table" | rg -n '^fmha_fp8\s+0\s'
python3 schema_workflow/tools/wiki_excerpt.py --ref "$pin" \
  --lines "$page" 1 7 --lines "$page" 17 17 --lines "$page" 26 26 \
  --lines "$table" 1 1 --lines "$table" 22 22 --out "$outdir/e40002.json"
```

在本次 Design、Implement、Optimize 或 Workflow 首建命令加 `--reference "$outdir/e40002.json"`。附件保留原文、闭区间行号及文件和选段各自的 SHA-256；提交出处写作 `完整提交:相对文件名`，可在来源 checkout 用 `git show` 复查。首写 DOC2 时在 Wiki 叶登记适用的仓内目录，选段的提交和行号留在资料中。若需未提交资料，将 `--ref "$pin"` 换为 `--worktree` 并按工作树原文重新核对行号，出处只标工作树相对文件和实际摘要。

该行对应五次 capture 各一次 launch 的中位数 20.832 µs（可据此要求按 capture 汇总逐 launch 纳秒数，再取同一 case 的五窗中位数），测量对象是 12 头、D64、page16、返回 LSE 的历史前向；目标形状、输出和整段时延仍须按当前 Task 与候选另验。交接时写明原文支撑哪个 Design 或实现要求，并标出影响该决定的待证条件。[采集口径](../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md#launch)
