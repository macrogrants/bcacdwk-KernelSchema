# R6-B · 算子设计 Wiki 送排页单

供 R7/R8 作者取稿。送排 39 个主题页和 1 个静态导读。各表首列是目标文件，表题指定唯一执笔岗。六份旧稿 W01–W06 均原址修订。R1–R5 各轮 3、10、17、2、2 份文件的冻结摘要、六稿的字节摘要均已核合。此单供协调人按「原件定位＋候选判断」合单，合单后冻结。[冻结记录](handoff.md) · [旧稿摘要和原件路径](sources/R2-A/cases.md)

**回源约定。** A01a–A15b、X01–X05 指 Atrex Kernel Agent / Alibaba Group 的 `bf5557ac04f6ff9988901d511cf25e1cbe61a1bc`，各 ID 在 R2-A 有路径、blob、字段或源码行。Athanor 指 `4b36474c3b9525e96d13427d5a241792c306bb60`，以下该仓短路径从 `b300kb/` 起算。KernelSchema 固定 `ef24b7f7b793cc5954e1bc14d65620f6ee82119d`，Q、G、V、K、S 分别沿用案例路径表中的 QSA、分组 GEMM 实现、向量加、稀疏注意力实现、分组 GEMM 设计。正文引用时展开为提交＋路径＋字段或行号。W 编号只标工作树旧稿。[R1-A 筛选范围](R1-A.md) · [AKA 固定路径](R2-A.md) · [Athanor 路径与测法](R1-B.md) · [案例路径表](sources/R2-A/cases.md)

H、P、T 沿用 R4-A。R5B-K、R5B-S、R5B-P 分别指实现、设计和指标，均保留前缀以区别早期同号选件。原件短号如 P88、PY-A、NP 可在两份索引查到发布者、版本、章节、散列及权利。下表列应刊的判断与最近出处。微测的样本条件及复算以 R5-A 对应原行表为准。[R4-A](R4-A.md) · [R4-B](R4-B.md) · [R5-A](R5-A.md) · [R5-B](R5-B.md) · [R2-B 原件索引](sources/R2-B/originals.tsv) · [R3-B 原件索引](sources/R3-B/originals.tsv)

## R7-A · Hardware

