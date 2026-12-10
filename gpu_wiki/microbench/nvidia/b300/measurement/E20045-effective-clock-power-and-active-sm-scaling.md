# E20045 有效时钟、功耗与活跃 SM

一组 GPU2 的纯 MMA、10 s 连续负载中，实测有效频率 1.904 GHz、功耗 596 W、温度 45 °C，同窗 SMI SM 时钟为 2,032 MHz。用同一发起 SM 的周期和 globaltimer 区间估计折算吞吐的频率。

**从同一工作负载取哪个时钟解释周期与整卡吞吐？**

<a id="independent-runs"></a>

## 相同的 SMI 时钟下，两次 10 秒 MMA 记录

GPU2，grid=148，SMI 每 200 ms 轮询，设备有效频率用同窗 clock64 差除以 CUDA-event 时长。10 s 采样时，纯访存记录为 2.0324 GHz、295.4 W、38°C。两次 **独立** 的纯 MMA 运行分别为 1.9040 GHz、596 W、45°C 和 1.9016 GHz、600 W、44°C，三点的 SMI 均为 2032 MHz，污染标志均为 false。60.1 s 与 300.2 s 的稳态平均，以及另次污染门禁，各有自己的窗口。

<a id="sampled-clock"></a>

## 功耗、限频与采样口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / pmu / fma load power w | 426 实测 | — |
| GPU / pmu / fma load throttle | false 实测 | — |
| GPU / pmu / idle power w | 238 实测 | — |
| GPU / pmu / mma load throttle | true 实测 | — |
| GPU / pmu / tdp power limit w | 1100 实测 | — |

比较整卡与局部 SM 时先选相同的操作和计时窗。 板功耗、SM 时钟与 event 算力各有独立的观测量。

GPU2 的 steady_thermal 探针在纯 MMA、10 s 窗下的一次记录为 1.904 GHz、596 W、45 °C，同一行的 SMI SM 时钟为 2,032 MHz。 固定 SM 数、热身和采样窗后再比较两种时钟。

共同输入：contaminated=False，GPU=[GPU2]，probe=steady_thermal_probe。

固定条件：["clock64/cudaEvent","smi -lms200"]，实测，steady_thermal，cell=T1xT2，clock=[clock64/cudaEvent, smi -lms200]。

