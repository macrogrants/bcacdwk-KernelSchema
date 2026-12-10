# B300 调度、驻留与同步

[B300 总目录](../README.md) › 调度、驻留与同步（10 篇）

按调度层次选条目：**同 SM 发射竞争与异步干扰**看 `E20015`、`E20027`；**网格波次、CTA 驻留与动态资源**看 `E20016`、`E20037`、`E20043`；**时钟寄存器、barrier/fence/mbarrier 与跨 CTA 同步**看 `E20033`–`E20036`、`E20054`。模拟器队列与释放分支见 [E20104](../models/E20104-warp-queue-admission-and-release.md) 和 [E20107](../models/E20107-control-flow-launch-and-synchronization.md)。

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E20015 同一调度器上的竞争](E20015-warp-placement-and-contended-scheduler-issue.md) | 施压 warp 放在相同或不同 SMSP 后，哪条发射路径变慢？ | solo/共跑 · [8 warp 掩码与 VIADD/LOP3 交替](E20015-warp-placement-and-contended-scheduler-issue.md#placed-warp-observations) · [FFMA/LOP3 掩码与中性对照](E20015-warp-placement-and-contended-scheduler-issue.md#mixed-operation-controls) |
| [E20016 满波与尾波](E20016-grid-waves-and-tail-occupancy.md) · [轻重 CTA 的五组时间窗](E20016-irregular-grid.tsv) | 为什么 296 个 CTA 与 297 个 CTA 的整核时间会跳变？ | 148 SM、每 SM 两块，最慢 CTA 与整核 · [满波之间的槽位空闲](E20016-grid-waves-and-tail-occupancy.md#full-waves-work-distribution) |
| [E20027 异步资源竞争](E20027-asynchronous-resource-occupancy-and-interference.md) | 1/4/16 KB tile 和在途条数怎样影响同段读，哪两种搬运使其慢 1.10×、6.21×？ | [32/64 KiB 完成](E20027-asynchronous-resource-occupancy-and-interference.md#bulk-tile-windows) · [单 SM 与全卡四级流水](E20027-asynchronous-resource-occupancy-and-interference.md#bulk-four-stages) |
| [E20033 特殊寄存器与 GPU 时钟](E20033-special-registers-identities-and-clocks.md) | warp 标识、SM 局部周期和全局时间各应读哪个寄存器？ | %smid、%warpid，clock64 与 globaltimer · [双计时与时钟树证据范围](E20033-special-registers-identities-and-clocks.md#clock-domain-evidence) |
| [E20034 具名 barrier](E20034-named-barriers-warp-and-cta-participants.md) | 只到达与等待全部线程的费用各是多少？ | [BAR.RED.POPC 取谓词个数](E20034-named-barriers-warp-and-cta-participants.md#named-barrier-assembly-targets) · [BAR.SYNC.DEFER_BLOCKING 等最后到达者](../models/E20107-control-flow-launch-and-synchronization.md#synchronization-cta-release) · [BSYNC 分支重汇合](../models/E20107-control-flow-launch-and-synchronization.md#control-branch) |
| [E20035 fence 的作用域](E20035-memory-fence-scope-and-proxy-visibility.md) | 相同前后操作下如何选择代理可见性和排序范围？ | CTA/GPU/cluster/SYS，async proxy |
| [E20036 mbarrier 的代翻转](E20036-mbarrier-arrival-transaction-and-parity.md#participants-and-bytes) | 期待的到达数、事务字节和 parity 如何共同解除等待？ | arrive.expect_tx、相位翻转、56 cyc 的别名与单次往返、ping-pong 的 487 cyc/stage |
| [E20037 常驻 CTA 与动态寄存器](E20037-persistent-cta-cancellation-and-register-reallocation.md) | 怎样分派下一块工作，以及何时能重新分配寄存器？ | 原子队列、取消工作，warpgroup setmaxnreg |
| [E20043 CTA 驻留预算](E20043-resident-warps-blocks-and-launch-resource-limits.md#dynamic-shared-residency) · [九档 carveout 工作集](E20043-carveout-working-sets.tsv) | 每块几 KiB dynamic shared 会因 1 KiB 预留而少驻留一个 CTA？ | [L1 工作集与 dynamic shared 台阶](E20043-resident-warps-blocks-and-launch-resource-limits.md#carveout-threshold) · [每 CTA 默认/opt-in 与每 SM 额度](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md#execution-limits) · [NCU 实际分配与理论占用](../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md#resources) |
| [E20054 跨 CTA 屏障](E20054-grid-barrier-timing-and-convergence.md) · [13 个 grid 的两种屏障](E20054-barrier-windows.tsv) | 怎样从成对循环求一次全网格屏障开销并检查收敛？ | cooperative barrier、200 次，空循环与 timeout |