| 目标文件 | 主 ID 与拟用段落 | 原件及随页边界 |
| --- | --- | --- |
| `wiki/hardware/L20D.md` | **W01 原址保留。H01、H02、H04–H07。** 旧 9–13、18–26 行保留 QSA 与 GEMM 两次可见资源，缓存另列。3–7、30–36 行改写身份、驻留和缺证。用 CC 10.3 上限判断 120 KB/CTA 时能否双驻留。旧向量加工作量和掩码归 P19–P20，006 归 R5B-S05，FTZ 归 P18。 | Q 的同次 `profile.json:4–16`、`summary.json:2–7` 给作业 `dv_17b5efef6a3b`、CC 10.3、148 SM。G 的 `performance/ncu/result.json:19–26,730–755`、`0.csv:4–10` 给 warp 32、L2 132644864 B、启动属性及该实例分配。三实例表由 R5B-S03 保管。V/`environment.json:2–31` 的 `total_memory_mb=274113` 保留缓存身份和原单位。CAP §5.1 表 30–32 单列架构上限。DRV 附录 A 5030–5039、5680–5684 仅见 L20 与 B300 SXM6 AC 等条目。L20D 额定 SM、容量、带宽及分区缺对应 SKU 修订与同次身份。 |
| `wiki/hardware/athanor-grid-20260812.md` | **H03、R1B-DEV-G。** 题为「2026-08-12 网格采集（CUDA 报 NVIDIA L20D，作者标 B300）」。L20D、B300 两旧页均互引本页。微测页自带两标签与必要工况。 | `sources/memory/results/grid_sched_raw.jsonl:1` 的 props，`evidence/probes/arch/grid_sched_probe.cu:263–275` 的取字段处，`sources/sync/grid_sched-b300-2026-08-12.yaml:3–7` 的作者标签。随页列 CC 10.3、148 SM、233472 B/SM、L2 132644864 B、两项 launch 属性为 1。以 R1-B 的四阶段前后检查接到同批。分区、物理 SKU、驱动及构建摘要未定。 |
| `wiki/hardware/B300.md` | **W02 原址保留。H08、H09、H17、R1B-MODEL。** 旧 3–5 行保留 FP32 dense CUDA Core 的分母，7–12 行补出处，分列第三方满卡情景和原空字段。另段讲由吞吐折算占用周期的前提。 | A01a `facts.peak_compute:24–31,compute_units:83–100,provenance.sources:106–113` 记载 HGX 的 600÷8=75 TFLOP/s，160 SM 属架构分析，每 SM 共享内存为空。H01、H07 分别给型号拼写和架构上限。Athanor `sources/compute/pipe_occupancy-derived-b300-2026-08-09.yaml:21–36` 的 1024 B ÷ 177.5 B/cyc/SM ≈ 5.77 cyc 须随作者的 `refuted` 标识，只作模型假设史。 |
| `wiki/hardware/B200.md` | **H10–H11。** 怎样权衡 L1/纹理与共享内存的 carveout，TMEM 累加器按哪种几何寻址。 | A01b 的 148 SM 仅引 B200 第三方分析。BW §1.4.2.3 的 B200/10.0 示例，A02a 与 PTX 9.5 §9.7.18.1 的 128 行 × 512 列 × 32 bit 限相应 `sm_100a/sm_100f`。分配规则引 P13。 |
| `wiki/hardware/MI308X.md` | **H12。** CDNA3/gfx942 的算子读者可接 R5B-K08、P23–P25。卡级分母只写缺项。 | A12a 的 `compute_units.sm_count/cuda_cores`、`peak_compute[].unit_kind` 混用 CUDA 模板。缺 AMD 该 SKU 的 CU 数、矩阵/向量精度与稠密度规格。 |
| `wiki/hardware/MI355X.md` | **H13。** CDNA4/gfx950 的 LDS 视图案例引 R5B-K09。预算与驻留保留缺项。 | A12b 的 `facts.memory/compute_units` 仅有 provenance，峰值单元名有歧义。缺该 SKU 的 CU 数、每 CU 的 LDS、封装容量和峰值规格。 |
| `wiki/hardware/GeForce-RTX-5060.md` | **H14。** 本次 OpenCL 可见 30 compute units，用来标注并行规模。 | R3A-5060 原 JSON 958–974 行，2026-10-20 10:40:30 UTC，驱动 615.71.09。`NVIDIA CUDA` 是 OpenCL 平台名。原值速率归同卡微测页。 |
| `wiki/hardware/Apple-M1-Pro.md` | **H15。** 同一属性在这次 Apple GPU 运行报 16，实际驻留工作组数仍缺资源字段。 | R3A-M1PRO 原 JSON 808–824 行，2026-10-20 12:33:15 UTC，OpenCL 驱动原字段 `1.2 1.0`。16 与 30 缺跨厂商等效单元定义。 |

## R7-B · Programming

