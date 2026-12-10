# B300 · 理论驻留上限与实际并行

这批报告均采自同一公开研究，collector 2025.4.0.0、importer 2025.4.1.0。C1/C2/C3 指三个独立 campaign，G 指 GEMM 或校准部分；相同编号在不同 campaign 中仍是不同 action。链接可打开对应报告 SHA、函数及输入。

<a id="launch-occupancy-limit-barriers-field"></a>

## `launch__occupancy_limit_barriers`

单独按 barrier 计算的理论驻留 CTA 上限。各资源上限对同一 launch 取最小值，再与实测活跃 warp 分开解释。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `32.00` block | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `21.00` block | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |

<a id="launch-occupancy-limit-blocks-field"></a>

## `launch__occupancy_limit_blocks`

单独按 块数上限 计算的理论驻留 CTA 上限。各资源上限对同一 launch 取最小值，再与实测活跃 warp 分开解释。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `32.00` block | 全部 34 份已返回报告 |

<a id="launch-occupancy-limit-registers-field"></a>

## `launch__occupancy_limit_registers`

单独按 寄存器 计算的理论驻留 CTA 上限。各资源上限对同一 launch 取最小值，再与实测活跃 warp 分开解释。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `16.00` block | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) |
| `9.00` block | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `32.00` block | [C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `21.00` block | [C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) |
| `6.00` block | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `1.00` block | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-occupancy-limit-shared-mem-field"></a>

## `launch__occupancy_limit_shared_mem`

单独按 共享内存 计算的理论驻留 CTA 上限。各资源上限对同一 launch 取最小值，再与实测活跃 warp 分开解释。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1.00` block | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `10.00` block | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) |
| `14.00` block | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |

<a id="launch-occupancy-limit-warps-field"></a>

## `launch__occupancy_limit_warps`

单独按 warp 容量 计算的理论驻留 CTA 上限。各资源上限对同一 launch 取最小值，再与实测活跃 warp 分开解释。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `16.00` block | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `10.00` block | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `8.00` block | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="sm-maximum-warps-avg-per-active-cycle-field"></a>

## `sm__maximum_warps_avg_per_active_cycle`

每个 SM在 active cycle 内理论可有的 warp 数量，实际 occupancy 另需 achieved-active-warp 指标。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `4.00` warp | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `36.00` warp | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `6.00` warp | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `8.00` warp | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="sm-maximum-warps-per-active-cycle-pct-field"></a>

## `sm__maximum_warps_per_active_cycle_pct`

每个 SM在 active cycle 内理论可有的 warp 百分比，实际 occupancy 另需 achieved-active-warp 指标。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `6.25` % | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `56.25` % | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `9.38` % | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `12.50` % | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="smsp-maximum-warps-avg-per-active-cycle-field"></a>

## `smsp__maximum_warps_avg_per_active_cycle`

每个 SMSP在 active cycle 内理论可有的 warp 数量，实际 occupancy 另需 achieved-active-warp 指标。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1.00` warp | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `9.00` warp | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `1.50` warp | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `2.00` warp | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

[返回B300 专题](b300-bf16-gemm.md#metrics) · [GPU Wiki 目录](../../../../README.md)
