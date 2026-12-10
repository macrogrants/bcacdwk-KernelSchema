# 公开 B300 BF16 热缓存报告怎样读

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="one-launch"></a>

## 重新导入并找对这一份报告

先用 ncu --import "$rep" --page session 核采集器，再用 --page raw --csv --print-units base 读逻辑表头和单位行。Moral 发布修订 b6d72b97、采集代码 5f6902c5，34 份原件各一个 launch 和一个 pass。Session 为 2025.4.0.0 build 36690805，本地导入器为 2025.4.1.0 build 37053803。34 份都重用 ID 0、Context 1、Stream 7，应把报告 SHA 放在这组局部身份之前。

每个 tile 的时间和字节按同一报告 + action 求值，两份报告只在输入配对后比较。[改宽 tile 后流量和耗时怎样变化](b300-bf16-gemm.md#gemm-hot)

<a id="gemm-hot"></a>

## 改宽 tile 后流量和耗时怎样变化

4096³ 的相同输入、BF16 A/B、FP32 C、persistent 双 CTA，256×128 的 DRAM 读写是 43,549,696 和 67,417,088 B，时长 84,864 ns；256×256 对应 61,414,400、67,848,448 B 与 84,608 ns。同一 launch 的 (读+写)/ns 给 1307.584 与 1527.785 GB/s。8192³ 同样配对得到 4891.405、4174.923 GB/s，同时时长从 771.648 减至 557.536 µs。两形状的比较方向不同，须保留输入、通过校验状态与具体 tile。

每个 tile 的时间和字节按同一报告 + action 求值，两份报告只在输入配对后比较。[重新导入并找对这一份报告](b300-bf16-gemm.md#one-launch)

独立方法对照；内部原 case 的缺键继续留空。[若要区分 DRAM 与计算应补什么](../2025.4.1.0/b300-mxfp4-gemm.md#missing-metrics)

<a id="tma-byte-calibration"></a>

## TMA 路径与 DRAM 是否计同一批字节

独立单播校准的 useful 传输为 17,226,006,528 B，global TMA load 原计数相同，DRAM 读为 17,226,103,296 B。单个路径计数和整卡 DRAM 在该次 launch 有各自的边界。

校准报告的同 action、PTX 与发行头坐标；计数归整 launch。[报告 PC 的 PTX 与源码落在哪里](../../../../programming/sass/b300-blockscaled-mma.md#report-source)

<a id="replay-controls"></a>

## 两次相同名字的采集可比较哪些窗口

先记 replay 模式、pass、冷热状态、NVTX 过滤和计时边界。热缓存配对各有五次预热，application replay，cache 与 clock control 为 none；内部 MXFP4 则有输入重放和驱逐。CLI --launch-skip 数过滤命中，--launch-skip-before-match 数所有 launch。graph replay 的事件与单普通 launch 也分别取时间。

<a id="metrics"></a>

## 如何选择单位和分母

DRAM 的 .sum 是字节，.sum.per_second 是 byte/s。sm__throughput.avg.pct_of_peak_sustained_elapsed 以 elapsed 周期的持续峰值作分母；同一 throughput 的各 constituent 取最大。分别检查 metric 目录中可请求的键、原表是否有实际值、该值附什么单位。34 份中 28 份有读写总量，未采的字段留空。

<a id="occupancy"></a>

## 理论可驻留与实际活跃分别查哪里

原报告均有 sm__maximum_warps_per_active_cycle_pct，按 launch 资源给理论 occupancy。实际 active warp occupancy 要 sm__warps_active.avg.pct_of_peak_sustained_active，这组报告均缺。模型预测 0 CTA/SM 时还应读该次实际 kernel 的分配粒度、动态 shared、返回状态。

<a id="scheduler"></a>

## 为什么需要 eligible 和 issue 两项

eligible warp 的 per_cycle_active 观察调度器有多少候选，issue-active 的 sustained_active 表示活跃周期中能否发射。两键在 34 个真实报告里均缺，不能用较高理论 occupancy 重建。需要判断是否依赖阻塞时先补同一 kernel、同一采集窗的实值。

<a id="classifier"></a>

## 诊断分类器的判词受哪些缺省值影响

AKA 工具 18 个 emit 分支经 CPU 正反输入复演。真实 34 份仅有其所需 24 输入中的 5 个，给出 A-high 6、K-medium 3、其余 25 无 emit。A-high 六项是刻意只用一个或两个 SM 的 UMMA 探针。F 在高 FMA 比例且 tensor 缺键时也可触发，须先检查缺省行为再归因。

<a id="hotspots"></a>

## IAction 能解出一条指令就有动态样本吗

34 个 action 共 9209 个 metric/report 项，2324 个带实例关联 ID，按报告与各自反汇编绝对地址求交均为空。以 launch__block_size 的 ID=0 请求 sass_by_pc 能解码函数入口，但这个 ID 来自 launch 实例；没有把 block_size、时间或 DRAM 字节分给该指令的依据。本组没有 pcsamp 命名指标。

九份 BF16 各以自己的报告和函数核静态位置，五种符号文本。[没有 lineinfo 时最多知道什么](../../../../programming/sass/b300-blockscaled-mma.md#report-limits)

<a id="active-cycles"></a>

## CycleScope 的 active.max 能与 duration 互换吗

CycleScope 固定 8cc965b1 的 full_gpu/reference.tsv 有七个 suite 共 500 个具名 case，每个有三次 active.max 的摘要，环境登记 2026.1.1.0。CUF-DSL-BS-SM103-C04 的 min/median/max 为 32772/33190/33219 cycle；active.max 取各 SM 活跃周期中的最大者。该 suite 未随每个 case 交付原 rep。五个独立 trace 中只有一组名称/几何相同，trace 与 NCU ordinal 仍不同。此段仅用作窗口比较。

<a id="other-captures"></a>

## 只有作者摘要或路径时怎样保留事实

FlashKDA 已取得公开决策和条件，六个具名 NCU 文件在三个固定树均缺。应分别引用作者交付的汇总和缺件状态。PR 附件、作者机的本地路径、无目标许可的表各自留在相应来源索引。

[采集 worker](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/scripts/profile_gemm.py#L76) · [2025.4 指标命名](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-naming-conventions) · [独立 suite 原摘要](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv)

编辑原证索引。[r08_b_launches.tsv](../../../../../r08_b_launches.tsv) · [r12_b_reports.tsv](../../../../../r12_b_reports.tsv) · [r12_b_correlation.tsv](../../../../../r12_b_correlation.tsv) · [r11_b_rules.tsv](../../../../../r11_b_rules.tsv) · [r09_a_reference.tsv](../../../../../r09_a_reference.tsv)
