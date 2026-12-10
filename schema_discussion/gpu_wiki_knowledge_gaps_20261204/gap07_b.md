# R07B 外部定点取材：B300 原计数、legacy IMMA、TMA 与发射调度

## G4　同一 shared 读核改变地址跨度后，NCU 看见什么？

Apache-2.0 发布的 ChewingOn 原始 NCU 摘取表，在 B300 SXM6 AC 的一次实验中，用同一 `smem_bw_kernel` 读取 shared 的 32 位 word，改变相邻 lane 之间的跨度。两种 launch 都是 grid 148、block 1024、动态 shared 131,136 B；采集按核名过滤，取第 0 与第 5 次匹配。下表的 stall 列均是 `smsp__average_warps_issue_stalled_{mio_throttle,short_scoreboard,long_scoreboard}_per_issue_active.ratio`。数值保留原分母，单位没有百分号。[原数据与源码 P01/P01C/P01M](gap07_b_sources.tsv)

| 相邻 lane 跨度 | 核时间 | MIO throttle | Short scoreboard | Long scoreboard |
|---|---:|---:|---:|---:|
| 1 word，同一指令的相邻 lane 落在不同 bank | 70,368 ns | 11.62 | 0.52 | 0.00 |
| 32 words，32 个 lane 读取同一 bank 的不同 word | 2,074,912 ns | 573.36 | 18.00 | 0.00 |

在这组固定 launch 上，32-word 跨度的核时间是 1-word 的 **29.49 倍**。耗时倍率、每个 issue-active 窗口记录的停顿读数以及冲突计数 / wavefront 是三个不同量。该采集没有无方向的 shared conflict 和 wavefront 二列，也没有 tensor active/elapsed 双列和采集器 build；不能从 29.49 倍反算冲突百分比。

FlashInfer 的 B300 方法将正常调优选中的 tactic 固定，采集时关闭再次调优，并将两次矩阵调用作为两个节点看待。仓库的代码参数可公开转述。本次发布说明只标 NCU 2026.1.1；其所述查询采用 `sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed`。没有同一行的 `...sustained_active` 就不能由此换算 active 百分比；未作为同许可证数据发布的计数表只在讨论登记定位。[R01](gap07_b_sources.tsv)

**限讨论定位。** FastPair 八张完整 CSV 的设备字段确认 B300，部分字段和形状信息能连到同一 action，完整 NCU 版本未知。另一份带 NCU 版本的验证包属于不同采集，实际核过其内部 70 条 SHA256、两张逐 action CSV 和方向性字段。该仓库未见覆盖这些数据的明示许可；这两批材料仅登记固定链接、哈希、成员和行位置，不进入正式页，不转录数值、不据以复算或拼接等价数据。下列工单中的 [完整字段表定位](gap07_b_actions.tsv) 与 [独立验证包定位](gap07_b_versioned_actions.tsv) 不作为公开引用入口。

旧研究发布包 `study-20261021T202311Z.tar.gz` 整包 SHA256 为 `8d410c2230ffad11be094df427c53394ed6145782d7a5890b6378c649a81254f`。新仓库头和 release 仍指向同包，逐个重算 34 个 .ncu-rep 的 SHA 集合与上一轮完全相等，采集器仍为 2025.4.0.0。CycleScope 的 500 个 2026.1.1.0 active.max 案例与 ATH 只标 2026.1 的私有校准分开。到本轮未取得能公开承载所问八字段且同窗给出 2026.1 build 的新 B300 Session。

## G5　B300 的 warp 级有符号 INT8 MMA 能持续到什么量级？

**B300 的一项整卡 CUDA event 测量报告约 151 TOPS；另一块 148 SM 的 B300 SXM6 AC 逐 SM 计数折算为 151.54 TOPS。** 前一数字来自 xzwgit 在提交中明确单列的 `int8_mma` 指令测试；后者的设备、SM 数、时钟与测量量来自 AbiralShakya 发布的原 JSON。xzwgit 未随该数字发布 SM 数；这里的 148 明确属于逐 SM 那块卡。两例均只计 dense `mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32`，每个 warp 指令的 16 × 8 × 32 个整数 MAC 记 8,192 op。测量以寄存器中的输入反复发令，没有整块矩阵 DRAM 读写。用于旧条目时应将两组作者、测时和数值分开。[固定源码、原数据与作者报告](gap07_b_sources.tsv)

