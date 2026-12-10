# 第一轮 Design 寻路和交接实证

样题取自 Template 的 FA4 prefill。任务卡为 NVIDIA L20D，架构为 SM103，选定 CuTe DSL 4.6.1。工作负载采用案例 README 已列的 `B=3, Q=[32,32,32], KV=[512,384,256]`，用于讨论 root 的实现交接和有限图。测试以 `/home/shaohanyong.shy/KernelSchema` 为 checkout。工作树可见的 Wiki 是本轮阅读对象。YAML 和评测配置沿用原件，所有探针运行文件放在仓外临时目录。[样题及样本](../../schema_template/examples/fa4_prefill/README.md) · [共享 Contract](../../schema_template/examples/fa4_prefill/root.yaml)

## 第一次如何找到资料

| 顺序 | 实际打开的文件或入口 | 当时得到的信息 |
| --- | --- | --- |
| 1 | 仓库根 `pwd`、`ls -la`、`AGENTS.md:1–9` | 文件列表里首次看见 `gpu_wiki/` 名字，旁边还有 `kernel_wiki/` 和 `schema_wiki/`。AGENTS 讲主代理协作，未指示查询硬件资料。此次路径未找到下层适用的 AGENTS。 |
| 2 | `README.md:9–22,26–57,138–148` | 第 16 行把给定 Contract 的新算子分到 `DESIGN_SCHEMA.md`。第 47 行区分普通资料与 Schema 近邻。第 57 行是首次自然遇到的**可点击指引**，原文为“schema 只引用，不抄录。按卡型、指令、性能工具或编程问题查阅 [GPU Wiki](../../gpu_wiki/README.md)”。相对链接从 README 所在的仓根抵达。第 148 行给出样题入口。 |
| 3 | `DESIGN_SCHEMA.md:15–19,23–29,59–67`，`schema_design/README.md:3–13`，`schema_template/examples/README.md:7,16`，再到 `fa4_prefill/{README.md,root.yaml}` | Design 第 29 行明确指示能力、容量看 `Wiki.Hardware`，相对代价看 `Wiki.Microbench`，已选栈看 `Wiki.Programming`。这里通过 DOC2 学字段规则，未直接指到实体 GPU Wiki。独立 Design README 先讲 Task、reference 与近邻。示例索引的第一项恰有完整 SM103 任务，root 第 82–92 行的八个 Wiki 叶子全是 `<…@pending:…>`，不能点击到实际资料。 |
| 4 | 从根 README 第 57 行进入 `gpu_wiki/README.md:7–33` | 第 9 行给 B300 卡档，第 25 行分别给 B300 和 L20D 报告。沿 L20D 链接到 E40002 的 `#launch`，正文第 5–7 行给设备、NCU 版、测窗与聚合方法。根的硬件目录另可走到厂商索引。 |
| 5 | `schema_docs/2.contract.hardware_specification.md:62–72,113–137`，`schema_template/README.md:65–71` | 资料入口要绑定具体修订，缺口可保留占位。冻结参考、保留工作负载和待验证判断是交接动作。在上述入口中未发现本 FA4 工况的正确性或候选计时，转回题目自身的参考和实验记录。 |

第一遍在此结束，随后才查机器实现、Git 对象、更多 Wiki 页和对照案例。若从脚本目录直接接单，`schema_design/README.md` 指向根 Design 方法，方法指 DOC2。基线下在 `DESIGN_SCHEMA.md`、独立 README、作者 prompt、DOC2、Template README 中搜索字面 `gpu_wiki/` 均无命中。人从根 README 看得到路径，自动作者另有输入范围。[根导引](../../README.md) · [Design 步骤](../../DESIGN_SCHEMA.md) · [独立入口](../../schema_design/README.md)

## 一张可交接的 Design 工作纸

以下片段摘自 `schema_template/examples/fa4_prefill/root.yaml:62–69` 的现有字段。`Golden_reference.Source` 是字符串，`Tolerance` 是输出名到判据字符串的映射，`Device` 与 `Architecture` 是字符串。八处 Wiki 占位保存在同一原件第 82–92 行。

