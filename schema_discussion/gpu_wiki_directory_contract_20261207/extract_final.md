# P1 与目录菜单终验

真实 `bf16_nvfp4_gemm` 从新 starter 进入生产 Extract。worker 和只读 reviewer 各收到 4,268 字节的可选目录，实际选择的八个 Wiki 叶均通过完成、批准和合并检查，进入 P2。实现与标准答案仍固定到各自的源码函数。本次 CPU 脚本化回执保留清单、角色输入摘要和两阶段检查结果。[末次回执](extract_final.json)

- 菜单直接列出现有硬件厂商和收录型号、微测卡、编程目录、工具平台与采集版本。两个案例库按实际批次列出算子族，深层实现再按任务识别。仅给 A100、未给型号，或设备说明在独立 host 深处，都能看到同一批可选设备目录。限定摘录单列为 Triton 3.7.1 的 scalar/tensor-pointer masked load/store，其他版本或 API 需另查材料。[菜单生成](../../schema_template/tools/wiki_catalog.py)
- `Store.create` 从通用 starter 建立 root，原写集不能登记已独立采用的模板库。新的 P1 只增加配对所需的 `Stack.Template` 叶。合成夹具将设备和独立模板库声明放在固定源码第 4,552 字节，两个角色分别引用原句并通过实际批准门。落地值为 `CuTe C++ from CUTLASS 4.3.2` 与 `/KernelSchema/gpu_wiki/programming/cute-cpp`，其余 Stack 字段保留原值。单边登记、空身份、占位、不完整维护授权及后续阶段改写均被拒绝。[权限与回归](../../schema_extract/tools/tests/test_artifact_transactions.py) · [角色装配](../../schema_extract/tools/tests/test_prompt_materials.py)
- Wiki 解析拒绝 `.git` 路径段、指入实际管理目录的链接和当前仓已识别的独立 Git 管理目录。无 Git、指针不可读或损坏时，普通实际资料目录仍可用；合法的隐藏资料目录也可用。定位真正算子源码的检查继续使用原有规则。[只读解析](../../schema_template/tools/schema.py) · [路径测试](../../schema_template/tools/tests/test_schema.py)
- CPU 测试通过 164 项模板校验、18 项 Design 和 52 项 Extract 权限、材料、维护和审阅用例。单独复跑无关键词的案例目录和两种后端的脚本化 P1–P6 联调，两项通过。旧冻结规则保留原有字段授权。以上运行使用临时输出，没有模型、GPU 或远程调用。
