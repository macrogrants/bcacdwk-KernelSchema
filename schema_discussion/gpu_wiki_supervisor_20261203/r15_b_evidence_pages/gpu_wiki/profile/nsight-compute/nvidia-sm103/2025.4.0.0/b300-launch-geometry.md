# B300 · 网格、cluster 与波数

这批报告均采自同一公开研究，collector 2025.4.0.0、importer 2025.4.1.0。C1/C2/C3 指三个独立 campaign，G 指 GEMM 或校准部分；相同编号在不同 campaign 中仍是不同 action。链接可打开对应报告 SHA、函数及输入。

<a id="launch-block-dim-x-field"></a>

## `launch__block_dim_x`

CTA 的线程，沿 x 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `128.00` block | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `192.00` block | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `256.00` block | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-block-dim-y-field"></a>

## `launch__block_dim_y`

CTA 的线程，沿 y 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1.00` block | 全部 34 份已返回报告 |

<a id="launch-block-dim-z-field"></a>

## `launch__block_dim_z`

CTA 的线程，沿 z 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1.00` block | 全部 34 份已返回报告 |

<a id="launch-block-size-field"></a>

## `launch__block_size`

每个 CTA 的线程总数

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `128.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `192.00` （原单位栏空） | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `256.00` （原单位栏空） | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-cluster-dim-x-field"></a>

## `launch__cluster_dim_x`

cluster 的 CTA，沿 x 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `2.00` （原单位栏空） | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `4.00` （原单位栏空） | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-cluster-dim-y-field"></a>

## `launch__cluster_dim_y`

cluster 的 CTA，沿 y 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `1.00` （原单位栏空） | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-cluster-dim-z-field"></a>

## `launch__cluster_dim_z`

cluster 的 CTA，沿 z 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `1.00` （原单位栏空） | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-cluster-max-active-field"></a>

## `launch__cluster_max_active`

在当次资源和 cluster 几何下可同时驻留的 cluster 数

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` cluster | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `74.00` cluster | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `33.00` cluster | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-cluster-max-potential-size-field"></a>

## `launch__cluster_max_potential_size`

在本次配置下可用的最大潜在 cluster 规模

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `8.00` block | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `16.00` block | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-cluster-scheduling-policy-field"></a>

## `launch__cluster_scheduling_policy`

该 launch 请求的 cluster 调度策略标识

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `PolicySpread` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-cluster-size-field"></a>

## `launch__cluster_size`

每个 cluster 的 CTA 数

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `2.00` （原单位栏空） | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `4.00` （原单位栏空） | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-grid-dim-x-field"></a>

## `launch__grid_dim_x`