共同值：clk_sm_smi_mhz = 2032.0 MHz。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| load=mma_pure，tensor_duty=1.0，time_s=10.0 | f_eff_ghz (GHz) = 1.904；power_w (W) = 596.0；temp_c (°C) = 45.0 | — |
| load=mma_pure，tensor_duty=1.0，time_s=0.1 | f_eff_ghz (GHz) = 1.9048；power_w (W) = 241.7；temp_c (°C) = 35.0 | — |
| load=duty090，tensor_duty=1.0，time_s=10.0 | f_eff_ghz (GHz) = 1.9048；power_w (W) = 597.8；temp_c (°C) = 47.0 | — |
| load=mma_pure，tensor_duty=1.0，time_s=0.1 | f_eff_ghz (GHz) = 1.9012；power_w (W) = 249.4；temp_c (°C) = 34.0 | — |
| load=duty015，tensor_duty=0.03，time_s=1.0 | f_eff_ghz (GHz) = 1.9048；power_w (W) = 243.5；temp_c (°C) = 36.0 | — |
| load=duty030，tensor_duty=0.18，time_s=10.0 | f_eff_ghz (GHz) = 1.9047；power_w (W) = 444.4；temp_c (°C) = 42.0 | — |
| load=mem_pure，tensor_duty=0.0，time_s=10.0 | f_eff_ghz (GHz) = 2.0324；power_w (W) = 295.4；temp_c (°C) = 38.0 | — |
| load=mma_pure，tensor_duty=1.0，time_s=300.0 | f_eff_ghz (GHz) = 1.9048；power_w (W) = 599.4；temp_c (°C) = 48.0 | — |
| load=duty090，tensor_duty=1.0，time_s=60.0 | f_eff_ghz (GHz) = 1.9049；power_w (W) = 598.7；temp_c (°C) = 48.0 | — |
| load=duty015，tensor_duty=0.03，time_s=10.0 | f_eff_ghz (GHz) = 1.9049；power_w (W) = 429.5；temp_c (°C) = 42.0 | — |
| load=duty030，tensor_duty=0.18，time_s=0.1 | f_eff_ghz (GHz) = 1.9043；power_w (W) = 243.5；temp_c (°C) = 37.0 | — |
| load=mma_pure，tensor_duty=1.0，time_s=60.0 | f_eff_ghz (GHz) = 1.9016；power_w (W) = 602.2；temp_c (°C) = 46.0 | — |
| load=mma_pure，tensor_duty=1.0，time_s=60.0 | f_eff_ghz (GHz) = 1.9048；power_w (W) = 599.2；temp_c (°C) = 47.0 | — |
| load=mem_pure，tensor_duty=0.0，time_s=1.0 | f_eff_ghz (GHz) = 2.0324；power_w (W) = 263.3；temp_c (°C) = 38.0 | — |
| load=duty060，tensor_duty=0.699，time_s=10.0 | f_eff_ghz (GHz) = 1.9047；power_w (W) = 529.5；temp_c (°C) = 45.0 | — |
| load=duty030，tensor_duty=0.18，time_s=1.0 | f_eff_ghz (GHz) = 1.9048；power_w (W) = 243.5；temp_c (°C) = 37.0 | — |
| load=fma_pure，tensor_duty=0.0，time_s=0.1 | f_eff_ghz (GHz) = 2.0309；power_w (W) = 242.7；temp_c (°C) = 35.0 | — |
| load=duty015，tensor_duty=0.03，time_s=0.1 | f_eff_ghz (GHz) = 1.9048；power_w (W) = 243.5；temp_c (°C) = 36.0 | — |
| load=duty060，tensor_duty=0.699，time_s=0.1 | f_eff_ghz (GHz) = 1.9046；power_w (W) = 243.5；temp_c (°C) = 37.0 | — |
| load=duty060，tensor_duty=0.699，time_s=1.0 | f_eff_ghz (GHz) = 1.9048；power_w (W) = 310.2；temp_c (°C) = 41.0 | — |
| load=mma_pure，tensor_duty=1.0，time_s=1.0 | f_eff_ghz (GHz) = 1.9049；power_w (W) = 300.2；temp_c (°C) = 40.0 | — |
| load=mem_pure，tensor_duty=0.0，time_s=0.1 | f_eff_ghz (GHz) = 2.0322；power_w (W) = 244.8；temp_c (°C) = 38.0 | — |
| load=fma_pure，tensor_duty=0.0，time_s=60.0 | f_eff_ghz (GHz) = 2.0309；power_w (W) = 449.2；temp_c (°C) = 43.0 | — |
| load=duty015，tensor_duty=0.03，time_s=60.0 | f_eff_ghz (GHz) = 1.9049；power_w (W) = 434.6；temp_c (°C) = 42.0 | — |
| load=duty060，tensor_duty=0.699，time_s=60.0 | f_eff_ghz (GHz) = 1.9044；power_w (W) = 532.5；temp_c (°C) = 45.0 | — |
| load=mem_pure，tensor_duty=0.0，time_s=60.0 | f_eff_ghz (GHz) = 2.0324；power_w (W) = 294.5；temp_c (°C) = 37.0 | — |
| load=mma_pure，tensor_duty=1.0，time_s=1.0 | f_eff_ghz (GHz) = 1.9009；power_w (W) = 312.6；temp_c (°C) = 39.0 | — |
| load=duty030，tensor_duty=0.18，time_s=60.0 | f_eff_ghz (GHz) = 1.9049；power_w (W) = 442.5；temp_c (°C) = 43.0 | — |
| load=fma_pure，tensor_duty=0.0，time_s=10.0 | f_eff_ghz (GHz) = 2.0309；power_w (W) = 447.6；temp_c (°C) = 42.0 | — |
| load=mma_pure，tensor_duty=1.0，time_s=10.0 | f_eff_ghz (GHz) = 1.9016；power_w (W) = 600.0；temp_c (°C) = 44.0 | — |
| load=duty090，tensor_duty=1.0，time_s=0.1 | f_eff_ghz (GHz) = 1.9048；power_w (W) = 243.8；temp_c (°C) = 37.0 | — |
| load=fma_pure，tensor_duty=0.0，time_s=1.0 | f_eff_ghz (GHz) = 2.0308；power_w (W) = 242.8；temp_c (°C) = 35.0 | — |
| load=fma_pure，tensor_duty=0.0，time_s=1.0 | f_eff_ghz (GHz) = 2.0236；power_w (W) = 354.3；temp_c (°C) = 37.0 | — |
| load=fma_pure，tensor_duty=0.0，time_s=0.1 | f_eff_ghz (GHz) = 2.0236；power_w (W) = 248.3；temp_c (°C) = 32.0 | — |
| load=fma_pure，tensor_duty=0.0，time_s=10.0 | f_eff_ghz (GHz) = 2.0237；power_w (W) = 455.6；temp_c (°C) = 39.0 | — |
| load=duty090，tensor_duty=1.0，time_s=1.0 | f_eff_ghz (GHz) = 1.9049；power_w (W) = 365.6；temp_c (°C) = 44.0 | — |

