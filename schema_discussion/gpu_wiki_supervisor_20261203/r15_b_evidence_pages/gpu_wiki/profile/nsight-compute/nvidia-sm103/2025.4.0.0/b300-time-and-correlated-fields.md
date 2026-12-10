# B300 · 历时 rollup、元数据与相关 ID

同一报告可含宿主信息、launch 字段、结构性指标及采到的性能计数。先选所问对象，再按其单位、实例和报告身份取值。

<a id="process-id-125dd"></a>

### `Process ID`

进程号为本机、本次采集产生的标识。以报告 SHA 加 context、stream、action 和完整函数识别测窗；不同 NCU 会话中的同编号没有跨会话唯一性。

<a id="process-name-aa88d"></a>

### `Process Name`

可执行文件名指宿主进程，同一进程能发出多个 kernel，不能凭进程名确定被计时函数。

<a id="host-name-8bdf4"></a>

### `Host Name`

主机名只用于原环境识别；判断卡型用设备回显和 CC，主机名不作为产品 SKU 证据。

<a id="launch-function-pcs-393f3"></a>

### `launch__function_pcs`

该 launch 的函数 PC 结构与静态反汇编关联。raw 表的单个汇总字段不提供各 PC 的执行次数。逐地址对照当前报告的 SASS 和 debug 映射；动态热点需要本次报告的相应采样计数。

<a id="launch-kernel-name-0b839"></a>

### `launch__kernel_name`

代码身份请用 raw 的 Kernel Name 原字符串或 IAction.name()。这个指标的 raw 单元不是可拿来比较不同 specialization 的完整函数名。

<a id="numa-cpu-affinity-8f62d"></a>

### `numa__cpu_affinity`

此 NUMA 字段属于主机拓扑或亲和性结构，须在原报告的实例值和对应索引中解释。raw 标量不足以重建 CPU 列表、NUMA 节点集合或测出 GPU 到主机的带宽。

<a id="numa-dev-display-name-all-41c54"></a>

### `numa__dev_display_name_all`

此 NUMA 字段属于主机拓扑或亲和性结构，须在原报告的实例值和对应索引中解释。raw 标量不足以重建 CPU 列表、NUMA 节点集合或测出 GPU 到主机的带宽。

<a id="numa-id-cpu-eefe8"></a>

### `numa__id_cpu`

此 NUMA 字段属于主机拓扑或亲和性结构，须在原报告的实例值和对应索引中解释。raw 标量不足以重建 CPU 列表、NUMA 节点集合或测出 GPU 到主机的带宽。

<a id="numa-id-memory-8a499"></a>

### `numa__id_memory`

此 NUMA 字段属于主机拓扑或亲和性结构，须在原报告的实例值和对应索引中解释。raw 标量不足以重建 CPU 列表、NUMA 节点集合或测出 GPU 到主机的带宽。

<a id="nvlink-destination-ports-7c43c"></a>

### `nvlink__destination_ports`

属于 NVLink 端点、设备名称或端口结构。解码时将同一实例号配到该报告的两端和相应端口。单看 raw 标量不能指定本次数据的源、目的或其流量。

<a id="nvlink-dev0id-1b6d3"></a>

### `nvlink__dev0Id`

属于 NVLink 端点、设备名称或端口结构。解码时将同一实例号配到该报告的两端和相应端口。单看 raw 标量不能指定本次数据的源、目的或其流量。

<a id="nvlink-dev1id-d6646"></a>

### `nvlink__dev1Id`

属于 NVLink 端点、设备名称或端口结构。解码时将同一实例号配到该报告的两端和相应端口。单看 raw 标量不能指定本次数据的源、目的或其流量。

<a id="nvlink-dev-display-name-all-7de84"></a>

### `nvlink__dev_display_name_all`

属于 NVLink 端点、设备名称或端口结构。解码时将同一实例号配到该报告的两端和相应端口。单看 raw 标量不能指定本次数据的源、目的或其流量。

<a id="nvlink-source-ports-16d4d"></a>

### `nvlink__source_ports`

属于 NVLink 端点、设备名称或端口结构。解码时将同一实例号配到该报告的两端和相应端口。单看 raw 标量不能指定本次数据的源、目的或其流量。

<a id="gpu-time-duration-avg-6ab7f"></a>

### `gpu__time_duration.avg`