| 目标文件 | 主 ID 与拟用段落 | 原件及随页边界 |
| --- | --- | --- |
| `wiki/programming/cuda-cpp/13.1.1/dependent-launch.md` | **W03 原址保留。P04–P05。** 旧 3–9 行保留同流触发、提前准备和消费前等待。11 行补归档，13–19 行缩为行级 A/scale 发布缺件，转 R5B-K07。 | PDL §4.5.1–2、T 3882–3892、E 432–467、PTX `griddepcontrol.wait` 26390–26413。写 CC≥9.0、各前驱 CTA 触发或退出，以及后继读取前驱写入的条件。 |
| `wiki/programming/cuda-cpp/13.1.1/resources-and-build.md` | **P01–P02、P18。** 从每块动态 opt-in、函数配置和驻留估计，接到实际编译组件、目标镜像和函数。W01 的 FTZ、W05 的 128 位读、B200 案的 WGMMA 各写缺哪份构建证据。 | R 3997–4002、4260–4267、9310–9363，V、CV、MAC 38–51。写该 CCCL 非 Clang 分支的 CUDA/PTX 对应。BIN §2.2、NU 1478–1488 分辨链接前 PTX、多目标 fatbin、最终 cubin/SASS。FTZ 另缺选项与临界输入。 |
| `wiki/programming/ptx/8.8-9.0/tcgen05-forms.md` | **P06、P08–P10。** 按修订分节排 FP4 分块、lane 内 load-reduce、MMA 发起线程与跨线程交接。形状表保留 CTA group、M、N 步长、K 下标及 target。 | P88 表 40、P90 表 39 的 dense 非 `.ws` K=96 对应双 CTA 的 M=256 形态及 `sm_103a`。P88 35786–35829 单列 `ld.red` 的目标、每 lane 多列和独立的 32 位结果。P90 表 46 与 §9.7.16.11.1 单列组 2 的活跃 peer、两侧 fence 和中间定序。A02b/c、A06a 由各条原定义校正。 |
| `wiki/programming/ptx/9.5/targets-and-tmem.md` | **P03、P07、P13。** 分基线/a/f 目标、该版 FP4 单 CTA 形状和非 exclusive TMEM 的列分配、寿命。与上一页互引修订差异。 | 本地定版 PTX 的 `.target`、表 48 和目标注记、`tcgen05.alloc/dealloc` 40677–40692。CCCL F 33–56。K=96 的单 CTA、M=128、N=8..256 步 8 限列出的 103a/107a。9.5 的原件散列见 R2-B，未与在线归档逐字比对。 |
| `wiki/programming/cuda-cpp/cutlass-4.2.1/layout.md` | **W04 原址保留。P16。P17 仅作未定修订的 C++ 线索。** 保留旧 3–11、21 行的元素偏移及行尾填充，缩 12–19 行示例。23–25 行补入已取得的 4.2.1 章和头。 | CPP-D 305–325、CPP-H 164–175、332–349，X05 并入。随页保留 (4,2) 中同一坐标的 6/5/7 元素验算。C、CVER 另标 FlashInfer 0.6.8.post1 捆绑 4.4.2。A06b `payload.sections[1,2]` 的 SM90 风格 EVT 只指向叶子、访客和输出类型。实例与头文件修订待定，该旁注不归入 4.2.1 契约。 |
| `wiki/programming/cute-dsl/4.6.1/guarded-copy.md` | **W05 原址保留。P11、P14–P15。** 保留旧 3–21 行的地址与先保护后建视图、23–25 行的作业绑定。27 行旧缺项更新为已核 4.6.1 选择规则。 | PY-A 331–422 的位宽、静态 shape、共同布局和两端对齐。D 195–267 只标 4.4.2。Q 的 `input.py:446–448`、`qsa_preprocess.py:145–174,294–324`、同次 `profile.json:274–278`。随页保留 packed 偏移 `8208r+16q`、行距改 2056 个字时应为 8224 B、最后一组含计数的反例。机器宽度引 P18。 |
| `wiki/programming/cute-dsl/4.6.1/tiled-mma.md` | **P12。** 工厂以 A/B 类型、主序、累加类型、CTA 组及 (M,N) 选择对象，发起谓词另接 P09。 | PY-E 124、PY-M 1037–1206。保留 F16/BF16 同型的 K=16 和 TF32/F32 同型的 K=8 分支。A06a 未给实际调用点与 lowering，死锁归因待证。 |
| `wiki/programming/triton/3.7.1/masked-tail.md` | **W06 原址保留。P19–P20。** 旧 3、17–38 行保留两读一写与三种指针语义，5–15 行用固定分派，42–43、46 行留契约与定版，44 行流程删除。49 行失效出处改为固定 Git 路径。 | Triton 3.7.1 `core.py:2149–2191,2224–2261`，V/`task.md:3–11, schema/dispatch.md:5–16, eval/reference.py:7`。保留 12N 逻辑 B 与 N=1025 的尾块，重叠域及 006 七例的归属见 R5B-S05。 |
| `wiki/programming/triton/3.7.1/dot.md` | **P21。** BF16×BF16 与 `input_precision` 的作用域。 | TR-D 2048–2055 将参数限定于 F32×F32。A13a 的 B200 历史构建缺 Triton 版本、输入与指令位置。相关构建判据引 P18。 |
| `wiki/programming/gluon/3.7.1/wmma-layout.md` | **P22。** AMD 的 A、B、acc 要满足哪些父布局及版本检查。 | TR-R 7–17、TR-V 12–30、TR-L 121–125。列 gfx1200/1201 的 v2 与 gfx1250 的 v3，说明 `rdna4.wmma` 对 v2 的要求。A12c 的 Wave32 lane→fragment 具体映射缺目标 ISA。 |
| `wiki/programming/flydsl/0.3.4/layout-copy-lds.md` | **P23–P25。** 按元素位宽重解释 layout，按线程和值布局划分 copy，按 leaf 核对静态/动态 LDS 预算。 | AKA A05a 指南 §§5.1、5.2、7 及 S1/S6/S8，署该指南核对的 0.3.4 wheel 和提交，另版 gitlink 单列。MI308X/gfx942 示例限前端。尾组可读性、gfx 指令宽度分开。MI355X 的版本未知负例仅链接 R5B-K09。 |
| `wiki/programming/triton-for-sail/43b5295/aiu-lowering.md` | **P26，仅引及缺口。** ZW-M890P 所报兼容标签的用途，目标 AIU lowering 所缺材料。 | A13b 的 `payload.problem.target/sections`、gitlink `reference-projects/triton-for-sail@43b5295484f94b1255aaafe467260eadd0f93a54`。缺目标树测试源或该构建报告。`sm_89` 不提供 Ada 资源，也无与 PPU0015 对应的设备凭据。 |

