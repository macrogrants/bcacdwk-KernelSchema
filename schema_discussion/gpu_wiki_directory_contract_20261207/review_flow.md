# 独立终审 B · 首次写作与审阅

## 独立入口记录

从仓库 README 的提取和独立 Design 入口进入，先读 EXTRACT_SCHEMA.md、P1 阶段页、worker/reviewer 指令及 DESIGN_SCHEMA.md、Design 写作提示。未读取本次其余作者报告或迁移清单。P1 页面给两个角色同一份本轮 `<wiki-directories>`，要求 worker 先对照固定来源、reviewer 独立核对每叶。Design 写作提示首段指向 `input/wiki-directories.md`，要求先查再写已有的虚拟仓内目录。DOC2 区分硬件资料目录、已选栈、实测与真实 Golden_reference.Source。随后从两个 CLI 的 main 顺着实际执行函数找首轮请求。

## 首轮独立 CPU 复现

- P1 以临时 `scalar_copy` 固定源码启动实际 Store、冻结规则、`prepare_attempt`、`build_prompt` 与 `accept_result`。测试只对模型用脚本回执。源码前段明确 AMD MI308X / HIP，worker 的九个目录均存在，其中有 `/KernelSchema/gpu_wiki/hardware/amd` 和 `/KernelSchema/gpu_wiki/microbench/amd/mi308x`。从首轮清单选择这两个叶，其余保留适用上级；固定 reference 仍指向临时源树经摘要固定的 `kernel.py::reference`。worker `complete` 的 check=0，P1 尚无 approval。独立 reviewer 窗包含相同清单与独立审适用性的要求，`approve` 后 merge_check=0、P1 有 approval、进入 P2。
- 首轮位置反例，将同一句设备说明移到同一固定源文件 4300 字节的无关注释之后，实际清单变为与未指定设备相同的六个通用目录。主机目录和源身份均可确定，但原 `_wiki_task` 每个文件只读前 4096 字节。[P1 装配](../../schema_extract/tools/prompts.py)
- Design 用正常 CLI 的 `main` 从临时 Task 开始，仅替换最后的模型传输，保持选材、输入快照和请求装配。没有显式 reference，`--max-calls 1`。Task 通过绝对 OS 路径链接外部 scope，指定 T-Head PPU001，首次且唯一的 `write` 收到真实硬件与本卡微测目录，共九个；指定卡型缺席时得到六个通用目录。该传输探针故意报告任务没有提供固定比较入口，不产出候选。另一反例，仅把目标指定为 A100 时也只给六个通用目录，实际硬件目录有 A100 资料。原筛选只从微测子目录识别卡，A100 没有专属微测子目录。[Design 装配](../../schema_design/tools/runner.py) · [NVIDIA 硬件目录](../../gpu_wiki/hardware/nvidia/README.md)
- 原 Programming 清单在 `AMD MI308X / ROCm / Triton 2.2.0 / softmax` 下唯一的较具体入口为版本限定的 vector_add 3.7.1 例子。该目录只有 Triton 3.7.1 masked load/store 语言资料，清单没有版本说明。三个发现已在修复前报给主管。[目录枚举](../../schema_template/tools/wiki_catalog.py) · [示例资料](../../schema_workflow/examples/vector_add/triton_3_7_1_language.json)

## 范围、冻结与资料

- 旧冻结规则继续以其自身的 starter 和写集为准；新规则按前一稿保留硬件其余字段。P1 原始写集只有 root，后续阶段冻结共享 Contract，带上限的维护任务另核定义阶段与字段。独立跑了五个相关 Extract 测试，覆盖 P1 完成、更改冻结字段、旧规则、worker 完成后删除目录时拒绝 reviewer 批准、维护草稿恢复及独立审阅。五项通过，另有五个子用例。[事务](../../schema_extract/tools/tests/test_artifact_transactions.py) · [恢复](../../schema_extract/tools/tests/test_maintenance_receipts.py) · [复核缺失目录](../../schema_extract/tools/tests/test_prompt_materials.py)
- Design 第一次候选、错目录后的修稿、单次普通附件及 Workflow 恢复的五项相关测试通过，另有两个子用例。独立把有效虚拟目录和一个真实绝对 OS 文件路径写进同份 Markdown。普通文件被逐字节固定，目录继续作为导航。换成实际不存在的目录，原材料处理对必需链接报告 `needs_input` 和该原路径。[材料处理与用例](../../schema_design/tools/tests/test_design.py) · [Workflow 恢复](../../schema_workflow/tools/tests/test_workflow.py)
- 单独跑标准 `check_yaml.py …/vector_add/schema/root.yaml --read-only`，二个实际设计通过，三份 YAML 预览均无改动。该 root 的 Golden_reference.Source 仍为 `KernelSchema@2c9c346cdd0373821b633012bdfece446c766d65:schema_workflow/examples/vector_add/eval/reference.py::Model.forward`。另跑固定入口反例组，通过一项及三个子用例。[示例](../../schema_workflow/examples/vector_add/schema/root.yaml) · [固定来源测试](../../schema_template/tools/tests/test_schema.py)

## 修订后在同一入口复查

首次修订将硬件、编程、微测与采集目录按实际仓树枚举，包括厂商索引里的型号，并单列版本适用范围。用同一临时 P1 及 Design 调用复测，43 个导航项分离说明文字后均能解析至仓内真正的目录。MI308X 说明在前段或 4300 字节之后，两个首次写窗均可查到该卡；用有效方案再次经过独立批准与合并，进入 P2。单次 Design 的隔离作者能据硬件目录说明为裸 A100 选 NVIDIA，为 T-Head PPU001 选本卡微测，未给身份时按首行说明选通用上级。Triton 2.2.0 的输入能从显式版本和 API 限定识别 3.7.1 摘录的范围。

同次复查在 P1 发现剩余案例入口缺口。来源 ID 为 `job_001`，固定来源明确给出 GEMM 和 `C=A@B`，实现与参考均计算两个二阶输入的矩阵乘法。实际首窗 Sota.Kernel 与 Sota.Schema 都只有 Wiki 顶层，当时仓中各有六个算子族。复现与按真实算子族列导航的修法已反馈主管。

最终复核使用同一 `job_001`，另外取与仓库 GEMM 案例相符的 NVIDIA B300 / CUDA C++，避免跨设备借用。修前对于这一组合也只有两个顶级 Wiki；修后正常 P1 worker 请求中两类 Sota 均列出六个真实家族，可直接为实现和设计分别选取 `operators/gemm`。在最终版再次重复前述四组真实 Design 首窗，56 个目录全部存在，四组各自选择保持正确。再次冻结并走 P1 正常请求、worker 完成、独立 reviewer 批准和合并，最终退出 P1 进入 P2。硬件其余字段沿原有归属保留，目录的适用条件由作者和 reviewer 对照原材料判断。

最终版针对首写、错误后的修稿、实际目录枚举、两个 P1 角色和批准前目录删除的六项回归另行通过，含六个子用例。独立核验采用 CPU、本地 checkout 和隔离临时工作区，脚本替代真实模型响应；本轮未重新运行 GPU 正确性或性能测量。
