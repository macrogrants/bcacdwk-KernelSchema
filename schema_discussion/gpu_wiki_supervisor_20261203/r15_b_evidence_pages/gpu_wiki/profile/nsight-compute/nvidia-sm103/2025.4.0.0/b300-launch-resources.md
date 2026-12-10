# B300 · 函数资源和执行模式

这批报告均采自同一公开研究，collector 2025.4.0.0、importer 2025.4.1.0。C1/C2/C3 指三个独立 campaign，G 指 GEMM 或校准部分；相同编号在不同 campaign 中仍是不同 action。链接可打开对应报告 SHA、函数及输入。

<a id="launch-barrier-count-field"></a>

## `launch__barrier_count`

该 kernel 需要的硬件 barrier 数

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1.00` （原单位栏空） | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `3.00` （原单位栏空） | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `2.00` （原单位栏空） | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-execution-model-field"></a>

## `launch__execution_model`

该次发射所属的执行模型标识

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `SIMT` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-func-cache-config-field"></a>

## `launch__func_cache_config`

为函数设置的缓存配置标识

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `CachePreferNone` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-registers-per-thread-field"></a>

## `launch__registers_per_thread`

每线程源报告请求的寄存器数

**campaign-1**　[C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16) 32.00 register/thread；[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256) 56.00 register/thread；[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16) 16.00 register/thread；[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256) 54.00 register/thread；[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32) 16.00 register/thread；[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32) 23.00 register/thread；[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64) 26.00 register/thread；[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64) 16.00 register/thread。

**campaign-2**　[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16) 32.00 register/thread；[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256) 56.00 register/thread；[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16) 16.00 register/thread；[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256) 54.00 register/thread；[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32) 16.00 register/thread；[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32) 23.00 register/thread；[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64) 26.00 register/thread；[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64) 16.00 register/thread。

**campaign-3**　[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16) 32.00 register/thread；[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) 56.00 register/thread；[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16) 16.00 register/thread；[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) 54.00 register/thread；[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32) 16.00 register/thread；[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) 23.00 register/thread；[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) 26.00 register/thread；[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64) 16.00 register/thread。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 53.00 register/thread；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 53.00 register/thread；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 255.00 register/thread；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 53.00 register/thread；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 53.00 register/thread；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 255.00 register/thread；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 53.00 register/thread；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 53.00 register/thread；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 255.00 register/thread；[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) 16.00 register/thread。

<a id="launch-registers-per-thread-allocated-field"></a>

## `launch__registers_per_thread_allocated`

按资源粒度折算出的每线程已分配寄存器

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `32.00` register/thread | [C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16)、[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64)、[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16)、[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64)、[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16)、[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) |
| `56.00` register/thread | [C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256)、[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256)、[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256)、[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256)、[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256)、[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256)、[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta)、[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `16.00` register/thread | [C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16)、[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32)、[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64)、[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16)、[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32)、[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64)、[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16)、[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32)、[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64)、[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |
| `24.00` register/thread | [C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32)、[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32)、[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) |
| `256.00` register/thread | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |

<a id="launch-uses-cdp-field"></a>

## `launch__uses_cdp`

是否使用 CUDA Dynamic Parallelism

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-uses-green-context-field"></a>

## `launch__uses_green_context`

是否由 green context 发起

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-uses-mps-field"></a>

## `launch__uses_mps`

是否在 MPS 配置下执行

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="launch-uses-vgpu-field"></a>

## `launch__uses_vgpu`

是否在 vGPU 配置下执行

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

[返回B300 专题](b300-bf16-gemm.md#metrics) · [GPU Wiki 目录](../../../../README.md)
