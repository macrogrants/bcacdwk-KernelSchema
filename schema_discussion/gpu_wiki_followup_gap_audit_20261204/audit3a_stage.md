# R3 独立读者 A 在修订前的回执

实测起点 `/tmp/gpu-wiki-followup-r2-02wskdt3/gpu_wiki/microbench/nvidia/b300/`。隔离副本 385 文件，无 `.git`。19 道逐题原始记录、原始题面见 `audit3a_initial.md`、`audit3a_initial_questions.md`。在核原件前登记 SHA，随后以 `sha256sum -c audit3a_initial.sha256` 复核。作者题面 A01–A11 是先前作者出的题，仅自拟 S1–S8 属于本读者从零产生的题。正文未从另一名读者取答案。

## 初次检索与独立答全

|起点与题组|题数|首个 E 页相关|第一个 E 页独立答全|需另一个正文/范围来解题|全 Wiki 检索|无关 E 页访问|
|---|---:|---:|---:|---:|---:|---:|
|只给 B300 根目录，自拟 S1–S8|8|8|3|5|1|2|
|只给 B300 根目录，作者 A01/A02/A04/A05/A06|5|5|3|2|0|0|
|B300 两个叶起步，作者 A03/A11|2|2|0|2|0|0|
|Cute、PPU001、H100 PCIe、B200 各一个，作者 A07–A10|4|4|3|1|0|0|
|合计|19|19|9|10|1|2|

从专门指定的 B300 根单目录出发是 **13/13 首文相关、6/13 单篇独立答全**；加另两个 B300 叶为 **15/15、6/15**。所有题 17/19 在一层 README 后选中正文，S3、S6 经调度子目录的第二层。S2 为 scalar stride 对应的实测/地址覆盖额外搜 Wiki 一次，S8 替换 DSMEM 和距离等字样搜 B300 子树一次。S1/S2 在另外两篇各有一次折返。A05、A10 为点击同一篇两个位置。补点有价值的第二个正文不算折返，也没有把正文链接的题名当成给出了证据。

19/19 所报的关键数值或否定范围与独立源、可复算条件相容，未见方向或数量级错答。按更严格的工程语义，在只给初答的情况下，**18/19** 有明确的现有量或足够限定的边界。S1 的措辞仍不能用所选向量读同次字节与时长证明分子；后来确实能从原件补齐，故未算严口径完整。S3 的“下一个 SM”和 S8 的“物理距离分档”只可报告现有证据边界。S2 的满活动/对齐 4→8 个 sector 可由地址证明，而该精确标量步长 2 的实际请求计数仍缺同工况证据。S6 的普通标志发布耗时也没有因具名屏障的 38 cyc 而解决。未将这些负结果当新硬件观测。

## 回源与运行

`audit3a_verify.py`、`audit3a_verify.log` 包含真实运行的数字和进程退出码。用 ATH 公共 `search/get/derive`，未打开受限底层文件。旧代码、配置、论文、压缩归档和随 Wiki 的例子用固定作者文件；PPU001 `.hg` 从固定提交的 HTTPS raw 读取并以已有 blob SHA256 验证，访问发生在冷答冻结之后。全程未运行 Git。

