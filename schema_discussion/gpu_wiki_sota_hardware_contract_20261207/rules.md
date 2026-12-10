# Sota 总库入口与硬件填写规则核验

`Wiki.Sota.Kernel` 固定填写 `/KernelSchema/kernel_wiki`，`Wiki.Sota.Schema` 固定填写 `/KernelSchema/schema_wiki`。普通模板、standalone 和 P1 用的 `validate_hardware_wiki` 复用同一个字段规则，并在读取工作树时核实目录确实存在。其他 Wiki 叶继续按设备、实际栈和采集工具选择现有目录。Design 的目录清单只列两个 Sota 根，不因算子名或附件内容收窄。Agent 可从总库选择参考案例。隔离自动化沿既有权限读快照，Design 的独立选材阶段仍发现并提供真实设计和说明。[DOC2](../../schema_docs/2.contract.hardware_specification.md#引用格式) · [共享规则](../../schema_template/tools/rules/hardware.py) · [宿主目录菜单](../../schema_template/tools/wiki_catalog.py) · [Design](../../schema_design/tools/runner.py)

DOC2 和 Design 首写提示要求按已确认的设备家族或 SM 填 Architecture。B300 属于 NVIDIA Blackwell Ultra，SM103 / CC 10.3。具体构建目标取决于候选。Feature 用机制名和作用域描述同设备的设计空间，DOC2 给出 TMA 完成条件、配对 TMEM 生命周期及单/双 CTA 的 UMMA 例子。Language 依据设备侧运算体，Toolchain 依据本候选的构建入口及同候选的构建、测量或登记记录。已知编译器、历史版本缺失时可写工具名或在工具名后说明缺口。机械检查接受这样的非空值，硬件与构建证据的归属由作者和审阅者核实。[DOC2 主体字段](../../schema_docs/2.contract.hardware_specification.md#主体字段) · [Design 作者提示](../../schema_design/prompt/design.md) · [Optimize](../../schema_optimize/prompt/optimize.md) · [Implement](../../schema_implement/prompt/implement.md)

## 首次 Design 写请求

用正式 `runner.main` 从三份仓外 Task 启动，各限一次调用。随任务交付同型号硬件与同题源码/构建记录的真实行段。宿主实际发现近邻、固定普通附件、组装请求、收集候选和校验。CPU 传输替身回放相应已审 YAML，核对输入包和校验后的 Contract。三次写窗均收到同一份 43 项现有目录清单，Sota 只列两总根。另有 18 个设计供既有选材流程发现。每个输出的固定 `META_DATA.Source` 和 `Golden_reference.Source` 均与原实例相等。[逐例来源、行段摘要与输出](rules_checks.json)

| 候选 | 输入与校验后的栈 |
| --- | --- |
| GDN conv MTP | Python 文件含 CUDA C++ 计算体，`load_inline` 编译。相同候选的 NCU 记录同时有 torch 的 CUDA 13.0 和 nvcc V13.1.115。保留 CUDA C++ / nvcc 13.1.115。 |
| KDA raw prefill | `runtime.py` 使用 nvcc 并加载 `.cu` 文件。留存回执只记历史环境文件的路径和摘要。保留 CUDA C++ / nvcc。 |
| QSA prefill 模板 | `cute.compile` 与同一提交快照的验证环境支持 CuTe DSL 4.6.1 及其 bundled compiler。原例补充列出的 CUDA、cuda-python 和 torch 身份保留。 |

这些运行验证了真实写窗能读到相应规则和材料，并验证了宿主接受的字段。模型生成质量、算子运行结果和 GPU 性能须另有对应证据。

## CPU 校验

在 checkout 外对临时 minimal 任务分别运行正式 CLI 和 Wiki 专项。退出码 0 表示通过，1 表示拒绝。CLI 显式跳过硬件时仍核验 Golden 源码。P1 另行调用 Wiki 专项来检查两总根。Wiki 专项仅检查本区目录及模板库成对条件。[原始诊断](rules_checks.json)

| 输入 | 普通只读 | standalone | 显式跳过硬件的只读 CLI | Wiki 专项 |
| --- | --- | --- | --- | --- |
| 正确两根，工具链写 `nvcc` | 0 | 0 | 0 | 0 |
| 正确两根，`nvcc (historical version unrecorded)` | 0 | 0 | 0 | 0 |
| Kernel 指向库内确实存在的批次子目录 | 1 | 1 | 0 | 1 |
| Schema 错写为 Kernel 根 | 1 | 1 | 0 | 1 |
| Golden 源码错写为实现库目录 | 1 | 1 | 1 | 0 |

使用 Python 3.13.12、PyYAML 6.0.4、pytest 9.2.0、jsonschema 4.26.0 与本地 atrex-gateway-client 0.14.37。完整 Template + Design 198 项通过，429 个 subtest 通过。Optimize + Implement + Workflow 141 项通过，7 个 subtest 通过，包含一节点和两节点临时 Extract 实际发布产物进入后续 Workflow 的 CPU 联调。定稿后重跑首写、修稿、Wiki、普通附件与固定黄金入口专项，11 项及 39 个 subtest 通过。测试隔离了模型传输与远端设备。以下命令从仓根复跑。[Template 回归](../../schema_template/tools/tests/test_schema.py) · [Design 回归](../../schema_design/tools/tests/test_design.py) · [Workflow 联调](../../schema_workflow/tools/tests/test_workflow.py)

```sh
PYTHONDONTWRITEBYTECODE=1 /tmp/ks-fit04-b-cpu/bin/python -B -m pytest -q -p no:cacheprovider schema_template/tools/tests schema_design/tools/tests
PYTHONDONTWRITEBYTECODE=1 /tmp/ks-fit04-b-cpu/bin/python -B -m pytest -q -p no:cacheprovider schema_implement/tools/tests schema_optimize/tools/tests schema_workflow/tools/tests
```

上轮讨论中的 GEMM 子目录示例、历史阶段资料和冻结运行包保留当时的记录。上述五模块中，具体子目录作为 Sota 字段值用于拒绝测试。Optimize 的合成 fixture 本来就填两总根，Implement 使用正式示例，Workflow 的标量数据取自 minimal。真实算子选择、普通附件内的导航、固定源码和实验出处仍有各自的用途。旧冻结 P1 兼容和新阶段的写入边界按 Extract 专项核验。[上轮记录](../gpu_wiki_directory_contract_20261207/design.md) · [来源和证据](../../schema_docs/0.common.md#来源与证据)
