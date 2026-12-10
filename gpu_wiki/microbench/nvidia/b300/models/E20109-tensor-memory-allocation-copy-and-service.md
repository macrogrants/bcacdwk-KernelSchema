# E20109 TMEM 分配与数据服务模型

TMEM 的活列预算、分配、读取、写入与复制分别计费。先检查形态、repeat 宽度、数据服务和 drain/commit 所在窗口，再查 guard；结构性的路由和占位有别于逐点校准。

**TMEM 的存活列、加载、复制和存储在何种守卫下计费？**

<a id="field-status"></a>

## 字段等级与未测项

| 模型分支与量 | 证据能支持的判断 |
| --- | --- |
| blackwell.tmem.alloc：cycles, enabled | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |
| blackwell.tmem.load：cycles, enabled, pipe_service_cycles，blackwell.tmem.store：cycles, enabled, pipe_service_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| blackwell.tmem.load：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| blackwell.tmem.store：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| blackwell.tmem.load_stat：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| blackwell.tmem.load：pipe_service_cycles，blackwell.tmem.store：pipe_service_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| blackwell.tmem.columns_live：columns_live | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| blackwell.tmem.load：pipe_service_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| blackwell.tmem.load：cycles, enabled, pipe_service_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| blackwell.tmem.copy：cycles, enabled | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| blackwell.tmem.columns_live：empty_fence_cycles, sttm_read_barrier_lead_cycles, tcgen05_l1_depth, tcgen05_l1_drain_commit_cycles, tcgen05_l1_drain_copy_cycles, tcgen05_l1_drain_mma_cycles, tcgen05_l2_depth，blackwell.tmem.load：pipe_service_cycles，instruction.service：issue_interval_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 条件：57/57 个工况, capture/reference-a/reference-b/replay |
| blackwell.tmem.columns_live：tcgen05_mma_l2_release_cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 条件：20/20 个工况, capture/reference-a/reference-b/replay |
| blackwell.tmem.columns_live：tcgen05_l1_drain_block_scaled_pair_cycles, tcgen05_l1_drain_commit_pair_cycles, tcgen05_l1_drain_mma_pair_cycles, tcgen05_l1_latency_copy_cycles, tcgen05_l1_latency_cycles, tcgen05_pair_queue_depth, tcgen05_pair_release_copy_cycles, tcgen05_pair_release_mma_cycles, tcgen05_pair_release_mma_operand_read_ratio, tcgen05_pair_staging_depth | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 条件：24/24 个工况, capture/reference-a/reference-b/replay |

先找要核的模型字段，再看作者如何为它取证。 同一来源可以支撑多个模型字段，多个登记也可以共同支撑一条曲线。 这里只记录字段级联系，对应原始样本未发布时，各形状的值按该版模型配置解释。

证据能支持的判断：这些字段供模拟器决定路由、开关或模型回退，不能把结构值解释为设备测得的周期。

<a id="blackwell-tmem-alloc"></a>

## blackwell.tmem.alloc

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| root | cta | cycles = 114.0 cycles | 发布模型值，来源按字段登记 |
| root | cta | enabled = 1 | configuration/classification |

<a id="blackwell-tmem-columns-live"></a>

## blackwell.tmem.columns.live

