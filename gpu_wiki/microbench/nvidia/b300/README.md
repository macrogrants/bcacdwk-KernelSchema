# B300 微基准与模型

[NVIDIA 微基准](../README.md) › B300（`sm_103`，共 66 篇：`E20001`–`E20111`）

## 先选路径与子目录

先按**证据层**和**微架构主题**选目录，再去对应正文核对窗口与适用条件：
- **硬件微测**按微架构拆成前四个子目录（`arithmetic/`、`memory/`、`scheduling/`、`tensor/`）；
- **设备环境、计时口径、校准与待复查上报**进 `measurement/`；
- **CycleScope 模拟器条件查询表**进 `models/`（须按 guard 和字段状态区分实验标定、结构约定与未测回退零值）；
- **跨区材料**：整卡规格与板型边界见 [E10001 卡档](../../../hardware/nvidia/E10001-b300-hardware-specifications.md)，NCU 实机采集见 [nsight-compute 报告](../../../profile/nsight-compute/nvidia-sm103/README.md)，本地可核对/运行的源码见 [examples](../../../examples/README.md)。

| 子目录 | 涵盖内容 | 篇数 |
| --- | --- | ---: |
| [算术与 warp 指令](arithmetic/README.md) | 归约、FP32/FP64/半精度/整数、位运算、SFU 与打包转换的依赖延迟和发射率（`E20001`、`E20007`–`E20014`） | 9 |
| [访存与数据搬运](memory/README.md) | 缓存/DRAM 延迟、全局与 shared 访存、原子争用、LDGSTS/TMA/DSMEM、PCIe/NVLink、指令/常量缓存与 TLB（`E20002`、`E20004`–`E20005`、`E20017`–`E20026`、`E20032`、`E20038`–`E20040`） | 17 |
| [调度、驻留与同步](scheduling/README.md) | SMSP 调度竞争、波次与尾波、异步干扰、常驻资源与 carveout、特殊寄存器/时钟、barrier/fence/mbarrier（`E20015`–`E20016`、`E20027`、`E20033`–`E20037`、`E20043`、`E20054`） | 10 |
| [张量指令与矩阵](tensor/README.md) | `tcgen05` MMA、TMEM 读写/分配/搬运/同步、warp `mma.sync`、FP4 布局、整核 GEMM 与 SS/TS 峰值（`E20003`、`E20006`、`E20028`–`E20031`、`E20041`、`E20048`–`E20049`） | 9 |
| [设备与计时](measurement/README.md) | 设备身份与拓扑、`sm_103` 编译/运行门控、有效时钟与功耗、屋顶线、依赖/发射测法、SASS/UBLKCP 校准与整负载复查（`E20042`、`E20044`–`E20047`、`E20050`–`E20053`、`E20055`、`E20110`–`E20111`） | 12 |
| [模型参数](models/README.md) | CycleScope 发布模型的条件查询表：MMA 准入/完成、指令服务、队列守卫、缓存/DRAM、数据搬运、控制流、取指与 TMEM 模型（`E20101`–`E20109`） | 9 |

## 按常见微架构问题直达

