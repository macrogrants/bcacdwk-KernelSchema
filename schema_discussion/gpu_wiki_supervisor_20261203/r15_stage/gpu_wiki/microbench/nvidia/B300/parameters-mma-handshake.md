# mma_handshake：已返回的原曲线能回答什么？ 等实验

以下各项按具名操作、来源修订和出现该结果的工况列出。 [返回主题](warp-collectives.md#mma-handshake) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## mma_handshake：已返回的原曲线能回答什么？ · 固定测量或模型曲线的逐点值

| 确切原字段 | 返回下标 → 原值 | 单位、证据与独立的测量轴 | 回查一个实见点 |
| --- | --- | --- | --- |
| <a id="v-32b7631e00f5"></a>`mma_handshake.cyc_per_mma_no_wait.curve.items` | 0→263.4，1→174.7，2→106.0，3→78.9，4→66.5，5→65.3 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/mma_handshake.cyc_per_mma_no_wait.curve.items[0]` · `q:arch/mma_handshake.cyc_per_mma_no_wait.curve.items` + 表内方括号下标 |
| <a id="v-7b5a9729e01b"></a>`mma_handshake.cyc_per_mma_wait_each_group.curve.items` | 0→394.5，1→245.2，2→140.8，3→117.5，4→85.4，5→74.7 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/mma_handshake.cyc_per_mma_wait_each_group.curve.items[0]` · `q:arch/mma_handshake.cyc_per_mma_wait_each_group.curve.items` + 表内方括号下标 |

## mma_handshake 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-cad03be55ae9"></a>mma_handshake.cyc_per_mma_no_wait | cyc_per_mma 无单标量；measured | `get q:arch/mma_handshake.cyc_per_mma_no_wait` |
| <a id="v-736e39fca0b3"></a>mma_handshake.cyc_per_mma_wait_each_group | cyc_per_mma 无单标量；measured | `get q:arch/mma_handshake.cyc_per_mma_wait_each_group` |
| <a id="v-0d25b5132786"></a>mma_handshake.depth_does_not_help | true measured | `get q:arch/mma_handshake.depth_does_not_help` |
| <a id="v-9d1f6e71ceed"></a>mma_handshake.steady_state_no_wait_cyc_per_mma | 64.2 cyc measured | `get q:arch/mma_handshake.steady_state_no_wait_cyc_per_mma` |
| <a id="v-c478395df779"></a>mma_handshake.try_wait_instruction_cyc | 31.7 cyc measured | `get q:arch/mma_handshake.try_wait_instruction_cyc` |
| <a id="v-fe756b3dadeb"></a>mma_handshake.wait_for_mma_completion_exposed_cyc | 179.2 cyc measured | `get q:arch/mma_handshake.wait_for_mma_completion_exposed_cyc` |