```yaml
    Golden_reference:
      Source: KernelSchema@3d64ad35900a0e6a66d6f93da34108fbceba0daf:kernel_wiki/aka-four-problems-20261019/fa4_prefill/reference.py::Model.forward
      Tolerance:
        output: atol=0.06, rtol=0.04
        out_after: atol=0.06, rtol=0.04
  Hardware_specification:
    Device: NVIDIA L20D
    Architecture: SM103
```

| 给实现者的决定 | 证据及边界 |
| --- | --- |
| 实现 root 的非分裂、每 CTA pair 一项工作。页面大小 64，Q/KV head 数 16/1，D=256，Q 和 KV 为 `fp8_e4m3fn`，写 BF16 `out` 并返回同一对象。 | root 第 8、12–20、34–48、56–66 行。代表样本属于 root 的 `B=2..4` 范围。完整任务含其他分支，两个其余节点和 `dispatch.yaml` 仍交给 Coder。 |
| 保留双 CTA `tcgen05` 的累计完成、Page64 TMA 的 pair transaction barrier、每 CTA 384 线程以及单次 512-column TMEM allocation。 | root 第 377–384 行的两个 `REALIZATION.Require`。E70003 第 3、19–23 行帮助核查 global→shared 的事务完成与 shared→global 的 bulk group 语义。E70008 第 19–23 行核对 FA4 prefill 的 HND 页和因果边界。其第 54–67 行的后向稀疏分派只适用于所列源码、dtype 和梯度任务。Wiki 页没有替 root 解决 4.6.1 的编译或 FA4 的数值误差。 |
| 能力和容量先核准设备身份，再判断所选实现。 | E10001 第 3、13–26 行把 Moral 的 B300 SXM6 AC（PCI 3182/10DE/20E6、148 SM）与历史 L20D CC 10.3 的 OEM 身份缺口分列。49,152 B/block（默认）、232,448 B/block（opt-in）、233,472 B/SM（总额）提供三个有作用域的预算对照。FA4 的 `Wiki.Hardware` 继续沿用其原占位。 |
| 固定参考同时比较返回值与 `out` 的原地结果，保留完整 standalone callable 的计量边界。 | 原题 `metadata.json:10–37` 载两项 atol/rtol 和 mutation。`reference.py:114–118` 写回后 `return out`。root 第 139–144 行仍记录 fast `exp2/log/division` 缺独立误差界、FP8 分子舍入。按既有 Contract 的容差语义以真实候选比对，两个输出均须满足。 |
| 交接时区分两组真实历史测量。 | 同题四题快照 `evidence/fa4_prefill/summary.json:4–16` 在 30 个 shape 上以 `gpu__time_duration.sum` 得出 production 与所选 v37 的比值 1.19898，跨需要的 kernel 求和，未含 host。GPU Wiki 的 E40002 可离线复算 `fmha_fp8` case 0 中位 **20.832 µs**，五窗为 22.016、20.672、20.832、20.864、20.736 µs。该行是 Q/KV=2048、heads 12/12、D64、page16、返回 LSE；本 FA4 样本是 D256、page64、返回/写 `out`。两个数均不能成为新候选的成绩或验收阈值。 |

