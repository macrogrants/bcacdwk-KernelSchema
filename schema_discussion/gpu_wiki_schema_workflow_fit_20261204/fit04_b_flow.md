# R4 B · 固定资料交到哪个工作窗

三个 Workflow 新建起点都接受可重复的普通 `--reference`，Task 起点可另给 Schema 近邻。独立 Optimize 接同一资料参数，仍用 `--feedback` 接候选诊断和测量。对 result 或 raw feedback，Optimize 从该条反馈所在目录解析其普通材料，固定实际字节，逐相对名、逐 SHA-256、全映射摘要核实。成功后按本次 `input/manifest.json` 的 `bindings.references[].snapshot` 找到保全目录关系的根；`origin` 是发送者给的来源，`sources` 列实际收到的路径。显式来源与反馈声明的副本各自核实后才可合并；普通 JSON 的未声明可选路径沿用原闭包。[Optimize](../../schema_optimize/tools/runner.py) · [Implement](../../schema_implement/tools/coder.py) · [手递说明](../../schema_optimize/README.md)

外部首个 Optimize 回来后，Workflow 校验这些根并纳入自己的不可变产物。新建 Implement 用 `--reference` 收该组根；首次 keep/repair 同时取得原反馈和本轮意见，按本轮 Optimize 已固定的反馈文本及其声明复核第二次收取。直接 revise 用新 Schema、seed 和本次修订意见；旧候选的反馈单独留在上一版。后续 Optimize 从当前 Implement 的 result 取得本版材料。新进同版的修复意见仍属于 feedback，原 `reference_paths`、累计预算和当前 job 恢复沿旧协议。[Workflow](../../schema_workflow/workflow.py) · [Implement 输入](../../schema_implement/implement_kernel.py)

## 实收

[离线链路](fit04_b_probe.py) 运行 Workflow 及三个业务 CLI 的 `main(argv)` 和生产收取、校验、真实 prompt 组装、结果与状态处理。在同进程派发 CLI 以便截住 Design/Optimize 的写作调用，用既有离线 writer/Agate FakeClient 截住 Implement 的模型与远端。新 Schema 使用受跟踪的 vector_add 目录，revise 使用可被正式验证器接受的测试修订。固定回调选取流程分支，未执行模型、候选或 GPU。外部起点取实际 Implement `initialize/materialize/feedback/result` 产出的静态 N=513 分支缺陷夹具，`cases=[]`、`job=null`；后续测试 transport 自报的 case/job 仅检验本次反馈通道。[外部夹具](fit02_consumer_probe.py) · [CPU transport](../../schema_implement/tools/tests/test_implement.py)

| 起点 | 生产主机看到的次序 | 普通根 |
| --- | --- | --- |
| Task | Design → I₁ → O → 同版 I₁ resume → O revise → 新版 I₂ → O | 初次 Design 另收 1 个完整 Schema 近邻，新 I 各收 4 根；同版 resume 与常规 O 的 argv 均无额外 reference。 |
| 已有 Schema | I₁ → O keep | 新 I 收 4 根，O 从当前反馈逐包核验。 |
| 外部→keep | O₁ → 新建 I₁ → O₂ keep | 首个 O 的 3 个显式件与收到的 2 个声明合为 4 根，当前 I 和再次 O 均实收。 |
| 外部→repair | O₁ → 新建 I₁ → O₂ revise → 新版 I₂ → O keep | 同样 4 根，次版只接本次意见和固定普通根。 |
| 外部→revise | O₁ → 新版 I₂ → O repair → 同版 I₂ resume → O keep | 第一版直接交新 Schema；同版新修复不追加普通根。 |