## R8-A · Microbench

每个数字段在页上保留运行/批次、设备原字段或缺项、操作与输入、并发、预热/缓存、计时器起止、轮次/择轮、原字段、单位及原行。换算紧邻原值给分子、分母和公式。下表的成对值按 ID 顺序排列。R1B 行号指上游文件，三张 build5 打印表均在该固定树的 `evidence/untracked/measured_build5/`。可直接用 R1-B 的署名事实投影和 R5-A 的自写复算表排版。[24 行观测与身份索引](sources/R1-B/observations.tsv) · [同次配对与计时范围](R4-B.md) · [原值、分母与冲突校核](R5-A.md)

| 目标文件 | 主 ID 与应随页的原值或测法 | 原件及允许的对照 |
| --- | --- | --- |
| `wiki/microbench/athanor-runs/grid-sched-20260812.md` | **R1B-WAVE-148 / R1B-WAVE-149、R1B-LOCAL-CTA / R1B-LOCAL-CL2、R1B-GRID-148 / R1B-GRID-2368。** 页首写「CUDA 报 NVIDIA L20D，作者标 B300」，引 H03。尾波段留 75.68/144.736 µs 的 5 次 Event 中位及最快轮的 Event 与 CTA 跨度。局部同步留 55.938/421.813 cyc/barrier。协作网格留 2288.03/11803.64 cyc/barrier 及独立 Event 差的 1.1255/5.7395 µs/barrier。 | `sources/memory/results/grid_sched_raw.jsonl:1,8–9,236,239,95,110`。同版 `evidence/probes/arch/grid_sched_probe.cu` 的 wave/localbar/gbar 段。分别标 1 CTA/SM 跨尾波、开关两相各取跨 CTA 的最小中位、作差除 4000，以及各相取 Event 最快轮的 CTA 中位、作差除 3200。µs 列保留自身 Event 分子，各段只作组内比较。 |
| `wiki/microbench/athanor-runs/async-and-burst.md` | **R1B-ASYNC-D0、R1B-ASYNC-D1、R1B-ASYNC-D2、R1B-ASYNC-D60** 单列 GPU2 group 4 的 delta/skew/probe 四行，probe 均值 339.01、57.03、339.01、57.00 cyc。**R1B-MMA-R2、R1B-MMA-R3、R1B-MMA-R4** 保留 R=1 起点、每 burst/每 MMA 均摊与三段差分 45.53、46.51、45.50 cyc/新增 MMA。**R1B-TMA-LAG、R1B-TMA-WAIT** 保留 p(8)、p(16)、[p(16)−p(8)]/8 及 59.43/65.00 cyc/新增指令。 | `evidence/raw/memory/async_occupancy_raw.txt:872–874,919–921,933` 和同目录 `async_occupancy_run_audit.json:38–49`，四档为 4000 轮均值，缺组 4 无复制对照。build5 的 `issueslot.txt:4–9` 和 `evidence/probes/arch/issue_slot_probe.cu:77–104` 表明 commit/wait 在窗内。随页列作者汇总 45.51、同日 45.5、异日报告 45.8 与三点算术均值约 45.8467 的出处/差异，汇总算法缺原累计数。TMA 见 `tmaissue.txt:9–10,20–22` 和 `evidence/probes/arch/tma_issue_probe.cu:52–117`，两种等待边界分别画定。只有 MMA 段配到 KEEP。各段没有设备名，同期资料按 R1-B 各自归属。 |
| `wiki/microbench/athanor-runs/reads-and-cache.md` | **R1B-LD-V1 / R1B-LD-V4、R1B-CONST-2K / R1B-CONST-8K、R1B-CARVE-0 / R1B-CARVE-100。** 向量读 536870912 B，0.39568/0.08723 ms，1356.83/6154.52 GB/s。单线程常量链 39.00/92.95 cyc/load。偏好 0/100% 的离散阈值 (224,240] / (24,28] KB（1024 B）。**R1B-PTR** 另段仅存指针环方法及署名表值线索。 | `sources/memory/results/global_ld.jsonl:1,3` 与 `constant_cache.jsonl:2–3` 的 `provenance.clean_raw`，分别为 30 次 Event 最短轮与 4096 步每步周期的 30 轮最小。build5 `carveout.txt:2–6,14,16,20` 的 165 cyc/load 阈值只定位工作集转折。PTR 的 `sources/memory/results/latency.jsonl:2,6,8` 缺 stdout、设备及命中层，三行仅引为作者表。各段不共享设备名、命中层或同期时钟。LD 最快轮缺 DRAM 字节。 |
| `wiki/microbench/methods/timing-windows.md` | **R1B-CLK-FMA / R1B-CLK-MMA** 是两次实际采样，各取约 60 s 的单个 chunk，分别留 472.211/453.923 ms、2.0309/1.9048 GHz 与 `cycles/(chunk_ms×10⁶)`。**A11b、R1B-LAUNCH** 为方法段，分别排依赖链/独立链，主机提交/同流 Event 的单核、双核及图回放。 | `evidence/raw/memory/steady_thermal_raw_main_fma.txt:135`、`steady_thermal_raw_main_mma2.txt:140` 与各自 CLEAN 记录。未锁频、未报 SKU。其他探针缺同钟域、同区间频率，尾波的张量负载外推缺对应 Event。A11b 18–38 行缺匹配二进制与样本。`probe_launch.cu:16–63,100–115,137–192` 取 25 轮丢首轮的上中位。pending-review 第 42 行的 5.31 µs 缺对应格与 stdout，页上只写测法和缺口。 |
| `wiki/microbench/methods/effective-bandwidth.md` | **A03a、A03b、A14a。** 区分 Gluon 逻辑一读一写 `2Ns/t/10¹²` TB/s、PyTorch BF16 copy 的单向请求 `Q/t/10⁹` GB/s、集合通信的算法量与 bus 折算。**R3A-CL-READ** 为 clpeak 两张卡共用的测法段。 | AKA 两份 copy 的 `measure_bandwidth_ceiling:98–146,157–189`、`measure_memcpy_bw:35–62`，写实际单向 `2×floor(Q/2)` B、do_bench 参数与 Event 批平均之别。A14a 56–66 行每轮取最慢 rank 再跨轮中位，allreduce 系数 2(N−1)/N，allgather/reduce-scatter 为 (N−1)/N。缺拓扑、物理字节及样本。clpeak 构建 `7c1eeaa7a6e18bd2a6233a94d0aa93661f14d8c4` 的逻辑读 `G×16×w×4` B 除以两步长中较小的主机批均时，排除上传和写回。原节选见 R3-A，两个结果页均交叉引用。 |
| `wiki/microbench/GeForce-RTX-5060/opencl-global-read.md` | **R3A-5060。** 同卡 float4、float16 分别为 **4.196461e+11、4.244296e+11 B/s**。保留各自择优偏移的统计口径。约 +1.14% 仅是此运行的差。 | clpeak 3.1.0 `d4fbbc9c72454a8c7fadbaf76c92f95c7c9ee545:results/Nvidia/GeForce_RTX_5060.json:958–974,1335,1350–1351,1360–1361`，运行自报 `3.0.2-b1-17-g7c1eeaa`。时间与驱动见 H14，同页给出。[设备与读数](sources/R3-A/rtx5060-opencl.facts.json) |
| `wiki/microbench/Apple-M1-Pro/opencl-global-read.md` | **R3A-M1PRO。** 同样两档分别为 **1.825075e+11、9.548494e+10 B/s**，这次 float4 较高。两卡均无各步长实际网格、工作集、逐次样本及物理 DRAM 字节，跨卡排行留缺。 | 同发行提交 `results/Apple/M1_Pro.json:808–824,1185,1200–1201,1210–1211`，自报构建同上。时间与驱动见 H15，同页给出。两卡均署 Krishnaraj Bhat 更新的 clpeak 结果，原字段为 `devices[2].tests[9].metrics[2/4].value`（分别取下标 2、4）。[设备与读数](sources/R3-A/m1pro-opencl.facts.json) |

