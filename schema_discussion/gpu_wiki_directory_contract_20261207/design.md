# Design 首次写 Contract 的目录输入

Design 在选择近邻前，以固定的 Task、Task 直接引用的材料和显式普通附件为线索，查询当前 KernelSchema checkout，生成 `input/wiki-directories.md`。清单按设备、栈、采集工具和算子列目录及用途，记录在 `input/manifest.json` 的 `bindings.wiki_directories`，随每次请求内联。模板样例和自动发现的近邻不参与目标目录筛选。首写指令要求保留任务已给的适用目录，按现有目录层级落实每个 Wiki 叶，模板库、虚拟 ISA、机器 ISA 按实际栈填写。作者端保留原有输入只读范围，验收沿用正常模板目录检查。[Design 提示](../../schema_design/prompt/design.md) · [Design 运行器](../../schema_design/tools/runner.py) · [设计方法](../../DESIGN_SCHEMA.md)

## 首轮生产入口离线复核

本节保留首次筛选版的目录项计数。完整菜单与四模块合跑见[终版核验](#终版核验)。

用主机真实目录发现、材料快照、请求组装、候选收取、规范化和模板校验。固定本地回调模拟选择器和写作者。以下数据说明实际进入作者窗口的内容和宿主的接受结果。候选来自 CPU 协议夹具，未运行模型、算子或远端测量。[回归用例](../../schema_design/tools/tests/test_design.py)

| 输入与调用 | 窗口及结果 |
| --- | --- |
| NVIDIA B300、CUDA C++、PTX/SASS、GEMM、Nsight Compute SM103，无额外 `--reference`，默认调用数 | 发现 18 个近邻。成功选择真实的 `fp8_mxfp4_grouped_gemm_masked` 并实际读取其描述，正常 `select → write` 两次完成，交付严格校验通过。 |
| 同一输入，选择器返回不存在的近邻，首次候选填入虚构的硬件目录 | 三个实际请求 `select → write → repair` 均包含同一份 996 字节、16 个真实目录的清单。宿主诊断指出硬件目录不存在，修正确实存在的目录后接受。两条路径交付的候选字节一致。 |
| H100，单次调用，附一个指定当前目标和硬件资料上级目录的普通文本 | `write` 收到 724 字节、11 个目录的清单。交付保留任务明确要求的 `/KernelSchema/gpu_wiki/hardware`，微测选 `/KernelSchema/gpu_wiki/microbench/nvidia/h100`，fixture 解释器栈省略两项 ISA。清单中无 B300 微测或 PTX。唯一的普通附件逐字节保持。 |
| 普通标量 Task，无已选 GPU 型号或 ISA | 隔离写窗看到通用目录。原生子进程协议用例亦核实请求已含清单，唯一只读 `--add-dir` 为本次 `input/`。 |

B300 候选的设备入口为 `/KernelSchema/gpu_wiki/hardware/nvidia`，微测为 `/KernelSchema/gpu_wiki/microbench/nvidia/b300`，编程入口分别为 `gpu_wiki/programming` 下的 `cuda-cpp`、`ptx` 和 `sass`。实现与设计的案例目录分别在 `kernel_wiki` 和 `schema_wiki` 的 `aka-cuda-operators-20261030/operators/gemm`，采集入口止于 `gpu_wiki/profile/nsight-compute/nvidia-sm103`。B300 与 H100 两次输入 manifest 均未收入 `gpu_wiki` 正文。固定算子入口仍为夹具原有的 `testing.invalid/pair@v1:reference.py::add`。另有既有的真实临时 Git 用例校验提交、blob 与原始字节。[固定材料回归](../../schema_design/tools/tests/test_materials.py)

## 正反与所有权

- 首写候选给虚构目录、给 E10001 的具体 Markdown 文件，或把 `Virtual_ISA` 留成 null，均被宿主拒绝。省略不适用 ISA 的通用夹具和双 ISA 齐全的 NVIDIA 夹具均通过。存在性由模板验证，目录下资料能否用于当前设备和观测条件由作者读原文核对。[目录规范](../../schema_docs/2.contract.hardware_specification.md#引用格式)
- 小 Task 同时写 `[导航](/KernelSchema/gpu_wiki/hardware/nvidia)` 与 `[本地案例](case.txt)`。修前 Design 和 Optimize 均在准备 Task 时把前者当作缺失的宿主绝对文件，Implement 也拒收含此链接的普通附件。修后这三处仅把现有、合法的目录视为导航。Task 与案例的原字节均被固定，正文附件目录只含交付的说明与案例。在 Design 和 Optimize 的真实读取入口，必需 Markdown 链接给文件、虚构目录、越界路径或锚点的四个反例仍报告缺失输入。Implement 的非法路径和候选摘要绑定测试均通过。[Implement 材料边界](../../schema_implement/README.md) · [联调夹具](../../schema_workflow/tools/tests/test_workflow.py)
- 给 Optimize 一次带真实设计修改的 revise，并将既定 Wiki 硬件目录从 `gpu_wiki/hardware` 改为同样存在的 `gpu_wiki/hardware/nvidia`。宿主在规范化前报 `CONTRACT parsed values changed before normalization`，候选未获交付。Implement 沿用固定 Contract。[Optimize 运行器](../../schema_optimize/tools/runner.py)

## 回归

用本机已有的正式 SDK 0.14.37、PyYAML 6.0.4、jsonschema 4.26.0、pytest 9.2.0 在 CPU 上复跑。四模块共 174 项通过，另有 87 个 subtest 通过。两个从真实 Extract 冻结、发布一/二节点 Schema 到 Workflow 的联调独立运行，两项均通过（94.40 秒）。其余 172 项通过（99.03 秒）。此前并发编辑 Extract 代码时，首次整组测试的双节点联调命中已有执行器摘要保护；随后在代码稳定窗口重跑通过。测试中的 Git 建库和提交均局限于既有测试的临时源仓库。

```sh
py=/tmp/ks-fit04-b-cpu/bin/python
PYTHONDONTWRITEBYTECODE=1 "$py" -B -m pytest -q -p no:cacheprovider \
  schema_design/tools/tests schema_implement/tools/tests schema_optimize/tools/tests schema_workflow/tools/tests \
  -k 'not reviewed_extract_to_workflow'
PYTHONDONTWRITEBYTECODE=1 "$py" -B -m pytest -q -p no:cacheprovider \
  schema_workflow/tools/tests/test_workflow.py -k reviewed_extract_to_workflow
```

## 终版核验

在完整目录菜单、P1 独立模板库成对登记和 Git 管理目录拒绝规则定版后，用同一条命令运行四模块。退出码为 0，pytest 报告 `174 passed, 87 subtests passed in 187.18s (0:03:07)`。收集项包括 Design 33、Implement 61、Optimize 24、Workflow 56，覆盖从真实 Extract 发布单节点和双节点设计到 Workflow 的两项联调。运行使用 Python 3.13.12、pytest 9.2.0、PyYAML 6.0.4、jsonschema 4.26.0 与本地 SDK 0.14.37；模型和远端运行由 CPU 测试替身承担。

```sh
PYTHONDONTWRITEBYTECODE=1 /tmp/ks-fit04-b-cpu/bin/python -B -m pytest -q -p no:cacheprovider \
  schema_design/tools/tests schema_implement/tools/tests schema_optimize/tools/tests schema_workflow/tools/tests
```

另取前述 B300 无附件任务和 H100 单个普通附件任务，实际生产写窗各收到 4,175 字节、56 个真实目录。B300 经过选材回退、首写与修稿后使用本卡微测、PTX 和 SASS。H100 单次写作使用 H100 微测并省略不适用于该夹具解释器的 ISA。两个任务都能看见其它卡的候选目录。规则、实际填写的例子与独立复核如下。[DOC2](../../schema_docs/2.contract.hardware_specification.md#引用格式) · [B300 GEMM 实例](../../schema_wiki/aka-cuda-operators-20261030/operators/gemm/dense/bf16_nvfp4_gemm/root.yaml) · [P1 成对登记](extract_final.md) · [数据终审](review_data.md) · [流程终审](review_flow.md)

复查 60 份现行 Markdown，覆盖顶层说明、DOC0–6、各业务手册、角色与阶段提示、Template/Workflow 示例说明及 Wiki 导航。按旧占位和修订语法、文件名与 Wiki/资料入口的上下文核对，未发现继续要求把提交、具体文件、锚点或 `@pending` 写入 Wiki 的指令或正例。普通摘录和算子源码仍各用其固定出处，Triton 附件中提到 pending 的历史适用说明保持原文。既有提取任务其余硬件事实的缺口和完整校验状态见逐题对账。[固定源码与实验出处](../../schema_docs/0.common.md#来源与证据) · [普通资料摘录](../../schema_design/README.md#从-gpu-wiki-准备普通资料) · [Triton 原附件](../../schema_workflow/examples/vector_add/triton_3_7_1_language.json) · [已签实例](instances.md)
