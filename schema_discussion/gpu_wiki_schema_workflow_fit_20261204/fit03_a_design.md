# R3 A · 从已选技术点到隔离作者手中的一份普通资料

R1 的 Planner 能从仓根 README 找到 GPU Wiki，从 Design 的“查 `Wiki.*`”接单还得回到仓根。隔离作者收到的普通 Task 有 53 个固定文件、18 个 Schema 近邻、0 个 GPU Wiki 原件。一份裸 E40002 页在 Design 的链接闭包展开到 385 文件、5,297,874 B，在 Implement 单文件范围又缺少同号表。给一串带完整 commit 的定位符只能读到那串字。已有 `environment.json` 和 Triton 3.7.1 资料展示了能走完全程的普通文件；新的做法沿用相同 `--reference`。 [R1 Design](fit01_design.md) · [R1 Optimize](fit01_optimize.md) · [R2 编写](fit02_authoring.md) · [R2 消费](fit02_consumer.md)

## 一个入口，一种选段

持有 checkout 的准备者先从 Task 或有效节点取设备型号、架构、所选栈/报告采集版和要做的决定。在既有 GPU Wiki 按卡、指令、工具或编程问题向下，读一条 E 正文及本次需要的同号原表。遇到已知 E 号可 `rg --files gpu_wiki` 按文件名定位。一个已有自足普通文件就能回答时直接交它。需给隔离作者几段原文时，R4 加一个可选的本地命令收取明确行区间。在 GPU Wiki、`rg`、现有 `ncu_action.py --case` 已各有入口的情况下，无需新的搜索、测量或 E 编号服务。 [既有导航](../../gpu_wiki/README.md) · [复算程序](../../gpu_wiki/examples/profiling/ncu_action.py)

**交给 R4 A 的 CLI 约定**。`schema_workflow/tools/wiki_excerpt.py` 按自身所在的 KernelSchema checkout 读相对文件。`--ref REV` 或 `--worktree` 明选一次源，重复 `--lines FILE FIRST LAST` 收一或多件 UTF-8 原件中的包含端点行段。TSV 表头和经联合键核过的一行就用两次 `--lines`。这些选项只供主动要求摘录的准备者使用。用 `--out FILE.json` 写一个普通可读 JSON，成功才发布完整输出。输出示例文件可放任务旁或临时目录。宿主和角色没有解析这个 JSON 内部结构的义务，现有自足普通资料继续直接传。无需让 Task/Workflow CLI 识别 `file.md#id`，也无需把 Markdown 标题/anchor 变成稳定的选段边界。

- `--ref` 先把 REV 解析为一个本地完整 commit，再从该 tree 的指定普通文件 blob 读取。每个源记 `KernelSchema@<完整提交>:<相对文件>` 和原文件 SHA-256；每段记原文件行号、选段 SHA-256 和解码后的原文（保留换行）。全文和各选段取自同一份已读字节。`--worktree` 对原文件实际读到的字节作相同处理，只写工作树标识、相对名、原文件和选段 SHA-256，不发任何 commit locator。即使另有同名已提交版本，也不能用它给当前字节背书。保留本机 Git 本地读取的既有约束。 [现行 SourceTree 和 Git 环境](../../schema_extract/tools/inputs.py) · [现有文件与路径处理](../../schema_extract/tools/common.py)
- 源名或 locator 用描述性的 `original`、`source_name` 一类普通键。原文（即使有 Markdown 链接、反引号或 JSON `path`）整体存为字符串。这样另一人的快照只需读这一个文件。用途、适用范围和待证项可以写在 Task/交接 notes；正文、表头、原行与原单位可供复核。源行号补充字节标识，独立于人阅读时的 `#anchor`。无此证据的一般设计可以照常写。
- 路径相对 checkout，范围有效、确为可解码的普通文件；相同行文件多段共读一份原字节。复用 `SourceTree.git/read`、既有相对路径检查和标准库即可。固定提交的 `SourceTree.read` 单独调用 `git show` 也可能返回 tree 说明/符号链接 blob，故仅在读取已知普通 blob 后使用。`read_evidence` 的 `quote` 最多 320 字符且生成 `path`，无法逐字保留长正文和 TSV；不改 Extract 的收据。 [现行摘录](../../schema_extract/tools/reading.py) · [现行材料闭包](../../schema_design/tools/runner.py) · [Implement 允许的补充资料](../../schema_implement/tools/coder.py)

**R4 正式指南只保留一份可复制命令**。从仓根执行。示范选择固定提交，R4 写入指南前用实现本身跑一遍。这里的命令是接口约定，本轮未安装该工具。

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

