# Extract P1 的目录选择与批准

在临时运行目录对真实题目 `bf16_nvfp4_gemm` 调用 `create_run`。生产装配分别生成新 starter 的 worker 输入和该稿件的只读 reviewer 输入。两者收到相同的 1,089 字节清单，列出 B300 微测、NVIDIA 硬件、CUDA C++、PTX、SASS、SM103 的 Nsight Compute 平台及本题的 GEMM 案例。清单来自当前规则宿主仓，运行材料保留当次文本。[装配记录](extract.json)

离线脚本以题库已有算法和执行单元填入新 starter 的授权字段，选择八个 Wiki 目录，分别提交脚本化的 worker 和 reviewer 回执。原样经过规范化、P1 复读、批准及合并检查后进入 P2。worker 只可写 `root.yaml`，reviewer 写集为空。Golden reference 和实现入口各自保留固定源码修订及函数。此验证覆盖流程与目录绑定，未调用模型、GPU 或远程服务，也未重新评定算子结果。[P1 阶段说明](../../schema_extract/prompt/phases/01_contract.md)

- 针对 P1 的阶段权限、输入装配、维护回执、来源与审阅协议，49 项 CPU 测试一次通过。补充回归验证独立无 Git 目录包中的 H100、B300、未知卡、文件、越界链接及删除后的最新选择，并实际走 reviewer 批准路径，确认 worker 完成后删除了资料目录会阻止批准。[输入装配与批准](../../schema_extract/tools/tests/test_prompt_materials.py)
- 合法 Wiki 修改及按单叶授权的 P1 维护通过。空值、旧提交路径、文件、虚构目录、修改其他硬件字段和 P2 越界编辑被拒绝。旧规则集继续采用旧 starter 权限；只读检查保留原始空 Wiki。权限和目录错误均在临时副本验证。[产物事务](../../schema_extract/tools/tests/test_artifact_transactions.py)
- 最终公共模板规则的 162 项 CPU 测试通过。单叶 API 与整个 Wiki 检查共用路径和目录判据，独立模板库配对仍由整段检查负责。[规则 API](../../schema_template/tools/README.md#只读-python-api)
- 从 `8449967cfccdfaff38993e7434d4f5291a0bb480` 只读取出旧模板规则及该 GEMM 的旧 root。旧规则的 P1 结构检查、只读权限检查均退出 0；同一份六叶全空的 root 用新 P1 检查退出 1。检查前后的 root SHA-256 同为 `34b026f90a32e90c183cda8d61093533883f3a32ec567de3f6dc6eb1296a8134`。
- 输入冻结、executor 快照和阶段联调共 27 项。初跑 25 项通过，KDA 测试作者复制整份新题库 Contract 后越权写入 Device，另一次并行编辑触发了 executor 的身份保护。KDA 夹具改为只转录算法、Execution 和 Wiki，待执行器稳定后，两项单独复跑均通过，KDA 两节点完成 P6 并发布至临时目录。[阶段联调](../../schema_extract/tools/tests/test_stage_flow.py)