- **逐 SM 窗。** 公开许可版本 `dc22efcf` 的 `bench_tc.cu` 保留该原测实现（采集时发布为 `c6df191d`，默认的相同 launch；新版另有可选 grid 上限）。该程序 对一条累加依赖链用一 CTA 一 warp 做 8 和 40 个外层迭代，每次展开 16 条；差分得到 **73.9492 cyc/warp MMA**。吞吐 launch 为 148 CTA、512 threads/CTA（16 warp），每 warp 四组独立累加器，64 × 16 × 4 条指令，每 CTA 合计 65,536 条。每个配置跑三次，每次取各 CTA 周期中位数，再取最短的中位数。原表为 **0.0615007 warp MMA/(SM·cycle)**、**503.814 整数 op/(SM·cycle)**。同一测试程序用独立约 20 ms 的时钟校准窗，以各 SM 的 `%clock64` 对 `%globaltimer` 得 **2032.39 MHz**。换算 503.814 × 148 × 2.03239 / 1,000 = **151.5441 TOPS**。该值使用单个频率读数及 CTA 局部计时，保留四位用于复算。发布物未附按次温度、时钟曲线、三次原 span 或这次 INT8 内核的 SASS 文件。
- **整卡 event 窗。** xzwgit 提交 `4096252f` 同时报告名字清楚分开的 `int8_mma` 与 cuBLASLt INT8 两项均约 151 TOPS。前者每 SM 启动 8 CTA、每 CTA 256 threads（8 warp），每个外层迭代每 warp 运行 256 次有累加依赖的同一指令；先预热，以事件校准外层次数，再重复计时 3 次取最高整卡率。代码按 8,192/32 op/线程/指令计数，除以 10¹²。该历史版本共用浮点测试的单位字符串，作者提交明确标为整数 TOPS。没有该次取得的 CUDA 频率、迭代数、逐次 ms 或机器报告，不能从该项反算每 SM 周期。同作者 MIT 版本 `9393b78b` 的 README 第 60 行另明确把 mma.sync 与 cuBLASLt INT32I 放在约 149–152 TOPS 带内，B300 一项报 151 TOPS；视为同一来源。最新版汇总表的“INT8”栏被标为 cuBLASLt；只按有指令归属的历史记录引用。此事件窗和上一窗彼此独立。
- 原 ATH 的 128 项读回继续负责结果正确性。两个新来源只回答其各自的指令微测；不为旧探针追补时钟、功耗或报表，也不给完整 S8 GEMM 程序或其他板型的保证。

## G6　把 TMA tile 提到 32/64 KiB，或者换一组发射 warp，能测到什么？

**完成延迟。** 另一项具名 B300 SXM6 AC 实验（148 SM，程序独立测钟 2030.94 MHz）用一条发起线程做一维 global→shared `cp.async.bulk`，在 `mbarrier` 到达后等待完成。热窗先预触 64 KiB，反复用同一地址；跨址窗每次移 1 MiB，每个点各测 32 次并取周期均值。16、32、64 KiB 的热窗结果为 **482、616、875 cyc**，对应跨址窗 **1,293、1,516、1,770 cyc**。这里的单 CTA 内只发出 bulk copy 并等完成，没有并发的 shared 读 warp。源将跨址列命名为 HBM；没有逐次 cache miss 计数，保留实际发送地址的定义。[128 B 至 64 KiB 的十个实测点](gap07_b_tma_latency.tsv)

**四级流水的分母。** 每 CTA 只有 thread 0 发起，4 槽顺序复用，各槽有自己的 barrier。单 SM 顺序读 256 MiB，4、16、32 KiB 块达到 **14.1064、41.3636、84.5816 B/cycle**。同三种块在 148 CTA 全卡流式读约 8 GiB 时，CUDA event 给 **3,840.74、7,191.82、7,164.56 GB/s**；独立按各 CTA 周期中位数归一是 **13.0018、24.3562、25.5792 B/(cycle·SM)**。单 SM 和全卡不能互代。32 KiB 的点补充现有最大 tile 之外的一档；原问的读写共用路径、更高写压力下何时拖慢读，以及同段/异段竞争仍缺带并发读 warp 与 FFMA 中性对照的同一组测量。[三档原测](gap07_b_tma_rate.tsv)

**保持指令主体的调度对照。** CycleScope 对 B300 的 `sched_basic` 采用每 CTA 32 warp、64 轮、同一 stall-4 NOP 循环，改变活跃位图。在“warp 序号模 4”放置假设下，掩码 `0x11111111` 令八个工作 warp 集中到同一 SMSP。作者明确列出的 B300 数字是 VIADD 后一个 PC 每次执行积累 **128.0** 个归一化 `not_selected` 采样值（按每次 PC 执行计，不是单条 VIADD 的周期）。同研究的 `warp_issue` 对 H100 和 B300 分别取两遍样本，发布了两卡相同的码热单 warp 数据：连续 64 条 VIADD 为 **2.02 cyc/指令**，64 条 LOP3 为 **2.03**；32 对交替 VIADD/LOP3 是 **1.05**，VIADD/IMAD 为 **2.02**。两 warp/SMSP 的 2-cycle 类出现相继执行的 130 + 130 cyc 窗，或 holder 129、等待方 255 cyc。仅采用报告中点名 B300 或明确两卡相同的结果。其他掩码的详细摘录使用 H100 主列，不能据此填 B300 点。该组由研究者公开发布硬件测量摘录；所述逐 warp 记录在作者外置采集区。它回答分派位置、同类与混合指令在这些测试中的变化。原 issuer=0、worker=4 的固定指令/ILP 转折、并发曲线及重叠率仍无同条件新表。[探针对照及观察位置](gap07_b_sources.tsv)

## 给 R08 的落点

E40017/E40019 可收 P01 的固定地址跨度对照与 stall 分母。E20031/E20049 可收 P02 和 I02 的两种 INT8 测法，E20027 可收 P03 的大 tile 与不同带宽分母，E20015 可收 S01/S02 的已署名硬件观察。P02/P03 的正式链接采用同时带 Apache-2.0 许可和原测数据的版本；数据字节与采集发布版本一致。S01/S02 以 MIT 协议文档中的具名实测摘要为依据，仅就明确标有 B300 的测窗转述。FastPair 限讨论定位；FlashInfer 仓库代码的方法与合并说明中单独列出的未随档原表分开。此轮未改正式条目。[覆盖及发布边界](gap07_b_coverage.tsv) · [检索入口](gap07_b_search.tsv)
