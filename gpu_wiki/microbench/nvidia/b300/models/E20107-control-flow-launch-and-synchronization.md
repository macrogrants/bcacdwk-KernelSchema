# E20107 控制流、启动与同步释放模型

关闭谓词的控制流分支将 fallthrough_hold_cycles 设为 0，属于结构约定。实际 CTA/cluster 的释放或 mbarrier 超时按参与者和等待事件选择模型中的相应资源。

**分支、CTA/cluster 释放和 mbarrier 超时如何触发模型参数？**

<a id="control-branch"></a>

## BSYNC 分支重汇合与控制流

谓词开启时，BSYNC 的 taken=0/1 在发布模型中分别选 13/16 的 control_envelope，fallthrough_resolve 为 8/6 cycles，resolve 为 0/3 cycles。若日志实际是 CTA 的 `BAR.SYNC.DEFER_BLOCKING`，按[warp 到达与释放](#synchronization-cta-release)取值。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| predicated_on=0 | control_envelope = 0 | 结构约定 |
| predicated_on=0 | fallthrough_hold_cycles = 0 cycles | 结构约定 |
| predicated_on=0 | fallthrough_resolve_cycles = 0 cycles | 结构约定 |
| predicated_on=0 | resolve_cycles = 0 cycles | 结构约定 |
| predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=0 | control_envelope = 0 | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=0 | fallthrough_hold_cycles = 0 cycles | 结构约定 |
| predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=0 | fallthrough_resolve_cycles = 0 cycles | 结构约定 |
| predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=0 | resolve_cycles = 0 cycles | 结构约定 |
| predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=1 | control_envelope = 7 | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=1，predicated_on=1/operation_class=BREAK/branch_taken=0，predicated_on=1/operation_class=BREAK/branch_taken=1，predicated_on=1/operation_class=BRX，predicated_on=1/operation_class=BRXU，predicated_on=1/operation_class=BSYNC/branch_taken=0，predicated_on=1/operation_class=BSYNC/branch_taken=1，predicated_on=1/operation_class=CALL/control_register_target=0，predicated_on=1/operation_class=CALL/control_register_target=1，predicated_on=1/operation_class=RET，predicated_on=1/operation_class=WARPSYNC/control_register_target=1 | fallthrough_hold_cycles = 4 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=1 | fallthrough_resolve_cycles = 2 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=1，predicated_on=1/operation_class=BREAK/branch_taken=0，predicated_on=1/operation_class=BSYNC/branch_taken=0，predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=0，predicated_on=1/operation_class=WARPSYNC/control_register_target=1 | resolve_cycles = 0 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BRA/branch_taken=1 | control_envelope = 10.33 | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BRA/branch_taken=1 | fallthrough_hold_cycles = 4 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BRA/branch_taken=1，predicated_on=1/operation_class=BRXU，predicated_on=1/operation_class=CALL/control_register_target=0，predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=0 | fallthrough_resolve_cycles = 0 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BRA/branch_taken=1 | resolve_cycles = 3 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BREAK/branch_taken=0，predicated_on=1/operation_class=BSYNC/branch_taken=0 | control_envelope = 13 | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BREAK/branch_taken=0，predicated_on=1/operation_class=BSYNC/branch_taken=0 | fallthrough_resolve_cycles = 8 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BREAK/branch_taken=1，predicated_on=1/operation_class=BSYNC/branch_taken=1 | control_envelope = 16 | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BREAK/branch_taken=1，predicated_on=1/operation_class=BSYNC/branch_taken=1 | fallthrough_resolve_cycles = 6 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BREAK/branch_taken=1，predicated_on=1/operation_class=BRX，predicated_on=1/operation_class=BRXU，predicated_on=1/operation_class=BSYNC/branch_taken=1，predicated_on=1/operation_class=CALL/control_register_target=0，predicated_on=1/operation_class=CALL/control_register_target=1，predicated_on=1/operation_class=RET | resolve_cycles = 3 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BRX，predicated_on=1/operation_class=CALL/control_register_target=1，predicated_on=1/operation_class=RET | control_envelope = 38.33 | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BRX，predicated_on=1/operation_class=CALL/control_register_target=1，predicated_on=1/operation_class=RET | fallthrough_resolve_cycles = 28 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=BRXU，predicated_on=1/operation_class=CALL/control_register_target=0 | control_envelope = 10.33 | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=0 | control_envelope = 0 | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=0 | fallthrough_hold_cycles = 0 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=1 | control_envelope = 63 | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=1 | fallthrough_hold_cycles = 8 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=1 | fallthrough_resolve_cycles = 44 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=1 | resolve_cycles = 6 cycles | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=WARPSYNC/control_register_target=1 | control_envelope = 35 | 发布模型值，来源按字段登记 |
| predicated_on=1/operation_class=WARPSYNC/control_register_target=1 | fallthrough_resolve_cycles = 30 cycles | 发布模型值，来源按字段登记 |

<a id="control-nanosleep"></a>

## control.nanosleep

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| control.nanosleep.root | warp | enabled = 1 | unregistered source |

| 匹配的操作或分支 | 共同守卫 | 输入 → 模型量 | 坐标 → 值 | 字段性质 |
| --- | --- | --- | --- | --- |
| control.nanosleep.root | warp | requested_sleep_cycles → cycles (cycles) | 0→47.67，100→249.33，1000→2064.23，10000→32622.53，100000→243709.0，1000000→1944673.03 | 发布模型值，来源按字段登记 |
| control.nanosleep.root | warp | requested_sleep_cycles → syncs_wake_cycles (cycles) | 0→136.0，20320→136.0，203200→72.0，2032000→72.0 | 发布模型值，来源按字段登记 |

<a id="control-reconvergence"></a>

## control.reconvergence

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| control.reconvergence.root | cta · control_path_count=1 | control_envelope = {"slope":0.0,"intercept":0.0} | 发布模型值，来源按字段登记 |

<a id="kernel-lifecycle"></a>

## kernel lifecycle

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| kernel.lifecycle.root | entry_fragment_wait_cycles = 400.0 cycles | 发布模型值，来源按字段登记 |
| kernel.lifecycle.root | exit_branch_resolve_cycles = 8 cycles | 发布模型值，来源按字段登记 |
| kernel.lifecycle.root | exit_drain_tail_cycles = 6 cycles | 发布模型值，来源按字段登记 |

<a id="launch-dispatch"></a>

## launch dispatch

守卫和坐标：launch。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| launch.dispatch.root | enabled = 1 | 结构约定 |
| launch.dispatch.root | first_wave_interval_ns = 0 | 发布模型值，来源按字段登记 |
| launch.dispatch.root | serial_ns_per_cta = 0.513613 | 发布模型值，来源按字段登记 |
| launch.dispatch.root | slot_free_to_entry_ns = 159.4 | 发布模型值，来源按字段登记 |
| launch.dispatch.root | slot_free_to_entry_slow_ns = 250.9 | 发布模型值，来源按字段登记 |
| launch.dispatch.root | slow_gpc_mask = 228 | 发布模型值，来源按字段登记 |
| launch.dispatch.root | dependents_launch_serial_ns = 0.513613 | 发布模型值，来源按字段登记 |

<a id="synchronization-cluster-release"></a>

## synchronization cluster release

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| synchronization.cluster.release.root | cluster · actual_participant_warps=1 | cycles = 87.0 cycles | 发布模型值，来源按字段登记 |
| synchronization.cluster.release.root | cluster · actual_participant_warps=1048576 | cycles = 87.0 cycles | 发布模型值，来源按字段登记 |
| synchronization.cluster.release.root | cluster | enabled = 1 | configuration/classification |

<a id="synchronization-cp-async-arrival"></a>

## synchronization cp async arrival

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| synchronization.cp_async.arrival.root | warp | cycles = 14.0 cycles | 发布模型值，来源按字段登记 |
| synchronization.cp_async.arrival.root | warp | enabled = 1 | configuration/classification |

<a id="synchronization-cta-release"></a>

## BAR.SYNC.DEFER_BLOCKING 的 CTA 到达与释放

CycleScope 的 B300 校准按每 CTA 排队受理 warp 到达，服务起点之间隔 2 cycles，模型从服务起点按 `ceil(start + 14)` 放行。14 是模型基准，旧版本取 16。DEFER_BLOCKING 的 5 cycles 是停顿归属的位置阈值。放置实验在距离 d=4 时，S2R 上的 barrier 占比为 30%/29%，d=5 时为 100%。

| 同时到达的 W（warp/CTA） | 1 | 4 | 8 | 16 | 32 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 同时到达实验直接窗口中位数（cycles） | 53.20 | 59.19 | 67.18 | 84.19 | 118.25 |

这五个数是作者报告的直接计时窗。W=1 的停顿归因另给 wait 3.99、barrier 8.99、selected 1.00，合计 13.98 cycles。4 个 warp 中仅 1 个晚到时测得 6.81 barrier cycles；16 个 warp 中 8 个晚到时为 16.31 barrier 加 3.02 not_selected cycles。16 个 warp 只让 4 个参加的子集窗为 13.06，作者归到 W=4 组。参与数、到达顺序、计时窗与停顿分类各影响可比较的量。具名 barrier 如同时需要谓词计数，应查[BAR.RED.POPC.DEFER_BLOCKING 与 B2R.RESULT](../scheduling/E20034-named-barriers-warp-and-cta-participants.md#named-barrier-assembly-targets)。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| synchronization.cta.release.root | enabled = 1 | configuration/classification |
| synchronization.cta.release.root | service_interval_cycles = 2.0 cycles | 发布模型值，来源按字段登记 |
| synchronization.cta.release.root | defer_stop_distance_cycles = 5 cycles | 发布模型值，来源按字段登记 |

| 匹配的操作或分支 | 共同守卫 | 输入 → 模型量 | 坐标 → 值 | 字段性质 |
| --- | --- | --- | --- | --- |
| synchronization.cta.release.root | cta | actual_participant_warps → cycles (cycles) | 1→14.0，4→14.0，8→14.0，16→14.0，32→14.0 | 发布模型值，来源按字段登记 |

<a id="synchronization-descriptor-visibility"></a>

## synchronization descriptor visibility

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| synchronization.descriptor.visibility.root | sm | cycles = 0 cycles | 发布模型值，来源按字段登记 |
| synchronization.descriptor.visibility.root | sm | enabled = 0 | configuration/classification |

<a id="synchronization-mbarrier-release"></a>

## synchronization mbarrier release

守卫和坐标：cta。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| synchronization.mbarrier.release.root | cycles = 87.78346192794399 cycles | 发布模型值，来源按字段登记 |
| synchronization.mbarrier.release.root | enabled = 1 | configuration/classification |
| synchronization.mbarrier.release.root | suspended_wake_cycles = 145.6 cycles | 发布模型值，来源按字段登记 |
| synchronization.mbarrier.release.root | service_interval_cycles = 5.68 cycles | 发布模型值，来源按字段登记 |

<a id="synchronization-mbarrier-trywait-timeout"></a>

## synchronization mbarrier trywait timeout

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| synchronization.mbarrier.trywait_timeout.root | cycles = 0 cycles | 发布模型值，来源按字段登记 |
| synchronization.mbarrier.trywait_timeout.root | enabled = 1 | configuration/classification |
| synchronization.mbarrier.trywait_timeout.root | origin_hold_cycles = 7757 cycles | 发布模型值，来源按字段登记 |

<a id="blackwell-clc-query"></a>

## blackwell clc query

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| root | cluster | cycles = 266.402099609375 cycles | 发布模型值，来源按字段登记 |
| root | cluster | enabled = 1 | configuration/classification |

<a id="blackwell-umma-commit"></a>

## blackwell umma commit

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| root | cta_group=1 | cycles = 1.0 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=1 | enabled = 1 | configuration/classification |
| root | cta_group=2 | cycles = 21.5 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=2 | enabled = 1 | configuration/classification |

<a id="blackwell-umma-commit-pair-skew"></a>

## blackwell umma commit pair skew

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| root | cta | cycles = 29.92919921875 cycles | 发布模型值，来源按字段登记 |
| root | cta | enabled = 1 | configuration/classification |

<a id="field-status"></a>

## 字段等级与未测项

先找要核的模型字段，再看作者如何为它取证。 同一来源可以支撑多个模型字段，多个登记也可以共同支撑一条曲线。 这里只记录字段级联系，对应原始样本未发布时，各形状的值按该版模型配置解释。

| 模型分支与量 | 证据能支持的判断 |
| --- | --- |
| synchronization.cp_async.arrival：cycles, enabled | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| launch.dispatch：first_wave_interval_ns | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| launch.dispatch：dependents_launch_serial_ns, slot_free_to_entry_ns, slot_free_to_entry_slow_ns, slow_gpc_mask | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| blackwell.umma.commit.pair_skew：cycles, enabled | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| synchronization.cluster.release：cycles, enabled | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| control.nanosleep：syncs_wake_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| synchronization.mbarrier.release：suspended_wake_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| synchronization.cluster.release：cycles，synchronization.cta.release：enabled，synchronization.mbarrier.release：cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| control.branch：control_envelope，control.reconvergence：control_envelope，instruction.service：completion_latency_cycles, result_latency_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| synchronization.mbarrier.trywait_timeout：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| synchronization.descriptor.visibility：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| launch.dispatch：serial_ns_per_cta | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| synchronization.mbarrier.release：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| blackwell.umma.commit：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| blackwell.clc.query：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| synchronization.mbarrier.trywait_timeout：origin_hold_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| control.branch：fallthrough_hold_cycles, resolve_cycles，synchronization.cta.release：defer_stop_distance_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| control.nanosleep：cycles，synchronization.mbarrier.release：service_interval_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| synchronization.cta.release：cycles, service_interval_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| control.branch：control_envelope, fallthrough_hold_cycles, fallthrough_resolve_cycles, resolve_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| kernel.lifecycle：entry_fragment_wait_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |

证据能支持的判断：这些字段供模拟器决定路由、开关或模型回退，不能把结构值解释为设备测得的周期。

**发布模型的守卫、字段与适用范围**

| 模型字段 | 字段性质 |
| --- | --- |
| control.branch：control_envelope, fallthrough_hold_cycles, fallthrough_resolve_cycles, resolve_cycles | 模型结构约定 |
| launch.dispatch：enabled | 模型结构约定 |

| 模型分支与量 | 证据能支持的判断 |
| --- | --- |
| control.nanosleep：enabled | 固定发布版未找到这个 ID，模型点可回文件核数，来源身份仍缺。 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [依赖、发射、差分与负对照](../measurement/E20050-dependency-chain-and-independent-issue-windows.md#dependency-and-issue)