## R8-B · Sota.Kernel 与 Sota.Schema

| 目标文件 | 主 ID 与设计问题 | 原件及必须随案保留的状态 |
| --- | --- | --- |
| `wiki/sota/kernel/paged-latent-split-kv.md` | **R5B-K01–K03。** 列表槽宽怎样决定 split/CTA 组，何时同伴能在主核内归并，何时另起 combine。 | K/`candidate/launch.cu:190–220,253–305,335–391`、`kernel_tcgen.cuh:532–576,680–709`。署 REFERENCE。随页保留网格、共享内存和 64-head 的三道融合门。`performance/ACCEPTANCE.json` 的 SM103 样本与 **6/10** 性能门，例外 shape **0、1、3、9**。shape 0 两侧各 20 个样本的 kernel sum 中位 **19.488/33.040 µs**，PCCP/CPPC 两序比分列。缺归并子段、逐输出误差原表和最新题目绑定。 |
| `wiki/sota/kernel/qsa-prefill.md` | **R5B-K04、R5B-K10。** 何时合并四索引的哈希插入，何时须逐 token 回退。融合门控时保留哪一次 BF16 舍入。 | Q 中 `qsa_preprocess.py:145–198,218–247,294–324`、`qsa_kernel.py:601–644`，同一报告 `profile.json:274–278`、`summary.json:5–50,87–195`。随页留两侧各 16/16、四 shape 各四次及整段几何均值 production/AKA 1821.472/428.667 µs（保留原字段定位和舍入）。区间含 attention 与输出门控。H02、P14 引同一报告。 |
| `wiki/sota/kernel/triton-causal-attention.md` | **R5B-K05。** 对完整 FP16 Q 块，前缀与对角块的掩码、状态传递及块长约束各是什么。 | TR-K 的 `06-fused-attention.py:48–110,135–247,516`。随页给两个半开区间、BLOCK_N 条件与原函数。MI300X/gfx942 的 A09a/b 缺正确的 8 路一一映射、实际形状及运行行，只写该缺口。[定版教程选段](sources/R3-B/triton-causal-forward.py.txt) |
| `wiki/sota/kernel/sm120-parallelism-and-handoff.md` | **R5B-K06–K07。** 分两案署名。RTX PRO 5000 的 NVFP4 GEMV 用 split-K 扩网格并支付 partial 的读写。RTX PRO 5000/4000 的 RMSNorm/MLP 报告讨论整块或逐行 A/scale 交接。 | A07a/b 的 `payload.sections/observed`，给 N=5120、17408 时 160→640、544→2176 的块数推导。X04 的 Whole-A、Row-Chunk、C1 Wait-Cache 三节，原案只报 CUDA 13。未配原实现、同形状计时/时间线。两案各自限定，PDL 契约引 P04–P05。 |
| `wiki/sota/kernel/flydsl-intermediates.md` | **R5B-K08–K09。** 按卡分写两种中间结果的取舍。MI308X/gfx942 拆 dV/dK 时重算分数和 softmax 的代价。MI355X/gfx950 用四个定界视图管理 LDS 分段。 | A08a `attempted/observed/root_cause:47,56–57`，A08b `attempted/root_cause/implementation.snippet:49,58,60`。保留作者报分遍变慢、动态偏移写法曾读错的性质。分别缺 shape/计时/驻留，与当次版本/IR/误差行。只刊代价和现象。 |
| `wiki/sota/schema/fp8-scaled-grouped-gemm.md` | **R5B-S01–S04、R5B-S06。** root/wide 的 A 复用、两半输出缓冲的等待、engine 2 缩环深换整块写回，按 `ne,mtiles,I,kb` 验 selector。另段列后置 scale 的求值反例。 | S 的基线 `root.yaml` v5、`wide.yaml` v2、`dispatch.md:11–42`。G/`candidate/fp8gg_umma.cu::sched_policy` 与 `performance/ncu/{0,2,3}.csv:4–10`。随页唯一实例表保留 shape、模板、线程、动态 232448/230400/214016 B、driver 1024 B 和 limit 1 block/SM。shape 0 kernel sum 五次中位 108.704 µs，production 独立作业。实现 fixed/domain 采样、设计人工复核/跳过硬件的结构检查分列。两个 scale 皆为 2¹⁰⁰、零 payload 的 NaN 是公式反例。缺外部比较器及全域依据。出处另见 S/`.extraction/current.json:22–53` 与基线审单 `schema_discussion/schema_audit_and_cleanup_20261119/reviews/gemm/REVIEW.md:57–68`。 |
| `wiki/sota/schema/vector-add-tail.md` | **R5B-S05。** 由两份设计的重叠域读出显式优先级，并说明增加 CTA 与未填满 tile 的取舍。 | V/`schema/{dispatch.md:5–16,root.yaml:52–92,tiled.yaml:7–36}`。随页列 513..1024 选短、1025 选五块。V/`eval/shapes.json` 的七例及基线 `schema_discussion/standalone_modules_20261122/EXECUTION.md:282–292,300` 只绑定 006。教学代码的身份和同长两路径成对耗时留缺。访存契约链接 P19。 |