五条正路的 Workflow 均为 `complete/done`，完成后 resume 没有重放。每个新 I 的真实请求都指向 4 组文件，后续每个 O 的 prompt 含全部四份正文。两份由 A 的正式命令生成，E40002 示例为 3,708 B、文件 SHA-256 `a4f346c75a0e9d77351ebaba530b60b37411c6ab4367b2bf6ca991f14d87d01c`；E70003 为 1,496 B、`20f4966ea44911b9c6cd6b1535e8436aba52b437aea7c79a4df23465f0028f56`。其余是原语言资料和环境记录。四组根的相对名与摘要在每窗重新计算。A 的选段是可选输入，固定纯文本、目录内自足链接、原始语言 JSON 和无资料路径均保有各自的入口。[A 的命令及实收](fit04_a_probe.py) · [准备教程](../../schema_design/README.md#从-gpu-wiki-准备普通资料)

## 缺件与归属

- 移走已声明整包、去一成员、加一成员、替换一字节、只改映射总 SHA，独立 Optimize 均在写作前返回 `incomplete/needs_input`，`calls_used=0,decision=null`，notes 指向实际反馈、包及可定位的成员。caller 另给原始同名包不能挽救错误的固定副本。
- 原始来源标注不存在时，只用声明所指的实物验收。同一目录内两个子目录的同名文件有各自相对路径；另一个来源的同名普通件独立保留。多次显式提供同一来源只有一个根；同一来源的冻结副本也须通过逐项核验。
- 将真实外部 O 与首个 I 之间的旧材料改一字节，首 I 为 `needs_input`。同时修改原 feedback 里的文件图和总 SHA，首 I 为 `input_changed`。两种均消耗零次 coder，未生成 request。增加到 Task 的旧 design_gap result 与普通附件里的 `diagnosis` 不能满足缺少 kernel 的例外。
- 原 Workflow 的无资料三起点、已完成不重放、同版预算及 422 无 job 恢复继续用回归覆盖。新增状态回归删除 `config.material_references` 后从中断恢复，确认跨版继续传旧配置中的普通件。外部首次 O 固定包在运行结束后被换字节，再次 resume 给出 `input_changed`。[Optimize 回归](../../schema_optimize/tools/tests/test_optimize.py) · [Workflow 回归](../../schema_workflow/tools/tests/test_workflow.py)

## 复跑

使用含 PyYAML、jsonschema、pytest 及本地已有正式 SDK 0.14.37 的解释器。先运行 A 的探针，在其打印的目录取两个普通文件。

```sh
PYTHONDONTWRITEBYTECODE=1 /tmp/ks-fit04-b-cpu/bin/python -B schema_discussion/gpu_wiki_schema_workflow_fit_20261204/fit04_b_probe.py /tmp/ks-fit04-a-76k8dcii/e40002.json /tmp/ks-fit04-a-76k8dcii/e70003.json
PYTHONDONTWRITEBYTECODE=1 /tmp/ks-fit04-b-cpu/bin/python -B -m pytest -q -p no:cacheprovider schema_workflow/tools/tests schema_implement/tools/tests schema_optimize/tools/tests
```

最后一次整链 CPU 运行暂留在 `/tmp/ks-fit04-b-l9ojvysb/`。常规分支的每个 O 用 1 次固定回调；Task 起步同版两次 I 累计 2 次，revise 后新 I 从 1 计。外部首轮直接 revise 后，v001 没有 I，v002 的 repair 前后 I 累计 2 次。三个新建起点均按本版当前反馈分类，后续 O argv 不重添材料。

[隔离 Optimize 工作窗的复建程序](fit04_b_window.py) 在生产请求交给 writer 前保存 request 及其真实 input。工作窗仅含 `request.txt`、`input/` 两项，没有预填决定或 writer 回复。当前候选来自离线夹具，附带的静态分派表按 materialize 落下的源码、受跟踪的 eval shapes 计算；普通材料中的独立采集记录保留其设备、对象与单位。准备者可传读者 A 提交的普通文件重新组窗。首份 R5 工作窗在 `/tmp/ks-r5-reader-p7_dhiow/optimize/`。

末次全量结果为 `126 passed, 5 subtests passed in 126.78s (0:02:06)`。解释器来自临时 venv，使用本机已有 SDK 0.14.37、PyYAML 6.0.4、jsonschema 4.26.0、pytest 9.2.0。三模块业务代码及测试通过 `git diff --check`。
