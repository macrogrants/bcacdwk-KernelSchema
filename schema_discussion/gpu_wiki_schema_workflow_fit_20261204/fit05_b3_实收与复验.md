# 读者 B 的实收与复验

## 两个真实角色窗

| 窗口 | 首次依据与结论 | 冻结 UTC / SHA-256 |
| --- | --- | --- |
| 隔离 Optimize | 从角色提示到 manifest 的两个普通根、固定 kernel 与反馈。两条人工判断是重叠域的静态 repair 和历史 GEMM 可复算范围。 | 2026-12-04 16:42:33，`943251f3a40bd17095cc0bba828ff7e2e6fa88a4f4752f880e69ff90fcef5713` |
| 隔离 Implement | 从 A 递来的工作纸、三节点 Schema、E70013/E40002 摘件与原始五窗的一行 TSV 投影，读出四槽初次回绕及 K/V 不同释放，独立得到 32.000 µs。 | 2026-12-04 16:44:53，`5bd527a6b89ecea50adbc97d480f7aaa1dd1d7fbd7c0a130858daaa65bdb0a8f` |

两份文件按冻结字节复制进讨论目录，访问根在原答开头。答完整后才核对固定 Git blob。E70013、E40002 两页的原件 SHA、五个节选的行段、SHA 与文字全部一致，原 TSV 的 SHA、表头与第 24 行也一致。该行已公布五窗和与中位，同我的独立计算逐项相等。原 root v8 到 A 的 v9 只有版本和最后一条 REALIZATION.Require 有变动。Implement 按已定 Require 行事；若无法兑现应交设计方处理 design_gap，只有获授权的 Planner 能改设计。原始初答保留原文。[Optimize 初答](fit05_b1_Optimize初答.md) · [Implement 初答](fit05_b2_FA4收件初答.md) · [原 TSV](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-times.tsv) · [实现方法](../../IMPLEMENT_SCHEMA.md)

修订提示后，再读 `/tmp/ks-r5-reader-xm5544ou/optimize/request.txt`（SHA-256 `8db2f1dab798859490484d9cef90d472394a3090a5ac04a6152b2c941b59e9b2`）。本次指令按主张要求核实条件。Triton v3.7.1 的标量/张量指针 API 说明可以解释两次 masked load 和一次 masked store 的 false lane；它不保证 tl.add 舍入、真地址有效、PTX 或设备性能。硬件约束应核目标/配置，实测比较则另核设备、工况、指标、单位、窗口。固定候选和两包字节与首次一样。另复读 A 的 `post/after-{none,language,handwritten,case2}/implement-before-model.txt` 和各自 `impl/state.json` 的 reference_paths。实际 prompt 列表为 0/1/1/1；后面三份的文件分别为 triton_3_7_1_language.json、abi-note.json、wiki.json，摘要前 16 位 c6c0db0d563f16ce、7cd3c55b5c5380cd、159c8d397aef7c06。各窗口都有按接口、布局、配置及比较计量分别核实的语句。这一步是明示复读。[Design 原始路线与四组对照](fit05_a_design.md)

## 支持栈的离线业务入口

以下调用实际 Workflow 和各模块的 `main(argv)`、解析、验证、快照、请求与结果处理。用仓内 vector_add 固定 Task、Schema 与 eval，复用离线 FakeClient 和候选回调；未运行其 Python/GPU 源码。三份附件为两个同目录名 paper 的自足目录（均含 metric.txt 与 record.bin；两套内容不同）以及 A 实际交接的 wiki.json，均作为独立普通输入。该工作纸在 vector_add 中只作传递测试。主动重算每个收件根的文件图和 SHA，文本还核对实际 prompt，二进制成员核对冻结字节。对旧反馈的单独运行直接除去 materials 字段，无显式资料。

| 起点 / 操作 | 角色收件、候选归属和结果 |
| --- | --- |
| Task，显式重复一个路径 | Design 的两目录各两件及一个 JSON，共五个唯一文件；I 收三个根，O 从本次反馈收三个根。done；完成后 resume 没有重放。 |
| 已有 Schema，显式重复一个路径 | I 收三个根，O 收相同三个；后者有 CPU transport 的七个 case。done；resume 没有重放。 |
| 外部旧结果，先删除两份已冻结材料的最初发表路径 | O₁ 收一个显式根（传两次）与两份旧反馈声明的快照。三根不同；O₁ 的源反馈 job=null、cases=[]。静态 repair 后新 I 实收三根；O₂ 无显式 reference，从新反馈收三根与本次 FakeClient 的七个 case。done；resume 没有重放。 |
| 旧结果，移除 materials 字段，零普通件 | O₁、首 I、O₂ 均收零根。done。 |
| 外部包在两原始发表路径已删除后，改已声明的 record.bin 一字节 | O₁ 在写作前返回 needs_input；诊断含当前 feedback、相对包和成员 record.bin。未进 I。 |

第一次运行的独立见证目录依次为 `/tmp/ks-fit05-b-flow-task-tju37jnh`、`/tmp/ks-fit05-b-flow-schema-rwgasdos`、`/tmp/ks-fit05-b-flow-external-cwfyd7h0`、`/tmp/ks-fit05-b-flow-old-56jv3z03`、`/tmp/ks-fit05-b-flow-broken-7rzynkbd`；每处的 reads.json 保留收到的逐文件图。入口在 `/tmp/fit05-b-X8zml1aO/stages.py`。现有 CLI 子进程、旧状态等回归 `test_workflow.py -k 'three_starts or real_workflow_implement or older_state_reuses or external_references_follow'` 通过 7 个。CPU transport 的 job-original 等字段只检验反馈来自当前实现。[Workflow 测试](../../schema_workflow/tools/tests/test_workflow.py)

## 独立边界的首次结果