- `/global_ld/1c19a791` 536870912 B、0.08723 ms、6154.52 GB/s；`/814c76c6`、`/34bb3059` 的 stride1/2 共用 256 MiB buffer，真正 moved 分别 256/128 MiB，0.06387/0.04630 ms，4202.71/2898.62 GB/s。三个 rounded-ms 反算各在舍入范围。另一组 2334/1583 的步长单位为元素，基线含部分 L2，未给同次 scalar 逐层 sector counters。v8 的 `/10ff58c7` 是偏移 32 B、6184.01 GB/s 的独立记录，所列 8 sectors/request 与几何全 warp 数不应混用。调用现有 `warp_addresses.py::covered`，在 32 B granule 上实算 32-lane scalar stride1/2=4/8；起始地址偏移 4 B 时 stride1=5；16 B/lane、stride1/2=16/32；32 B/lane、stride1=32。这些都是地址覆盖。
- cp.async `c:cp_async/ad2088c8`、`/25652efd` 的配置相同，各为 310378496 B、0.05072/0.05021 ms、6119.45/6181.85 GB/s。第二格带宽由完整精度时间得到，印值反算 6181.607。另从 Moral 归档三轮各 30 个相同配置原样本重算 LDGSTS/TMA 的 7024.05/6961.02 GB/s，Abiral 发布的 calibration JSON 与 `bench_tma.cu` 核对 32 KiB 616/1516 cycles 与 barrier 等待。1 GiB 四级同步/ca/cg/TMA 实测来自另一组 `f:cp_async_legacy/M022`。
- E20016 的 `c:grid_sched/001cbe72` 有相同 296 CTA 的 0.20168 与 148 个 SM；E20007 的 `i:fma.rn.f32/merged` 4.06 cyc；E20034 的 `i:bar.sync/merged` 38、`i:bar.arrive/merged` 29；E20023 两个 32-bit 环为 `c:dsmem/5e6c0f4f` 与 `/a5652521`。`c:nvlink_p2p/a7903131` 的 2167.5 ns/30.24 GB/s 是 peerDRAM→SMEM、NVLink，一 CTA、64 KiB，和 cluster shared 的指针环分属不同物理端点。后者不能用来填按物理距离的曲线。
- gpu004 `b300.measured.json` 和三份 repeat 的七样本中位逐列复算 64×8192×8192 的 302.47/336.11/328.40/335.72 TFLOP/s。ATH `derive peak_tflops --precision bf16 --operand-form ts` 给 2290.0 未降额 SS 及 2048.3 的 TS；4067.6 MAC/cyc/SM 是用整卡参照反解。2167.5 ns/call、65.5 cyc/MMA、跨 SM 峰值之类的数均不能替代整核 M64 时长。
- 原 atomic q、constant/gather/peer c、occupancy ladder q 与 CycleScope source/leaf 分开复核。两份 arXiv HTML 拿表 VII 的 0.759/0.217 与唯一 4.710 ms，3.16× / 201.44 ms 及 64 KB chunk 行分别从原表和原文读。PPU 源 `rows/TILE_H`、`big_h*MAT_C*2`、1000 次整核 event 共证实 A08。CUTLASS e8ecfad7，nvcc 13.1.115 / sm_90a 正例通过，显式 TMA C4/D16 命中 C/D alignment 断言，自定义 Auto C4/D16 命中 fusion 断言。`ptxas` + `nvdisasm` 在 sm_103 及 sm_103a 实际产生 `BAR.RED.POPC.DEFER_BLOCKING` 与 `B2R.RESULT`。
- 从同一份 Wiki 编译 pointer_chase 到 sm_103，CPU 自检 65536 项、262145 步、末项 40917；实机入口实际调用返回 77，宿主无 CUDA 设备，未复现历史 GPU 周期。额外未列入 19 题的地址样例完整运行，通过既有分组检查。

## 邻题检索与能力边界

另独立走六个 B300 叶 README 与父级，检查未专为作者题列的条目。以下不加入首次冷读的 19 题及命中率。

|起点|变化的工程问题|从目录看得到的去向和结论|
|---|---|---|
|arithmetic|BFFMA2 四 warp 的 55.704 如何换算？|E20009 `bffma2-fits`：满 lane 的两个元素/指令，111.408 elem/cyc/SM；与 2 warp-inst/cyc/SM 的另一 NCU 观测分开。|
|memory|用 4 B 索引的 ns/load 能否抄成默认策略 8 B 指针的 cycles？|E20002：默认缓存 8 B、256 MiB 为 664.89 cycles/load，独立 4 B 1 GiB CUDA event 为 346.230 ns/load，另有自己的 `.cg` 4 B/clock64 可运行示例。|
|scheduling|生产者只到达而事务尚未完成，能否离开等待？|E20036：到达和 tx 字节均归零；487 cyc/stage 是特定 ping-pong 往返；56 cyc 泛称出现自相冲突的证据标签。原 `q:arch/rates.latency.mbarrier_cyc` 标 deprecated，`q:code/facts._build_b300.mbarrier_latency_cyc` 说是 arrive/test_wait/往返混合别名。|
|tensor|dense S8 指令窗能否填 DRAM 整核 S8 GEMM 时长？|E20031 `dense-s8-warp`，8192 op/warp 指令；151 TOPS 是研究发的寄存器指令实验，另有单 warp 差分 73.9492 cyc/MMA；没有整问题输入输出窗。|
|measurement|曲线首点能否填 in-flight=64？|E20051 `axis-and-unit`，新首项 45.8，旧具名 64 是 130.5，缺轴不能用下标或相同数值补。|
|models|模拟器归零是否表示 completion 当周期？|E20102 `field-status`，4359 项的 337 个为未测结构回退；用完整 guard 和字段级别，不用 0 解释硬件时延。|
|microbench、nvidia、amd/mi308x|从父层找芯片；AMD 同一 dispatch 的 72.7% 与 3.7% 为何不同？|microbench→厂商→芯片按板型，H100 PCIe 与板型未注明的 H100 各有入口。MI308X 叶直达 E21503，72.7% 的 LDS 指令分母与 3.7% GPU 时间分母分别可查。|

报主管复核的四处是 E20017 的 moved/ms 和 sector 计数口径、E20032 的同配置重复观测、E20036 的 56 cyc 别名、E20023 的两种 peer。文稿改动由作者完成。审计报告中运行和复算均未修改正式 Wiki。

送修树的 canonical manifest 是 `audit3a_pre_repair_tree.sha256`，385 项，表的 SHA256 `143ad7a8babe7a8554d1ca064324a04a1eaaa950c10c66f0d679721c8cece60b`（纯相对 POSIX 路径，两个空格，LF 排序）。冷答里用 `./` 路径的同一输入签名 `d404d71a…`，仅 manifest 路径表示不同。修后正式共同候选仍需重新进给定目录、复算、逐文件签名。