## R7-A · Profile

| 目标文件 | 主 ID 与拟用段落 | 原件及应说明的分母或缺口 |
| --- | --- | --- |
| `wiki/profile/nsight-compute/2025.4.1/memory-throughput.md` | **R5B-P01、R5B-P02、R5B-P05。** 从 SOL 组成与 active/elapsed 到 L2↔设备内存字节，再讲 replay/cache 对观测窗的影响。 | NP §§2.2.3、2.3.2、2.6.3、2.11.5，NM、SpeedOfLight.section，A04a 32–93、94–126。随页列同进程同 launch 的总 B 或读写 B 之和除以 ns 得十进制 GB/s。G 的 shape 0 有时长、缺 DRAM 字节，五次 capture 各 1 pass、0 profiler warmup，应用另预热两次。Athanor LD 的 NCU 另跑。缺连续应用的 cache 状态。 |
| `wiki/profile/nsight-compute/2025.4.1/warp-sampling-and-occupancy.md` | **R5B-P03、R5B-P04。** 随机活跃 warp 的 PC 和 not-issued 样本怎样限定解释。资源上限与实际活跃 warp 各用哪一列。 | NP §§2.4.8、2.5.2 及 Launch Metrics，NW、Occupancy.section、A04b `aggregate/build_line_rows`。按 action 明示全部/未发射样本分母，含未映射 PC。long scoreboard 指 L1TEX 依赖。G 的理论 8 warp/12.50% 与三表的 shared-memory limit 引 R5B-S03。实测 active warp 指标缺列。 |
| `wiki/profile/rocprofv3/aka-bf5557a/dispatch.md` | **R5B-P06。** AMD ATT 只覆盖选中 CU、SE/SIMD 掩码和 dispatch。三次独立 PMC 的采集范围。 | A10a `profile_kernel.sh:228–253,311–330`。目录版本标固定适配脚本。缺定版 gfx 事件定义、同一代码/输入/dispatch 的报告。decoder 注记只归该组件。 |
| `wiki/profile/acu/2.2/cache-hit-windows.md` | **R5B-P07–P08。** KSD/KVD 的有效请求分母、L2 的缺项，局部区间与设备全局 PM 窗的可能/必然重叠。 | A10b 10–34、127–131，A10c 149–165，X03 `merge.py:321–355,685–717`。保留同 packet、正访问量、偏移区间与两组不等式。时长加权均值和全程请求命中率分别需哪些分子。缺型号绑定、底层定义和同次访问数。 |
| `wiki/profile/atrex-timeline/1.0/cuda-writer.md` | **R5B-P09。** 选中 writer 的哪个区间可由一对站点时间戳测量。 | A11a `atrex_timeline.cuh:22–23,108–120,139–172,192–216`。同一 writer 的 site、SMID、globaltimer 及溢出/占槽条件。1.0 标缓冲 ABI，缺同工况无插桩对照及完整 writer 覆盖。 |

