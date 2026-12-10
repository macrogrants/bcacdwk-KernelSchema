# B300 设备查询与计时方法

[B300 总目录](../README.md) › 设备查询与计时方法（12 篇）

按用途分成三类：
- **设备环境与编译门控**：`E20042`（卡型与拓扑）、`E20044`（`sm_103` 工具链与目标后缀）、`E20045`（有效时钟与功耗）、`E20047`（启动与流同步）；
- **测法口径与底层校准**：`E20046`（屋顶线与缓冲级数）、`E20050`（依赖链与独立发射对照）、`E20051`（扫描曲线下标与未知横轴）、`E20110`–`E20111`（SASS 与 UBLKCP 校准，衔接 `models/`）；
- **汇总与整负载观察**：`E20052`（FlashKDA 分相）、`E20053`（各探针族逐列极值与覆盖率）、`E20055`（待独立复测的外部整负载上报，不与已复测微基准混用）。

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E20042 设备身份与拓扑查询](E20042-device-attributes-identity-and-topology.md) | 怎样用同一设备的 PCI 标识、SM 与 GPC 核对板型？ | B300 SXM6 AC、148 SM，L20D 的 SKU 缺项 |
| [E20044 sm_103 编译与运行](E20044-sm103-compiler-target-and-runtime-compatibility.md) | 给定 ptxas、目标和操作数，如何判断指令能否使用？ | CUDA 12.9 起，sm_103、103f、103a · [两版例 89 的 tile 与 AB/SF 级数](../../../../programming/cute-cpp/E60008-pipeline-storage-and-wait.md#stages) |
| [E20045 有效时钟与活跃 SM](E20045-effective-clock-power-and-active-sm-scaling.md) | 怎样由同一时间窗的周期与时长解释整卡吞吐？ | MMA 持续负载，clock64、globaltimer、NVML，grid148 的两次独立 10 s 样本 |
| [E20046 屋顶线与 stage 数](E20046-roofline-bandwidth-compute-and-stage-budgets.md) | 怎样由带宽、SS/TS 峰值及发起间隔预算缓冲级数？ | FLOP/B，每 SM 的在途量和可用 shared，带宽×延迟/每请求有效字节 |
| [E20047 启动与流同步](E20047-kernel-launch-events-and-synchronization-time.md) | 空 kernel 启动和主机等流完成分别用哪个时钟？ | gpu004 四次快照，launch_us、sync_us，N=1…1000 次空启动后一次同步 |
| [E20050 依赖链与独立发射](E20050-dependency-chain-and-independent-issue-windows.md) | 如何用相同指令构造单链、多链和差分对照？ | [SHFL 单链、多 warp 和独立链](E20050-dependency-chain-and-independent-issue-windows.md#warp-shuffle-example) · [SASS 结果延迟和边际发射](E20110-sass-dependency-and-issue-calibration.md#issue-and-result) · [整核 GEMM 时间](../tensor/E20048-whole-kernel-gemm-shape-and-clock.md#matched-shapes) |
| [E20051 扫描点与物理横轴](E20051-calibrated-sweep-coordinates-and-unknown-axes.md) | 曲线下标怎样对应在途请求，缺轴时哪两点仍可比较？ | 七点 MMA 曲线，in_flight=64 与 burst 1/4 |
| [E20052 FlashKDA 分相](E20052-flashkda-phase-and-kernel-timing.md) | 哪些阶段占比要除以行周期，哪些要除以整核周期？ | regular、N=1，row_cycles 与 kernel_cycles |
| [E20053 极值与工况覆盖](E20053-probe-family-maxima-coverage-and-repeat-observations.md) | 同一族中每列的最大值是否来自同一工况？ | 原子 27 格，有效格、缺项与重复观测 |
| [E20055 整负载复查](E20055-reported-workload-observations-and-reproduction-limits.md) | KV 页宽 256/128 的时长差异还能由哪些因素解释？ | 热态、每 SM 一个 CTA，同一 shared/TMEM 预算（待独立复测） |
| [E20110 SASS 依赖与发射校准](E20110-sass-dependency-and-issue-calibration.md) | 同一 SASS 的结果延迟和发射间隔怎样从两种链中取得？ | FLO，单 warp 与每 SMSP 四 warp |
| [E20111 UBLKCP 热缓存校准](E20111-ublkcp-hot-cache-service-and-burst-completion.md) | 怎样从末次 barrier 等待的截距和斜率拆分持续服务？ | 热 L2、1,024 B，lane 0、OLS |

## 可复现实例

E20050 用 SHFL 对照单链、四链和活动 warp 数。[源码](../../../../examples/instructions/warp_issue.cu) · [运行方法与输出](../../../../examples/instructions/README.md)