固定条件：未给定计时起止，实测，steady_thermal，cell=steady，time_s=steady。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| load=mem_pure，tensor_duty=0.0，dur_s=60.5 | f_eff_steady_ghz (GHz) = 2.0324；f_eff_short_ghz (GHz) = 2.0322；temp_steady_c (°C) = 36.9；power_steady_w (W) = 289.6 | — |
| load=fma_pure，tensor_duty=0.0，dur_s=120.1 | f_eff_steady_ghz (GHz) = 2.0309；f_eff_short_ghz (GHz) = 2.0309；temp_steady_c (°C) = 42.6；power_steady_w (W) = 437.8；tau_thermal_s (s) = 18.3 | — |
| load=duty015，tensor_duty=0.03，dur_s=60.4 | f_eff_steady_ghz (GHz) = 1.9049；f_eff_short_ghz (GHz) = 1.9048；temp_steady_c (°C) = 41.4；power_steady_w (W) = 415.8；tau_thermal_s (s) = 5.2 | — |
| load=duty090，tensor_duty=1.0，dur_s=60.2 | f_eff_steady_ghz (GHz) = 1.9049；f_eff_short_ghz (GHz) = 1.9048；temp_steady_c (°C) = 47.0；power_steady_w (W) = 564.3；tau_thermal_s (s) = 28.8 | — |
| load=mma_pure，tensor_duty=1.0，dur_s=60.1 | f_eff_steady_ghz (GHz) = 1.9016；f_eff_short_ghz (GHz) = 1.9012；temp_steady_c (°C) = 44.9；power_steady_w (W) = 568.0；tau_thermal_s (s) = 20.1 | — |
| load=duty060，tensor_duty=0.699，dur_s=60.3 | f_eff_steady_ghz (GHz) = 1.9045；f_eff_short_ghz (GHz) = 1.9046；temp_steady_c (°C) = 44.3；power_steady_w (W) = 499.1；tau_thermal_s (s) = 17.4 | — |
| load=fma_pure，tensor_duty=0.0，dur_s=30.0 | f_eff_steady_ghz (GHz) = 2.0236；f_eff_short_ghz (GHz) = 2.0236；temp_steady_c (°C) = 38.9；power_steady_w (W) = 424.2；tau_thermal_s (s) = 11.3 | — |
| load=duty030，tensor_duty=0.18，dur_s=60.1 | f_eff_steady_ghz (GHz) = 1.9048；f_eff_short_ghz (GHz) = 1.9043；temp_steady_c (°C) = 41.7；power_steady_w (W) = 420.2；tau_thermal_s (s) = 17.1 | — |
| load=mma_pure，tensor_duty=1.0，dur_s=300.2 | f_eff_steady_ghz (GHz) = 1.9047；f_eff_short_ghz (GHz) = 1.9048；temp_steady_c (°C) = 47.5；power_steady_w (W) = 583.1；tau_thermal_s (s) = 39.4 | — |

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| steady_thermal | tau_thermal_s 为 null | 1 |

**按已知横轴取点，未知轴保留顺序**

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| `droop_model.curve.curve` | 0→2.0171，1→1.8927，2→1.8916，3→1.8952，4→1.8978 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| droop model / 活动频率（GHz） | 1.892 实测 |
| droop model / 曲线 | GHz 无单标量，实测，["clock64","cudaEvent","148 CTA","NREP=8000","cc10.3"] |
| droop model / form | "step_on_tensor_activity" 实测 |
| droop model / idle state ghz | 2.0171 实测 |
| droop model / transition unresolved range | [0.0, 0.155] 实测 |

