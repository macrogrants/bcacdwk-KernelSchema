# R9-B · 冻结版落页审单

**本岗通过 R8 冻结版。** R6 采纳、改写及仅引的候选均有正文落点。抽读的五类及 Sota 两支能给出设计选择、成立条件、限制和原件归属。无影响设计结论的退修项。有两项可就地改善读者复核的建议，见末节。此判定仅对下列摘要有效。

## 版本与路径

- 按字节逐份复算，40/40 个 SHA-256 与冻结清单相符。按仓库相对路径排序后的合成摘要为 `907343499990a4aaf75a3a19afccc6d395b5adbf7cfc0b9c640253a6cdc6582c`。R6 两单的合成摘要亦相符。准确页名取 R6-B，内容和证据边界取 R6-A、R5-A。[冻结记录](handoff.md) · [送排页单](R6-B.md) · [采用裁决](R6-A.md) · [数值裁决](R5-A.md)
- R6-B 的目标路径与冻结集合相同。导读按问题直链 39 个不同主题，可从卡、栈、测量对象、实现、设计或指标进入。逐页解析了仓内 167 处行内链接和 74 处引用式链接定义，文件均存在。34 个不同的「目标文件＋片段」逐一核过显式锚点、标题或源文件行号。[静态导读](../../../../wiki/README.md)
- 本单的 AKA 固定在 `bf5557ac04f6ff9988901d511cf25e1cbe61a1bc`，Athanor 固定在 `4b36474c3b9525e96d13427d5a241792c306bb60`（探针路径从 `b300kb/` 起算），KernelSchema 固定在 `ef24b7f7b793cc5954e1bc14d65620f6ee82119d`。已从最后一个提交读出向量加与分组 GEMM 两份旧 `dispatch.md`，blob 前缀分别为 `9d128a6faef2`、`09812de230b4`。两张 Schema 页把现行 `dispatch.yaml` 另标为工作树入口，固定出处有效。[向量加第 19 行](../../../../wiki/sota/schema/vector-add-tail.md) · [分组 GEMM 第 5 行](../../../../wiki/sota/schema/fp8-scaled-grouped-gemm.md)

## 39 个主题的对账

下表用导读的连续行号定位每个实际文件，候选号按行内所列页分组。✓ 表示该组应刊的判断、引用及随页事实可读。原件抽核的深度另列在表后。

| 类别、负责岗 | 导读行与主题（按导读顺序） | R6 候选落点 |
| --- | --- | --- |
| Hardware · R7-A | 9–12 · L20D、网格身份、B300、B200 | ✓ H01/02/04–07；H03、DEV-G；H08/09/17、MODEL；H10/11 |
| Hardware · R7-A | 13–16 · MI308X、MI355X、RTX 5060、M1 Pro | ✓ H12–H15 各有设备页；两份 AMD 作者观察接 K08/K09，两份 OpenCL 当次属性接同卡读数 |
| Programming · R7-B | 22–25 · CUDA 依赖与资源、PTX 两份修订页 | ✓ P04/05；P01/02/18；P06/08–10；P03/07/13 |
| Programming · R7-B | 26–30 · C++ Layout、Python 整组 copy 与 MMA、Triton 尾块与 dot | ✓ P16/17；P11/14/15；P12；P19/20；P21。EVT 保留修订缺口 |
| Programming · R7-B | 31–33 · Gluon WMMA、FlyDSL LDS、SAIL lowering | ✓ P22；P23–25；P26 仅引兼容标签和 gitlink |
| Microbench · R8-A | 41–44 · 网格、异步与批长、计时窗、读与缓存 | ✓ T01、T02。WAVE/LOCAL/GRID 6 行；ASYNC/MMA/TMA 9 行；CLK 2 行及 LAUNCH、A11b 测法；LD/CONST/CARVE 6 行及 PTR 作者表线索 |
| Microbench · R8-A | 45–47 · 有效带宽、RTX 5060、M1 Pro | ✓ A03a/b、A14a、R3A-CL-READ；R3A-5060、R3A-M1PRO 各两格。公共分子、计时与可用源码节选均有落点 |
| Sota.Kernel · R8-B | 55–59 · paged attention、QSA、因果前向、SM120 两案、AMD 两案 | ✓ R5B-K01–03；K04/10；K05；K06/07；K08/09。T03–05 与 D01 的整算子观察并回原案 |
| Sota.Schema · R8-B | 65–66 · 分组 GEMM、向量加 | ✓ R5B-S01–04/06；S05。实例表由 S03 主存，分派、历史采样和公式反例各有出处 |
| Profile · R7-A | 72–76 · NCU 吞吐与采样、rocprofv3、ACU、CUDA writer | ✓ T06/07。R5B-P01/02/05；P03/04；P06；P07/08；P09 |

