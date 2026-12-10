# 控制流与同步模型

按所需操作选择字段。对应的表给原条件、单位、测量或模型身份及固定版本出典。 [返回主题](instructions.md#model-blackwell-clc-query) · [Wiki 入口](../../../README.md)

## CycleScope · control.branch · 模型参数

[control.branch.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/control.branch.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-577683bf0f67"></a>predicated_on=0 | — | control_envelope = 0 | structural convention ·  · control_branch.structural.predicated_off |
| <a id="v-8e7c74eac220"></a>predicated_on=0 | — | fallthrough_hold_cycles = 0 cycles | structural convention ·  · control_branch.structural.predicated_off |
| <a id="v-89e4e62695bc"></a>predicated_on=0 | — | fallthrough_resolve_cycles = 0 cycles | structural convention ·  · control_branch.structural.predicated_off |
| <a id="v-737dbf039b9a"></a>predicated_on=0 | — | resolve_cycles = 0 cycles | structural convention ·  · control_branch.structural.predicated_off |
| <a id="v-f8ba93be473c"></a>predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=0 | — | control_envelope = 0 | published model coordinate; attribution by field only ·  · control_branch.structural.not_taken_fallthrough&#124;branch_basic.b300.v1 |
| <a id="v-cde036070c33"></a>predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=0 | — | fallthrough_hold_cycles = 0 cycles | structural convention ·  · control_branch.structural.not_taken_fallthrough |
| <a id="v-1ac53f11f7f2"></a>predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=0 | — | fallthrough_resolve_cycles = 0 cycles | structural convention ·  · control_branch.structural.not_taken_fallthrough |
| <a id="v-d1c3f1b04069"></a>predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=0 | — | resolve_cycles = 0 cycles | structural convention ·  · control_branch.structural.not_taken_fallthrough |
| <a id="v-2258516645ef"></a>predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=1 | — | control_envelope = 7 | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-cd4962bff114"></a>predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=1；predicated_on=1/operation_class=BREAK/branch_taken=0；predicated_on=1/operation_class=BREAK/branch_taken=1；predicated_on=1/operation_class=BRX；predicated_on=1/operation_class=BRXU；predicated_on=1/operation_class=BSYNC/branch_taken=0；predicated_on=1/operation_class=BSYNC/branch_taken=1；predicated_on=1/operation_class=CALL/control_register_target=0；predicated_on=1/operation_class=CALL/control_register_target=1；predicated_on=1/operation_class=RET；predicated_on=1/operation_class=WARPSYNC/control_register_target=1 | — | fallthrough_hold_cycles = 4 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-656670aee5fb"></a>predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=1 | — | fallthrough_resolve_cycles = 2 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-97955757f361"></a>predicated_on=1/operation_class=BRA/branch_taken=0/branch_divergent=1；predicated_on=1/operation_class=BREAK/branch_taken=0；predicated_on=1/operation_class=BSYNC/branch_taken=0；predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=0；predicated_on=1/operation_class=WARPSYNC/control_register_target=1 | — | resolve_cycles = 0 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-63670a302eba"></a>predicated_on=1/operation_class=BRA/branch_taken=1 | — | control_envelope = 10.33 | published model coordinate; attribution by field only ·  · branch_basic.b300.v1 |
| <a id="v-07d09a2aa3d6"></a>predicated_on=1/operation_class=BRA/branch_taken=1 | — | fallthrough_hold_cycles = 4 cycles | published model coordinate; attribution by field only ·  · placement.b300.v1 |
| <a id="v-282f076b8545"></a>predicated_on=1/operation_class=BRA/branch_taken=1；predicated_on=1/operation_class=BRXU；predicated_on=1/operation_class=CALL/control_register_target=0；predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=0 | — | fallthrough_resolve_cycles = 0 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-ac7b5fa22f14"></a>predicated_on=1/operation_class=BRA/branch_taken=1 | — | resolve_cycles = 3 cycles | published model coordinate; attribution by field only ·  · placement.b300.v1 |
| <a id="v-0623eae97d86"></a>predicated_on=1/operation_class=BREAK/branch_taken=0；predicated_on=1/operation_class=BSYNC/branch_taken=0 | — | control_envelope = 13 | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-a1395fc0b7ca"></a>predicated_on=1/operation_class=BREAK/branch_taken=0；predicated_on=1/operation_class=BSYNC/branch_taken=0 | — | fallthrough_resolve_cycles = 8 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-801f2a9f4512"></a>predicated_on=1/operation_class=BREAK/branch_taken=1；predicated_on=1/operation_class=BSYNC/branch_taken=1 | — | control_envelope = 16 | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-c0d55b14d5c9"></a>predicated_on=1/operation_class=BREAK/branch_taken=1；predicated_on=1/operation_class=BSYNC/branch_taken=1 | — | fallthrough_resolve_cycles = 6 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-8662f174707e"></a>predicated_on=1/operation_class=BREAK/branch_taken=1；predicated_on=1/operation_class=BRX；predicated_on=1/operation_class=BRXU；predicated_on=1/operation_class=BSYNC/branch_taken=1；predicated_on=1/operation_class=CALL/control_register_target=0；predicated_on=1/operation_class=CALL/control_register_target=1；predicated_on=1/operation_class=RET | — | resolve_cycles = 3 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-4bdf68cdece3"></a>predicated_on=1/operation_class=BRX；predicated_on=1/operation_class=CALL/control_register_target=1；predicated_on=1/operation_class=RET | — | control_envelope = 38.33 | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-588de8cebbb5"></a>predicated_on=1/operation_class=BRX；predicated_on=1/operation_class=CALL/control_register_target=1；predicated_on=1/operation_class=RET | — | fallthrough_resolve_cycles = 28 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-dc7d5401ebfe"></a>predicated_on=1/operation_class=BRXU；predicated_on=1/operation_class=CALL/control_register_target=0 | — | control_envelope = 10.33 | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-e8ca2a7ab213"></a>predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=0 | — | control_envelope = 0 | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-2bd54e20fa54"></a>predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=0 | — | fallthrough_hold_cycles = 0 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-e5093d758bdf"></a>predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=1 | — | control_envelope = 63 | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-41bb53c966d0"></a>predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=1 | — | fallthrough_hold_cycles = 8 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-a5631e77ce5b"></a>predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=1 | — | fallthrough_resolve_cycles = 44 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-f5076ae42a46"></a>predicated_on=1/operation_class=WARPSYNC/control_register_target=0/branch_taken=1 | — | resolve_cycles = 6 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-50684d1ff3ea"></a>predicated_on=1/operation_class=WARPSYNC/control_register_target=1 | — | control_envelope = 35 | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |
| <a id="v-d3a852717774"></a>predicated_on=1/operation_class=WARPSYNC/control_register_target=1 | — | fallthrough_resolve_cycles = 30 cycles | published model coordinate; attribution by field only ·  · control_indirect.b300.v1 |

## CycleScope · control.nanosleep · 模型参数

[control.nanosleep.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/control.nanosleep.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-39a1e462e2cb"></a>control.nanosleep.root | warp · requested_sleep_cycles=0 | cycles = 47.67 cycles | published model coordinate; attribution by field only ·  · sync_basic.b300.v2 |
| <a id="v-fa3df6c9b050"></a>control.nanosleep.root | warp · requested_sleep_cycles=100 | cycles = 249.33 cycles | published model coordinate; attribution by field only ·  · sync_basic.b300.v2 |
| <a id="v-ef609d737e18"></a>control.nanosleep.root | warp · requested_sleep_cycles=1000 | cycles = 2064.23 cycles | published model coordinate; attribution by field only ·  · sync_basic.b300.v2 |
| <a id="v-afdaecddc3a3"></a>control.nanosleep.root | warp · requested_sleep_cycles=10000 | cycles = 32622.53 cycles | published model coordinate; attribution by field only ·  · sync_basic.b300.v2 |
| <a id="v-74f0129b3442"></a>control.nanosleep.root | warp · requested_sleep_cycles=100000 | cycles = 243709.0 cycles | published model coordinate; attribution by field only ·  · sync_basic.b300.v2 |
| <a id="v-d433c7210ee5"></a>control.nanosleep.root | warp · requested_sleep_cycles=1000000 | cycles = 1944673.03 cycles | published model coordinate; attribution by field only ·  · sync_basic.b300.v2 |
| <a id="v-69b038da165c"></a>control.nanosleep.root | warp | enabled = 1 | unregistered source ·  · structural.nanosleep_requested |
| <a id="v-a96464139815"></a>control.nanosleep.root | warp · requested_sleep_cycles=0 | syncs_wake_cycles = 136.0 cycles | published model coordinate; attribution by field only ·  · nanosleep.b300.v2r1 |
| <a id="v-59ae24f474fe"></a>control.nanosleep.root | warp · requested_sleep_cycles=20320 | syncs_wake_cycles = 136.0 cycles | published model coordinate; attribution by field only ·  · nanosleep.b300.v2r1 |
| <a id="v-c27c9d7565b6"></a>control.nanosleep.root | warp · requested_sleep_cycles=203200 | syncs_wake_cycles = 72.0 cycles | published model coordinate; attribution by field only ·  · nanosleep.b300.v2r1 |
| <a id="v-e1648b4117cf"></a>control.nanosleep.root | warp · requested_sleep_cycles=2032000 | syncs_wake_cycles = 72.0 cycles | published model coordinate; attribution by field only ·  · nanosleep.b300.v2r1 |

## CycleScope · control.reconvergence · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-e9c0afee3b23"></a>control.reconvergence.root | cta · control_path_count=1 | control_envelope = {"slope":0.0,"intercept":0.0} | published model coordinate; attribution by field only · [control.reconvergence.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/control.reconvergence.json) · branch_basic.b300.v1 |

## CycleScope · kernel.lifecycle · 模型参数

[kernel.lifecycle.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/kernel.lifecycle.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-ce3a9999396c"></a>kernel.lifecycle.root | — | entry_fragment_wait_cycles = 400.0 cycles | published model coordinate; attribution by field only ·  · wait_attribution.b300.v1 |
| <a id="v-0fc663346cc5"></a>kernel.lifecycle.root | — | exit_branch_resolve_cycles = 8 cycles | published model coordinate; attribution by field only ·  · kernel_boundary.b300.v1 |
| <a id="v-2907d1d2d26c"></a>kernel.lifecycle.root | — | exit_drain_tail_cycles = 6 cycles | published model coordinate; attribution by field only ·  · kernel_boundary.b300.v1 |

## CycleScope · launch.dispatch · 模型参数

[launch.dispatch.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/launch.dispatch.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-3c552b1bd7ce"></a>launch.dispatch.root | launch | enabled = 1 | structural convention ·  · mechtree.dispatch.enabled |
| <a id="v-b43643fe07d3"></a>launch.dispatch.root | launch | first_wave_interval_ns = 0 | published model coordinate; attribution by field only ·  · dispatch.b300.r1v1.experimental |
| <a id="v-a438cfec6b78"></a>launch.dispatch.root | launch | serial_ns_per_cta = 0.513613 | published model coordinate; attribution by field only ·  · fullgpu.mechtree.m4.dispatch_a1&#124;dispatch.b300.r1v1 |
| <a id="v-5a2748a8c5fa"></a>launch.dispatch.root | launch | slot_free_to_entry_ns = 159.4 | published model coordinate; attribution by field only ·  · dispatch_refill.b300.r1&#124;dispatch_refill.b300.r2&#124;dispatch_refill.b300.r4 |
| <a id="v-86de0ee0c03d"></a>launch.dispatch.root | launch | slot_free_to_entry_slow_ns = 250.9 | published model coordinate; attribution by field only ·  · dispatch_refill.b300.r1&#124;dispatch_refill.b300.r2&#124;dispatch_refill.b300.r4 |
| <a id="v-14ef021ac5e5"></a>launch.dispatch.root | launch | slow_gpc_mask = 228 | published model coordinate; attribution by field only ·  · dispatch_refill.b300.r1&#124;dispatch_refill.b300.r2&#124;dispatch_refill.b300.r4 |
| <a id="v-6f9a45ce9a4f"></a>launch.dispatch.root | launch | dependents_launch_serial_ns = 0.513613 | published model coordinate; attribution by field only ·  · dispatch_refill.b300.r1&#124;dispatch_refill.b300.r2&#124;dispatch_refill.b300.r4 |

## CycleScope · synchronization.cluster.release · 模型参数

[synchronization.cluster.release.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/synchronization.cluster.release.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-4cf4d03a740e"></a>synchronization.cluster.release.root | cluster · actual_participant_warps=1 | cycles = 87.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w2.cluster.release&#124;form.reexpressed.2026-11-05&#124;barrier_release.b300.r3 |
| <a id="v-b27d281b10dd"></a>synchronization.cluster.release.root | cluster · actual_participant_warps=1048576 | cycles = 87.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w2.cluster.release&#124;form.reexpressed.2026-11-05&#124;barrier_release.b300.r3 |
| <a id="v-ea4090f05bae"></a>synchronization.cluster.release.root | cluster | enabled = 1 | configuration/classification ·  · mechtree.w2.cluster.release |

## CycleScope · synchronization.cp_async.arrival · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-ef8d768b5a49"></a>synchronization.cp_async.arrival.root | warp | cycles = 14.0 cycles | published model coordinate; attribution by field only · [synchronization.cp_async.arrival.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/synchronization.cp_async.arrival.json) · barrier_release.b300.r2 |
| <a id="v-a52de21f52da"></a>synchronization.cp_async.arrival.root | warp | enabled = 1 | configuration/classification · [synchronization.cp_async.arrival.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/synchronization.cp_async.arrival.json) · barrier_release.b300.r2 |

## CycleScope · synchronization.cta.release · 模型参数

[synchronization.cta.release.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/synchronization.cta.release.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-8b085f435318"></a>synchronization.cta.release.root | cta · actual_participant_warps=1 | cycles = 14.0 cycles | published model coordinate; attribution by field only ·  · cta_barrier_release.b300.v1 |
| <a id="v-dc3959df8355"></a>synchronization.cta.release.root | cta · actual_participant_warps=4 | cycles = 14.0 cycles | published model coordinate; attribution by field only ·  · cta_barrier_release.b300.v1 |
| <a id="v-95a571f76b03"></a>synchronization.cta.release.root | cta · actual_participant_warps=8 | cycles = 14.0 cycles | published model coordinate; attribution by field only ·  · cta_barrier_release.b300.v1 |
| <a id="v-f886392fc1fd"></a>synchronization.cta.release.root | cta · actual_participant_warps=16 | cycles = 14.0 cycles | published model coordinate; attribution by field only ·  · cta_barrier_release.b300.v1 |
| <a id="v-29d1701e9c6d"></a>synchronization.cta.release.root | cta · actual_participant_warps=32 | cycles = 14.0 cycles | published model coordinate; attribution by field only ·  · cta_barrier_release.b300.v1 |
| <a id="v-b38679ada824"></a>synchronization.cta.release.root | cta | enabled = 1 | configuration/classification ·  · barrier_release.b300.r3 |
| <a id="v-7d49b0b7900c"></a>synchronization.cta.release.root | cta | service_interval_cycles = 2.0 cycles | published model coordinate; attribution by field only ·  · cta_barrier_release.b300.v1 |
| <a id="v-0d574f534536"></a>synchronization.cta.release.root | cta | defer_stop_distance_cycles = 5 cycles | published model coordinate; attribution by field only ·  · placement.b300.v1 |

## CycleScope · synchronization.descriptor.visibility · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-4c6e040edb1b"></a>synchronization.descriptor.visibility.root | sm | cycles = 0 cycles | published model coordinate; attribution by field only · [synchronization.descriptor.visibility.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/synchronization.descriptor.visibility.json) · descriptor_visibility.b300.r4 |
| <a id="v-667564f71580"></a>synchronization.descriptor.visibility.root | sm | enabled = 0 | configuration/classification · [synchronization.descriptor.visibility.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/synchronization.descriptor.visibility.json) · descriptor_visibility.b300.r4 |

## CycleScope · synchronization.mbarrier.release · 模型参数

[synchronization.mbarrier.release.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/synchronization.mbarrier.release.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-389d40d05792"></a>synchronization.mbarrier.release.root | cta | cycles = 87.78346192794399 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.mbarrier.release&#124;barrier_release.b300.r3 |
| <a id="v-33fe555475e3"></a>synchronization.mbarrier.release.root | cta | enabled = 1 | configuration/classification ·  · mechtree.w1.mbarrier.release |
| <a id="v-b21b7ee9e015"></a>synchronization.mbarrier.release.root | cta | suspended_wake_cycles = 145.6 cycles | published model coordinate; attribution by field only ·  · trywait_wake.b300.r1 |
| <a id="v-18ee1a2f281b"></a>synchronization.mbarrier.release.root | cta | service_interval_cycles = 5.68 cycles | published model coordinate; attribution by field only ·  · sync_basic.b300.v2 |

## CycleScope · synchronization.mbarrier.trywait_timeout · 模型参数

[synchronization.mbarrier.trywait_timeout.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/synchronization.mbarrier.trywait_timeout.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-fe8ef8ec0bcd"></a>synchronization.mbarrier.trywait_timeout.root | — | cycles = 0 cycles | published model coordinate; attribution by field only ·  · crossings.trywait_timeout.b300.r3 |
| <a id="v-e7524a257d53"></a>synchronization.mbarrier.trywait_timeout.root | — | enabled = 1 | configuration/classification ·  · crossings.trywait_timeout.b300.r3 |
| <a id="v-68890b438f26"></a>synchronization.mbarrier.trywait_timeout.root | — | origin_hold_cycles = 7757 cycles | published model coordinate; attribution by field only ·  · poll_origin_basic.b300.v1 |

## CycleScope · blackwell.clc.query · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-1f45dc22b733"></a>root | cluster | cycles = 266.402099609375 cycles | published model coordinate; attribution by field only · [blackwell.clc.query.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.clc.query.json) · mechtree.w2.instruction.clc.query |
| <a id="v-8aff58388226"></a>root | cluster | enabled = 1 | configuration/classification · [blackwell.clc.query.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.clc.query.json) · mechtree.w2.instruction.clc.query |

## CycleScope · blackwell.umma.commit · 模型参数

[blackwell.umma.commit.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.umma.commit.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-5c8c726e4115"></a>root | cta_group=1 | cycles = 1.0 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tensor.umma.commit.cta_group.1 |
| <a id="v-c4874c8f9ffd"></a>root | cta_group=1 | enabled = 1 | configuration/classification ·  · mechtree.w1.tensor.umma.commit.cta_group.1 |
| <a id="v-8bd94b840cc2"></a>root | cta_group=2 | cycles = 21.5 cycles | published model coordinate; attribution by field only ·  · mechtree.w1.tensor.umma.commit.cta_group.2 |
| <a id="v-df03b0e8c2fd"></a>root | cta_group=2 | enabled = 1 | configuration/classification ·  · mechtree.w1.tensor.umma.commit.cta_group.2 |

## CycleScope · blackwell.umma.commit.pair_skew · 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-5b2e9a73e6ab"></a>root | cta | cycles = 29.92919921875 cycles | published model coordinate; attribution by field only · [blackwell.umma.commit.pair_skew.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.umma.commit.pair_skew.json) · mechtree.w1.tensor.umma.commit.pair_skew |
| <a id="v-cbdcfbeafb04"></a>root | cta | enabled = 1 | configuration/classification · [blackwell.umma.commit.pair_skew.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/mechanisms/blackwell.umma.commit.pair_skew.json) · mechtree.w1.tensor.umma.commit.pair_skew |