| 参数、探针或派生请求 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| arch/droop_model.form | "linear_in_tensor_duty" 旧模型假设 | — |

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.pmu` | APIs 的功率限制、采样板功耗及 DVFS 下实际 SM 时钟各有采样边界。 |
| `gpu.sm_clock_domain` | 整数、FP32、LD/ST 等运行时钟按实际负载求得，不能用设备最大频率替持续时钟。 |
| `gpu.tc_clock_domain` | 更正：该 独立微测 测试 FMA 负载 SM 约 2.028 GHz，MMA 时 SM 约 1.902 GHz，反算有效张量约 1.894 GHz。 用同载荷实钟，不能据两种数断言两个独立物理时钟。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.pmu` | 控制 gpu.sm_clock_domain、gpu.tc_clock_domain。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| pmu | APIs 的功率限制、采样板功耗及 DVFS 下实际 SM 时钟各有采样边界。 |
| sm clock domain | 整数、FP32、LD/ST 等运行时钟按实际负载求得，不能用设备最大频率替持续时钟。 |
| tc clock domain | 更正：该 独立微测 测试 FMA 负载 SM 约 2.028 GHz，MMA 时 SM 约 1.902 GHz，反算有效张量约 1.894 GHz。 用同载荷实钟，不能据两种数断言两个独立物理时钟。 |

<a id="active-sm-scaling"></a>

## 时钟与功耗工况

| 对象与配置 | 原统计量及值 | 计时、分母及证据 |
| --- | --- | --- |
| umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_temperature_c 48.214815 °C | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_tflops 15.501544 TFLOPS | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_kernel_time_ms 17.316709 ms | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_effective_sm_clock_mhz 1916.987440 MHz | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_tflops_per_sm 15.501544 TFLOPS/SM | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=1，work_units=1，scale=isolated | smi_mean_sm_clock_mhz 2032.000000 MHz | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_loop_flops_per_cycle_sm 8098.076596 FLOP/cycle/SM | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_loop_total_tflops 15.523911 TFLOPS | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_temperature_c 65.909091 °C | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_tflops 2108.574292 TFLOPS | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_kernel_time_ms 18.841419 ms | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_effective_sm_clock_mhz 1766.893242 MHz | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_tflops_per_sm 14.247124 TFLOPS/SM | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=148，work_units=148，scale=device_scale | smi_mean_sm_clock_mhz 1906.765152 MHz | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_loop_flops_per_cycle_sm 8097.756112 FLOP/cycle/SM | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_loop_total_tflops 2112.024414 TFLOPS | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_temperature_c 48.939394 °C | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_tflops 30.747125 TFLOPS | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_kernel_time_ms 17.460869 ms | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_effective_sm_clock_mhz 1916.912615 MHz | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_tflops_per_sm 15.373562 TFLOPS/SM | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=2，work_units=1，scale=isolated | smi_mean_sm_clock_mhz 2032.000000 MHz | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_loop_flops_per_cycle_sm 8032.136030 FLOP/cycle/SM | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_loop_total_tflops 30.793806 TFLOPS | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_temperature_c 66.618687 °C | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_tflops 2102.743555 TFLOPS | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_kernel_time_ms 18.893626 ms | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_effective_sm_clock_mhz 1776.411565 MHz | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_tflops_per_sm 14.207727 TFLOPS/SM | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=148，work_units=74，scale=device_scale | smi_mean_sm_clock_mhz 1920.646465 MHz | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_loop_flops_per_cycle_sm 8028.442856 FLOP/cycle/SM | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_loop_total_tflops 2105.987075 TFLOPS | 作者全设备/隔离 event，loop 与 SM 采样时钟分列 · 传感器窗或 event |
| umma_1sm | mean_power_w 1095.545416 W | 10 s 预热，约 30 s 传感器窗，单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event |
| umma_1sm | mean_sustained_tflops 2102.002628 TFLOPS | 10 s 预热，约 30 s 传感器窗，单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event |
| umma_1sm | mean_sm_clock_mhz 1901.768066 MHz | 10 s 预热，约 30 s 传感器窗，单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event |
| umma_1sm | mean_temperature_c 66.632512 °C | 10 s 预热，约 30 s 传感器窗，单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event |
| umma_1sm | minimum_gpu_duty_fraction 0.999515 fraction | 10 s 预热，约 30 s 传感器窗，单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event |
| umma_2sm | mean_power_w 1091.374057 W | 10 s 预热，约 30 s 传感器窗，单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event |
| umma_2sm | mean_sustained_tflops 2100.580827 TFLOPS | 10 s 预热，约 30 s 传感器窗，单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event |
| umma_2sm | mean_sm_clock_mhz 1919.279685 MHz | 10 s 预热，约 30 s 传感器窗，单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event |
| umma_2sm | mean_temperature_c 64.119933 °C | 10 s 预热，约 30 s 传感器窗，单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event |
| umma_2sm | minimum_gpu_duty_fraction 0.999508 fraction | 10 s 预热，约 30 s 传感器窗，单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| mean_sm_clock_mhz 1901.768066 MHz | umma_1sm，三组板功耗遥测窗，10 s warm-up + 30 s，observed average board 1095.545416 W, 66.632512 °C，limit 1100 W / 同实验板功率与 SM clock，访存探针没有热稳态匹配 |
| mean_sm_clock_mhz 1919.279685 MHz | umma_2sm，三组板功耗遥测窗，10 s warm-up + 30 s，observed average board 1091.374057 W, 64.119933 °C，limit 1100 W / 同实验板功率与 SM clock，访存探针没有热稳态匹配 |

