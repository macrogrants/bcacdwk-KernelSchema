# DOC2 与模板检查

`Hardware_specification.Wiki` 的叶子统一填写当前 KernelSchema checkout 内的实际目录。规范含 NVIDIA B300、CUDA C++、PTX、SASS 和 GEMM 案例目录的完整 Wiki 示例。旧的章节锚点可跳转到新条件字段。算子源码入口与实验记录沿用原有固定修订规则。[DOC0](../../schema_docs/0.common.md#来源与证据) · [DOC2](../../schema_docs/2.contract.hardware_specification.md#引用格式)

## 流程接口

`schema_template.tools.schema.validate_hardware_wiki(hardware, *, checkout=None)` 接收单个 `Hardware_specification` 映射，成功时返回各叶字段名到真实绝对 `pathlib.Path` 的字典，例如 `Programming.Virtual_ISA`。字段或目录错误抛 `schema.SchemaError`。正常导入的默认根是模板工具自身的 checkout，复制规则集运行时可传入宿主的实际 KernelSchema checkout 绝对路径。它能在其余硬件字段未齐备时独立核验 Wiki。模板库与 `Stack.Template` 成对，ISA 层按实际栈适用性由作者选择与审阅。[只读 API](../../schema_template/tools/README.md#只读-python-api)

`validate_documents` 在内存中查字段与路径形状。常规目录、节点 CLI、standalone 以及 `validate_local_repositories` 会检查目录存在与解析边界。`--skip-hardware` 保留既有的阶段检查范围，生成新 Contract 的流程另调上述 Wiki 接口。

## 核验结果

- Python 3.13.12、PyYAML 6.0.3。执行 `/tmp/schema-b05-a3-venv/bin/python -B -m unittest discover -s schema_template/tools/tests -t schema_template`，162 项通过。固定源码路径的两个 Git 用例只在各自临时夹具中初始化和提交。
- 从仓外 cwd 执行 `check_yaml.py <root> --read-only`，四个模板案例的全部九个设计、minimal 与 vector_add 所在任务均退出 0。DOC2 示例的八个目录全部存在。starter 的六个 Wiki 叶均有效，完整字段校验另有 40 项骨架待填。
- 18 个 `schema_wiki` root 的 144 个目录全部通过专门校验。正式完整校验对 `fmha_bf16/root.yaml` 报出既有的 Architecture、Feature.mechanism、Stack.Language 和 Stack.Toolchain 缺口。资产计数见[实例核验](instances.md)。
- 反例覆盖文件、虚构目录、输入任务旁的同名目录、旧修订和占位、null、锚点、通配符、路径歧义、符号链接逃逸、循环和悬空链接。固定算子入口仍会拒绝 Wiki 目录、浮动分支和缺失符号的引用。[测试](../../schema_template/tools/tests/test_schema.py)

## 运行侧交接

Extract 的新产出阶段及其模板规则快照、Design/Optimize 的作者上下文和测试、Workflow 的联调夹具均已交主管分配。正向构造器位于 `schema_design/tools/tests/test_design.py`、`schema_optimize/tools/tests/test_optimize.py` 和 `schema_workflow/tools/tests/test_workflow.py`。旧语义涉及 `DESIGN_SCHEMA.md`、`IMPLEMENT_SCHEMA.md`、`EXTRACT_SCHEMA.md`、`schema_design/prompt/design.md`、`schema_implement/README.md` 和 `schema_implement/prompt/implement.md`。vector_add 的历史 Triton 补充材料还在 `triton_3_7_1_language.json` 记述当时的使用边界。