[原题元数据](../../kernel_wiki/aka-four-problems-20261019/fa4_prefill/metadata.json) · [固定参考](../../kernel_wiki/aka-four-problems-20261019/fa4_prefill/reference.py) · [误差语义](../../schema_docs/1.contract.algorithm_requirement.md#误差判据) · [四题固定快照的时间边界](../../kernel_wiki/aka-four-problems-20261019/README.md) · [四题总结原值](../../kernel_wiki/aka-four-problems-20261019/evidence/fa4_prefill/summary.json) · [B300 板型](../../gpu_wiki/hardware/nvidia/E10001-b300-hardware-specifications.md#identity) · [DSL copy](../../gpu_wiki/programming/cute-dsl/E70003-async-copy-and-pipeline-completion.md#async-copy) · [DSL prefill](../../gpu_wiki/programming/cute-dsl/E70008-paged-attention-forward-and-backward.md#fa4-prefill) · [L20D 五窗原表第 22 行](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-times.tsv)

## 读得到、能绑定、能带走

**引用语法和版本。** Starter 第 23–31 行提供现成位置。DOC2 第 49、113–121、127–137、155–157 行规定每叶一个 `repository@ref:path`；普通叶可绑定文件或目录，`Wiki.Hardware` 要对应具体型号的单个资料文件。准备阶段可用分支，冻结后用 commit。工作纸中可写 `E40002#launch` 帮人导航。若任务方确认将同一卡的报告解释方法绑定至 `Wiki.Profile`，下面是本轮实查可定位的单个字符串，仍未更动案例 Contract。

```yaml
Profile: KernelSchema@dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2:gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md
```

将这一个字段放入内存，并以真实案例 `root.yaml` 的仓库上下文调用现有 `wiki()`、`local_repository_errors()`，得到如下结果。另对原完整目录运行过 Template 全量只读检查。DOC0 第 83 行允许定位仓内入口时使用 `::function` 或相应名称，DOC2 的 Wiki 没有定义 Markdown fragment 解析协议。[引用语义](../../schema_docs/0.common.md#来源与证据) · [DOC2](../../schema_docs/2.contract.hardware_specification.md#引用格式) · [实际代码 `values.py:257,541,585–613`](../../schema_template/tools/rules/values.py)

| 同一 `Profile` 试值 | 字段与本地对象检查结果 |
| --- | --- |
| 上述完整文件定位符 | 空诊断；Git tree 有该 blob，作者侧另核逐字节相同。 |
| 同一定位符追加 `#launch` | 缺少 commit 内路径。人可点开页面本身真实存在的 HTML `id="launch"`，机器把 `#launch` 算入文件名。 |
| 同一定位符追加 `::does_not_exist` | 空诊断；校验只取 `::` 前的文件查树，不验证页内条目。 |
| 将 ref 换成不存在的本地修订，或保留合法 `<wiki-profile@pending:NVIDIA/>` | 两例均空诊断。本地查不到修订时跳过，尖括号明确表示未绑定。外部仓库、无本地 Git 上下文等情况也不能从空诊断推出可解析。 |

**工作树与固定提交。** 现场 `main` 的本地 HEAD 是 `dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2`，本地 `origin/main` 指向 `2d5e8bd0da39182f040e0a8c9e2b66c9e33eb0e9`，落后两个提交。以下采用 Design host 的 `git_provenance` 逐文件比较。对远端可用性未发起查询。[实际字节比较 `runner.py:101–148`](../../schema_design/tools/runner.py)

| 工作树文件 | 此 HEAD 下的状态 | 对交接的影响 |
| --- | --- | --- |
| E40002 正文与同号 TSV | `verified`。Git blob 分别 `63f2861ae759ccddda2b7e1877664da6947ddcf3` / `250d41315bc9b0ee62a64721b88456f851b5d83c`。 | 文件级引用有根据。TSV 原字节 SHA-256 为 `6f6969b87f5a60bac62143637ef59e007ff67841a9d265a6073d3377bcb1deec`。 |
| E10001 B300 档 | `different_bytes`，工作树 SHA-256 为 `06b360b9930bbd1c12f21ed8216fe8c5737bcb1b49195c2a8dcbe215d4fa9b4f`。 | HEAD 有这个名字和旧 blob。引用其当前段落前须核定所依据字节；单做文件存在性检查不够。 |
| E10022 K40 档（作为新文件对照） | `absent_from_commit`，工作树 SHA-256 为 `ac71bcb762fa014a4dca03d40824c21b3c6839c54b5246d634fdef0d4562e2bb`。 | 工作树可读，拿该 HEAD 写正式定位符会指向不存在的路径。 |

**自动作者实际能见的资料。** 使用含前述任务和 shape 的纯文本，无链接也无额外 reference，调用 Design 真实 `Run.preparation()` + `discover()`，共固定 **53 文件、18 个可选 Schema 近邻、0 个 `gpu_wiki` 文件**。准备函数取 DOC0–6、方法、starter、dispatch 和一个 QSA 格式样例；发现函数取 Kernel Wiki catalog、Schema Wiki 现存目录与显式资料。提示要求只读当前快照和候选目录，原 checkout 路径只用来解释 locator。此处测到的是模型调用前的可供文件，并未运行模型或推测其点击率。[作者 prompt 第 3–7 行](../../schema_design/prompt/design.md) · [准备、发现、内联 `runner.py:678–704,885–920,990–997`](../../schema_design/tools/runner.py)

**同一 `--reference` 的两端实际行为。** 这组探针只运行本地资料准备和快照函数。元组中的文件数来自逐文件清单。

| 明确提供给程序的资料 | Design | Implement |
| --- | --- | --- |
| 孤立地传 E40002 Markdown 的原始路径 | `discover()` 沿正文、索引回链和相邻文档递归，`explicit_reference_files` 得到 **385 文件、5,297,874 B**，覆盖当时整个 Wiki。含发现目录及 catalog 的单独 `discover()` 快照共 422 文件、5,604,210 B，无 omission。后续写作对显式清单逐文件试图内联；385 件当时均可按 UTF-8 解码。 | `snapshot_reference` 以单文件为范围，正文第 7 行的兄弟 TSV 不在该范围，返回 `needs_input`。把输入改成 `2025.4.1.0/` 仍因超出目录的导航/示例链接失败，最先报的链接随遍历次序可变。 |
| 整个 `gpu_wiki/` | 上一行的显式单页在本次目录已经触及相同 385 件。 | 完整目录实际通过，385 文件，目录摘要 `da013179148e34f0beb2fe3c8912e3c27ff2e58b64b078a7a8b47da52b7d8bf3`。 |
| 只给同号自足 TSV | 实际调用 `Inputs.closure()`，增加一个原始文件。处理链接的分支限 `.json/.md/.txt`。 | 实际接受一文件。用可运行栈的 `vector_add` 原始 Task/Schema/eval 作**传递对照**，仅调用 `initialize()` 和 `prompt()`，作者请求列出 `inputs/reference/000`，其中 TSV 与原件逐字节相同。该对照只证明材料通道。 |

直接用正文作 reference，所以会在两端得到“收得过宽”和“边界不闭合”两种不同结果。已有的独立资料正例是 `vector_add/environment.json` 的源、采集时间、工具链和限制，以及 `triton_3_7_1_language.json` 对特定 API 和版本的自足说明。使用者能传小资料，单给标题/E 号/Repo 定位符不会自动带入其正文。Workflow 将初版 Design notes 经 `--feedback` 交 Implement、普通资料经 `--reference` 传递、Schema 近邻留在 Design；后续 Optimize 从 Implement 的 `materials` 指回原快照。已有 Schema 的 Workflow 起点不接受 `--reference`，独立 Implement 新建运行可以接收。[Wiki 引用快照 `coder.py:117–177`](../../schema_implement/tools/coder.py) · [Workflow 路由与 cwd](../../schema_workflow/README.md) · [环境材料](../../schema_workflow/examples/vector_add/environment.json) · [语言材料](../../schema_workflow/examples/vector_add/triton_3_7_1_language.json)

## 只给 Design 应交内容，Implement 会拿到什么

给下游的盲交接只暴露任务、前述代表 workload、完整 `schema_template/examples/fa4_prefill` 三个节点与 dispatch，附“固定输出/原地写回判据；验证近似精度和完整调用计量范围”的说明，不额外指定 Wiki 页。本轮另一位已完成自身寻路的代理仅凭这段交接按 Implement 角色独立作答，随后与实际宿主接口核对。

**独立收件回复。** 对方先按案例 README 第 27 行和 dispatch 把 B=3 选到 root，再核第 34–37、62–81 行的两个 BF16 观察值、对象身份和固定 oracle 的两项阈值，计划核查完整 `forward`。对方自行发现第 82–92 行的叶子全是 pending，未收到 4.6.1 原语资料、整次 `forward` 计时或 NCU 报告，也发现 CuTe DSL 与独立适配器的限制。其判断是可以交付实施、验证与计量的安排，历史或主核时间无法提供本次完整调用成绩。持有整个 checkout 的人可再经根 README 查阅，单独收到目录时该路径未随包附送。

1. `coder.schema_view()` 真正展开了 `root`、`packed_persistent`、`split_kv`。返回的 `hardware['Wiki']['Profile']` 仍是 `<wiki-profile@pending:NVIDIA/>`。能够读到正式 `Require`、来源、范围和精度，不需反扫 Wiki 才知道自己要实现哪套设计。当前包未提供 E40002 正文/表，8 个 pending 均不能提供 commit 身份。若某项决定依赖它们，回报具体缺的是设备、栈资料还是测量；`schema_implement/prompt/implement.md:1–5` 要求核对另附资料，从资料快照本身推不出候选实测或隐式填补 pending。[实际接收 `coder.py:236–262`](../../schema_implement/tools/coder.py) · [实现提示](../../schema_implement/prompt/implement.md)
2. 自动 Coder 从 run cwd 读 `inputs/schema`、`effective.json`、eval、规则、Task 绑定、补充资料及反馈，原始仓库路径不是自动载入 Wiki 的通道。Task 或 notes 若有实际本地 Markdown 链接，可由 `freeze_feedback()` 固定存在的目标；裸 `repository@ref:path` 不等于该种链接。手工作业的实现者有 checkout 时可从根 README 找 E40002 或 CuTe DSL 栈；补读结果还须核对卡型、版本、原始测量对象，不应凭常识扫描全库重建缺失的固定资料。[实际固定和 prompt `implement_kernel.py:152–218`](../../schema_implement/implement_kernel.py) · [Task/反馈链接 `coder.py:265–302`](../../schema_implement/tools/coder.py)
3. FA4 旧题有 `reference.py/input.py/shapes.json` 和原始核对材料，但该题目录没有 `eval.json`，原 `shapes.json:3` 的 `init_kwargs` 也是 `null`。当前自动适配器固定收字典对象，要求自足 eval 和 Python Model/Triton，且该 FA4 的 `Stack.Language` 明写 CuTe DSL。于是它适合核对 Design 接口与人工交接，不能拿来声称本次自动实现或用 Wiki 解决适配器缺口。上表 vector_add 的初始化检验独立排除了这个混淆。[原题 shapes](../../kernel_wiki/aka-four-problems-20261019/fa4_prefill/shapes.json) · [eval 检查 `agate.py:18–49`](../../schema_implement/tools/agate.py) · [实现栈检查第 176–181 行](../../schema_implement/implement_kernel.py)

## 可复验的命令与待后轮判断的问题

从仓根运行。此机默认 `/usr/local/bin/python3` 缺 PyYAML，纯校验首次退出 2，改用已有 Python 3.13.12 / PyYAML 6.0.3 环境后通过；标准库复算用默认 Python 即可。探针只调用宿主本地资料函数并在临时目录写快照。

```sh
P=/tmp/ks-round2-r1-venv/bin/python
"$P" -B schema_template/check_yaml.py schema_template/examples/fa4_prefill/root.yaml --read-only
"$P" -B schema_template/check_yaml.py schema_template/examples/fa4_prefill/root.yaml --read-only --graph check --set 'tile_count(t)=4' --set 'valid(t)=1' --set 'rescale(n)=1' --worktiles 1
python3 -B gpu_wiki/examples/profiling/ncu_action.py --case fmha_fp8 0
"$P" -B schema_discussion/gpu_wiki_schema_workflow_fit_20261204/fit01_design_probe.py "$PWD"
git --no-optional-locks rev-parse HEAD origin/main
```

两次 Template 校验均退出 0，4 个 YAML 无规范化改动、3 个设计节点通过。有限图仅针对一个代表 worker 的给定样本，194 个 action、700 条边、29 个边界跳过，无环。[原始探针](fit01_design_probe.py) · [规范化与有限图范围](../../schema_template/README.md#校验边界)

后轮可优先验证两处最小改动的价值。其一，在 Design 接收 Contract 时用一句话把按问题查阅的物理 Wiki 入口连到 DOC2 已有语义，请一位只从 Design 开始的读者找卡档，并另核他能否辨别工作树页与固定提交。其二，给真实的 Task 起点一个范围窄、可复现的选材与携带示例，考察 Implement 收到几份资料、依据是否包含适用条件、是否保留原 Contract、是否仍能用零 reference 或现有自足 JSON 运行。单页递归至 385 件的证据足以测试输入规模，尚不足以选定新的加载策略。此轮未提出新字段、强制阅读顺序或性能结论。