| 手头的问题或看到的词 | 直接查的段落 |
| --- | --- |
| trace 里的 BSYNC、BAR.SYNC.DEFER_BLOCKING、BAR.RED.POPC 各管什么？ | [分支重汇合与 taken](models/E20107-control-flow-launch-and-synchronization.md#control-branch) · [CTA 到达、晚到 warp 与放行](models/E20107-control-flow-launch-and-synchronization.md#synchronization-cta-release) · [谓词计数与 B2R.RESULT](scheduling/E20034-named-barriers-warp-and-cta-participants.md#named-barrier-assembly-targets) |
| LDC/LDCU、LDG.E.CONSTANT 查表一次几周期？模拟器的 return 又取哪项？ | [指令、工作集与 cyc/load](memory/E20039-constant-cache-broadcast-and-divergent-addresses.md#constant-cache-conditions) · [issue、return_chain 与返回间隔](models/E20103-instruction-service-result-and-completion.md#constant-load-service) |
| histogram、atomicAdd 或 RED：每个 bin 有几线程争用？是否要等旧值？ | [每地址争用线程数 C 与 Gatom/s](memory/E20020-atomic-contention-returned-values-and-reductions.md#atomic-contention-curve) · [返回旧值再寻址的 RMW 周期](memory/E20020-atomic-contention-returned-values-and-reductions.md#atomic-return) |
| 顺序或连续读 HBM 有多少有效带宽？stride 或 L2 驱逐策略如何影响结果？ | [v4 顺序读的有效载荷、整核 ms 与 GB/s](memory/E20017-global-vector-access-and-alignment.md#global-ld-conditions) · [标量 FP32 各 lane 地址覆盖几个 32 B sector](memory/E20017-global-vector-access-and-alignment.md#warp-sector-coverage) · [不同 L2 驱逐和持久化实验](memory/E20018-cache-persistence-eviction-and-partitions.md#l2-policy-comparisons) |
| peer copy / NVLink 两方向，行列谁发起，哪个数可相加？ | [CE/SM 逐方向矩阵与 sum](memory/E20005-peer-transfers-and-nvlink-direction.md#peer-direction-matrix) · [两条 stream 同时双向的 aggregate](memory/E20005-peer-transfers-and-nvlink-direction.md#nvlink-p2p-conditions) · [独立两向取较慢者](memory/E20005-peer-transfers-and-nvlink-direction.md#gpu004-transfer) |
| peer 指同卡另一 CTA 的 shared，还是另一 GPU 的 DRAM？ | [cluster / DSMEM 本地与远端 CTA 的依赖时延、距离边界](memory/E20023-cluster-shared-memory-and-multicast.md#local-and-remote) · [跨 GPU 的 peer DRAM 经 TMA 读入本 CTA](memory/E20005-peer-transfers-and-nvlink-direction.md#nvlink-p2p-conditions) |
| 每 CTA 的 dynamic shared / opt-in 如何影响每 SM 驻留？ | [每块预留 1 KiB 与驻留分界](scheduling/E20043-resident-warps-blocks-and-launch-resource-limits.md#dynamic-shared-residency) · [每 CTA 默认 / opt-in 限额](../../../hardware/nvidia/E10001-b300-hardware-specifications.md#execution-limits) · [NCU 每块实际分配与理论占用](../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md#resources) |
| TMA 大 tile 发完何时可用？cp.async、LDGSTS 与 gather4 的流水带宽各看哪组？ | [cp.async.cg 的整核搬运量](memory/E20032-asynchronous-per-thread-global-to-shared-copy.md#moved-bytes-and-time) · [固定在途字节的 LDGSTS / TMA](memory/E20004-ldgsts-and-tma-pipeline-bandwidth.md#ldgsts-tma) · [32/64 KiB 单次完成](scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#bulk-tile-windows) · [同级数的单 SM 与整卡速率](scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#bulk-four-stages) · [按行宽、grid、stages 查 gather4](memory/E20022-tensor-memory-accelerator-gather-and-scatter.md#tma-gather4-conditions) |
| 算术指令依赖延迟、独立发射率、谓词半开或同槽争用怎么判？ | [FFMA 单链](arithmetic/E20007-fp32-alu-dependencies-and-issue-rate.md#fma-rn-f32) · [SASS 的连续发起与等待结果](measurement/E20110-sass-dependency-and-issue-calibration.md#issue-and-result) · [有效 lane-op 与 warp 数](arithmetic/E20007-fp32-alu-dependencies-and-issue-rate.md#predicated-lane-rate) · [同 SMSP 的 LOP3 放置与中性计时](scheduling/E20015-warp-placement-and-contended-scheduler-issue.md#mixed-operation-controls) · [FP4 预期 32 条而回边折叠仅剩一条](arithmetic/E20014-packed-conversion-rounding-and-control.md#fp4-folded-chain) |
| tcgen05 每发等待、连续 MMA、整核 GEMM 与 INT8 峰值如何比较？ | [每发或末尾 commit/wait](tensor/E20003-tcgen05-mma-issue-and-completion.md#mma-issue) · [整次 GEMM 的形状和时长](tensor/E20048-whole-kernel-gemm-shape-and-clock.md#matched-shapes) · [INT8 规格与 warp 微测分母](tensor/E20049-tensor-peak-by-cta-group-and-operand-source.md#int8-denominators) |
| 热循环 code footprint 扩大后，测到的是哪层取指代价？ | [指令体大小与 cyc/instr](memory/E20038-instruction-cache-capacity-and-loop-size.md#instruction-footprint) · [模型取指与 cyc/line](models/E20108-instruction-fetch-and-register-read-service.md#instruction-fetch) |
| FlashKDA 分相百分数是用行周期还是 kernel 周期算的？ | [行内阶段](measurement/E20052-flashkda-phase-and-kernel-timing.md#row-phases) · [完整 kernel 周期](measurement/E20052-flashkda-phase-and-kernel-timing.md#whole-kernel) |

## 按 E 号直达正文

| 条目 | 条目 | 条目 |
| --- | --- | --- |
| [E20001 CREDUX 归约](arithmetic/E20001-warp-reduction-latency-and-throughput.md) · [SHFL.BFLY / shuffle 蝶形交换与五级归约树](arithmetic/E20001-warp-reduction-latency-and-throughput.md#dependency-variants) | [E20002 随机指针与索引链](memory/E20002-pointer-chase-latency-by-working-set.md) | [E20003 TCGEN05 MMA 的发射与完成](tensor/E20003-tcgen05-mma-issue-and-completion.md) · [N128 五种供数](tensor/E20003-tcgen05-mma-issue-and-completion.md#operand-supply-by-form) |
| [E20004 LDGSTS 与 TMA 流水](memory/E20004-ldgsts-and-tma-pipeline-bandwidth.md) | [E20005 双卡 NVLink](memory/E20005-peer-transfers-and-nvlink-direction.md) | [E20006 TMEM 读写与等待](tensor/E20006-tensor-memory-load-store-and-wait.md) |
| [E20007 FP32 与 FFMA](arithmetic/E20007-fp32-alu-dependencies-and-issue-rate.md) | [E20008 FP64 与 DFMA](arithmetic/E20008-fp64-alu-and-dfma-launch-limits.md) | [E20009 半精度双元素算术](arithmetic/E20009-packed-half-and-bfloat-arithmetic.md) |
| [E20010 IMAD 与 uniform 操作](arithmetic/E20010-integer-multiply-add-and-uniform-issue.md) | [E20011 位运算与解量化](arithmetic/E20011-bitwise-dequantization-and-permutation.md) | [E20012 普通倒数与无 FTZ 倒数](arithmetic/E20012-reciprocal-latency-and-noftz-composite.md) |
| [E20013 特殊函数与激活](arithmetic/E20013-special-function-and-activation-throughput.md) | [E20014 打包转换与舍入](arithmetic/E20014-packed-conversion-rounding-and-control.md) | [E20015 同一调度器上的竞争](scheduling/E20015-warp-placement-and-contended-scheduler-issue.md) |
| [E20016 满波与尾波](scheduling/E20016-grid-waves-and-tail-occupancy.md) | [E20017 全局向量读写](memory/E20017-global-vector-access-and-alignment.md) | [E20018 缓存驻留与驱逐](memory/E20018-cache-persistence-eviction-and-partitions.md) |
| [E20019 shared 的 bank 与向量读写](memory/E20019-shared-memory-bank-service-and-vector-access.md) | [E20020 原子返回值与争用](memory/E20020-atomic-contention-returned-values-and-reductions.md) | [E20021 TMA bulk 与预取](memory/E20021-tensor-memory-accelerator-bulk-and-prefetch.md) |
| [E20022 TMA gather4 与 scatter](memory/E20022-tensor-memory-accelerator-gather-and-scatter.md) | [E20023 簇内 shared 与多播](memory/E20023-cluster-shared-memory-and-multicast.md) | [E20024 主机与设备拷贝](memory/E20024-copy-engine-endpoints-and-startup.md) |
| [E20025 低精度载荷与 scale](memory/E20025-packed-payload-scale-and-transfer-bytes.md) | [E20026 硬件解压](memory/E20026-hardware-decompression-format-and-bytes.md) | [E20027 异步资源竞争](scheduling/E20027-asynchronous-resource-occupancy-and-interference.md) |
| [E20028 TMEM 列的分配与归还](tensor/E20028-tensor-memory-allocation-and-release.md) | [E20029 SMEM 到 TMEM 的搬运](tensor/E20029-tensor-memory-copy-and-shift.md) | [E20030 Tensor Core 的同步](tensor/E20030-tensor-core-commit-wait-and-fence.md) |
| [E20031 warp 矩阵与 fragment](tensor/E20031-warp-matrix-instructions-and-fragment-loads.md) · [dense S8 两种时窗](tensor/E20031-warp-matrix-instructions-and-fragment-loads.md#dense-s8-warp) | [E20032 每线程 cp.async](memory/E20032-asynchronous-per-thread-global-to-shared-copy.md) | [E20033 特殊寄存器与 GPU 时钟](scheduling/E20033-special-registers-identities-and-clocks.md) |
| [E20034 具名 barrier](scheduling/E20034-named-barriers-warp-and-cta-participants.md) | [E20035 fence 的作用域](scheduling/E20035-memory-fence-scope-and-proxy-visibility.md) | [E20036 mbarrier 的代翻转](scheduling/E20036-mbarrier-arrival-transaction-and-parity.md) |
| [E20037 常驻 CTA 与动态寄存器](scheduling/E20037-persistent-cta-cancellation-and-register-reallocation.md) | [E20038 指令缓存拐点](memory/E20038-instruction-cache-capacity-and-loop-size.md) | [E20039 常量地址广播](memory/E20039-constant-cache-broadcast-and-divergent-addresses.md) |
| [E20040 TLB 页转换](memory/E20040-tlb-reach-page-size-and-address-translation.md) | [E20041 FP4 操作数与 scale 布局](tensor/E20041-fp4-matrix-operand-layout-and-scale.md) | [E20042 设备身份与拓扑查询](measurement/E20042-device-attributes-identity-and-topology.md) |
| [E20043 CTA 驻留预算](scheduling/E20043-resident-warps-blocks-and-launch-resource-limits.md) | [E20044 sm_103 编译与运行](measurement/E20044-sm103-compiler-target-and-runtime-compatibility.md) | [E20045 有效时钟与活跃 SM](measurement/E20045-effective-clock-power-and-active-sm-scaling.md) |
| [E20046 屋顶线与 stage 数](measurement/E20046-roofline-bandwidth-compute-and-stage-budgets.md) | [E20047 启动与流同步](measurement/E20047-kernel-launch-events-and-synchronization-time.md) | [E20048 整核 GEMM](tensor/E20048-whole-kernel-gemm-shape-and-clock.md) |
| [E20049 SS/TS 与张量峰值](tensor/E20049-tensor-peak-by-cta-group-and-operand-source.md) · [FP4 模型输入](tensor/E20049-tensor-peak-by-cta-group-and-operand-source.md#ss-ts-peak) | [E20050 依赖链与独立发射](measurement/E20050-dependency-chain-and-independent-issue-windows.md) | [E20051 扫描点与物理横轴](measurement/E20051-calibrated-sweep-coordinates-and-unknown-axes.md) |
| [E20052 FlashKDA 分相](measurement/E20052-flashkda-phase-and-kernel-timing.md) | [E20053 极值与工况覆盖](measurement/E20053-probe-family-maxima-coverage-and-repeat-observations.md) | [E20054 跨 CTA 屏障](scheduling/E20054-grid-barrier-timing-and-convergence.md) |
| [E20055 整负载复查](measurement/E20055-reported-workload-observations-and-reproduction-limits.md) | [E20101 模型中的 MMA 准入](models/E20101-tensor-pipeline-issue-interval-by-kind.md) | [E20102 模型中的 MMA 完成](models/E20102-tensor-completion-latency-by-kind.md) |
| [E20103 指令服务与结果可用](models/E20103-instruction-service-result-and-completion.md) | [E20104 warp 队列与释放](models/E20104-warp-queue-admission-and-release.md) | [E20105 缓存与 DRAM 模型](models/E20105-cache-dram-capacity-residency-and-service.md) |
| [E20106 数据搬运与可见性模型](models/E20106-data-movement-issue-completion-and-visibility.md) | [E20107 控制流与同步释放模型](models/E20107-control-flow-launch-and-synchronization.md) | [E20108 取指与寄存器读模型](models/E20108-instruction-fetch-and-register-read-service.md) |
| [E20109 TMEM 数据服务模型](models/E20109-tensor-memory-allocation-copy-and-service.md) | [E20110 SASS 依赖与发射校准](measurement/E20110-sass-dependency-and-issue-calibration.md) | [E20111 UBLKCP 热缓存校准](measurement/E20111-ublkcp-hot-cache-service-and-burst-completion.md) |
