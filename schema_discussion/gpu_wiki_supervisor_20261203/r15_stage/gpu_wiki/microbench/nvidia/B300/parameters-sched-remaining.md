# sched_remaining 的参数与测量口径

以下各项按具名操作、来源修订和出现该结果的工况列出。 [返回主题](warp-collectives.md#synchronization) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-e039c65ce5ab"></a>sched_remaining.S1_issuer_split_speedup | x 无单标量；measured | [b300] | `get q:arch/sched_remaining.S1_issuer_split_speedup` |
| <a id="v-3dc4c4e18d20"></a>sched_remaining.S2_3warp_degradation_x | 无单标量；measured | [nrep=64000, b300] | `get q:arch/sched_remaining.S2_3warp_degradation_x` |
| <a id="v-bb242f6c93bc"></a>sched_remaining.S3_mma_queue_credit_depth | 5 条 in-flight measured | [b300] | `get q:arch/sched_remaining.S3_mma_queue_credit_depth` |
| <a id="v-8cc7338cbc53"></a>sched_remaining.S4_flow_control_penalty_cyc | cyc 无单标量；measured | [b300] | `get q:arch/sched_remaining.S4_flow_control_penalty_cyc` |
| <a id="v-a32b0123fb89"></a>sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.ld_volatile_shared_poll_high_freq | 143.0 unknown | — | `get q:arch/sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.ld_volatile_shared_poll_high_freq` |
| <a id="v-65fd179b3b2e"></a>sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.ld_volatile_shared_poll_low_freq | 120.0 unknown | — | `get q:arch/sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.ld_volatile_shared_poll_low_freq` |
| <a id="v-46f27dc99600"></a>sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.mbar_ping_pong_round_trip | 487.0 unknown | — | `get q:arch/sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.mbar_ping_pong_round_trip` |
| <a id="v-9160c11dda5c"></a>sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.mbar_test_wait_hit | 50.0 unknown | — | `get q:arch/sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.mbar_test_wait_hit` |
| <a id="v-71fa652cf6fc"></a>sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.mbar_try_wait_hit | 31.7 unknown | — | `get q:arch/sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.mbar_try_wait_hit` |
| <a id="v-96df03027f5f"></a>sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.mbar_try_wait_hw_suspend_miss | 7772.0 unknown | — | `get q:arch/sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.mbar_try_wait_hw_suspend_miss` |
| <a id="v-1a3d1c24e0f0"></a>sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.named_bar_arrive | 29.0 unknown | — | `get q:arch/sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.named_bar_arrive` |
| <a id="v-f4305ae4b985"></a>sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.named_bar_round_trip | 38.0 unknown | — | `get q:arch/sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.named_bar_round_trip` |
| <a id="v-6ac045d9b1ba"></a>sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.pure_for | 0.0 unknown | — | `get q:arch/sched_remaining.S4_flow_control_penalty_cyc.by_mechanism.pure_for` |
| <a id="v-6893f0e2dda7"></a>sched_remaining.S6_rotation_depth_helps | false measured | [b300] | `get q:arch/sched_remaining.S6_rotation_depth_helps` |
| <a id="v-6175c46b7e56"></a>sched_remaining.S7_cyc_per_mma_vs_n | cyc_per_mma 无单标量；measured | [b300] | `get q:arch/sched_remaining.S7_cyc_per_mma_vs_n` |
