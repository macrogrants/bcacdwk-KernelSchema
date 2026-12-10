# QSA prefill

[root.yaml](root.yaml) 定义行块 hash union 预处理与 ticket 动态调度的持久稀疏 attention。适用范围和两槽分数环见 [dispatch.yaml](dispatch.yaml)，代表 worker 的事件依赖见 [root.png](root.png)。

**固定来源：**

- 候选源码：[solution.py](../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/solution.py) · [operator.py](../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/operator.py) · [预处理](../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/qsa_preprocess.py) · [主 kernel](../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/qsa_kernel.py) · 参考实现 [reference.py](../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/reference.py)
- 固定引用：`KernelSchema@3d64ad35900a0e6a66d6f93da34108fbceba0daf:kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution`（BF16 FIT v3 `fc30f74`）；现行 B300/Wiki 与原始 L20D/SM103 记录的分层见[示例来源](../README.md#来源)。

**误差口径与源码限制：**

- **Contract 误差判据**：依据[原验收器](../../../kernel_wiki/aka-four-problems-20261019/evidence/qsa_prefill/reproduce/checker/atrex_bench/eval/correctness.py)转 FP64 比较，以实现值 `x` 为相对误差基准逐元素检查 `abs(x - g) <= 3.2e-5 + 0.02 * abs(x)`，且拒绝非有限输出（不同于 `validation-20261021` harness 的 FP32 参考基准判据）。
- **源码限制**：未写的 `qblk` padding 行参与修正投票；单槽 `halfmax` 仅在两半写入后同步一次，下一片覆写前无 peer 读完屏障；fast `exp2` 与 `rcp_fast` 无独立误差界；缓存 workspace 无跨 stream 隔离，CUDA Graph 重放不更新 host ticket `base`。

**检查与图样本：**

常规整目录检查见 [Template 检查](../../README.md#4-检查与处理反馈)。从仓库根目录运行只读检查、主图生成与空 worker 有限图检查：

```sh
python3 -B schema_template/check_yaml.py schema_template/examples/qsa_prefill/root.yaml --read-only
python3 -B schema_template/check_yaml.py schema_template/examples/qsa_prefill/root.yaml --graph png \
  --set 'tile_count(t)=4' --set 'has_next(0)=1' --set 'has_next(1)=0' \
  --set 'correction(0)=0' --set 'correction(1)=1' --set 'correction(2)=0' --set 'correction(3)=0' \
  --set 'correction(4)=0' --set 'correction(5)=0' --set 'correction(6)=0' --set 'correction(7)=0' \
  --set last_loaded=7 --worktiles 2
python3 -B schema_template/check_yaml.py schema_template/examples/qsa_prefill/root.yaml --read-only --graph check \
  --set 'tile_count(t)=4' --set last_loaded=-1 --worktiles 0
```

- **主图样本**：将每份工作的 union 遍历缩至 4 片，覆盖双槽 KV 复用、单次修正（`correction(n)=1` 表示 `SOFTMAX_A` 任一 warp 触发 32 行 `move_ref` 投票，命中时仅投票 warp 等待前序 PV 并重标定对应 Y 行）、跨工作延迟发布与 Q/输出交接。真实输入域每份工作至少 32 片，该样本仅用于局部协议检查与示意，不代表合法任务输入。
- **空 worker 样本（`--worktiles 0`）**：即使初始已减 `base` 的票据 `u` 即为终止票，仍完成全员确认及 `min(u, worktile_count-1)` 的初始 Q 读取与发布。
