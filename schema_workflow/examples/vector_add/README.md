# FP32 vector_add

此示例包含固定 [Task](task.md)、[eval 包](eval/) 和手写 [两分支 Schema](schema/dispatch.yaml)（用于演示分支与整区继承；真实流程可从 Task 与参考资料独立 Design）。参考入口固定到提交 `2c9c346cdd0373821b633012bdfece446c766d65`。

合法长度为 `1..65536`；`root` 域为 `1..1024`（一 CTA / 1024 元素），`tiled` 域为 `513..65536`（每 CTA 256 元素），两者尾块均掩码并在 `513..1024` 重叠。Task 要求重叠域显式选择 `root`。`tiled` 的数学区与流水线区通过 `from: root` 继承，工作调度本地完整定义。固定七例为 `1,512,513,1024,1025,4097,65536`，`shapes.json` 键为 JSON 字符串 `"0".."6"`。

## 固定后端的计时语义

`eval.json` 固定 `bench_iters=100`、`warmup_iters=10` 与 `benchmark_mode="eager"`。固定 Bench `0.1.0.post20260917160311` 的 eager 主计时路径将两项分别传给 Triton 3.7.1 `do_bench` 的 `rep=100`、`warmup=10`，单位为 **毫秒预算**，实际样本数由校准结果推导，不固定为 100/10 次。

计时口径保留服务原报的中位数、标准差等统计，覆盖整个 `Model.forward` 的 eager GPU event 时间，而非 host 墙钟时间。`kernel_events` 来自独立 profiler，不能与主计时简单相减作为直接测得的开销分解。历史锁定运行、wheel 源码核验与 006 实测明细见[历史执行记录](../../../schema_discussion/standalone_modules_20261122/EXECUTION.md)。

## 资料与运行

参考为 PyTorch FP32 相加；误差、计时与固定输入见 `task.md` 与 `eval/eval.json`。Task 目标为 Agate L20D；手写 Schema 的 `NVIDIA L20D / SM103` 依据 [environment.json](environment.json) 返回的 `arch` 字段（`sm_103`），不由型号名称推断。两份随附参考资料：

- **[environment.json](environment.json)**：固定到 `KernelSchema@51f6b2399d29bafbeacf401de45afa7011160dc8:schema_workflow/examples/vector_add/environment.json`，来自 SDK 0.14.37 只读 `get_env('L20D')` 缓存（`source=cache`、`probed_at=2026-11-22T11:48:31.084555+00:00`，未创建 GPU job），报告 PyTorch 2.9.0+cu130、CUDA 13.0、Triton 3.7.1、nvcc/ptxas 13.1.115（未报告 Python 版本）。手写 Schema 的 Wiki 以本示例目录作为 Triton 3.7.1 语言资料入口，并绑定 NVIDIA 硬件、PTX/SASS 与 SM103 分析工具目录；查阅 NVIDIA 微测索引时按 L20D/SM103 核对适用条件。候选的实际设备、工具链、正确性与计时以本次 Implement 反馈为准。
- **[triton_3_7_1_language.json](triton_3_7_1_language.json)**：提供官方 Triton `v3.7.1`（提交 `f797708c0626e5f9840ca5b0a98790e2c7cb09ad`）的 `load`/`store` 文档原文、版本声明与 MIT 许可：false mask 抑制对应地址的加载或存储，但不声称屏蔽周围算术，也不提供生成指令或 GPU 实测证据。

推荐使用 Workflow 串联 Design、Implement 和 Optimize（两份参考资料自动传递到各阶段），也可用 `check_yaml.py` 校验手写示例：

```sh
# 校验手写示例 Schema
python3 schema_template/check_yaml.py schema_workflow/examples/vector_add/schema/root.yaml --read-only

# 端到端 Workflow（全新输出目录 R）
T=schema_workflow/examples/vector_add
python3 schema_workflow/workflow.py --task "$T/task.md" --eval-task "$T/eval" \
  --reference "$T/environment.json" --reference "$T/triton_3_7_1_language.json" \
  --gpu L20D --out .schema_workflow/runs/vector-add
```

若需在每个阶段之间手工检查交接，依次运行三个独立入口，将各阶段 `result.json` 返回的相对路径（`schema`、`notes`、`kernel`）按该 `result.json` 所在目录解析后传递：

```sh
T=schema_workflow/examples/vector_add

# 1. Design → 确认 D/result.json 为 complete，按 D/ 解析其 schema ($S) 与 notes ($DN)
python3 schema_design/design_schema.py --task "$T/task.md" \
  --reference "$T/environment.json" --reference "$T/triton_3_7_1_language.json" --out D

# 2. Implement → 传入 $S 与 Design 说明 $DN
python3 schema_implement/implement_kernel.py --task "$T/task.md" --eval-task "$T/eval" \
  --schema "$S" --feedback "$DN" \
  --reference "$T/environment.json" --reference "$T/triton_3_7_1_language.json" \
  --gpu L20D --out I

# 3. Optimize → 按 I/ 解析 I/result.json 的固定 schema ($IS) 与 kernel ($K)，传入 I/result.json
python3 schema_optimize/optimize_schema.py --task "$T/task.md" \
  --schema "$IS" --kernel "$K" --feedback I/result.json --out O
```

独立 Design 只需可读的固定参考与完整误差判据，不要求提供完整 `eval` 评测包（`--eval-task` 供 Implement 与端到端 Workflow 使用）。但本示例的 `task.md` 显式链接了 `eval/` 下的本地文件，Design 会将这些本地链接作为必需材料随包读取，不会仅凭 Git 提交定位自动补回缺失文件；若删去 `eval/` 后直接执行上面的 Design 命令，会报 `needs_input`。仅做 Design 且不带完整评测包时，应另整理含可读固定参考与完整判据的 Task 资料包。

每次新建运行必须使用全新 `--out`；`--resume` 仅适用于 Workflow 和 Implement（独立 Design 与 Optimize 无 resume 入口）。本示例不包含既有成绩或速度承诺，结论以本次固定全案例的真实反馈为准。