实际 grid 的 block，沿 x 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `148.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `1.00` （原单位栏空） | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) |
| `2.00` （原单位栏空） | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `512.00` （原单位栏空） | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |
| `2048.00` （原单位栏空） | [G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |

<a id="launch-grid-dim-y-field"></a>

## `launch__grid_dim_y`

实际 grid 的 block，沿 y 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-grid-dim-z-field"></a>

## `launch__grid_dim_z`

实际 grid 的 block，沿 z 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `74.00` （原单位栏空） | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |

<a id="launch-grid-size-field"></a>

## `launch__grid_size`

网格的 CTA 总数

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `148.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `1.00` （原单位栏空） | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) |
| `2.00` （原单位栏空） | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `512.00` （原单位栏空） | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |
| `2048.00` （原单位栏空） | [G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |

<a id="launch-occupancy-cluster-gpu-pct-field"></a>

## `launch__occupancy_cluster_gpu_pct`

全 GPU 范围的理论 cluster 占用百分比

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` % | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `1.76` % | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `0.29` % | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `0.35` % | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |
| `0.39` % | [G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |

<a id="launch-occupancy-cluster-pct-field"></a>

## `launch__occupancy_cluster_pct`

cluster 资源口径的理论占用百分比

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` % | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `3.12` % | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `2.79` % | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-persisting-l2-cache-size-field"></a>

## `launch__persisting_l2_cache_size`

已设置的 persisting L2 保留容量

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `24870912.00` byte | 全部 34 份已返回报告 |

<a id="launch-preferred-cluster-dim-x-field"></a>

## `launch__preferred_cluster_dim_x`

首选 cluster 的 CTA，沿 x 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-preferred-cluster-dim-y-field"></a>

## `launch__preferred_cluster_dim_y`

首选 cluster 的 CTA，沿 y 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-preferred-cluster-dim-z-field"></a>

## `launch__preferred_cluster_dim_z`

首选 cluster 的 CTA，沿 z 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-preferred-cluster-size-field"></a>

## `launch__preferred_cluster_size`

首选 cluster 内的 CTA 数

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-shared-mem-config-size-field"></a>

## `launch__shared_mem_config_size`

本次 kernel 对应的共享内存配置大小

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `135168.00` byte | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `233472.00` byte | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-shared-mem-per-block-field"></a>

## `launch__shared_mem_per_block`

每 CTA 的共享内存用量

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `117888.00` byte/block | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `13440.00` byte/block | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) |
| `9344.00` byte/block | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `230656.00` byte/block | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `206144.00` byte/block | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |
| `214312.00` byte/block | [G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-shared-mem-per-block-allocated-field"></a>

## `launch__shared_mem_per_block_allocated`

按资源粒度分配给每 CTA 的共享字节

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `117888.00` byte/block | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `13440.00` byte/block | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) |
| `9344.00` byte/block | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `230656.00` byte/block | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `206208.00` byte/block | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |
| `214400.00` byte/block | [G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-shared-mem-per-block-driver-field"></a>

## `launch__shared_mem_per_block_driver`

由驱动为此 CTA 预留的 shared

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1024.00` byte/block | 全部 34 份已返回报告 |

<a id="launch-shared-mem-per-block-dynamic-field"></a>

## `launch__shared_mem_per_block_dynamic`

每 CTA 由 launch 指定的动态 shared

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `116864.00` byte/block | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `12288.00` byte/block | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) |
| `8192.00` byte/block | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `229632.00` byte/block | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `205120.00` byte/block | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |
| `213288.00` byte/block | [G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-shared-mem-per-block-static-field"></a>

## `launch__shared_mem_per_block_static`

每 CTA 的编译期静态 shared

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` byte/block | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `128.00` byte/block | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |

<a id="launch-sm-count-field"></a>

## `launch__sm_count`

对本次 launch 可见的 SM 数

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `148.00` SM | 全部 34 份已返回报告 |

<a id="launch-stack-size-field"></a>

## `launch__stack_size`

该 kernel 的栈大小，依原单位

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1024.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-thread-count-field"></a>

## `launch__thread_count`

该次 grid 的线程总数

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `18944.00` thread | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `128.00` thread | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) |
| `256.00` thread | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `28416.00` thread | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `131072.00` thread | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |
| `524288.00` thread | [G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |

<a id="launch-tpc-count-field"></a>

## `launch__tpc_count`

本次 launch 报告的 TPC 数量

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `74.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-tpc-enabled-field"></a>

## `launch__tpc_enabled`

本次 launch 的 TPC 可用配置，按原属性解释

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `all` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-user-grid-dim-x-field"></a>

## `launch__user_grid_dim_x`

用户 grid 的 block，沿 x 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `148.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `1.00` （原单位栏空） | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) |
| `2.00` （原单位栏空） | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `512.00` （原单位栏空） | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |
| `2048.00` （原单位栏空） | [G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |

<a id="launch-user-grid-dim-y-field"></a>

## `launch__user_grid_dim_y`

用户 grid 的 block，沿 y 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-user-grid-dim-z-field"></a>

## `launch__user_grid_dim_z`

用户 grid 的 block，沿 z 轴的数目

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `74.00` （原单位栏空） | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |

<a id="launch-user-grid-size-field"></a>

## `launch__user_grid_size`

用户配置的网格 CTA 数

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `148.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `1.00` （原单位栏空） | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) |
| `2.00` （原单位栏空） | [C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `512.00` （原单位栏空） | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |
| `2048.00` （原单位栏空） | [G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |

<a id="launch-uses-blocks-as-clusters-field"></a>

## `launch__uses_blocks_as_clusters`

本次 launch 是否按 block-as-cluster 模式组织

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-waves-per-multiprocessor-field"></a>

## `launch__waves_per_multiprocessor`

按当前 kernel 和网格推算每 SM 需要的波数

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `0.00` （原单位栏空） | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) |
| `3.46` （原单位栏空） | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |
| `13.84` （原单位栏空） | [G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |

[返回B300 专题](b300-bf16-gemm.md#metrics) · [GPU Wiki 目录](../../../../README.md)
