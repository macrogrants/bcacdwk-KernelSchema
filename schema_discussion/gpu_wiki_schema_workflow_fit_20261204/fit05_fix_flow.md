# R5 复验修订 · 首轮反馈及最后可用配对

独立读者发现了两个交付间隔与一个恢复间隔。修前，显式同时给原件 A 和发送者快照 S，反馈又声明 S 来自 A 时，Optimize 的第二个普通根已被删但仍在成功 manifest 内。在同一份原始 result 和 feedback 下，只替换它外链的 response，新建 Implement 却把新文本交给 coder。当最后一次 Implement 的反馈正文没变时，Workflow 完成后恢复也没有检查 feedback 所声明的普通件。复现日志及原始目录在[读者的验收记录](fit05_b3_实收与复验.md)。

| 正常入口 | 正式改动 | 复验结果 |
| --- | --- | --- |
| 独立 Optimize / Workflow 外部首 O | 先捕获每个不同的实物并核材料声明，再按来源关联及相同的完整映射摘要归组。所有关联确定后才发布固定根、重定位逐件记录。 | A/S 和 S/A 均保留一个实际可读根，另一出处即使文件名、字节也相同仍有独立根。旧错误的独立复现为 `/tmp/ks-r5-b-dup-os9q1r79/`，修后的相同操作在 `/tmp/ks-r5-b-dup-1z4k_agq/` 由 Workflow 成功签收。 |
| 外部首 O → 首次 keep/repair 新 I | 在现有 Optimize manifest 的 `bindings.feedback_closures` 保留每个显式反馈此次实际跟随的路径。哈希沿用 `files` 的记录。新 I 与本轮 Optimize 意见同时收到原反馈时，按这组路径收取、比对本地固定副本，目录覆盖确切的成员及各 SHA，原先的材料声明仍另行验证。 | 更换 response、目录内成员或在已审目录添成员，I 返回 `input_changed`。删除已读 notes/response 返回 `needs_input`。均为零 coder、无 request。未在 O 中出现的可选路径即使后来新增也不进入新 I；原来未带普通件的旧式外部结果照常可用。响应从 `OLD_AT_TIME_OF_REVIEW` 变成新文本的修前/修后目录分别是 `/tmp/ks-r5-b-rebind-hu5xeyxc/`、`/tmp/ks-r5-b-rebind-x9vu7ec4/`。 |
| 完成的 Workflow → `--resume` | 签收可用 Implement 配对及复用原状态时，从该配对的实际 feedback 位置检查其明确声明的文件图和总 SHA。该检查也能用于早先已完成、未保存这项额外状态的目录。 | 改 I 固定普通件后返回 `incomplete/input_changed`，`last_usable=null`，诊断定位 feedback、包与成员；未声明普通件的旧结果继续按原流程。 |

手递诊断采用再次冻结并核对已观察字节的方式。发送者须保有本次实际链接的反馈附件。外部普通件的 `origin` 仍只记录出处。独立首建、旧 manifest、同版修复意见与剩余预算沿已有入口；结果业务字段和发表的 Schema 不变。[Optimize 收取](../../schema_optimize/tools/runner.py) · [Implement 收件](../../schema_implement/implement_kernel.py) · [目录校验](../../schema_implement/tools/coder.py) · [Workflow 恢复](../../schema_workflow/workflow.py)

## 复跑与范围

[独立探针](fit05_b_probe.py) 的七项修前反例与修后结果见 `/tmp/fit05-b-X8zml1aO/pre-checks.log`、`/tmp/fit05-b-X8zml1aO/post-all.log`。模块回归另外走真实 Optimize 与 Implement 新建 CLI，组合有/无普通件、稳定、response 替换、notes 消失、目录成员变化和新增，10 项均通过；稳定时逐项读取收到的 response 和目录原件。原 Task / 已有 Schema / 外部候选及同版修复、跨版修订的七条 CPU 路径复跑在 `/tmp/ks-fit04-b-cbtr97_n/`。writer 与执行 transport 用测试替身，没有模型或 GPU 测量。[Optimize 回归](../../schema_optimize/tools/tests/test_optimize.py) · [Implement 回归](../../schema_implement/tools/tests/test_implement.py) · [Workflow 回归](../../schema_workflow/tools/tests/test_workflow.py)

```sh
PYTHONDONTWRITEBYTECODE=1 /tmp/ks-fit04-b-cpu/bin/python -B -m pytest -q -p no:cacheprovider \
  schema_implement/tools/tests schema_optimize/tools/tests schema_workflow/tools/tests schema_design/tools/tests
```

复测工作树的宿主代码完整 SHA-256 如下，Optimize 文件同时含 A 的来源身份修订。

- `schema_workflow/workflow.py`：`21e7bfdba650cb03c0d42ce2022dbe03f6c0a9886d07874d10e4951baa6bf972`
- `schema_optimize/tools/runner.py`：`2b4ff389fa9fdf22ac344566f9197a2e0ca8908e183510d13db3847aa4dadea5`
- `schema_implement/implement_kernel.py`：`4160700ce419b5698d9bed7599003f670d8db9a8b82bf8a084e0c411a5bb7cad`
- `schema_implement/tools/coder.py`：`f4d7c9113c600e051ce81b79551754a79e72afce71ae196024daba926a1e6d24`

最终合跑（含 A 的 Design/Optimize 来源校验）：`169 passed, 85 subtests passed in 156.43s (0:02:36)`。对四模块运行 `git diff --check` 通过。