<a id="machine-interference"></a>

## 活跃 SM 数与有效时钟

固定条件：未给定计时起止，环境门禁日志，仅回引。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| async_occupancy_gpu_log · 采集 clean=False。 只判断本次采集环境。 · environment_gate=idx=2，clean=False | 仅有执行状态或计数，未给该性能量 | — |
| async_occupancy_gpu_log · 采集 clean=True。 只判断本次采集环境。 · environment_gate=idx=2，clean=True | 仅有执行状态或计数，未给该性能量 | — |

固定条件：未给定计时起止，环境门禁日志，仅回引，采集 clean=工况未给。 只判断本次采集环境。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| sched5_gpu_log · environment_gate=event=transition，verdict=BUSY | 仅有执行状态或计数，未给该性能量 | — |
| sched5_gpu_log · event=transition，verdict=CLEAN，note=他人进程退出 | 仅有执行状态或计数，未给该性能量 | — |
| sched5_gpu_log · environment_gate=event=gate，verdict=BUSY | 仅有执行状态或计数，未给该性能量 | — |
| sched5_gpu_log · event=transition，verdict=CLEAN | 仅有执行状态或计数，未给该性能量 | — |
| sched256k+carveout · event=gate_abort，probe=sched256k+carveout，verdict=PRE-BUSY，action=aborted | 仅有执行状态或计数，未给该性能量 | — |
| sched5_gpu_log · environment_gate=event=session_start，verdict=BUSY | 仅有执行状态或计数，未给该性能量 | — |
| sched5_gpu_log · environment_gate=event=run，verdict=KEEP | 仅有执行状态或计数，未给该性能量 | — |
| sched5_gpu_log · event=transition，verdict=BUSY | 仅有执行状态或计数，未给该性能量 | — |
| sched5_gpu_log · environment_gate=event=run，verdict=DISCARD | 仅有执行状态或计数，未给该性能量 | — |

