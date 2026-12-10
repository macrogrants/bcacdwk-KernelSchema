# B300 按条件查询模型参数

[B300 总目录](../README.md) › 模型参数（9 篇）

本目录收录 **CycleScope 发布模型的条件查询表**（而非原始硬件微测报告）。查数时先核对完整条件（`guard`、谓词、形状、操作数来源），再看字段状态，将**实验标定值**与**结构约定、占位字段或未测回退零值**分开读；对应的底层实测校准见 [E20110 SASS 校准](../measurement/E20110-sass-dependency-and-issue-calibration.md) 和 [E20111 UBLKCP 校准](../measurement/E20111-ublkcp-hot-cache-service-and-burst-completion.md)。

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E20101 模型中的 MMA 准入](E20101-tensor-pipeline-issue-interval-by-kind.md) | 给定 kind、group 和形状，下次 MMA 何时能发起？ | A 来源、major/max_shift，pipe 的 N 曲线 |
| [E20101 数据表（TSV）](E20101-tensor-pipeline-issue-interval-by-kind.tsv) | 逐形状查 MMA 的 pipe 准入间隔，2,730 个 N 点，含一处与 beat 80 登记值冲突 | 完整 guard、cycles、字段状态 |
| [E20102 模型中的 MMA 完成](E20102-tensor-completion-latency-by-kind.md) | 怎样从 completion 表区分有效周期和未测零值？ | 完整 guard、N 曲线，337 点结构回退 |
| [E20102 数据表（TSV）](E20102-tensor-completion-latency-by-kind.tsv) | 逐形状查 MMA 的 completion 周期，4,359 个 N 点，337 点是未测的结构回退 | 完整 guard、cycles、字段状态 |
| [E20103 指令服务与结果可用](E20103-instruction-service-result-and-completion.md) | 同一 SASS 操作的 issue、result、completion 如何分别取值？ | [LDC/LDCU 模型 return 与 issue](E20103-instruction-service-result-and-completion.md#constant-load-service) · [同工作集的实测 cyc/load](../memory/E20039-constant-cache-broadcast-and-divergent-addresses.md#constant-cache-conditions) |
| [E20104 warp 队列与释放](E20104-warp-queue-admission-and-release.md) | 请求入队后哪项容量或释放条件控制下次准入？ | SASS、predicated_off，活动请求单列 |
| [E20105 缓存与 DRAM 模型](E20105-cache-dram-capacity-residency-and-service.md) | 怎样区分缓存命中服务时间、DRAM 在途容量和分区？ | 常量命中 cycles，DRAM 队列以 requests 计 |
| [E20106 数据搬运与可见性模型](E20106-data-movement-issue-completion-and-visibility.md) | 给定搬运量和目的数量，哪一条发起、完成或可见性分支生效？ | LDGSTS、TMA，transfer_bytes、destination_count |
| [E20107 控制流与同步释放模型](E20107-control-flow-launch-and-synchronization.md) | 分支、CTA/cluster 释放和超时怎样触发模型字段？ | [BSYNC 重汇合与 taken](E20107-control-flow-launch-and-synchronization.md#control-branch) · [BAR.SYNC.DEFER_BLOCKING 到达 / 释放](E20107-control-flow-launch-and-synchronization.md#synchronization-cta-release) · [BAR.RED.POPC 谓词规约](../scheduling/E20034-named-barriers-warp-and-cta-participants.md#named-barrier-assembly-targets) |
| [E20108 取指与寄存器读模型](E20108-instruction-fetch-and-register-read-service.md) | 取指的每行服务时间和 RF 操作数读取怎样分别计量？ | L1 指令流 cycles/line，寄存器端口 |
| [E20109 TMEM 数据服务模型](E20109-tensor-memory-allocation-copy-and-service.md) | 列存活、读写和复制何时分别计费、何时只选路由？ | repeat 宽度、drain/commit，分配额度 |
