# R4 A · 把选定原文交到 Design 和 Implement 工作窗

持有 checkout 的准备者现在能从 Design §1、Implement §1 直接打开 GPU Wiki，根据设备、已选栈或工具采集版查原件。两条方法和独立模块入口指向同一份可复制的准备说明。命令只读点名的文件及行段，作者继续用普通 `--reference` 收件。正式示例按 Markdown 原样执行过。[Design 方法第 31 行](../../DESIGN_SCHEMA.md#1-接收-contract建立设计起点) · [Implement 方法第 21 行](../../IMPLEMENT_SCHEMA.md#1-确认任务设计与实现起点) · [公共示例第 23 行](../../schema_design/README.md#从-gpu-wiki-准备普通资料) · [Implement 模块第 16 行](../../schema_implement/README.md)

## 补丁与来源身份

- `schema_workflow/tools/wiki_excerpt.py` 第 16 行从指定提交的树检查普通 blob 并读原字节，工作树通过已有 `SourceTree.read` 取当前普通文件。第 41 行的 CLI 解析一次 REV，按文件合并请求。输出只含每个文件的 `original / sha256` 及各个选段的 `lines / sha256 / text`。行号从 1 起，两端均计。工作树标作 `worktree:相对名`，源内容的换行保留在正文中。第 74 行复用原子 JSON 写入。三个模块无须为选段新增读入协议。[选段实现](../../schema_workflow/tools/wiki_excerpt.py)
- Design 写作指令第 7 行从 manifest 的 `bindings.explicit_reference_files` 找可读字节，给节点/动作或 `REALIZATION.Require` 标来源及适用条件。宿主对临时 JSON 的 Git 状态和摘录所述原文件是两项事实。DOC1 代码入口需要确实存在的符号，DOC2 Wiki 叶保留一个文件或目录 locator，浏览锚点、选段行号随 notes。补充资料支持设计，正式 Contract 绑定按任务方确认的来源维护。[Design prompt](../../schema_design/prompt/design.md)
- Implement 指令第 3 行让 Coder 打开请求列举的 `Fixed supplementary references`，对照固定的 Design/Require 核设备、版本、对象和单位。具体证据缺口只在影响必需对象时进入 `gaps`。当前候选耗时需要相应候选反馈；历史测窗可用来规定采集方法。[Implement prompt](../../schema_implement/prompt/implement.md)

## 原字节和三端收件

固定提交 `dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2`。仓外运行实际 CLI，用另一条 `git show` 调用读取原件，对全部原文件摘要、选段区间、原文和选段摘要逐项比对。正式示例中 E40002 正文、表的文件 SHA-256 分别为 `18cfb0c15c54b7e39c4802f0a431169708dae4344b69ba4c102554d37fc3b57a`、`6f6969b87f5a60bac62143637ef59e007ff67841a9d265a6073d3377bcb1deec`。从实收表头及公开示例行复算，五个 capture 的合计为 22,016、20,672、20,832、20,864、20,736 ns，中位数 20.832 µs；原行 SHA-256 为 `80a958ef8aa19adc9ddf25f315712db9856e17db7877f0e4daf5ea6965dd9881`。另取 E70003 的适用条件和异步搬运段验证同一接口能处理编程问题。[核对原件第 25 行](fit04_a_probe.py) · [表行复算第 92 行](fit04_a_probe.py)

| 传入的普通材料 | 附件字节 / SHA-256 | Design 写作请求 / Implement 请求所列目录 / Optimize 普通收件的固定文件数 |
| --- | --- | --- |
| 无 | — | 0 / 0 / 0 |
| 原有 `vector_add/environment.json` | 1,344 B / `00222f8edfcb31e6e2538b3b1a8721bf9b4fe05d46f1d4bbf369a46350df9ba5` | 1 / 1 / 1 |
| 公开示例 E40002 | 3,708 B / `a4f346c75a0e9d77351ebaba530b60b37411c6ab4367b2bf6ca991f14d87d01c` | 1 / 1 / 1 |
| E70003 两段 | 1,496 B / `20f4966ea44911b9c6cd6b1535e8436aba52b437aea7c79a4df23465f0028f56` | 1 / 1 / 1 |

Design 的 `vector_add` Task 在无额外资料时固定 58 个文件，发现 18 个 Schema 近邻。增传 E40002 后共 59 个文件，`input/materials/0023/e40002.json` 的完整正文和编号路径进入写作请求；其余 Wiki 原件没有被收进来。Implement 的 `initialize/prompt` 实际列出 `inputs/reference/000`，其中只有该 JSON。Optimize 的普通 `Inputs.closure` 收到 `input/materials/0001/e40002.json`。三份 SHA-256 相同。R2 的裸页对照已有 Design 固定 385 文件、5,297,874 B 和 Implement 单页遇到范围外链接的结果，本次用选段直接比较。[真实请求装配第 49 行](fit04_a_probe.py) · [R2 裸页实测](fit02_consumer.md)

在配置好 PyYAML、jsonschema 和 pytest 的 Python 环境中从仓根重跑如下。探针自行建立新的仓外目录，打印路径，保留 `writer-request.txt`、`coder-request.txt`、manifest 和固定附件。本次记录在 `/tmp/ks-fit04-a-jt_dpvh6`。使用可进入 Python/Triton adapter 的 `vector_add` 核实交付，Design 在模型调用边界记录写作请求并返回测试停止，Implement 止于实际初始化和生成请求，Optimize 此处测试普通读入器。全链路工作窗由 R4 B 另测，独立作者的判断属于 R5。

```sh
python3 -B schema_discussion/gpu_wiki_schema_workflow_fit_20261204/fit04_a_probe.py
python3 -B -m pytest -q -p no:cacheprovider schema_workflow/tools/tests/test_wiki_excerpt.py schema_design/tools/tests
```

新增 12 项针对性测试，和 Design 原有 29 项及 72 个子例一起通过。首项在临时 Git 仓从另一个 cwd 真正启动 CLI，分别取同名文件的两个提交、脏工作树及新增文件，验证空格/Unicode 文件名、CRLF、LF、CR 和无末尾换行。其余检查非 UTF-8 原件、坏版本、缺项、目录/符号链接、行号错误、输出硬链接/原名覆盖，以及同一原件两段之间内容改变时仍使用一次读取。现存有效输出在输入校验失败后字节一致。工作区源码输入、GPU Wiki 和正式样题均未由 A 改写，测试的 Git 提交仅在临时夹具。此次没有模型或 GPU 调用。[CPU 回归](../../schema_workflow/tools/tests/test_wiki_excerpt.py)

本机探针使用 `/opt/venv/python3.13.12/bin/python3`。同一解释器加载已有测试环境的 pytest 后完成上述 41 项测试。Implement 的定向回归另以已安装的 SDK 和测试替身核对同一请求中仍有 `references cannot replace CONTRACT`，固定资料与修复反馈各从原绑定读取，该项通过。[既有 Implement 用例](../../schema_implement/tools/tests/test_implement.py)
