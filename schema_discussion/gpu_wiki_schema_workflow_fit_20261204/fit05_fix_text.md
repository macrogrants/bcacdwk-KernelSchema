# R5 复核后的资料适用条件与来源身份

## 不同判断用什么条件

正式 Optimize 方法第 25 行和 Optimize、Implement 作者指令（分别第 7、3 行）现在按具体判断取条件。语言原语可依赖栈版本、指针或调用形式，布局可依赖形状和步幅，硬件上限可依赖目标配置。以报告中的数值作比较时才核工作负载、指标、单位和窗口。原有的 Task/Schema 约束、候选诊断和计量来源、允许的 pending、只报受阻对象的规则仍进入作者请求。其他正式入口已有“按需”“适用范围”或特定测量上下文，没有发现同类的无条件要求。[Optimize 方法](../../OPTIMIZE_SCHEMA.md#1-接手设计判断反馈) · [Optimize 指令](../../schema_optimize/prompt/optimize.md) · [Implement 指令](../../schema_implement/prompt/implement.md)

使用受跟踪的 `vector_add`、生产 `initialize/prompt` 及 Optimize CLI，逐组保存即将交给作者的真实请求。每组以同一个已有的静态源码分派反例作为候选，`cases=[]`、`job=null`。Implement 和 Optimize 的 `root.yaml` 与原输入逐字节相同，含其允许的 pending。仅语言组的实际原文给出 Triton 3.7.1 在相应指针形态下 false mask 的行为，历史报告组有逐 launch 原值和原单位。本机产物根为 `/tmp/ks-fit05-claim-l4t5xsd4`。[三组控制与收件校验](fit05_fix_text_probe.py)

| 普通输入 | Implement / Optimize 固定件数 | 实际请求位于各组目录中 |
| --- | --- | --- |
| 无 | 0 / 0 | `no-reference/{implement,optimize}/request.txt` |
| 仅原有语言 JSON | 1 / 1 | `only-language/{implement,optimize}/request.txt` |
| 仅历史五窗与表行 | 1 / 1 | `only-profile/{implement,optimize}/request.txt` |

R5 B 第一次盲读所用的三份 Schema 文件、一份 kernel 和两份补充材料与修正文案后的复读窗逐字节相同。复读窗在 `/tmp/ks-r5-reader-xm5544ou/optimize`。A 独立复读了四个新窗。B 复读了 Optimize 工作窗及上表六份请求，另核实两端材料摘要和条件语句。原始首答保留。以上请求在模型调用前截获，未运行候选或 GPU。[复建 Optimize 工作窗](fit04_b_window.py)

## 选段能证明哪份 Git 原件

R4 的工具把任何 checkout 的本地提交都写成 `KernelSchema@…`，其中包括无 origin、同名 fork 以及只存在于本机的提交。现行选段的 `original` 是 Git 可复查的 `完整提交:相对文件名`，工作树仍标作 `worktree:相对文件名`。在有该对象的来源 checkout 中可直接用 `git show` 核对整件和行段的 SHA-256。工具无需读 remote URL，也不会把路径相同或名字相同的仓库当作已核准的上游。正式 DOC2 仓库身份和任务授权独立确定。[实现第 23 行](../../schema_workflow/tools/wiki_excerpt.py) · [使用说明第 41 行](../../schema_design/README.md#从-gpu-wiki-准备普通资料)

无 origin、带凭据样式的同名 fork origin 和官方 origin 三种临时 Git 仓均从另一个 cwd 真实运行 CLI。各自的两个提交、脏工作树、新增文件都能取对原字节，输出中无远端标识或凭据。当前官方来源 checkout 也用真实示例再跑，E40002 是 3,682 B，SHA-256 `9174be399a7f6e19d17514f920c87ff7f61799ced7f7382e165536fc9d3d054a`，E70003 是 1,483 B，SHA-256 `b1653fc8c80fb7f00df5aca64c11d1e47e8d812a3630e9b093b632cd36df13aa`。与 R4 记录相比，差异只在提交出处的仓库前缀，源行、文件 SHA-256 和选段 SHA-256 完整复核。正式 E40002 示例仍可从实收件复算 20.832 µs，三端各固定一件。此次三控制中的历史摘录少选正文第 26 行，为 3,044 B。[仓库身份与选段回归第 13 行](../../schema_workflow/tools/tests/test_wiki_excerpt.py) · [原件和三端实际收件](fit04_a_probe.py)

在有项目依赖的 Python 环境从仓根运行：

```sh
python3 -B schema_discussion/gpu_wiki_schema_workflow_fit_20261204/fit05_fix_text_probe.py
python3 -B schema_discussion/gpu_wiki_schema_workflow_fit_20261204/fit04_a_probe.py
python3 -B -m pytest -p no:cacheprovider -q schema_workflow/tools/tests/test_wiki_excerpt.py \
  schema_implement/tools/tests/test_implement.py::test_fixed_references_are_separate_from_repair_feedback
```

定向 15 项测试通过，其中 14 项属选段工具，另一项从实际 Implement 调用请求核对补充资料与修复反馈的既有约定。测试仅在临时夹具写 Git 对象。

## 宿主签收已提交的普通文件

另从两端的生产收件器复现，旧函数把目录名为 `KernelSchema` 的 fork 里的已提交普通文件标为上游 `KernelSchema@…`。这条记录指向送入 manifest 的整份材料。Design 第 128 行、Optimize 第 131 行现在对这个保留短名读取 Git 的本地或 worktree origin，使用模板已有的仓库身份匹配规则。解析时沿用模板的作用域优先级，不请求远端，也不把 URL 放入记录。文件逐字节匹配但短名无法核准时，沿用 `unusable_repository_identity`，仍给本地 `commit / path / blob` 和可读快照。核准的短名和普通本地仓名保留原有 locator。该检查凭本机配置和本地 Git 对象识别修订，公开服务器上的提交可用性另取证。[Design 宿主](../../schema_design/tools/runner.py) · [Optimize 宿主](../../schema_optimize/tools/runner.py) · [模板身份规则](../../schema_template/tools/rules/values.py)

两个业务 CLI 在每组第一次写作调用前保留完整 `request.txt` 和 `input/manifest.json`，本次十个工作窗都在 `/tmp/ks-fit05-repo-windows-byefv40b/<组>/{design,optimize}`。前四组使用相同的带空格文件 `语言 note [v1].json`，SHA-256 为 `042b058e2242cef541a011f5a191796f1041bb0d1a6aa80f13a8aba7a1dc18fb`。

| 组 | 两端的实际 Git 记录 |
| --- | --- |
| `no-origin`、`same-name-fork` | 同一 `26b9a746…` 本地提交、相对名、`3c4805b9…` blob 和 `unusable_repository_identity`，省略 `repository / locator` |
| `official-origin` | 官方 origin 配置夹具，`verified`，locator 的仓库身份为 `KernelSchema` |
| `ordinary-name` | `verified`，原有 `ordinary-local@…:语言 note [v1].json` |
| `existing-official` | 当前 checkout 的正式语言文件，`KernelSchema@dd4836f7…:schema_workflow/examples/vector_add/triton_3_7_1_language.json` |

两个同名负例的文件照常进入 Design 和 Optimize，假凭据均未进入任何一份实际请求或 manifest。新的 `test_kernelschema_short_name_requires_its_recognized_origin` 直接核六个宿主收件组合，已有测试另核普通本地仓、路径中空格、不可用 Git、未提交和脏文件。该测试模块共 5 项、14 个子例通过。无资料、仅语言、仅历史材料对照在宿主修正后亦重跑通过。[宿主回归第 88 行](../../schema_design/tools/tests/test_materials.py) · [六份角色请求的生产探针](fit05_fix_text_probe.py)

最后合跑 Design 和 Optimize 的全部 CPU 测试、选段测试及 Implement 补充资料约定用例，69 项、85 个子例通过。
