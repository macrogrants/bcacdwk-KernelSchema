# coexistence：已返回的原曲线能回答什么？ 等实验

以下各项按具名操作、来源修订和出现该结果的工况列出。 [返回主题](warp-collectives.md#coexistence) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## coexistence：已返回的原曲线能回答什么？ · 固定测量或模型曲线的逐点值

| 确切原字段 | 返回下标 → 原值 | 单位、证据与独立的测量轴 | 回查一个实见点 |
| --- | --- | --- | --- |
| <a id="v-573969980970"></a>`coexistence.victim_slows_mma.root_cause_is_scheduler_sharing.curve` | 0→1.02，1→1.02，2→1.02，3→6.06，4→1.81 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/coexistence.victim_slows_mma.root_cause_is_scheduler_sharing.curve[0]` · `q:arch/coexistence.victim_slows_mma.root_cause_is_scheduler_sharing.curve` + 表内方括号下标 |

## coexistence 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-25a5981b9997"></a>coexistence.smem_read_ceiling_Bpcyc_per_sm | 126.5 B/cyc/SM measured | — | `get q:arch/coexistence.smem_read_ceiling_Bpcyc_per_sm` |
| <a id="v-61cdb3687171"></a>coexistence.victim_slows_mma.root_cause_is_scheduler_sharing | true measured | — | `get q:arch/coexistence.victim_slows_mma.root_cause_is_scheduler_sharing` |