守卫和坐标：sm。

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 模型字段与值 | 字段性质 |
| --- | --- | --- |
| root | columns_live = 512 | 发布模型值，来源按字段登记 |
| root | empty_fence_cycles = 11.0 cycles | 发布模型值，来源按字段登记 |
| root | sttm_read_barrier_lead_cycles = 3.0 cycles | 发布模型值，来源按字段登记 |
| root | tcgen05_l1_depth = 4 | 发布模型值，来源按字段登记 |
| root | tcgen05_l2_depth = 2 | 发布模型值，来源按字段登记 |
| root | tcgen05_l1_latency_cycles = 13.0 cycles | 发布模型值，来源按字段登记 |
| root | tcgen05_l1_drain_mma_cycles = 6.0 cycles | 发布模型值，来源按字段登记 |
| root | tcgen05_l1_drain_copy_cycles = 4.0 cycles | 发布模型值，来源按字段登记 |
| root | tcgen05_l1_drain_commit_cycles = 6.0 cycles | 发布模型值，来源按字段登记 |
| root | tcgen05_mma_l2_release_cycles = 36.0 cycles | 发布模型值，来源按字段登记 |
| root | tcgen05_l1_latency_copy_cycles = 11.0 cycles | 发布模型值，来源按字段登记 |
| root | tcgen05_l1_drain_mma_pair_cycles = 7.0 cycles | 发布模型值，来源按字段登记 |
| root | tcgen05_l1_drain_block_scaled_pair_cycles = 8.0 cycles | 发布模型值，来源按字段登记 |
| root | tcgen05_l1_drain_commit_pair_cycles = 5.0 cycles | 发布模型值，来源按字段登记 |
| root | tcgen05_pair_queue_depth = 15 | 发布模型值，来源按字段登记 |
| root | tcgen05_pair_staging_depth = 2 | 发布模型值，来源按字段登记 |
| root | tcgen05_pair_release_mma_cycles = 86.0 cycles | 发布模型值，来源按字段登记 |
| root | tcgen05_pair_release_mma_operand_read_ratio = 0.75 | 发布模型值，来源按字段登记 |
| root | tcgen05_pair_release_copy_cycles = 40.0 cycles | 发布模型值，来源按字段登记 |

<a id="blackwell-tmem-copy"></a>

## blackwell.tmem.copy

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| root | cta_group=1 · tmem_shape=copy_default | cycles = 64.01543598790323 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=1 · tmem_shape=4dp256bit | cycles = 4.33863289125504 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=1 · tmem_shape=128dp128bit | cycles = 32.30434097782258 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=1 · tmem_shape=2x64dp128bit_lw02_lw13 | cycles = 16.225177067582326 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=1 · tmem_shape=4x32dp128bit | cycles = 8.372779309368337 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=1 | enabled = 1 | configuration/classification |
| root | cta_group=2 · tmem_shape=copy_default | cycles = 63.48742478893649 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=2 · tmem_shape=4dp256bit | cycles = 4.41934827578965 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=2 · tmem_shape=128dp128bit | cycles = 31.71375430527554 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=2 · tmem_shape=2x64dp128bit_lw02_lw13 | cycles = 16.069841282342068 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=2 · tmem_shape=4x32dp128bit | cycles = 8.259262074116027 cycles | 发布模型值，来源按字段登记 |
| root | cta_group=2 | enabled = 1 | configuration/classification |

<a id="blackwell-tmem-load"></a>

## blackwell.tmem.load

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| root | tmem_shape=x1 | cycles = 11.440653873489694 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x1 | enabled = 1 | configuration/classification |
| root | tmem_shape=x1 | pipe_service_cycles = 1.9043478260869566 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x2 | cycles = 11.578535891968729 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x2 | enabled = 1 | configuration/classification |
| root | tmem_shape=x2 | pipe_service_cycles = 1.9043478260869566 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x4 | cycles = 12.45273631840796 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x4 | enabled = 1 | configuration/classification |
| root | tmem_shape=x4 | pipe_service_cycles = 2.4434782608695653 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x8 | cycles = 14.377398720682303 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x8 | enabled = 1 | configuration/classification |
| root | tmem_shape=x8 | pipe_service_cycles = 4.443478260869565 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x16 | cycles = 18.250888415067518 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x16 | enabled = 1 | configuration/classification |
| root | tmem_shape=x16 | pipe_service_cycles = 8.357142857142858 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x32 | cycles = 26.994314143567873 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x32 | enabled = 1 | configuration/classification |
| root | tmem_shape=x32 | pipe_service_cycles = 16.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x64 | cycles = 43.72850035536603 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x64 | enabled = 1 | configuration/classification |
| root | tmem_shape=x64 | pipe_service_cycles = 32.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit，tmem_repeat=x1 | cycles = 18.108742004264393 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit，tmem_repeat=x1 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp256bit，tmem_repeat=x1 | pipe_service_cycles = 8.147826086956522 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit，tmem_repeat=x2 | cycles = 26.033404406538736 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit，tmem_repeat=x2 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp256bit，tmem_repeat=x2 | pipe_service_cycles = 16.14782608695652 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit，tmem_repeat=x4 | cycles = 42.033404406538736 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit，tmem_repeat=x4 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp256bit，tmem_repeat=x4 | pipe_service_cycles = 32.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit，tmem_repeat=x8 | cycles = 74.4051172707889 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit，tmem_repeat=x8 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp256bit，tmem_repeat=x8 | pipe_service_cycles = 64.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit，tmem_repeat=x16 | cycles = 139.17128642501777 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit，tmem_repeat=x16 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp256bit，tmem_repeat=x16 | pipe_service_cycles = 128.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x1 | cycles = 11.43695652173913 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x1 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x1 | pipe_service_cycles = 1.2217391304347827 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x2 | cycles = 11.515217391304349 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x2 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x2 | pipe_service_cycles = 1.2217391304347827 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x4 | cycles = 12.330434782608696 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x4 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x4 | pipe_service_cycles = 2.2217391304347824 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x8 | cycles = 14.123913043478261 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x8 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x8 | pipe_service_cycles = 4.3 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x16 | cycles = 18.284472049689438 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x16 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x16 | pipe_service_cycles = 8.17857142857143 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x32 | cycles = 27.002173913043478 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x32 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x32 | pipe_service_cycles = 16.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x64 | cycles = 43.70652173913044 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x64 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x64 | pipe_service_cycles = 32.25 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x128 | cycles = 76.41435678749112 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x128 | enabled = 1 | configuration/classification |
| root | tmem_shape=x128 | pipe_service_cycles = 64.0 cycles | 发布模型值，来源按字段登记 |