H16/A15b 的峰值模型、SYN 构造数据及 A15a 的异型号对比按裁决退出。D02 只留下 MI300X 映射和 B200 指令归因的缺口，D03 只留可核的指标释义。三者均未计作待补主题。[R6-A 第 21、94–96 行](R6-A.md)

## 原址六稿

旧稿为工作树版本，按已冻结的 W 指纹和逐段裁决核处置；下列为现页行号。[旧稿指纹](sources/R2-A/cases.md) · [W01–W06 裁决，第 87–92 行](R6-A.md)

| 旧页 | 原址及迁出段 |
| --- | --- |
| W01 / W02 | ✓ L20D:13–38 留两作业、缓存和驻留；向量工作量、006、FTZ 分到 P20/S05/P18。B300:5–24 留均分分母、160 SM 分析、shared 空字段和模型撤回状态。 |
| W03 / W04 | ✓ dependent-launch:3–13 留同流触发与消费前等待，行级交接归 K07。layout:7–21 留 6/5/7 元素和有填充行的地址，补 4.2.1 头；实际 include 留缺。 |
| W05 / W06 | ✓ guarded-copy:7–21 留 8208/8224 B 反例、两道边界、同次源码摘要，补 4.6.1 接口。masked-tail:7–26 留两读一写与固定分派，七例归当次 006。 |

## 从正文回读的证据