## R8-B · 静态导读

**目标 `wiki/README.md`，R8-B 执笔。** 采用五类中文标题和相对文件链接。Hardware 从卡名进入，Athanor 双标签另列采集日期。Programming 从栈、版本、操作进入。Microbench 从「尾波与同步」「依赖/计时」「读宽与有效带宽」进入，列 RTX 5060、M1 Pro 的独立设备结果。Sota 下分 Kernel 实现与 Schema 设计，各直链案例。Profile 从工具、版本和所要解释的计数进入。把上述每个目标页放在对应组并用一句话标明能回答的问题。读者打开目录即可依链接读正文，原始 ID、取件记录、命令和检索不作阅读前置。

## 来源 ID 与跨页用料

版本查件号按下表接到主页面。行内 H、P、R5B 等 ID 的目标路径和作者见上表。TAG-PY、TAG-CPP、TAG-TR 随各自发行件用于标定版本，许可文件随相应选段。

| 阶段一问题与选件 | 主段落 |
| --- | --- |
| NB-SKU、R3B-ID / NB-OCC、R3B-CAP | 型号/作业用 H01–H06，架构驻留和 B200 carveout 用 H07、H10，函数 opt-in 用 P01。 |
| NB-VER、NB-BIN、R3B-DOT / NB-PDL、R3B-PDL | 组件及构建用 P02、P18，dot 语义用 P21。同流契约用 P04–P05，X04 的原案用 R5B-K07。 |
| NB-TC、NB-K96、R3B-K96、R3B-RED、R3B-TC | TMEM 几何用 H11，编译目标、指令形状、发起/同步和分配分别用 P03、P06–P08、P09–P10、P13。 |
| NB-DSL、R3B-COPY、R3B-MMA / NB-CPP、R3B-LAYOUT / R3B-WMMA | Python 的 copy、工厂及实际调用用 P11–P12、P14–P15，C++ 元素坐标用 P16，Gluon 布局版本用 P22。 |
| R3B-CAUSAL / NB-DRAM、NB-WARP、NB-PEAK、R3B-NCU | 教程的分段前向用 R5B-K05。厂商指标、样本分母和采集条件用 R5B-P01–P05。 |

