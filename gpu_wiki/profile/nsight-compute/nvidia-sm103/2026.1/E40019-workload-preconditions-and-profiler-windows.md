# E40019　B300 自测怎样区分无效输入、真实停顿与计时窗口？

<a id="workload-preconditions"></a>

GPU2 的 18 种输入工况中，最短输入重复 3 次，默认快照与 `deep + SASS` 快照均得 **20 行：19 PASS、1 INVALID、0 FAIL**。唯一 `INVALID` 是本想构造半 warp 谓词空转的 `K2`，实测平均 32 threads/inst 超过前置上限 28——它虽有实际性能读数，但不能检验“半 warp 空转时分类器应如何判”。`FAIL` 仅在工况前置成立且分类器输出违背预期时触发。[各窗独立的输入、前置、结果与计数](E40019-selftest-cases.tsv)

设备身份按出处保留：开发报告将 **GPU1** 记为 **B300 / GB110（`sm_103`，CC 10.3，148 SM）**，而同机 `nvidia-smi` 显示 **L20D / CC 8.9**（作者另核 device query=103、NCU 芯片 GB110、设备属性 10/3）；GPU2 两份结果文件只给 ordinal 2、编译目标 `sm_103a` 与工具模式。本组采集系列仅知 **NCU 2026.1**，缺原 Session、UUID、精确 build、锁频与 replay 设置；GPU1 参考/早期基线与 GPU2 最终窗各自独立。

附表列口径：`GB/s`、`TFLOP/s` 来自独立程序 event 窗，`gpu__time_duration.sum_ns` 为 NCU 单 launch；SM/L1/L2/DRAM throughput 取各单元 `avg.pct_of_peak_sustained_elapsed`，tensor 取 `active`。`program_grid_x_for_148_SM` 与 `block_x` 按微核发布规则代入输入推算（不同于原 Session launch 属性）；`NA` 表示该快照未提供。`manifest_preconditions` 是清单检验式，早期快照的实际判定应看该行的 `precondition_ok` / `verdict`，不能假定各修订一直采集同一组字段。

<a id="synthetic-mma"></a>

## Tensor active 93.78% 的核究竟执行了什么？

`st_mma` 每 CTA 128 线程（4 warp），各 warp 执行 20,000 轮热循环；每条 `mma.sync.aligned.m16n8k16.row.col.f32.bf16.bf16.f32` 由整 warp 共同完成（BF16 输入、F32 累加，计 `2 × 16 × 8 × 16 = 4,096 FLOP`）。工况 C/G 每 warp 每轮分别跑 4/1 组寄存器累加链，grid 分别为 `8 × 148 = 1,184` CTA 与 `148` CTA（几何与独立链数同时改变）。G 用寄存器链构造供数受限对照，真实 GEMM 的 TMA 延时需另测。

| GPU2 窗 | C 应用 TFLOP/s | C 单 launch ns | C tensor active | G 应用 TFLOP/s | G 单 launch ns | G tensor active |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 默认 | 532.95 | 2,922,176 | 93.78% | 142.55 | 342,368 | 24.75% |
| deep + SASS | 532.88 | 2,914,912 | 93.74% | 142.62 | 342,240 | 24.75% |

工况 C 的逻辑工作量为 `1184 × (128/32) × 20000 × 4 × 4096 = 1,551,892,480,000 FLOP`，除以 `532.95 × 10¹² FLOP/s` 得 event 均时约 **2.912 ms**（GPU event 为 5 次预热后 20 次启动均值，NCU 列仅 1 次 launch）。该核只在累加触及哨值时写出以防裁剪，不提供完整 GEMM 输出正确性；两窗均判 PASS，但首条建议分别是“减少冗余”与“查 `math_pipe_throttle + wait`”。