- **设备与编程。** B300:5–15 的 600÷8 和 160 SM 分别对到 AKA `gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json:24–31,83–113`；Athanor 网格身份则对到 `sources/memory/results/grid_sched_raw.jsonl:1`。PDL 表的触发、可调度与消费前等待对到 NVIDIA 13.1.1 随包 `include/cuda_device_runtime_api.h:432–467`。Gluon v2 的 acc 及 A/B parent 三项检查对到 Triton 固定选段；gfx1250 的 v3 边界在同页明确。[B300](../../../../wiki/hardware/B300.md) · [PDL](../../../../wiki/programming/cuda-cpp/13.1.1/dependent-launch.md) · [Gluon 固定校验函数](sources/R3-B/gluon-wmma-verify.py.txt)
- **微测与普通卡。** 将 TSV 的 DEV-G 和 23 个观测 ID、各自主字段值逐项接回 Athanor 固定原行与正文。抽核 `evidence/untracked/measured_build5/issueslot.txt:6–9` 与 `evidence/probes/arch/issue_slot_probe.cu:89–104,153–156`，三段差分 45.53/46.51/45.50 的窗口包含每批 commit/wait；45.51 留在汇总冲突注。RTX 5060 与 M1 Pro 的两对 float4/float16 对过 Krishnaraj Bhat 更新结果的事实切片、实际运行构建和 clpeak 批计时选段。两卡均能在本页解释同卡择宽，欠缺的实发网格、逐次样本和物理流量写在数值旁。[Athanor 索引](sources/R1-B/observations.tsv) · [MMA 原值与冲突注](../../../../wiki/microbench/athanor-runs/async-and-burst.md) · [RTX 切片](sources/R3-A/rtx5060-opencl.facts.json) · [M1 Pro 切片](sources/R3-A/m1pro-opencl.facts.json) · [批计时选段](sources/R3-A/run_kernel.cpp.part)
- **实现与设计。** 稀疏 attention 的三道归并门对到固定 `candidate/launch.cu:369–391`；五个实现文件的 SHA-256 对上 `performance/ACCEPTANCE.json:candidate_files`，正文保留 6/10 与例外 0、1、3、9。QSA 三份实现对上同次 `profile.json:274–278`，双方 16/16 和四形状整段计时可从正文取得。AMD 两例各署 AKA 收录原案，按 blob `c5a5f34c9a77:47,56–57`、`7b410c3971a9:49,58,60` 可分别读到重算代价、动态偏移读错及其证据层次。Schema 的 0/2/3 三实例对过固定分派及各自 NCU CSV 第 4–10 行；原审查第 59、65–66 行支持有限事件样本与后置 scale 反例。[稀疏 attention](../../../../wiki/sota/kernel/paged-latent-split-kv.md) · [QSA](../../../../wiki/sota/kernel/qsa-prefill.md) · [AMD 两案](../../../../wiki/sota/kernel/flydsl-intermediates.md) · [GEMM 三实例与反例](../../../../wiki/sota/schema/fp8-scaled-grouped-gemm.md)
- **指标与采集。** NCU 两页的 Memory Throughput 对到 2025.4.1 `SpeedOfLight.section:27–28` 与 `MemoryWorkloadAnalysis.section:59–60`，not-issued 与随机活跃 warp 对到 `docs/ProfilingGuide/index.html:2016,2512`。shape 0 缺 DRAM 字节已有说明。AMD 页的 CU 1、两个 0xf 掩码与三批 PMC 对到 AKA `src/aka/execution/profiling/amd/profile_kernel.sh:235–253,311–330`。ACU 的两组区间不等式和按时长加权对到同提交 `src/aka/execution/skills/ppu-acu-joint-profile/scripts/merge.py:338–355,695–715`。[NCU 吞吐](../../../../wiki/profile/nsight-compute/2025.4.1/memory-throughput.md) · [AMD 采集范围](../../../../wiki/profile/rocprofv3/aka-bf5557a/dispatch.md) · [ACU 窗口](../../../../wiki/profile/acu/2.2/cache-hit-windows.md)

## 改进与抽核边界

- **P2 · R7-B，跨页引用。** `wiki/programming/cuda-cpp/13.1.1/dependent-launch.md:13`、`wiki/programming/flydsl/0.3.4/layout-copy-lds.md:15`、`wiki/programming/triton/3.7.1/masked-tail.md:26` 分别将 K07、K09、S05 的读者送到 R5-B 底稿。三个链接均可达，相应案例也已刊。建议直接链接正文的 `#r5b-k07`、`#r5b-k09`、`#r5b-s05`，FlyDSL 页可同时去掉“仅见 R5B-K09”。[K07](../../../../wiki/sota/kernel/sm120-parallelism-and-handoff.md#r5b-k07) · [K09](../../../../wiki/sota/kernel/flydsl-intermediates.md#r5b-k09) · [S05](../../../../wiki/sota/schema/vector-add-tail.md#r5b-s05)
- **P2 · R8-A，ASYNC 取样线程。** `wiki/microbench/athanor-runs/async-and-burst.md:11` 说明了 4000 轮的时间平均。可再标明 delta/probe/skew 最终由 CTA0 的线程 32（探测 warp 的 lane 0）写出，供读者区分取样线程和参与访存的整个 warp。固定 `evidence/probes/arch/async_occupancy_probe.cu:339–351,435–438` 可核，四档原值和同组比较成立。[ASYNC 表](../../../../wiki/microbench/athanor-runs/async-and-burst.md)

全查范围为冻结字节、路径、仓内相对链接和采用项落页。语义回源取上述样本；第三方公开结果使用定版切片，发行文档使用随包原件、许可选段或固定章节索引，未逐段重取外站。L20D 额定 SKU、AMD 峰值分母、历史 QSA 的单条 128 位 SASS、跨卡同工况读速率均已具体留缺。此次审读仅使用既有文件。