可在给 Design / Implement / Workflow / Optimize 的相关首建命令中添加 `--reference "$outdir/e40002.json"`。真实 E40002 的 `fmha_fp8/0` 行是 Q/KV=2048、12/12 头、D64、page16、返回 LSE；L20D、NCU 2025.4.1.0，同 capture 先加 launch 的 `gpu__time_duration.sum` 再取五窗中位。五个原值 22,016、20,672、20,832、20,864、20,736 ns 得 20.832 µs。可用来给自己的采集计划定义单位/测窗，FA4 题的完整 forward 含不同输入和输出。此行还缺同窗 DRAM 读写字节，另一台 B300 在 E40001 的读写分子无法参与本行带宽。对一般编程问题，同样可选 E70003 的适用条件和 `#async-copy` 对应原文，核实 `MAIN.LOAD_QK` 的方向、参与者和完成机制。DSL 4.6.1 的编译结果以及两成员归还的具体等待边另从目标和实际验证取得。 [原页](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md#launch) · [原表](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-times.tsv) · [E70003](../../gpu_wiki/programming/cute-dsl/E70003-async-copy-and-pipeline-completion.md#async-copy) · [FA4 原要求](../../schema_template/examples/fa4_prefill/root.yaml)

## 正式入口中的具体落点

| 所有者与文件 | R4 修改与原因 |
| --- | --- |
| A · `schema_design/README.md` | 增一个“从 GPU Wiki 准备普通资料”短节，收上面的通用命令、该例的正反用途、普通 reference 用法；开头指向 Wiki 已有四方向，短节便于其它入口深链。既有自足语言/环境资料直接可传。 |
| A · `DESIGN_SCHEMA.md` §1 | 在“围绕当前判断查资料”处直达 GPU Wiki 并链接同一份准备说明。手写或有 checkout 的准备者看卡/栈/采集版，只随本次决定传必需原文。保留现有与近邻、DOC2 的边界。 |
| A · `IMPLEMENT_SCHEMA.md` §1、`schema_implement/README.md` 的 `--reference` 说明 | 实施方法的环境核对段区分持有 checkout 的人和自动 Coder；模块 README 原来未链回此方法，在现有资料段给同一个准备说明链接即可。修正 §0 “该 Schema 已绑定的”这样的过窄措辞，既可随已绑定正式资料，也可给解释依据。 |
| A · `schema_design/prompt/design.md`、`schema_implement/prompt/implement.md` | 用各一短句衔接原有句段。Design 从 `input/manifest.json` 的 `bindings.explicit_reference_files` 找写作快照，说明原文如何支撑当前设计及缺的具体决定。Implement 从请求列出的 `Fixed supplementary references` 读固定文件，对应 `inputs/reference/NNN`，核对设备、栈/采集版、单位/对象及 scope。只有实际缺资料才报告受阻决定。两者可在 notes 引准备者提供的出处；派生文件的 SHA 并不让作者声称独立验证了原仓。 |
| B · `OPTIMIZE_SCHEMA.md`、Optimize prompt、模块/Workflow README、根 README 的三起点条款 | 具体见 [B 的资料传递设计](fit03_b_flow.md)。公共命令只需链接上述小节；Optimize 在 `input/manifest.json` 找字节，按 `source` 到 `snapshot` 对应，先区别候选 feedback 和补充资料。 |

Design prompt 第 5 行当前无条件写“Append a real entry symbol after reading the source.”。在原句内限定仅针对 DOC1 的 `Golden_reference.Source` 等真实代码入口。DOC0 对 `::` 有相应入口/符号时才用；R1 对 Wiki 虚构 `::does_not_exist` 的机械检查也会通过，更应避免教作者给 Markdown 硬造符号。 [现行作者原句](../../schema_design/prompt/design.md) · [DOC1 的实际参考入口](../../schema_docs/1.contract.algorithm_requirement.md#golden_reference)

DOC2 已规定单叶一个 `repository@ref:path`、冻结用 commit、Hardware 指具体型号文件；附录/行号及可点击锚供交接导航。已授权并核准的正式入口才写进对应叶，发送一份摘录不改变原 Contract。允许的 pending 保留，普通资料可以只用于支持某个决定。Template、样例 Schema、提取器、整份 `gpu_wiki/README.md`、Design/Implement 的一般闭包及隔离权限无需为此改动。 [DOC2](../../schema_docs/2.contract.hardware_specification.md#引用格式) · [Design 真实请求](../../schema_design/tools/runner.py) · [Implement 真实请求](../../schema_implement/implement_kernel.py)

## R3 的 CPU 核验

在仓根运行 `/opt/venv/python3.13.12/bin/python3 -B schema_discussion/gpu_wiki_schema_workflow_fit_20261204/fit03_a_probe.py`。探针只测现有收取器，先从上述固定对象按命令列的行号手工组一份普通 JSON，临时附件 4,288 B，SHA-256 为 `ebe3c5aa6b8829e7210e22659720a324e1626c3452a621f75f22c12109d4e8f7`。Design `Inputs.closure`、Implement `snapshot_reference`、Optimize `Inputs.closure` 各收 1 个文件，字节一致。对照将仓内合法相对名放进嵌套 `source_path`，隔离目录缺该目标，三个底层收取器均报 `needs_input`；Design 高层 `discover()` 对某些有问题的可选资料会记 omission 并继续。固定 source/hash、原文、副本和闭包已验证，正式 CLI 和真实新读者留待 R4/R5。 [可重跑探针](fit03_a_probe.py)
