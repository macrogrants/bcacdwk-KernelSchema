# E20103 指令服务、结果可用与完成模型

指令服务模型为 DADD 给出约 18.99386 的发射间隔、64 cycles 结果可用和 64 cycles 完成。CREDUX/REDUX 在同一模型的 0/1/1 是占位字段，解释具体归约应查依赖与独立发射实测。

**同一 SASS 拼写和谓词状态怎样选发射组与三个周期字段？**

<a id="field-status"></a>

## 字段等级与未测项

发布模型中共有 409 个 tensor completion 格采用未测结构回退值（其中 1 项即上述争议 `CYCLE-K96` 格，排重后仍为 409），另有 89 个各类 placeholder；表内按模型实际内容和来源状态记录，硬件性能列留空。结构保底、真正测得的零与模型默认值必须分属独立类别。

`control.nanosleep` 中有一个字段指向 `structural.nanosleep_requested`，但固定发布版未含该键；此处仅陈述该字段的结构位置，因缺登记与原始材料，不为其指定实测作者或方法。

| 模型分支与量 | 证据能支持的判断 |
| --- | --- |
| instruction.service：completion_latency_cycles, result_latency_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| instruction.service：issue_interval_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| instruction.service：issue_group_resource, resource | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| instruction.service：completion_latency_cycles, issue_interval_cycles, result_latency_cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| instruction.service：stage_admit_count, stage_residence_cycles, stage_slot_direct_cycles, stage_slot_parked_cycles, stage_slot_resource | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| instruction.service：completion_latency_cycles, result_latency_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：issue_interval_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：resource | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：completion_latency_cycles, resource, result_latency_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：issue_interval_cycles, resource | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：issue_group_resource, issue_interval_cycles, resource | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：issue_group_resource, resource | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：completion_latency_cycles, issue_interval_cycles, result_latency_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：completion_latency_cycles, issue_interval_cycles, result_latency_cycles, return_chain, return_interval_cycles, warp_inflight_group | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：sm_service_interval_cycles, warp_inflight_group | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：issue_group_resource | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：issue_interval_cycles, pair_destination_stage_micro_ops, stage_micro_ops，register_file.operand_read：collector | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| instruction.service：stage_admit_count, stage_residence_cycles, stage_slot_direct_cycles, stage_slot_parked_cycles, stage_slot_resource | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |

**发布模型的守卫、字段与适用范围**

| 模型字段 | 字段性质 |
| --- | --- |
| instruction.service：resource | 模型结构约定 |
| instruction.service：completion_latency_cycles, issue_group_resource, issue_interval_cycles, max_inflight, queue_class, result_latency_cycles | 模型结构约定 |
| instruction.service：issue_group_resource, max_inflight, resource | 模型结构约定 |
| instruction.service：issue_group_resource, issue_interval_cycles, max_inflight, queue_class | 模型结构约定 |
| instruction.service：completion_latency_cycles, result_latency_cycles | 模型结构约定 |
| instruction.service：queue_class | 模型结构约定 |

| 模型分支与量 | 证据能支持的判断 |
| --- | --- |
| instruction.service：completion_latency_cycles, issue_interval_cycles, result_latency_cycles | 当前字段只填占位，使用模拟输出时须把这一分支单独标示。 |
| instruction.service：issue_interval_cycles, result_latency_cycles | 当前字段只填占位，使用模拟输出时须把这一分支单独标示。 |
| instruction.service：completion_latency_cycles, issue_interval_cycles, result_latency_cycles，storage.shared.fence：cycles, enabled, service_interval_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |

<a id="constant-load-service"></a>

## LDC 与 LDCU 的模型 issue 和 return 各取哪个字段？