固定条件：未给定计时起止，环境门禁日志，仅回引，采集 clean=工况未给。 只判断本次采集环境。 steady_thermal_gpu_log。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| contaminated=False，environment_gate=cfg=duty060，contaminated=False，n_gate_polls=8 | 仅有执行状态或计数，未给该性能量 | — |
| contaminated=False，environment_gate=cfg=duty015，contaminated=False，n_gate_polls=8 | 仅有执行状态或计数，未给该性能量 | — |
| contaminated=False，environment_gate=cfg=fma_pure，contaminated=False，n_gate_polls=4 | 仅有执行状态或计数，未给该性能量 | — |
| contaminated=False，environment_gate=cfg=mem_pure，contaminated=False，n_gate_polls=8 | 仅有执行状态或计数，未给该性能量 | — |
| contaminated=False，environment_gate=cfg=duty090，contaminated=False，n_gate_polls=8 | 仅有执行状态或计数，未给该性能量 | — |
| contaminated=False，environment_gate=cfg=mma_pure，contaminated=False，n_gate_polls=8 | 仅有执行状态或计数，未给该性能量 | — |
| contaminated=False，environment_gate=cfg=mma_pure，contaminated=False，n_gate_polls=37 | 仅有执行状态或计数，未给该性能量 | — |
| contaminated=False，environment_gate=cfg=duty030，contaminated=False，n_gate_polls=8 | 仅有执行状态或计数，未给该性能量 | — |
| contaminated=False，environment_gate=cfg=fma_pure，contaminated=False，n_gate_polls=15 | 仅有执行状态或计数，未给该性能量 | — |
| contaminated=True，environment_gate=cfg=mma_pure，contaminated=True，n_gate_polls=37 | 仅有执行状态或计数，未给该性能量 | — |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| 探针覆盖边界 | G 族同时区分跨 CTA 同步、CTA 数、负载不均和调度组织。 |
| 探针覆盖边界 | T 族测负载、持续时间、有效时钟、温度及功耗，跨卡需重新校验。 |
| 探针覆盖边界 | E 族登记待补量，包括低精度小 N 和 TMEM 生命周期。 |
| 探针覆盖边界 | 设备门禁、计时、正确性及落盘角色属于运行方法。 |
| 探针覆盖边界 | GPU 门禁采样用于判别他人运行导致的污染。 |
| 探针覆盖边界 | 出报告前需核验真实指令、正确性、基线和计时方法。 |
| 探针覆盖边界 | 探针的工作不能被编译器删减，资源与调度对照也应按声明执行。 |
| 探针覆盖边界 | 历史分工用于解释各族为何可能来自不同设备和日期。 |
| 探针覆盖边界 | 有效频率由 clock64 与 CUDA event 求得，监控读数的时间粒度和初始温度需另记。 |
| 探针覆盖边界 | GPU2 的存储负载短/稳频率为 2.0322/2.0324 GHz，纯 MMA 300 s 为 1.9048/1.9047 GHz，稳态温度 47.5°C。 |
| 探针覆盖边界 | 300 s MMA 温度拟合时间常数 39.4 s，120 s FMA 为 18.3 s，频率稳定快于热平衡。 |
| 探针覆盖边界 | 纯 MMA 稳态有效频率 GPU2 1.9047 GHz、GPU5 1.9016 GHz，后者运行 60 s，温度不能直接等同 300 s 稳态。 |
| 探针覆盖边界 | 带有限等待与数值核对后，M128N64 的 FP4 K64 和 FP8 K32 都完成，均 56.52 cyc/mma。 |
| 探针覆盖边界 | group2 中，leader 自己 alloc/dealloc 与两 CTA 分别配对的对照均通过，省略 dealloc 后的 5 次申请全部失败。 新进程恢复。 |
| 探针覆盖边界 | 不同热测试的绝对功耗、温度与有效频率现象按工作负载与时间尺度分别比较。 |
| 探针覆盖边界 | T 的门禁和设备样本范围用于识别污染和跨卡缺口。 |
| 探针覆盖边界 | 其余 B300 卡、更多 tensor duty 点或硬件热行为均以仍欠缺的条件登记。 |

<a id="steady-state-and-power"></a>

## 采集环境和同机干扰

HGX 的 1,100 W 为可配置单卡 TDP。 Moral 同机两种 BF16 UMMA 工作负载在 10 s 预热后的 30 s 窗口报 1,095.545416 与 1,091.374057 W。 其三个 campaign 各保留遥测窗口。 DGX 系统额定供电为 14.5 kW（母排）或 15.1 kW（PSU），标准 10 RU 系统为风冷。 旧稿把液冷写成普遍要求，DGX 风冷构成反例。 对特定 L20D 部署仍需现场交付规格。

单位、来源与测量轴：未注明单位，下标为返回顺序，物理轴未列 · 未确定。

**按已知横轴取点，未知轴保留顺序**