<a id="blackwell-tmem-load-stat"></a>

## blackwell.tmem.load.stat

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| root | warp | cycles = 1.992892679459846 cycles | 发布模型值，来源按字段登记 |
| root | warp | enabled = 1 | configuration/classification |

<a id="blackwell-tmem-store"></a>

## blackwell.tmem.store

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| root | tmem_shape=x1 | cycles = 11.976086956521739 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x1 | enabled = 1 | configuration/classification |
| root | tmem_shape=x1 | pipe_service_cycles = 0.9341397849462363 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x2 | cycles = 12.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x2 | enabled = 1 | configuration/classification |
| root | tmem_shape=x2 | pipe_service_cycles = 0.9999999999999998 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x4 | cycles = 13.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x4 | enabled = 1 | configuration/classification |
| root | tmem_shape=x4 | pipe_service_cycles = 1.9999999999999996 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x8 | cycles = 15.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x8 | enabled = 1 | configuration/classification |
| root | tmem_shape=x8 | pipe_service_cycles = 3.999999999999999 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x16 | cycles = 19.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x16 | enabled = 1 | configuration/classification |
| root | tmem_shape=x16 | pipe_service_cycles = 8.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x32 | cycles = 27.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x32 | enabled = 1 | configuration/classification |
| root | tmem_shape=x32 | pipe_service_cycles = 16.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x64 | cycles = 43.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x64 | enabled = 1 | configuration/classification |
| root | tmem_shape=x64 | pipe_service_cycles = 32.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit | cycles = 19.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp256bit | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp256bit | pipe_service_cycles = 8.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x1 | cycles = 11.976086956521739 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x1 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x1 | pipe_service_cycles = 1.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x2 | cycles = 12.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x2 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x2 | pipe_service_cycles = 1.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x4 | cycles = 13.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x4 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x4 | pipe_service_cycles = 2.0000000000000004 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x8 | cycles = 15.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x8 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x8 | pipe_service_cycles = 4.000000000000001 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x16 | cycles = 19.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x16 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x16 | pipe_service_cycles = 8.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x32 | cycles = 27.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x32 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x32 | pipe_service_cycles = 16.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x64 | cycles = 43.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=16dp32bit，tmem_repeat=x64 | enabled = 1 | configuration/classification |
| root | tmem_shape=16dp32bit，tmem_repeat=x64 | pipe_service_cycles = 32.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x128 | cycles = 75.0 cycles | 发布模型值，来源按字段登记 |
| root | tmem_shape=x128 | enabled = 1 | configuration/classification |
| root | tmem_shape=x128 | pipe_service_cycles = 64.0 cycles | 发布模型值，来源按字段登记 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [依赖、发射、差分与负对照](../measurement/E20050-dependency-chain-and-independent-issue-windows.md#dependency-and-issue)