两者在谓词开启（predicated_on=1）时共用 LSU/SMSP。发布模型的 `issue_interval_cycles / result_latency_cycles / completion_latency_cycles` 对这两行均按 0/1/1 的结构约定填写。返回服务另设 `return_interval_cycles=2` cycles、`warp_inflight_group=4`；`return_chain` 在 LDC 为 2、LDCU 为 4。只有 LDC 行还列 `sm_service_interval_cycles=2`。工作集、广播或逐 lane 不同地址的查表要用[各组实测 cyc/load](../memory/E20039-constant-cache-broadcast-and-divergent-addresses.md#constant-cache-conditions)。

<a id="service-result-completion"></a>

## 谓词开启时的发射、结果与完成周期

先在谓词状态与 SASS 操作相同的分支上读 issue_interval_cycles，再用 result_latency_cycles 判断有依赖的后继何时可读，用 completion_latency_cycles 核完成窗。 模型所需的端口、排队及微操作另列。 结构约定和占位零不能作为设备时延。

除标出“谓词关”的行，其余操作均在谓词开时选择。 发射、结果、完成三列均以 cycles 计，— 表示该分支未给此字段。 每行源链接指向对应操作的模型分支，含守卫与逐字段来源。

**发布模型的守卫、字段与适用范围**

| 谓词、SASS 操作和分支条件 | 发射间隔 | 结果可用 | 完成 | 路由与在途资源 | 字段性质 |
| --- | --- | --- | --- | --- | --- |
| ATOM、ATOMG、RED、REDG | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="atomic_sm" | 结构约定：完成、发射组、发射、在途上限、队列、结果、资源 |
| BMMA、BMMA.SPARSE | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="matrix_smsp" | 占位：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| BMSK | 2.0011160714285716 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| BREV、F2I、FLO、I2F | 8.015066964285714 | 18 | 18 | 发射组="none"，在途上限=0，队列=0，资源="xu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| BSYNC | 0 | 13.0 | 13.0 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 发布模型值：完成、结果，结构约定：发射组、发射、在途上限、队列、资源 |
| CREDUX、FCHK、REDUX | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="xu_smsp" | 占位：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| CS2R、CS2R.ZERO、IABS、IADD、P2R、PLOP3、R2P、USGXT、VHMNMX | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 占位：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| CS2R.CLOCK、VOTE | 2.0 | 2 | 2 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| CS2R.GLOBALTIMER | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 占位：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| DADD | 18.993861607142858 | 64 | 64 | 发射组="none"，在途上限=0，队列=0，资源="fp64_sm" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| DFMA | 15.994419642857144 | 64 | 64 | 发射组="none"，在途上限=0，队列=0，资源="fp64_sm" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| DMMA | 143.00927734375 | 583.5217391304348 | 583.5217391304348 | 发射组="none"，在途上限=0，队列=0，资源="fp64_sm" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| DMUL | 18.994 | 64 | 64 | 发射组="none"，在途上限=0，队列=0，资源="fp64_sm" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| DSETP | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="fp64_sm" | 占位：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| ELECT、SHFL | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="shfl_smsp" | 占位：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| F2F | 67.35 | 63.996 | 63.996 | 发射组="none"，在途上限=0，队列=0，资源="xu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| F2FP | 2.001325334821429 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| FADD | 1.0030691964285716 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| FADD2 | 1.985909598214286 | 4 | 4 | 发射组="fmaheavy_smsp"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、结果、发射，configuration/classification：发射组、资源，结构约定：在途上限、队列 |
| FENCE、MEMBAR、MEMBAR.SC.SYS、tmem_load_stat | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 占位：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| FENCE.VIEW.ASYNC.G | 1.061 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="fence_view_async_sm" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| FENCE.VIEW.ASYNC.S | 0.0 | 22.0 | 22.0 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| FFMA | 1.0068359375 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| FFMA2 | 1.9869559151785716 | 4 | 4 | 发射组="fmaheavy_smsp"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、结果、发射，configuration/classification：发射组、资源，结构约定：在途上限、队列 |
| FHADD | 1.0 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| FHFMA | 1.0017787388392858 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| FMNMX | 2.001569475446429 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| FMNMX3 | 1.9270368303571435 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| FMUL | 1.0089285714285716 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| FMUL2 | 1.9869559151785716 | 4 | 4 | 发射组="fmaheavy_smsp"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、结果、发射，configuration/classification：发射组、资源，结构约定：在途上限、队列 |
| FRND | 8.01255580357143 | 18 | 18 | 发射组="none"，在途上限=0，队列=0，资源="xu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| FSEL | 1.9772600446428577 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| FSETP | 2.014718191964286 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| HADD2 | 0.5 | 4 | 4 | 发射组="fmaheavy_smsp"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、结果、发射，configuration/classification：发射组、资源，结构约定：在途上限、队列 |
| HADD2.F32 | 1.97412109375 | 5 | 5 | 发射组="fmaheavy_smsp"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、发射、结果，configuration/classification：发射组、资源，结构约定：在途上限、队列 |
| HFMA2 | 2.0224609375000004 | 4.0 | 4.0 | 发射组="fmaheavy_smsp"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、结果、发射，configuration/classification：发射组、资源，结构约定：在途上限、队列 |
| HMMA | 8.0 | 20.0 | 20.0 | 发射组="none"，在途上限=0，队列=0，资源="matrix_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| HMMA.SPARSE | 228.29017857142856 | 217.0 | 217.0 | 发射组="none"，在途上限=0，队列=0，资源="matrix_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| HMNMX2 | 0.19 | 2.0 | 2.0 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| HMUL2 | 0.5 | 4 | 4 | 发射组="fmaheavy_smsp"，在途上限=0，队列=0，资源="fma_smsp" | 发布模型值：完成、结果、发射，configuration/classification：发射组、资源，结构约定：在途上限、队列 |
| HSETP2 | 1.25 | 10.0 | 10.0 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| I2FP | 1.9933035714285718 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| IADD3、VIMNMX | 1.9972098214285716 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| IDP | 1.9942103794642863 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="fmaheavy_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| IMAD | 1.9974888392857146 | 4 | 4 | 发射组="none"，在途上限=0，pair_destination_stage_micro_ops=2，队列=0，资源="fmaheavy_smsp" | 发布模型值：完成、结果、发射、pair_destination_stage_micro_ops，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| IMAD.HI | 1.9974888392857146 | 9 | 9 | 发射组="none"，在途上限=0，队列=0，资源="fmaheavy_smsp"，stage_micro_ops=2 | 发布模型值：完成、结果、发射、stage_micro_ops，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| IMMA | 63.55357142857143 | 74.0 | 74.0 | 发射组="none"，在途上限=0，队列=0，资源="matrix_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| IMMA.SPARSE | 352.10937500000006 | 309.4260869565217 | 309.4260869565217 | 发射组="none"，在途上限=0，队列=0，资源="matrix_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| ISETP | 1.9944893973214286 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| LDC | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="lsu_smsp"，return_chain=2，return_interval_cycles=2.0 cycles，sm_service_interval_cycles=2.0 cycles，warp_inflight_group=4 | 结构约定：完成、发射组、发射、在途上限、队列、结果、资源，发布模型值：return_chain、return_interval_cycles、sm_service_interval_cycles、warp_inflight_group |
| LDCU | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="lsu_smsp"，return_chain=4，return_interval_cycles=2.0 cycles，warp_inflight_group=4 | 结构约定：完成、发射组、发射、在途上限、队列、结果、资源，发布模型值：return_chain、return_interval_cycles、warp_inflight_group |
| LDS | 0 | 21.9904 | 21.9904 | 发射组="none"，在途上限=0，队列=0，资源="lsu_smsp"，return_chain=1，return_interval_cycles=2.0 cycles，sm_service_interval_cycles=1.0 cycles | 发布模型值：完成、结果、return_chain、return_interval_cycles、sm_service_interval_cycles，结构约定：发射组、在途上限、队列、发射、资源 |
| LDSM | 0 | 27.9019 | 27.9019 | 发射组="none"，在途上限=0，队列=0，资源="lsu_smsp" | 发布模型值：完成、结果，结构约定：发射组、发射、在途上限、队列、资源 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=x1]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=x2]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=x4]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=x8]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=x16]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=x32]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=x64]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp256bit, axis=tmem_repeat，operator=eq，value=x1]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp256bit, axis=tmem_repeat，operator=eq，value=x2]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp256bit, axis=tmem_repeat，operator=eq，value=x4]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp256bit, axis=tmem_repeat，operator=eq，value=x8]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp256bit, axis=tmem_repeat，operator=eq，value=x16]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp32bit, axis=tmem_repeat，operator=eq，value=x1]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp32bit, axis=tmem_repeat，operator=eq，value=x2]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp32bit, axis=tmem_repeat，operator=eq，value=x4]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp32bit, axis=tmem_repeat，operator=eq，value=x8]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp32bit, axis=tmem_repeat，operator=eq，value=x16]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp32bit, axis=tmem_repeat，operator=eq，value=x32]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=16dp32bit, axis=tmem_repeat，operator=eq，value=x64]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LDTM、STTM，[axis=tmem_shape，operator=eq，value=x128]，instruction | 0 | 1 | 1 | 发射组="none"，在途上限=1，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、队列、资源，发布模型值：发射 |
| LEA | 2.0 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| LOP3、PRMT、SHF | 1.9994419642857144 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| MATCH，不同值数=1-1 | 1.0 | 27.9201 | 27.9201 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=10-10 | 2.5149 | 126.8985 | 126.8985 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=11-11 | 2.7316 | 137.8961 | 137.8961 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=12-12 | 2.9484 | 148.8937 | 148.8937 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=13-13 | 3.1651 | 159.8913 | 159.8913 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=14-14 | 3.3818 | 170.8889 | 170.8889 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=15-15 | 3.5985 | 181.8865 | 181.8865 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=16-16 | 3.8152 | 192.8841 | 192.8841 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=17-17 | 3.8152 | 203.8817 | 203.8817 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=18-18 | 3.8152 | 214.8793 | 214.8793 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=19-19 | 3.8152 | 225.8769 | 225.8769 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=2-2 | 1.0 | 38.9177 | 38.9177 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=20-20 | 3.8152 | 236.8745 | 236.8745 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=21-21 | 3.8152 | 247.8721 | 247.8721 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=22-22 | 3.8152 | 258.8697 | 258.8697 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=23-23 | 3.8152 | 269.8673 | 269.8673 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=24-24 | 3.8152 | 280.8649 | 280.8649 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=25-25 | 3.8152 | 291.8625 | 291.8625 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=26-26 | 3.8152 | 302.8601 | 302.8601 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=27-27 | 3.8152 | 313.8577 | 313.8577 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=28-28 | 3.8152 | 324.8553 | 324.8553 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=29-29 | 3.8152 | 335.8529 | 335.8529 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=3-3 | 1.1252 | 49.9153 | 49.9153 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=30-30 | 3.8152 | 346.8505 | 346.8505 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=31-31 | 3.8152 | 357.8481 | 357.8481 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=32-32 | 3.8152 | 368.8457 | 368.8457 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=4-4 | 1.2504 | 60.9129 | 60.9129 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=5-5 | 1.4582 | 71.9105 | 71.9105 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=6-6 | 1.666 | 82.9081 | 82.9081 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=7-7 | 1.8737 | 93.9057 | 93.9057 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=8-8 | 2.0815 | 104.9033 | 104.9033 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MATCH，不同值数=9-9 | 2.2982 | 115.9009 | 115.9009 | 发射组="none"，在途上限=0，队列=0，资源="match_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MEMBAR.ALL.CTA | 3.662946428571429 | 8.0 | 8.0 | 发射组="none"，在途上限=0，队列=0，资源="membar_cta_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| MEMBAR.ALL.GPU、MEMBAR.SC.GPU | 0 | 268.866 | 268.866 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| MEMBAR.ALL.SYS | 0 | 3394.699 | 3394.699 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| MEMBAR.SC.CTA | 3.662946428571429 | 8.0 | 8.0 | 发射组="none"，在途上限=0，队列=0，资源="membar_cta_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| MOV | 2.0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 占位：完成、结果，结构约定：发射组、在途上限、队列、资源，发布模型值：发射 |
| MUFU | 7.996093750000002 | 18.38 | 18.38 | 发射组="none"，在途上限=0，队列=0，资源="xu_smsp"，stage_admit_count=3，stage_slot_direct_cycles=2 cycles，stage_slot_parked_cycles=2 cycles，stage_slot_资源="fma_smsp"，stage_residence_cycles=6 cycles | 发布模型值：完成、结果、发射、stage_admit_count、stage_residence_cycles、stage_slot_direct_cycles、stage_slot_parked_cycles、stage_slot_resource，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| MUFU.EX2 | 3.9695870535714297 | 14 | 14 | 发射组="none"，在途上限=0，队列=0，资源="xu_smsp"，stage_admit_count=3，stage_slot_direct_cycles=2 cycles，stage_slot_parked_cycles=2 cycles，stage_slot_资源="fma_smsp"，stage_residence_cycles=6 cycles | 发布模型值：完成、结果、发射、stage_admit_count、stage_residence_cycles、stage_slot_direct_cycles、stage_slot_parked_cycles、stage_slot_resource，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| MUFU.LG2、MUFU.RSQ、MUFU.TANH | 7.996093750000002 | 17.95 | 17.95 | 发射组="none"，在途上限=0，队列=0，资源="xu_smsp"，stage_admit_count=3，stage_slot_direct_cycles=2 cycles，stage_slot_parked_cycles=2 cycles，stage_slot_资源="fma_smsp"，stage_residence_cycles=6 cycles | 发布模型值：完成、结果、stage_admit_count、stage_residence_cycles、stage_slot_direct_cycles、stage_slot_parked_cycles、stage_slot_resource，结构约定：发射组、发射、在途上限、队列，configuration/classification：资源 |
| PMTRIG | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、发射组、发射、在途上限、队列、结果、资源 |
| POPC | 8.020647321428573 | 18 | 18 | 发射组="none"，在途上限=0，队列=0，资源="xu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| R2UR、UP2UR、UPLOP3、UVIRTCOUNT、VOTEU | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="uniform_smsp" | 占位：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| S2R | 0 | 23 | 23 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp"，return_chain=1，return_interval_cycles=2.0 cycles，sm_service_interval_cycles=2.0 cycles | 发布模型值：完成、结果、发射、return_chain、return_interval_cycles、sm_service_interval_cycles，结构约定：发射组、在途上限、队列、资源 |
| S2UR | 0 | 35 | 35 | 发射组="none"，在途上限=0，队列=0，资源="uniform_smsp"，return_chain=3，return_interval_cycles=2.0 cycles，sm_service_interval_cycles=2.0 cycles，warp_inflight_group=4 | 发布模型值：完成、结果、发射、return_chain、return_interval_cycles、sm_service_interval_cycles、warp_inflight_group，结构约定：发射组、在途上限、队列、资源 |
| SEL | 1.9967912946428574 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| SGXT | 1.9999302455357146 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| SHFL.BFLY | 0 | 24.0 | 24.0 | 发射组="none"，在途上限=0，队列=0，资源="shfl_smsp"，return_chain=1，return_interval_cycles=2.0 cycles，sm_service_interval_cycles=1.0 cycles | 发布模型值：完成、结果、发射、return_chain、return_interval_cycles、sm_service_interval_cycles，configuration/classification：发射组，结构约定：在途上限、队列、资源 |
| SHFL.DOWN | 3.9854910714285716 | 24.0 | 24.0 | 发射组="none"，在途上限=0，队列=0，资源="shfl_smsp" | 发布模型值：完成、结果、发射，configuration/classification：发射组，结构约定：在途上限、队列、资源 |
| SHFL.IDX | 0 | 26.005434782608695 | 26.005434782608695 | 发射组="none"，在途上限=0，队列=0，资源="shfl_smsp"，return_chain=1，return_interval_cycles=4.0 cycles | 发布模型值：完成、结果、发射、return_chain、return_interval_cycles，configuration/classification：发射组，结构约定：在途上限、队列、资源 |
| SHFL.UP | 3.9903041294642865 | 24.0 | 24.0 | 发射组="none"，在途上限=0，队列=0，资源="shfl_smsp" | 发布模型值：完成、结果、发射，configuration/classification：发射组，结构约定：在途上限、队列、资源 |
| SYNCS.ARRIVE.STATE | 0 | 28.0 | 28.0 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 发布模型值：完成、结果，结构约定：发射组、发射、在途上限、队列、资源 |
| SYNCS.ARRIVE.STATE.COUNT | 0 | 32.0 | 32.0 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 发布模型值：完成、结果，结构约定：发射组、发射、在途上限、队列、资源 |
| SYNCS.PHASECHK | 0 | 37.92 | 37.92 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 发布模型值：完成、结果，结构约定：发射组、发射、在途上限、队列、资源 |
| UFLO | 2.0 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="uniform_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| UIADD3、UIMAD、UPRMT、USHF | 2.0 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="uniform_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| UISETP | 2.0 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="uniform_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| ULEA | 2.0 | 4 | 4 | 发射组="none"，在途上限=0，队列=0，资源="uniform_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| ULOP3 | 2.0 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="uniform_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| UMOV | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 占位：完成、结果，结构约定：发射组、在途上限、队列、资源，发布模型值：发射 |
| UPOPC | 2.0 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="uniform_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| USEL | 2.0 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="uniform_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列、资源 |
| VIADD | 2.0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="fmaheavy_smsp" | 占位：完成、结果，结构约定：发射组、在途上限、队列、资源，发布模型值：发射 |
| VIADDMNMX | 1.9984305245535714 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、发射、结果，结构约定：发射组、在途上限、队列、资源 |
| VIMNMX3 | 1.997349330357143 | 4.0 | 4.0 | 发射组="none"，在途上限=0，队列=0，资源="alu_smsp" | 发布模型值：完成、结果、发射，结构约定：发射组、在途上限、队列，configuration/classification：资源 |
| YIELD | 0 | 49.61 | 49.61 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 发布模型值：完成、结果，结构约定：发射组、发射、在途上限、队列、资源 |