| 曲线 | 返回下标 → 原值 |
| --- | --- |
| `steady_thermal.by_load.duty015.items` | 0→1.9048，1→1.9048，2→1.9049，3→1.9049 |
| `steady_thermal.by_load.duty030.items` | 0→1.9043，1→1.9048，2→1.9047，3→1.9049 |
| `steady_thermal.by_load.duty060.items` | 0→1.9046，1→1.9048，2→1.9047，3→1.9044 |
| `steady_thermal.by_load.duty090.items` | 0→1.9048，1→1.9049，2→1.9048，3→1.9049 |
| `steady_thermal.by_load.fma_pure.items` | 0→2.0309，1→2.0308，2→2.0309，3→2.0309 |
| `steady_thermal.by_load.mem_pure.items` | 0→2.0322，1→2.0324，2→2.0324，3→2.0324 |
| `steady_thermal.by_load.mma_pure.items` | 0→1.9048，1→1.9049，2→1.904，3→1.9048，4→1.9048 |

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 时钟 / cudacore ghz | 2.028 GHz 实测 | dimensions=[2.028 GHz] |
| 时钟 / nominal ghz | 2.032 实测 | — |
| 时钟 / tensor ghz | 1.902 GHz 实测 | dimensions=[1.902 GHz] |
| steady thermal / cross GPU / todo | [gpu0, gpu1, gpu3, gpu4, gpu6, gpu7] 未确定 | — |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| 时钟 / cudacore ghz | 2.028 未确定，代码/跨架构表 |
| 时钟 / nominal ghz | 2.032 未确定，代码/跨架构表 |
| 时钟 / tensor ghz | 1.902 未确定，代码/跨架构表 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / sm clock domain / frequency mhz | 2028 实测 | [clock64] |
| GPU / sm clock domain / nominal max boost mhz | 2032 实测 | — |
| GPU / sm clock domain / scope | SM 的整数、FP32、LSU、SFU 和张量执行采用共享的 SM 时钟。 负载会改变有效频率。 未确定 | — |
| GPU / sm clock domain / sustained under fma mhz | 2028 实测 | — |
| GPU / sm clock domain / sustained under mma mhz | 1902 实测 | — |
| GPU / tc clock domain / frequency mhz | 1902 实测 | [clock64] |
| GPU / tc clock domain / nominal max boost mhz | 2032 实测 | — |
| GPU / tc clock domain / scope | 该条按 MMA 引起的 SM DVFS 降频解释张量有效时钟。 时钟拓扑与不同负载下观察到的 GHz 分开写。 未确定 | — |
| GPU / tc clock domain / separate from sm clock | false 实测 | — |

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| TDP | Value = Up to 1,100 W (architecture-analysis value，verify the deployed platform) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications |
| Cooling | Value = Liquid-cooled | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications，历史液冷断言遇到 DGX B300 的 10 RU 风冷系统，对应板型须另证。 规格或系统对照见 H20。 |
| TDP | B300 (GB300 / sm_103) = Up to 1,100 W (provisional) | B300 vs B200 Key Differences |
| Cooling | B300 (GB300 / sm_103) = Liquid-cooled | B300 vs B200 Key Differences |

Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致，设备级字段

**实机报告或工作负载**

| NCU 设备字段 | 报告值 |
| --- | --- |
| device__attribute_clock_rate | 2032000.00 CSV 单位行为空，kHz（设备属性） |
| device__attribute_max_gpu_frequency_khz | 2032000.00 CSV 单位行为空，kHz（设备属性） |
| device__attribute_max_mem_frequency_khz | 3996000.00 CSV 单位行为空，kHz（设备属性） |
| device__attribute_memory_clock_rate | 3996000.00 CSV 单位行为空，kHz（设备属性） |

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| mean_power_w | 1095.545416 W | Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 umma_1sm，全卡 sustained，预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 |
| mean_sm_clock_mhz | 1901.768066 MHz | Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 umma_1sm，全卡 sustained，预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 |
| mean_temperature_c | 66.632512 °C | Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 umma_1sm，全卡 sustained，预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 |
| mean_sustained_tflops | 2102.002628 TFLOP/s | Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 umma_1sm，全卡 sustained，预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 |
| minimum_gpu_duty_fraction | 0.999515 fraction | Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 umma_1sm，全卡 sustained，预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 |
| mean_power_w | 1091.374057 W | Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 umma_2sm，全卡 sustained，预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 |
| mean_sm_clock_mhz | 1919.279685 MHz | Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 umma_2sm，全卡 sustained，预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 |
| mean_temperature_c | 64.119933 °C | Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 umma_2sm，全卡 sustained，预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 |
| mean_sustained_tflops | 2100.580827 TFLOP/s | Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 umma_2sm，全卡 sustained，预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 |
| minimum_gpu_duty_fraction | 0.999508 fraction | Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 umma_2sm，全卡 sustained，预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 |

适用范围：B300 微测 / sm_103 系列，实验机/编译版本只取该键明示内容。

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