| 交叉组 | 完整随页材料的唯一责任与其他页的用法 |
| --- | --- |
| T01、T02 · 身份、原数与测法 | H03 的批次身份表归 R7-A，网格三组时延、其余 17 条 Athanor 观测与两卡四个 clpeak 聚合值按上表归 R8-A。H14/H15 保管各卡属性。每张微测页嵌入能独立解读的原值、条件和稳定原件行。clpeak 公共分子、两次预热和按步长择小批均值由 effective-bandwidth 页主述，数据页互引。[Athanor 事实投影](sources/R1-B/observations.tsv) · [clpeak 版本链与 GPLv3 测法选段](R3-A.md) |
| T03–T05 · 案例、构建、报告 | 整算子时间与验收分别归 R8-B 的稀疏注意力、QSA、分组 GEMM 页。R7-B 留契约或特定调用。R5B-S03 三实例表只在 Schema 页完整刊一次。H04–H05、R5B-P04 各摘必要字段并指回。X01/X02 的同格式中位数与 ABBA 两侧汇总只在 R5B-K03 的口径注中作方法参照。R5B-D01 的同源摘要分别并回三个案例的原报告，各案保留自己的样本和计时窗。[固定案例摘记](sources/R2-A/cases.md) · [各案原表定位](R5-B.md) |
| T06、T07 · 跨层指标 | 官方 NCU 定义及例外由 R7-A 的两张 NCU 页保管，方法页引物理流量分母。ATT、ACU、CUDA 插桩的定向选段各归相应 Profile 页。VeloQ 移植的 A04b 仅署名写聚合事实。同版 NCU 两份载体、A10 及 X03 的重复解释各只计一份依据。[R2-B](R2-B.md) · [R3-B](R3-B.md) · [AKA 可用选段](sources/R2-A/aka.md) |
| 版本与节选 | R7-B 以 MAC/CCCL 的版本分支、CPP-D/H 的坐标例及 TR-D/TR-R/V/L 的接口为各自主题页的依据。R8-B 的因果教程引 TR-K，署 OpenAI kernel team、算法 Tri Dao。原值、形状表条件、坐标算例和计时公式可自写嵌入，授权节选可从正文指回底稿。若采用原段，AKA 自有段带项目署名、NOTICE 与 Apache 2.0。CCCL 带 Apache 2.0 WITH LLVM-exception，C++ CuTe 各带原文件 BSD-3-Clause，Triton 带 Philippe Tillet、OpenAI 的 MIT，clpeak 代码带贡献者署名及 GPLv3。均保留版本和截取行。NVIDIA 专有手册/头/Python DSL、Athanor 输出、无独立数据许可的 clpeak 结果、迁移卡与案例报告只用可披露的署名事实。留存件归原取件岗。[AKA 许可](sources/R2-A/LICENSE-AKA.txt) · [CCCL 许可](sources/R2-B/Apache-2.0-with-LLVM-exception.txt) · [C++ CuTe 节选](sources/R3-B/cute-layout.hpp.txt) · [Triton 许可](sources/R3-B/LICENSE-triton.txt) · [clpeak 许可](sources/R3-A/clpeak-GPL-3.0.txt) |

**仅底稿保留。** H16/A15b 用整卡峰值算单块再乘波数的模型输出，R1B-SYN 的构造数据，均剔除。R5B-D02 的 MI300X 重排加速与 B200 指令归因分别收窄至 R5B-K05、P21 所列缺口。H20/H100/H200 目标与 H800 表头冲突的 A15a 缺原实现、shape 和分母，整表退出，不设该案性能页。R5B-D03 的工具操作和重复指南只留已定位的指标释义。R1-A 未精读的目录与仅有指针的项目沿用原筛选理由，不据目录名增列型号或版本事实。[R2-A 路径处置](R2-A.md) · [R4-A 的 H16](R4-A.md) · [R5-B 的 D01–D03](R5-B.md)