1. 同一次外部首 O 里，显式传原件 A、发送者快照 S，且反馈声明 S 来自 A。所有材料正确，第一次 O 却留下指向已删 input/reference/001 的第二个包。O 报 done，Workflow 签收该 manifest 报 input_changed。见 `/tmp/ks-r5-b-dup-nsqaepqa/op/input/manifest.json`。
2. 外部 O 完成后仅改它已经读取的旧反馈所链接的 response.json；result、feedback、固定包与源码均未改。新 I 首次签收时将另一内容存入 inputs/feedback，coder 调用次数达到 1。源、O 与 I 在 `/tmp/ks-r5-b-rebind-3c1ou05j`。它说明只绑定反馈 JSON 顶层不足以保全被引用的候选诊断。该测试的外部数据没有作业；替换文字只作为字节标记。
3. 在两个已完成 Workflow 中，替换 last_usable.feedback 直接声明的 I 的 inputs/reference/000/metric.txt。同一时刻子 I 的 check_manifest 报 input_changed；Workflow --resume 返回 0/complete/done，last_usable 非空。实验后还原了第一次见证目录的字节。

## 作者修复后的独立回跑

同一探针（SHA-256 `019e9d97675fbee5d2a857281f11d6af2c95e3abf142099b7b23f1bfd5b24b70`）修前七项逐一失效，修后七项通过，进程 exit 0；独立日志为 `/tmp/fit05-b-X8zml1aO/{pre-checks.log,post-all.log}`。复跑命令使用带 PyYAML、jsonschema、pytest 与既有 Agate SDK 的解释器：[七个边界的见证程序](fit05_b_probe.py)

```sh
PYTHONDONTWRITEBYTECODE=1 /tmp/ks-fit04-b-cpu/bin/python -B \
  schema_discussion/gpu_wiki_schema_workflow_fit_20261204/fit05_b_probe.py
```

| 复跑输入 | 实际结果 |
| --- | --- |
| A、S 或 S、A，再加同文件名、同字节但出自另一发布者的 B | 前两者归成可读的一个根，分别保留原件和已核副本来源；独立 B 持有另一个根。两种次序的全部文件和组摘要正确。 |
| 有材料的外部反馈、无 materials 的旧外部反馈；分别改动或删除 O 已审 response.json | 改动得到 input_changed，删除得到 needs_input；四次 I 都是 calls_used=0。未生成 request。 |
| 已完成后重写 I 当前反馈所声明的同名文件 | Workflow resume 的诊断点名 I 的 feedback、相对快照和 reference.txt。返回 input_changed、last_usable=null。 |

另在修后原路重跑上表五条 Workflow：前三个正常入口和旧反馈均 done，坏包仍在 O₁ 点名 record.bin、停止于 needs_input。见 `/tmp/fit05-b-X8zml1aO/post-stages.log`。对 `/tmp/ks-fit05-claim-l4t5xsd4/{no-reference,only-language,only-profile}` 六个真实 I/O 请求再读一次，普通件根数 0/1/1；C6C0DB0D… 语言件、35807A0B… profile 件均核对至各自固定目录，两端相同。

独立比较裸页和小件时，直接运行当前 Design 的 `Inputs.closure`：交 E40002 原始 md 展开为 385 个文件、5,297,874 B。Implement 首建只交此单文件，确切缺项为 E40002-l20d-capture-times.tsv。A 的交接件走相同 Design 方法只收一个文件、5,441 B，I 的逐文件图为 wiki.json→159c8d39…，图 SHA-256 为 `ea6dccc2fc8d1caa86d23c321ad81ea2c0c976adda6e024f5cd363e5094269a4`。原文、原行与本版测量范围见冻结答；二者属于不同的消费用途。[A 的交付](fit05_a_design.md)

三项修订落入工作树后，从同一入口再造完整 Optimize 作者窗 `/tmp/ks-r5-reader-66l0kulq/optimize`。request SHA-256 为 `68240b8b5e60b5d3d7d885a9987387dcf92d3f57a846881ca4438da04ac7ed54`；manifest 为 `18c5a7f6188d2bff26ef0108c8e978a33fc26eb85f3695e0369d6ec7be08ef14`。实际角色正文仍指引到两个 reference 根，逐项 SHA 相等。当前反馈的 kernel.py 为 a0cceaae…，`n<=512` 未变，cases=[]、job=null、environment={}；按原证据再次给 repair，required_fix=true。历史行按同一算式仍得 1,307.583710… GB/s。再从 A 交付的唯一原始行与 root 重读，五窗仍为 34368 / 32320 / 31904 / 31360 / 32000 ns，32.000 µs；四槽的 K/QK、V/PV 释放与初答相符。这是修后回读，两份盲答的内容 SHA 仍与冻结时完全相同。

来源标注在 fork 修复后，B 取得我先前从未看过的新件 `/tmp/fit05_a_final.oDPQZU/rebuilt/handoff/wiki.json`，再读真实收件路径 `windows/rebuilt-case2/design/input/materials/0023/wiki.json`、`windows/rebuilt-case2/implement/inputs/reference/000/wiki.json`、`windows/rebuilt-case2/optimize/input/reference/000/wiki.json`（均相对同一临时根）。新件与三个实收均为 5,402 B、SHA-256 `80df1fc6a1c69ec29fcac3eff0b7618ef958cd575c0a1d2ee6f48a9830aeabe7`。解析两代 JSON，新件只移去三条 original 里的 KernelSchema@ 仓库短名前缀；页、原行 SHA、TSV 和 Schema 设计依据均可继续查验。分别从新归档和三处实收的 raw capture 列相加，五窗及中位仍与冻结答逐项相同。7 条既有 Workflow 选测也在全部修复后第二次通过，7.79 秒。