报告另有该 GPU 实例集合上的平均 duration，单位为 ns。单次 launch 对比以原报告的 sum 为准；这些 rollup 是同一采集的另一统计方式，不会增加独立重复次数。 单位统一成 µs：[campaign-1/00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256) 17288.384；[campaign-1/01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256) 17430.080；[campaign-2/00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256) 17323.360；[campaign-2/01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256) 17467.488；[campaign-3/00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) 17289.632；[campaign-3/01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) 17431.200；[gemm-profile-hot/00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 84.864；[gemm-profile-hot/01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 84.608；[gemm-profile-hot/02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 82.496；[gemm-profile-hot/03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 771.648；[gemm-profile-hot/04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 557.536；[gemm-profile-hot/05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 512.480；[gemm-profile-hot/06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 193.408；[gemm-profile-hot/07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 121.792；[gemm-profile-hot/08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 95.872。

<a id="gpu-time-duration-max-c0dc2"></a>

### `gpu__time_duration.max`

报告另有该 GPU 实例集合上的最大 duration，单位为 ns。单次 launch 对比以原报告的 sum 为准；这些 rollup 是同一采集的另一统计方式，不会增加独立重复次数。 单位统一成 µs：[campaign-1/00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256) 17288.384；[campaign-1/01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256) 17430.080；[campaign-2/00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256) 17323.360；[campaign-2/01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256) 17467.488；[campaign-3/00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) 17289.632；[campaign-3/01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) 17431.200；[gemm-profile-hot/00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 84.864；[gemm-profile-hot/01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 84.608；[gemm-profile-hot/02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 82.496；[gemm-profile-hot/03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 771.648；[gemm-profile-hot/04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 557.536；[gemm-profile-hot/05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 512.480；[gemm-profile-hot/06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 193.408；[gemm-profile-hot/07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 121.792；[gemm-profile-hot/08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 95.872。

<a id="gpu-time-duration-min-0dc83"></a>

### `gpu__time_duration.min`

报告另有该 GPU 实例集合上的最小 duration，单位为 ns。单次 launch 对比以原报告的 sum 为准；这些 rollup 是同一采集的另一统计方式，不会增加独立重复次数。 单位统一成 µs：[campaign-1/00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256) 17288.384；[campaign-1/01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256) 17430.080；[campaign-2/00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256) 17323.360；[campaign-2/01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256) 17467.488；[campaign-3/00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) 17289.632；[campaign-3/01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) 17431.200；[gemm-profile-hot/00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 84.864；[gemm-profile-hot/01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 84.608；[gemm-profile-hot/02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 82.496；[gemm-profile-hot/03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 771.648；[gemm-profile-hot/04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 557.536；[gemm-profile-hot/05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 512.480；[gemm-profile-hot/06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 193.408；[gemm-profile-hot/07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 121.792；[gemm-profile-hot/08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 95.872。

## 哪些 correlation ID 可以给 PC 分摊动态流量

34 份报告分别有自己的 ID 命名与指令地址空间。表内是各自按 Report API 找到的相关项数和数值 ID。选定的绝对 PC 与这些 ID 的精确数值交集均为零；碰巧可解码为指令，也不能代替相应指标的 PC 采样语义。

| 同一报告 | API metric 数 | 带关联项的 metric | 不同数字 ID | 与所选绝对 PC 交集 | 数值恰可解码 SASS 的 ID |
|---|---|---|---|---|---|
| [campaign-1/00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16) | 268 | 68 | 759 | 0 | 98 |
| [campaign-1/00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256) | 267 | 68 | 759 | 0 | 81 |
| [campaign-1/01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16) | 268 | 68 | 759 | 0 | 99 |
| [campaign-1/01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256) | 267 | 69 | 759 | 0 | 81 |
| [campaign-1/02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32) | 268 | 68 | 759 | 0 | 99 |
| [campaign-1/03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32) | 268 | 68 | 759 | 0 | 99 |
| [campaign-1/04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64) | 268 | 68 | 759 | 0 | 97 |
| [campaign-1/05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64) | 268 | 68 | 759 | 0 | 99 |
| [campaign-2/00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16) | 268 | 68 | 759 | 0 | 98 |
| [campaign-2/00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256) | 267 | 68 | 759 | 0 | 81 |
| [campaign-2/01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16) | 268 | 68 | 759 | 0 | 99 |
| [campaign-2/01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256) | 267 | 69 | 759 | 0 | 81 |
| [campaign-2/02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32) | 268 | 68 | 759 | 0 | 99 |
| [campaign-2/03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32) | 268 | 68 | 759 | 0 | 99 |
| [campaign-2/04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64) | 268 | 68 | 759 | 0 | 97 |
| [campaign-2/05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64) | 268 | 68 | 759 | 0 | 99 |
| [campaign-3/00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16) | 268 | 68 | 759 | 0 | 98 |
| [campaign-3/00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) | 267 | 68 | 759 | 0 | 81 |
| [campaign-3/01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16) | 268 | 68 | 759 | 0 | 99 |
| [campaign-3/01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) | 267 | 69 | 759 | 0 | 81 |
| [campaign-3/02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32) | 268 | 68 | 759 | 0 | 99 |
| [campaign-3/03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) | 268 | 68 | 759 | 0 | 99 |
| [campaign-3/04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) | 268 | 68 | 759 | 0 | 97 |
| [campaign-3/05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64) | 268 | 68 | 759 | 0 | 99 |
| [gemm-profile-hot/00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) | 279 | 69 | 759 | 0 | 0 |
| [gemm-profile-hot/01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) | 279 | 69 | 759 | 0 | 0 |
| [gemm-profile-hot/02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) | 279 | 69 | 759 | 0 | 0 |
| [gemm-profile-hot/03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) | 279 | 69 | 759 | 0 | 0 |
| [gemm-profile-hot/04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) | 279 | 69 | 759 | 0 | 0 |
| [gemm-profile-hot/05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) | 279 | 69 | 759 | 0 | 0 |
| [gemm-profile-hot/06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) | 279 | 69 | 759 | 0 | 0 |
| [gemm-profile-hot/07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) | 279 | 69 | 759 | 0 | 0 |
| [gemm-profile-hot/08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) | 279 | 69 | 759 | 0 | 0 |
| [gemm-profile-hot/calibration](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) | 272 | 68 | 759 | 0 | 0 |

[返回B300 专题](b300-bf16-gemm.md#metrics) · [GPU Wiki 目录](../../../../README.md)
