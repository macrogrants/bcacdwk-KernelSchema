# CycleScope 的模型字段如何追到作者依据

先找要核的模型字段，再看作者如何为它取证。同一来源可以支撑多个模型字段，多个登记也可以共同支撑一条曲线。这里只记录字段级联系；原样本仅有私有位置时，本版模型的具体坐标仍属于发布配置。 [返回主题](instructions.md#timing-windows) · [Wiki 入口](../../../README.md)

## 作者列为实验性

[固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json)

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID |
| --- | --- | --- |
| <a id="v-0677ce603491"></a>instruction.service：completion_latency_cycles, result_latency_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：run-a/run-b arrive_status.jsonl; SASS gate check.json passed; protocol 配套 protocol.json + addenda | arrive_status.b300.r3 |
| <a id="v-3f13c9d6bdad"></a>synchronization.cp_async.arrival：cycles, enabled | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：samples: 作者的运行产物; SASS checks barrier_release-model/b300-r2/checks.json | barrier_release.b300.r2 |
| <a id="v-936ffbd13684"></a>instruction.service：completion_latency_cycles, result_latency_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：same b300-r3 run as barrier_release.b300.r3 | barrier_release.b300.r3.tw_only |
| <a id="v-8d4b960ee249"></a>launch.dispatch：first_wave_interval_ns | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | dispatch.b300.r1v1.experimental |
| <a id="v-16982cb5b72c"></a>launch.dispatch：dependents_launch_serial_ns, slot_free_to_entry_ns, slot_free_to_entry_slow_ns, slow_gpc_mask | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：model 作者的运行产物 | dispatch_refill.b300.r1，dispatch_refill.b300.r2 |
| <a id="v-a821b09d08b8"></a>launch.dispatch：dependents_launch_serial_ns, slot_free_to_entry_ns, slot_free_to_entry_slow_ns, slow_gpc_mask | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：model 作者的运行产物, gpc_classes.json | dispatch_refill.b300.r4 |
| <a id="v-97b4fa8699c2"></a>instruction.fetch：capacity_l1_bytes | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | ifetch.b300.r1.experimental |
| <a id="v-72cec1a24ace"></a>instruction.fetch：launch_prefetch_bytes, sharing | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：samples 作者的运行产物,run-b}/, SASS gate checks.json | ifetch.b300.r3 |
| <a id="v-22ce02e71c76"></a>instruction.fetch：stream_cold_cycles_per_line, stream_l1_cycles_per_line, stream_l2_cycles_per_line | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：samples 作者的运行产物,run-b}/, SASS gate checks.json | ifetch.b300.r3.v2 |
| <a id="v-a1c4069c14dc"></a>instruction.fetch：capacity_l0_bytes, l0_ways | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：table 作者的运行产物 | ifetch.b300.v3 |
| <a id="v-b761dad9ea57"></a>instruction.fetch：fetch_parallelism | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.ifetch.r3 |
| <a id="v-fffe5a5d8690"></a>blackwell.umma.commit.pair_skew：cycles, enabled | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w1.tensor.umma.commit.pair_skew |
| <a id="v-79f71fc483e1"></a>synchronization.cluster.release：cycles, enabled | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w2.cluster.release |
| <a id="v-5e7640ea0ab2"></a>instruction.service：completion_latency_cycles, result_latency_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w3.instruction.service.S2R.result_latency，mechtree.w3.instruction.service.S2UR.result_latency，service_latency.b300.v4s4.corrected |
| <a id="v-112c19f10118"></a>instruction.service：issue_interval_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w4.dmul_interval，mechtree.w5.alu4.experimental，service_latency.b300.r3q.experimental，service_latency.b300.r3s.experimental，service_latency.b300.v6r10b1.ffma2_held |
| <a id="v-652d7b808ce2"></a>instruction.service：issue_group_resource, resource | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w4.pipe.HADD2，mechtree.w4.pipe.HMUL2 |
| <a id="v-98d97d7b7594"></a>instruction.service：completion_latency_cycles, issue_interval_cycles, result_latency_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | mechtree.w6.fp16.experimental，mma_sync.b300.r6.experimental，service_latency.b300.v3r4.experimental |
| <a id="v-b1ec6e246509"></a>control.nanosleep：syncs_wake_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | nanosleep.b300.v2r1 |
| <a id="v-a0c40b0bf597"></a>instruction.service：issue_interval_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：model 作者的运行产物 | service_latency.b300.v5r2.match.experimental |
| <a id="v-45c62784ab0f"></a>synchronization.mbarrier.release：suspended_wake_cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | trywait_wake.b300.r1 |
| <a id="v-4558d1ce9c60"></a>instruction.service：stage_admit_count, stage_residence_cycles, stage_slot_direct_cycles, stage_slot_parked_cycles, stage_slot_resource | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 原登记限定：addendum 1 | read_stage_queue.b300.v3.mufu_class |

