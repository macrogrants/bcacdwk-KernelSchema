# 框架问题维护入口

**只读查询命令**（不修改提取状态或台账）：

```sh
python3 schema_extract/extract_yaml.py candidates <run-uuid> --repo <当前仓库>   # 查本 run 已接受回执中的候选及同 ID 已有决定
python3 schema_extract/extract_yaml.py issues --repo <当前仓库>                   # 查全部待决项与历史决定
```

批次验收时，Supervisor 逐 run 查看 `candidates`：只将 reviewer 确认项列为正式待办，按根因和稳定 ID 查重后登记或记录已有决定，未解决项保持待决。`ready` 与证据审计通过不代表框架候选已处理，也不代替算子产物的表达质量验收。

**提报与流转。** 阶段回执的 `framework_candidates` 只含 `id`、`scope`、`summary`、`evidence`（编码见[提交与证据](../prompt/operations/response.md)）。worker 提候选，reviewer 独立核实后以同一 ID 写回：仅 worker 提报时状态为 `candidate`，经 reviewer 确认且 ID 合法时为 `confirmed`。候选提报不改变当前任务的审批结论；阶段角色不直接写台账，原候选、确认依据与已有决定保留供 Supervisor 整理入库。

**登记门槛与分流。** 本目录只保存可复用的问题与决定——仅当共享规则造成错误、遗漏或重复劳动时，登记能解决它的最小改动。同一根因沿用原稳定 ID；证据定位当前文件或明确 Git 版本，不依赖临时运行目录，不记录建设过程或试跑流水账。算子自身的实现差异、材料缺口与证明缺口留在本任务回执和导入来源记录中；用户要求独立追踪的源实现缺陷可由 Supervisor 记入 `kernel_wiki/`，源码修复与 Schema 审批独立。依 [REVIEW 源缺陷分流边界](../REVIEW.md#源实现缺陷与设计分流)，不改变同一完整抽象 Design 的有据源缺陷登记后可归档，与提取分别处理，残稿仍须补齐并独立审阅。

**待决登记格式。** 查重后将新项放入 `schema_docs/`、`schema_template/`、`kernel_wiki/`、`extract_workflow/` 或 `extract_tools/`（目录按需创建）。每个 `<id>.json` 保留 `id`、`category`、`problem`、`evidence`、`proposal`、`necessity`；ID 由小写字母数字词以单个 `-` 或 `_` 连接，不含运行指纹。

**归档与版本。** 作出决定后移入 `archive/<类别>/<id>.json`（不为已有 ID 另写副本），保留原字段并增加 `decision.outcome` 与 `decision.reason`：

- `outcome` 取 `declined`、`resolved` 或 `partially_adopted`；`partially_adopted` 须同时填写 `adopted` 与 `remaining`。
- `resolved` 与 `partially_adopted` 须填写 `decision.version`，记录当前已解决或已采纳改动所属的 Schema Extract 版本（同版可对应多项，部分采纳保留未决的 `remaining`）。仅在后续有实质修复时更新版本并在 `reason`/`evidence` 保留旧依据，纯归档整理不更新；无产品版本号的历史项填 `git:<完整修复提交 SHA>` 并在 `evidence` 注明依据。