另一路 `tcgen05` 的 2,290 TFLOP/s 除以 532.95 约 **4.30×**，但两路指令不同，不能将此商当作原指令路径可获得的加速。[校准字段与 active/elapsed](E40017-calibration-denominators-and-metric-scope.md#calibration)

<a id="comparison-basis"></a>

## before/after 报更快，比较的是哪个窗口，有多少正确性样本？

这组报告先取双方都有的非零应用 TFLOP/s，其次取应用 GB/s，最后才取单 launch 的 NCU duration。两侧都没有共同基准时结果为 n/a。吞吐用 (after−before)/before，时长用 (before−after)/before，严格超过 +1% 或低于 −1% 才判更快或更慢。先对齐输入、核、计量单位和窗口，再用独立重复观察波动。

| 单独构造的 before → after | 该报告怎样读 |
| --- | --- |
| 应用 100 → 110 GB/s，NCU 100 → 120 ns | GB/s 优先，应用窗高 10%。同一列的 NCU 时长增加 20%。 |
| 仅有 NCU 100 → 80 ns | 时间减少 20%，固定工作量的速度比是 100/80=1.25×。 |
| after 正确性 0/1，或 `bench_valid=False` | 输出 INVALID，即使吞吐升高。 |
| 正确性缺失或 0/0，吞吐 100 → 200 GB/s | 仍可能显示 EFFECTIVE，0/0 甚至可显示 [OK]。有效样本数为零，保留速度读数，正确性待验证。 |

真实的 `st_stream` 摘要在 grid 111 → 1,184 时报告 **3,645 → 6,474 GB/s**（约 +77.6%）。摘要没有这两次的完整输入、原行和匹配的 NCU 时长。若要据此认定优化，需看同一输入上非零个参考样本、误差容限与双方计时，保留实际采用的基准。

## 哪些比率会把有用工作量看反？

| 实际问题 | 在哪一次看到什么 | 下一步取什么 |
| --- | --- | --- |
| 几乎没有 L2 流量时，hit 能否大于 100%？ | GPU2 默认的 B_fma_sat（8 条 FFMA 链，20000 轮）和 K1_div_branch 的 L2 throughput 各为 0.00%，原样报 `lts__t_sector_hit_rate.pct`=455.92% / 507.87%。作者解释为 L2 请求稀少时分母退化；0.00% 是显示精度。 | 保留原读数但排除其作为有效 hit 比。要归因需同窗 hit sectors、查询的 sectors、其他引擎活动及重放信息。百分比本身无法还原分子、分母或确定哪一 pass 出错。 |
| shared 管线很忙，有效带宽也到顶了吗？ | GPU1 早期 J_bank 的 L1/TEX throughput=99.78%、DRAM=0%。GPU1 报告另测 float 元素 stride 1/8/32 的有效带宽分别为 26.02/4.79/1.20 TB/s，首尾相差 21.68×。 | 对固定有效读字节、布局和 launch 测时，另查 shared requests/wavefront/conflicts。99.78% 是硬件忙碌字段；不能据此把收益限在 0.22%。 |
| 热点 atomicAdd 为何没有 ATOM？ | GPU1 报告的 float atomicAdd 丢弃返回值，热点核记录 ATOM requests=0、RED requests=606,208。独立 event 基准把 slots 从 1 扩到 1,048,576，0.657→193.6 Gatom/s，约 295×。GPU2 默认分散态单窗 L2=76.72%、DRAM=0.52%。 | 合看 ATOM 和 RED 两类 requests，查地址分布及同路径有用操作/s。一个 warp 归并或一条请求可服务多个线程，不能用 606208 代线程操作数。lg_throttle 本身也不量竞争地址数。 |
| 分支与谓词的标签可信吗？ | GPU2 K1/K2 都取 2,000 轮。默认 9.53/16.71 TFLOP/s，NCU 1,019,968/583,552 ns；deep 9.52/16.67。K1 PASS、K2 INVALID。GPU1 叙述里 K1 平均 17.51 threads/inst、branch uniform=60.02%。 | 先用 threads/inst 和 branch uniform 确认分支确实制造预期 regime，SASS 区分分支和谓词；GPU1 的两个原数不外借给 GPU2。 |

这里的 atomic 吞吐基准按 `blocks × threads × 内迭代 / event 秒` 计线程原子操作；FP32 热点累加会失去整数精度，作者只在含预热的 `want < 2²³` 时报告严格计数检查。实际 1,184×256×64=19,398,656 次/launch，25 次共 484,966,400 次，已经越界。吞吐有记录，完整计数正确性在此条件下未判。

独立 bench 的速率还可能来自解析。输入 `RESULT kernel=st_stream ms=0.49040 GB/s=3284.25`，应取 0.49040 ms 与 3284.25 GB/s；旧的相邻单位匹配曾把 ms 的值读成 GB/s。现在的键值解析区分二者，shared 专用的 `shared_GB_per_s` 也不进入 DRAM 带宽字段。若程序打印多个不同速率，保留原单位并核对它们属于哪一个 kernel。

<a id="shared-stride-reference"></a>

## 同一个 shared 读核把 lane 跨度从 1 改到 32，时间和 stall 怎么变？

在 Abiral Shakya 的 B300 SXM6 AC 参考数据中，`smem_bw_kernel` 每次向每个 lane 加载一个 32 位 word，256 轮、每轮 16 次 `ld.shared.u32`。对于同一个 warp 和同一条读，word 下标是 `lane × stride + warp × 7 + k × 128`。bank 号取 word 下标模 32。stride=1 覆盖 32 个 bank，stride=32 将 32 个不同 word 放在同一 bank。两次 launch 均为 grid 148、block 1024、动态 shared 131,136 B/CTA，核名过滤后分别跳过 0 和 5 次匹配，只采下一次。

| stride（word/lane） | 整核 NCU duration（ns） | MIO throttle | Short scoreboard | Long scoreboard |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 70,368 | 11.62 | 0.52 | 0.00 |
| 32 | 2,074,912 | 573.36 | 18.00 | 0.00 |

三列均取 `smsp__average_warps_issue_stalled_<reason>_per_issue_active.ratio`（依次为 `mio_throttle`、`short_scoreboard`、`long_scoreboard`）。分子是全测窗累计等待量（warp·cycle，含未发射周期），分母是 SMSP 发生发射的周期数（issue-active cycles）；GB110 字典将 `smsp__warps_issue_stalled_<reason>.sum` 定义为累计等待 warp、`smsp__issue_active.sum` 为有发射的周期数，两个 2026.1 发行包的 `WarpStateStats` 均把该 ratio 标为「Warp State (All Cycles) / Cycles per Instruction」。同一 warp 多拍等待会被重复累加，ratio 综合各 SMSP 实例。

因此 **573.36 是累计等待量按发射活跃周期归一的比率**，不代表任一时刻同时等待或常驻的 warp 数。例如某构造窗共 32 拍、每拍 8 个 warp 等待，若全窗仅 2 拍发射指令，则比率为 `256 / 2 = 128`，而每拍实际只有 8 个等待 warp。各原因的指向：`mio_throttle` 表示等待进入 MIO 指令队列，`short_scoreboard` 表示等待 MIO 操作数依赖（如 shared 读），`long_scoreboard` 跟踪 L1TEX 管线依赖（此处显示精度下为 `0.00`）。

`2,074,912 / 70,368 = 29.49×` 是整核耗时比。若要复算 shared 冲突占比，仍须该 action 的原始 conflict 与 wavefront 计数，耗时比与 stall ratio 都无法推出这两个数。[对应计数和方向分母](E40017-calibration-denominators-and-metric-scope.md#gb110-shared-rule)

发布者的同一份 NCU 摘取表有 **20 个具名 launch 工况**，包括不同输入或匹配序号下的同名核。附表保留全部 20 行的核名过滤、匹配序号、几何、时长和这三项 stall。各行对应一次单核采集；发布脚本设置 `--clock-control none`，没有在摘取表中保存采集版、UUID 或原 Session。全部 20 行均缺无方向 shared 两计数、ATOM/RED 两请求、threads/inst、branch uniform 以及 tensor active/elapsed 这八个目标字段。GPU1 的 21.68× 有效带宽比、GPU2 的两个自测窗和这里的 29.49× 各自有独立输入与分母。[20 个工况的本地附表](E40019-b300-reference-launches.tsv) · [参考数据许可](ChewingOn-LICENSE.txt) · [Apache-2.0 固定版参考数据](https://github.com/AbiralShakya/ChewingOn_RackScaleSimulation/blob/dc22efcfbe84dcb50da02d08b02debd094c7c2bb/calibration/results/b300-sxm6-ac-sm103/ncu_reference.json) · [核名过滤与启动选择](https://github.com/AbiralShakya/ChewingOn_RackScaleSimulation/blob/dc22efcfbe84dcb50da02d08b02debd094c7c2bb/calibration/scripts/ncu_reference.py#L102-L126) · [地址、循环与 launch](https://github.com/AbiralShakya/ChewingOn_RackScaleSimulation/blob/dc22efcfbe84dcb50da02d08b02debd094c7c2bb/calibration/src/bench_mem.cu#L287-L318)

## 同一元素数为什么给出两个带宽？短核为什么要保留重复？

GPU2 默认 layernorm 的两行都是 67,108,864 个 FP32 元素。每行由一个 256 线程 CTA 处理，算法记三读一写，逻辑分子均为 4×rows×cols×4=1,073,741,824 B。65,536×1,024 的独立 event 带宽是 4,637.18 GB/s，4,096×16,384 是 3,683.09 GB/s。NCU 分别报 230,560/291,744 ns，L1 throughput 57.07%/16.44%，分类 compute_bound/latency_bound。长行改变每 CTA 工作量、调度规模和片上复用。要算 HBM GB/s 另取同 action 的 DRAM bytes 与 ns。正确性只用 host 参考抽查第 0 行，未验证其他行。

短核是 FP32 streaming 输入，4 MiB 为每个数组的容量，两读一写的逻辑分子为 12 MiB。GPU2 默认三行 duration 依次为 6,080、6,016、5,728 ns，三次都高于 5 µs。三行必须独立检验，不能拿一次值作为三次阈值结果。GPU1 的另一次背景负载使应用 `st_stream` 从 6,475 降至 3,277 GB/s，开发报告记每个 NCU launch 仍约 243 µs。应用吞吐要在相同竞争环境、独立 event 窗比较；不能由这一次推断 NCU 永远免受竞争。

GPU1 无 SASS 的早期快照有 10 PASS / 7 FAIL / 3 INVALID；同卡另两个开发阶段依次为 13/6/1、18/1/1。GPU2 的 19/0/1 为另一 ordinal、不同阶段。它们描述该套分类器的预期与前置条件；更换模型阈值、编译器或卡后，需先确认输入再次达成所问工况。[B200 的 profile 与独立计时](../2025.4.0.0/E40003-range-replay-and-kernel-filters.md#profile-versus-harness) · [CycleScope 的独立 2026.1.1.0 周期表](../2026.1.1.0/E40009-active-cycles-case-identity.md)