## 登记为实测依据

[固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json)

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID |
| --- | --- | --- |
| <a id="v-035fc4f8b766"></a>synchronization.cluster.release：cycles；synchronization.cta.release：enabled；synchronization.mbarrier.release：cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：samples 作者的运行产物,b}/*.jsonl; SASS checks b300-r3/checks.json, checks_bar.json | barrier_release.b300.r3 |
| <a id="v-3b3680b25d32"></a>control.branch：control_envelope；control.reconvergence：control_envelope；instruction.service：completion_latency_cycles, result_latency_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | branch_basic.b300.v1 |
| <a id="v-d29abdcbfbff"></a>synchronization.mbarrier.trywait_timeout：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：samples 作者的运行产物,b}/trywait.jsonl, SASS gate checks.json: one PHASECHK + one backward BRA per loop, nounroll | crossings.trywait_timeout.b300.r3 |
| <a id="v-63a2ed14405d"></a>synchronization.descriptor.visibility：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：model 作者的运行产物 | descriptor_visibility.b300.r4 |
| <a id="v-4a52c1ed5e3b"></a>launch.dispatch：serial_ns_per_cta | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | dispatch.b300.r1v1，fullgpu.mechtree.m4.dispatch_a1 |
| <a id="v-23ef8b200f62"></a>instruction.service：completion_latency_cycles, result_latency_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | dispatch_contention.b300.mufu，mechtree.w3.instruction.service.BREV.result_latency，mechtree.w3.instruction.service.DADD.result_latency，mechtree.w3.instruction.service.DFMA.result_latency，mechtree.w3.instruction.service.DMUL.result_latency，mechtree.w3.instruction.service.F2FP.result_latency，mechtree.w3.instruction.service.F2I.result_latency，mechtree.w3.instruction.service.FADD.result_latency，mechtree.w3.instruction.service.FADD2.result_latency，mechtree.w3.instruction.service.FFMA.result_latency，mechtree.w3.instruction.service.FFMA2.result_latency，mechtree.w3.instruction.service.FLO.result_latency，mechtree.w3.instruction.service.FMNMX.result_latency，mechtree.w3.instruction.service.FMNMX3.result_latency，mechtree.w3.instruction.service.FMUL.result_latency，mechtree.w3.instruction.service.FMUL2.result_latency，mechtree.w3.instruction.service.FSEL.result_latency，mechtree.w3.instruction.service.HADD2.result_latency，mechtree.w3.instruction.service.HFMA2.result_latency，mechtree.w3.instruction.service.HMUL2.result_latency，mechtree.w3.instruction.service.I2F.result_latency，mechtree.w3.instruction.service.I2FP.result_latency，mechtree.w3.instruction.service.IADD3.result_latency，mechtree.w3.instruction.service.IMAD.result_latency，mechtree.w3.instruction.service.ISETP.result_latency，mechtree.w3.instruction.service.LEA.result_latency，mechtree.w3.instruction.service.LOP3.result_latency，mechtree.w3.instruction.service.POPC.result_latency，mechtree.w3.instruction.service.PRMT.result_latency，mechtree.w3.instruction.service.SEL.result_latency，mechtree.w3.instruction.service.SHF.result_latency，mechtree.w3.instruction.service.SHFL.BFLY.result_latency，mechtree.w3.instruction.service.SHFL.DOWN.result_latency，mechtree.w3.instruction.service.SHFL.IDX.result_latency，mechtree.w3.instruction.service.SHFL.UP.result_latency，mechtree.w3.instruction.service.UFLO.result_latency，mechtree.w3.instruction.service.UIADD3.result_latency，mechtree.w3.instruction.service.UIMAD.result_latency，mechtree.w3.instruction.service.UISETP.result_latency，mechtree.w3.instruction.service.ULEA.result_latency，mechtree.w3.instruction.service.ULOP3.result_latency，mechtree.w3.instruction.service.UPOPC.result_latency，mechtree.w3.instruction.service.UPRMT.result_latency，mechtree.w3.instruction.service.USEL.result_latency，mechtree.w3.instruction.service.USHF.result_latency，mechtree.w3.instruction.service.VIMNMX.result_latency，mechtree.w3.instruction.service.VIMNMX3.result_latency，mechtree.w3.instruction.sfu.ex2.plan.result_latency，mechtree.w4.mufu_latency，service_latency.b300.mufu_rcp，service_latency.b300.r3s，shared.b300.r2b |
| <a id="v-868fae11d892"></a>instruction.service：issue_interval_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | exec_units.b300.v1，mechtree.w3.instruction.service.BREV.issue_interval，mechtree.w3.instruction.service.F2I.issue_interval，mechtree.w3.instruction.service.FLO.issue_interval，mechtree.w3.instruction.service.I2F.issue_interval，mechtree.w3.instruction.service.MUFU.issue_interval，mechtree.w3.instruction.service.POPC.issue_interval，mechtree.w4.pipe.F2FP，mechtree.w5.scope.interval，mechtree.w5.uniform，mma_sync.b300.v3r1，exec_units.b300.v4 |
| <a id="v-7fd585a2b4f2"></a>instruction.fetch：launch_prefetch_bytes, sharing | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | ifetch.b300.r1 |
| <a id="v-c030a1d55830"></a>instruction.fetch：launch_first_line_cycles；kernel.lifecycle：exit_branch_resolve_cycles, exit_drain_tail_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | kernel_boundary.b300.v1 |
| <a id="v-0b59e840f465"></a>synchronization.mbarrier.release：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w1.mbarrier.release |
| <a id="v-78964b9f242f"></a>blackwell.umma.commit：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w1.tensor.umma.commit.cta_group.1，mechtree.w1.tensor.umma.commit.cta_group.2 |
| <a id="v-38019f725c82"></a>blackwell.clc.query：cycles, enabled | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w2.instruction.clc.query |
| <a id="v-ab13ac04fa26"></a>instruction.service：resource | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w3.instruction.service.xu_binding，mechtree.w4.pipe_scope，mechtree.w7.svc.fence.fence_view_async |
| <a id="v-b7e42c9b7df9"></a>instruction.service：completion_latency_cycles, resource, result_latency_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w4.imad_hi |
| <a id="v-516f73f529e2"></a>instruction.service：issue_interval_cycles, resource | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w4.pipe.FADD，mechtree.w4.pipe.FFMA，mechtree.w4.pipe.FMNMX，mechtree.w4.pipe.FMUL，mechtree.w4.pipe.I2FP，mechtree.w4.pipe.IADD3，mechtree.w4.pipe.IMAD，mechtree.w4.pipe.LOP3，mechtree.w4.pipe.PRMT，mechtree.w4.pipe.SHF，mechtree.w4.pipe.VIMNMX，mechtree.w7.svc.fence.membar_cta，mechtree.w7.svc.fence.membar_gpu |
| <a id="v-1678f12d389a"></a>instruction.service：issue_group_resource, issue_interval_cycles, resource | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w4.pipe.FADD2，mechtree.w4.pipe.FFMA2，mechtree.w4.pipe.FMUL2 |
| <a id="v-b303561dc901"></a>instruction.service：issue_group_resource, resource | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w4.pipe.HFMA2 |
| <a id="v-e1ba0cedac14"></a>instruction.service：completion_latency_cycles, issue_interval_cycles, result_latency_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.w5.alu4，mechtree.w6.fp16，mma_sync.b300.r6，service_latency.b300.r3q，service_latency.b300.v3r4 |
| <a id="v-2e07f69bfc00"></a>instruction.service：completion_latency_cycles, issue_interval_cycles, result_latency_cycles, return_chain, return_interval_cycles, warp_inflight_group | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mio_basic.b300.v1 |
| <a id="v-145a7e494c66"></a>instruction.service：sm_service_interval_cycles, warp_inflight_group | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mio_basic.b300.v2 |
| <a id="v-04bc2b68c545"></a>synchronization.mbarrier.trywait_timeout：origin_hold_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：protocol 配套 protocol.json and its addendum | poll_origin_basic.b300.v1 |
| <a id="v-f2a4759af832"></a>control.branch：fallthrough_hold_cycles, resolve_cycles；synchronization.cta.release：defer_stop_distance_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：protocol 配套 protocol.json; readings 作者的运行产物 | placement.b300.v1 |
| <a id="v-965d1a5a2918"></a>instruction.service：completion_latency_cycles, result_latency_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：model 作者的运行产物 | service_latency.b300.v5r2.match |
| <a id="v-9e7c2594ca37"></a>instruction.service：completion_latency_cycles, issue_interval_cycles, result_latency_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：model 作者的运行产物; divisor corrected per protocol-v6 addendum 2026-11-06 | service_latency.b300.v6r10b1 |
| <a id="v-fb21c161c7d9"></a>instruction.service：issue_group_resource | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：model 作者的运行产物; protocol 配套 protocol.json v1 | shfl_scope.b300.r3 |
| <a id="v-e103631705e6"></a>control.nanosleep：cycles；synchronization.mbarrier.release：service_interval_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | sync_basic.b300.v2 |
| <a id="v-84f414d7e937"></a>register_file.operand_read：enabled, queue_entries, read_latency_cycles, reads_per_cycle | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | operand_basic.b300.v1 |
| <a id="v-5c0506a2cbfa"></a>instruction.service：issue_interval_cycles, pair_destination_stage_micro_ops, stage_micro_ops；register_file.operand_read：collector | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：addendum 1；addendum 1 | read_stage_queue.b300.v2 |
| <a id="v-4f76a9b66e32"></a>instruction.service：stage_admit_count, stage_residence_cycles, stage_slot_direct_cycles, stage_slot_parked_cycles, stage_slot_resource | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：addendum 1 | read_stage_queue.b300.v3 |
| <a id="v-e043ac0422ff"></a>synchronization.cta.release：cycles, service_interval_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | cta_barrier_release.b300.v1 |
| <a id="v-659aff693f83"></a>instruction.warp_queue：enabled, has_chain_turn, is_global_entry, queue_depth_count, read_after_release_cycles, release_interval_cycles, result_after_release_cycles, sm_depth_count, sm_start_interval_cycles, start_interval_ratio, start_latency_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mio_tma_queue.b300.v1 |
| <a id="v-8f5a493da890"></a>control.branch：control_envelope, fallthrough_hold_cycles, fallthrough_resolve_cycles, resolve_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | control_indirect.b300.v1 |
| <a id="v-dae4741bbf17"></a>instruction.fetch：gcc_cycles_per_line, launch_stream_cycles_per_line | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：derive-b300.txt, protocol 配套 protocol.json | ifetch_gpc.b300.v1 |
| <a id="v-c88f52a846a4"></a>kernel.lifecycle：entry_fragment_wait_cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：wait-derive-v1.txt / wait-derive-v2.txt, protocol 配套 protocol.json | wait_attribution.b300.v1 |

## 模型结构约定

[固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json)

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID |
| --- | --- | --- |
| <a id="v-b4b38f92146d"></a>control.branch：control_envelope, fallthrough_hold_cycles, fallthrough_resolve_cycles, resolve_cycles | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | control_branch.structural.not_taken_fallthrough，control_branch.structural.predicated_off |
| <a id="v-d0a3392828dd"></a>instruction.fetch：prefetch_depth_lines | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | ifetch.prefetch_depth.engine_default |
| <a id="v-f046ef892de0"></a>launch.dispatch：enabled | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | mechtree.dispatch.enabled |
| <a id="v-83238696eed7"></a>instruction.fetch：enabled | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | mechtree.ifetch.enabled |
| <a id="v-5446b46ecbb4"></a>instruction.fetch：line_bytes | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | mechtree.ifetch.structural |
| <a id="v-f47acde062e4"></a>instruction.service：resource | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | mechtree.w5.match.resource，mechtree.w5.uniform.resource，structural.class_resource |
| <a id="v-15913d97509b"></a>instruction.service：completion_latency_cycles, issue_group_resource, issue_interval_cycles, max_inflight, queue_class, result_latency_cycles | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | structural.pmtrig.no_result，structural.service_owner |
| <a id="v-657e1002ed40"></a>instruction.service：issue_group_resource, max_inflight, resource | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | structural.predicated_off |
| <a id="v-14f953916127"></a>instruction.service：issue_group_resource, issue_interval_cycles, max_inflight, queue_class | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | structural.v10.instruction_service |
| <a id="v-a113d5e5835e"></a>instruction.service：completion_latency_cycles, result_latency_cycles | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | structural.v10.predicated_noop.retirement，structural.v10.tmem_result_row |
| <a id="v-5173a8ef1c90"></a>instruction.service：queue_class | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | structural.v10.single_copy_admission_equivalence |

## 占位值

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID | 出处 |
| --- | --- | --- | --- |
| <a id="v-e92f49cf104d"></a>instruction.service：completion_latency_cycles, issue_interval_cycles, result_latency_cycles | 当前字段只填占位，使用模拟输出时须把这一分支单独标示。 | placeholder.p0 | [固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json) |
| <a id="v-9d4fc92ad309"></a>instruction.service：issue_interval_cycles, result_latency_cycles | 当前字段只填占位，使用模拟输出时须把这一分支单独标示。 | service_latency.b300.v5r2.unrealised | [固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json) |

## 模型引用了未登记的来源

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID | 出处 |
| --- | --- | --- | --- |
| <a id="v-2fc3b16cbc6a"></a>control.nanosleep：enabled | 固定 sources.json 未找到这个 ID；模型点可回文件核数，来源身份仍缺。 | structural.nanosleep_requested | [固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json) |