<a id="predicate-disabled"></a>

## 谓词关闭时的默认分支

**发布模型的守卫、字段与适用范围**

| 谓词、SASS 操作和分支条件 | 发射间隔 | 结果可用 | 完成 | 路由与在途资源 | 字段性质 |
| --- | --- | --- | --- | --- | --- |
| 谓词关 | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、结果、发射组、在途上限、资源、队列，占位：发射 |

<a id="memory-and-control"></a>

## 访存与控制类指令的结构路由

**发布模型的守卫、字段与适用范围**

| 谓词、SASS 操作和分支条件 | 发射间隔 | 结果可用 | 完成 | 路由与在途资源 | 字段性质 |
| --- | --- | --- | --- | --- | --- |
| ACQBULK、ARRIVES、BAR、BRA、BREAK、BRX、BRXU、BSSY、CALL、CCTL.IVALL、CGAERRBAR、DEPBAR、DEPBAR.FIFO、ENDCOLLECTIVE、ERRBAR、EXIT、HGMMA、LDGDEPBAR、LEPC、MBAR、NANOSLEEP、NOP、PREEXIT、QGMMA、RET、RPCMOV、SYNCS、UCGABAR、UCGABAR_ARV、UCGABAR_WAIT、UGETNEXTWORKID、USETMAXREG、UTCATOMSWS、UTCBAR、UTCCP、UTCHMMA、UTCOMMA、UTCQMMA、WARPGROUP、WARPSYNC、WGMMA | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="issue_frontend_smsp" | 结构约定：完成、发射组、发射、在途上限、队列、结果、资源 |
| ATOMS、CCTL、LD、LDG、LDL、REDS、ST、STG、STL、STS、STSM、ULDC | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="lsu_smsp" | 结构约定：完成、发射组、发射、在途上限、队列、结果、资源 |
| LDGSTS、STAS | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="async_copy_sm" | 结构约定：完成、发射组、发射、在途上限、队列、结果、资源 |
| UBLKCP、UBLKRED、UTMACCTL、UTMACMDFLUSH、UTMALDG、UTMAPF、UTMAREDG、UTMASTG | 0 | 1 | 1 | 发射组="none"，在途上限=0，队列=0，资源="tma_sm" | 结构约定：完成、发射组、发射、在途上限、队列、结果、资源 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [核对 B300 实测 CREDUX 的依赖和独立发射](../arithmetic/E20001-warp-reduction-latency-and-throughput.md#credux-max-f32)
