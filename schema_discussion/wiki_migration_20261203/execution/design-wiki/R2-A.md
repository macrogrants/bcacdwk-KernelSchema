# R2-A · 算子设计取件

输入为 [R1-A 的固定树精读清单](R1-A.md) 和 [R1 冻结记录](handoff.md)。按冻结算法校核三份输入文件，摘要为 `dffc73a08c020823a3addd173ec8e84a54cd236522769aa4846f0aa546a8b911`。下表 15 组 31 个 blob 均已从 AKA `bf5557ac04f6ff9988901d511cf25e1cbe61a1bc` 逐件回读。六份旧 Wiki 来自工作树，案例原件取 KernelSchema `ef24b7f7b793cc5954e1bc14d65620f6ee82119d`。原件均为只读历史材料。

- [AKA 节选与事实](sources/R2-A/aka.md) 收录复制测法、工具采样范围、布局和负例。可转载的原段保留原格式、行号、署名及[许可](sources/R2-A/LICENSE-AKA.txt)。来自第三方的架构分析、迁移卡内的代码或表格只作自写事实和定位，归属随卡内 `provenance.sources` 或 `evidence.raw.page_path`。后者记录的旧 Markdown 在本树已迁移，表中固定 JSON 才是本轮读到的原件。
- [旧页及两支 Sota](sources/R2-A/cases.md) 中 W01–W06 对应六页，K01 直达已有 kernel 和性能例外，S01 直达两份设计、selector 和三个实选实例。两案为入仓原件中的事实摘记，均保留原验收范围。
- L20D 的作业设备字段与 B300 规格分析分列。另核 Athanor `4b36474c3b9525e96d13427d5a241792c306bb60:b300kb/sources/memory/results/grid_sched_raw.jsonl:1` 的运行名 L20D、CC 10.3、148 SM。与作者 B300 标签的分歧、原测法和数据切片沿用 [R1-B 的 R1B-DEV-G](R1-B.md)，不另计本岗观测。

## 精读输入 → 选件或舍弃

`H/` = `gpu-wiki/hardware_wiki/records/`，`K/` = `gpu-wiki/kernel_wiki/records/`，`P/` = `src/aka/execution/profiling/`，`S/` = `src/aka/execution/skills/`。路径后为 Git blob 前 12 位，行号从 1 起。31 件中原段 9、事实 8、仅引 10、合并 1、剔除 3。原段按同 ID 去 AKA 节选。“事实”的正文或指向在末列。“仅引”留固定线索，“合并”指同源主件，“剔除”保留原判断失效的理由。

| ID | AKA 路径 · blob | 处置 | 用途 | 选段、判断及缺项 |
| --- | --- | --- | --- | --- |
| A01a | `H/spec-sheet/nvidia/blackwell-ultra/b300.json` · `67028db2fbd4` | 原段 | Hardware | `facts.peak_compute[dtype=fp32]`、83–100、106–113。B300/SM103 的 75 TFLOP/s 来自 HGX 八卡数均分。160 SM 属第三方分析，共享内存每 SM 为 null。→ A01a、W02。 |
| A01b | `H/spec-sheet/nvidia/blackwell/b200.json` · `2d2cc581628c` | 仅引 | Hardware | `identity`、`facts.compute_units`、`provenance.sources`。B200/SM100 卡片填 148 SM，来源是该型号的架构分析。仅留作 SKU 归属对照，不能给同为 148 的 L20D 作第二份规格依据。 |
| A02a | `H/arch-feature/nvidia/blackwell/tmem.json` · `1697c16f09c7` | 仅引 | Hardware | `identity.availability.sm_arch/products`、`facts.what/related_instructions`。SM100 卡片将 TMEM 用作 MMA 的累加存储，列指令族。目标表只列 `sm_100` 且产品列表为空。容量、分配粒度与目标后缀等 PTX 原定义。 |
| A02b | `H/instruction/nvidia/blackwell/tcgen05-fence-after-thread-sync.json` · `a97dee2611f1` | 仅引 | Programming | `identity.mnemonic`、`facts.syntax/semantics`。`tcgen05.fence::after_thread_sync` 的卡片将语义归结为 TMA/MMA 间 fence，缺前序线程同步、排序对象、参与线程及适用 target。暂缓写同步协议。 |
| A02c | `K/doc/nvidia/blackwell-ultra/any/any/nvidia.blackwell-ultra.any.ref-docs.blackwell-tensor-core-analysis-b300.json` · `ce2ff349ca37` | 仅引 | Programming | `payload.sections[1,2]`。B300/SM103 分析把 FP4 K=96 与 2CTA 联用，另提载入时沿 N 归约。两项分别等 PTX 8.8 的指令形态、限定目标、类型和 CTA 组条件。 |
| A03a | `P/common/measure_bandwidth_ceiling.py` · `71a625e2c165` | 原段 | Microbench | `measure_bandwidth_ceiling:98–146,157–189`。→ A03a 的读写字节与计时，通用和 HIP 两支。缺同次设备、版本、缓存及输出，保留方法。 |
| A03b | `P/common/bench_bandwidth.py` · `dfa24be32b9c` | 原段 | Microbench | `measure_memcpy_bw:35–62`。→ A03b 的单向请求字节与 event 平均时间。两种复制可服务同规模对照，原脚本分子、单位、统计量分别记录。 |
| A04a | `src/aka/evaluation/ncu_profile.py` · `5eca5bfc9ec9` | 原段 | Profile | `metric_rows/kernels:32–80,94–126`。→ A04a 的 launch、字节总量和 ns。示例原始 NCU 表见 W01/S01，固定工具 2025.4.1.0 只随该次报告。 |
| A04b | `P/nvidia/ncu_helpers/warp_stalls.py` · `afd9a3862d3a` | 事实 | Profile | `aggregate:54–91`、`build_line_rows`、`_assert_reconciles`。按一个 action 的 `timed_warp_samples` 将 PC/原因样本计数，`not_issued` 可与原因计数重叠。源行归属缺失及落在 cubin 外的样本另记。样本份额做定位，缺采样配置/间隔不能推停顿周期比例。头段注明移植 VeloQ，只留此自写事实。 |
| A05a | `src/aka/resources/reference/dsl/flydsl/0.3.4/guide.md` · `82b90704cdc9` | 事实 | Programming | §5.1、5.2、7 与 S1/S6/S8。→ A05a 的 FlyDSL 0.3.4 固定 wheel、布局位宽与 LDS 选择，代码生成范围留在实际 gfx 目标。 |
| A06a | `K/doc/nvidia/blackwell/cutedsl/any/nvidia.blackwell.cutedsl.ref-docs.cutedsl-sm100-helper-api.json` · `5770a154eb7a` | 仅引 | Programming | `payload.sections[0,1]`、`implementation.snippet`（在 payload 内）。SM100 Python `cutlass.utils.sm100.make_trivial_tiled_mma` 示例选择 operand 主序、CTA 组和 tile。缺 wheel 修订、完整签名与具体发起线程条件。 |
| A06b | `K/doc/nvidia/generic/cutedsl/any/nvidia.generic.cutedsl.ref-docs.cutlass-epilogue-visitor-tree.json` · `9478a68349cf` | 仅引 | Programming | `payload.sections[1,2]` 点出 C++ `include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp` 及对应 load 头。EVT 叶子输入组合成 epilogue 树，核 C++ 修订与输出类型。该卡路径虽有 `cutedsl`，不能归作 Python API。 |
| A07a | `K/doc/nvidia/blackwell-geforce/cuda/any/nvidia.blackwell-geforce.cuda.ref-docs.sm120-nvfp4-split-k-gemv-bf16-optimization.json` · `9f1ec219fc1f` | 事实 | Sota.Kernel | `payload.sections` 的 Algorithm baseline、Final perf vs baseline 和 `payload.implementation.snippet`。→ A07 的小 N 分派算术。RTX PRO 5000/SM120，CUDA C++。无原实现与对应计时。 |
| A07b | `K/anti-strategy/nvidia/blackwell-geforce/cuda/any/nvidia.blackwell-geforce.cuda.pitfalls.nvfp4-split-k-gemv-pitfalls.1-treating-split-k-as-an-all-shape-replacement.json` · `38c7503fdd1e` | 事实 | Sota.Kernel | `payload.observed/root_cause:59–60`。→ A07 的大 N 反例。已具并行度时 split-K 的额外归并成本，卡内判断受固定 shape 限制。 |
| A08a | `K/anti-strategy/amd/cdna3/flydsl/any/amd.mi308x.flydsl.pitfalls.attention-backward-dkdv-pitfalls.1-two-pass-split-dv-dk-loops-regresses-46-despite-improving-occupancy.json` · `c5a5f34c9a77` | 事实 | Sota.Kernel | `payload.attempted:47, observed/root_cause:56–57`。→ A08 的 gfx942 dV/dK 重算，未配测量原行，作原案所报的失败而非性能基线。 |
| A08b | `K/anti-strategy/amd/cdna4/flydsl/any/amd.cdna4.flydsl.pitfalls.chunk-gdn-pitfalls.1-silent-corruption-caused-by-a-single-large-smemptr-memref.json` · `7b410c3971a9` | 事实 | Programming | `payload.attempted:49, root_cause:58, implementation.snippet:60`。→ A08 的 gfx950 LDS 别名/偏移负例，作者的成因假设未配 lowering，不能推广到 A05a。 |
| A09a | `K/technique-card/amd/cdna3/gluon/any/amd.mi300x.gluon.kernel-opt.se_level_zigzag.solution-zigzag-remap.json` · `3e942e46fac0` | 剔除 | Sota.Kernel | `payload.implementation.snippet:55` 的 `remap_start_m_zigzag`。MI300X/gfx942 Gluon 摘要想平衡因果 attention 的长短 query tile，但按默认 8 路公式，输入 0..7 实得 0,6,2,4,4,2,6,0，有重复和遗漏。注释、实际表达式不符。无原 kernel，不用作分派设计。 |
| A09b | `K/technique-card/amd/cdna3/gluon/any/amd.mi300x.gluon.kernel-opt.se_level_zigzag.performance-comparison.json` · `00afb4ad06ec` | 合并 | Sota.Kernel | `payload.what:49`、`evidence.raw.page_path:60` 与 A09a:64 指向同一 `se_level_zigzag.md`。比较表的最忙/最闲 SE 与提升比例未附 shape、计时或实际执行映射。随 A09a 作为回源缺口。 |
| A10a | `P/amd/profile_kernel.sh` · `1cda41a3cc1d` | 原段 | Profile | `profile_kernel.sh:228–253,311–330`。→ A10a 的 ROCm/rocprofv3 ATT 几何与独立 PMC 批次。判断单 dispatch 的瓶颈还需其原报告、事件定义和输入。 |
| A10b | `S/ppu-acu-joint-profile/references/acu_collection.md` · `6201e5881b22` | 原段 | Profile | `acu_collection.md:10–34,127–131,174–176`。→ A10b 的 ACU 2.2 访问活动与命中率配对。无请求的窗和无有效分母的 L2 无法支持命中判断。 |
| A10c | `S/ppu-acu-joint-profile/references/timeline_contract.md` · `b951a64d73ce` | 事实 | Profile | `Joint merge semantics:149–165`。→ X03 以实现核对设备全局 PM、owner-local 窗与两类重叠条件。仅凭重叠无法将设备全局事件归给某个范围。 |
| A11a | `S/autonomous-gpu-kernel-timeline/backends/cuda_backend/atrex_timeline.cuh` · `65e3332bfef7` | 原段 | Profile | `read_globaltimer_ns/read_smid:108–120`、`Recorder::emit:192–216`。→ A11a 的 CUDA 本地插桩，时间戳/SMID 和有界 writer 覆盖。无无插桩时间对照。 |
| A11b | `plugins/micro-analysis/skills/micro-analysis/SKILL.md` · `3c1cb188b3de` | 原段 | Microbench | `Choose a method for the question:18–27`、`Validate and interpret:29–38`。→ A11b 的依赖链与独立链对照，只取测法。 |
| A12a | `H/spec-sheet/amd/cdna3/mi308x.json` · `a534938d245d` | 仅引 | Hardware | `identity.product`、`facts.compute_units.sm_count/cuda_cores`、`peak_compute[].unit_kind`。MI308X/CDNA3 使用 CUDA/SM 模板标签，不能直接作 AMD CU 数、矩阵/向量峰值分母。查 AMD 该 SKU/精度/稠密度。 |
| A12b | `H/spec-sheet/amd/cdna4/mi355x.json` · `d0f28be9af0d` | 仅引 | Hardware | `identity`、`facts.memory/compute_units/peak_compute`。MI355X/CDNA4 的前两组只剩 provenance，第三组仍有 `cuda-core`。与 MI308X 分案。该来源无法供 MI355X 的 LDS、CU 或封装容量。 |
| A12c | `K/technique-card/amd/rdna4/any/hands-on/amd.rdna4.any.kernel-opt.rdna4-wmma-optimization.pattern-wmma-wave32-matrix-multiplication.json` · `14aaf367e9f4` | 仅引 | Programming | `payload.problem.target:44`、`payload.implementation.snippet:54`。卡内把 RDNA4、gfx1250、Wave32 WMMA 并列且仅有示意调用。目标与指令组合须由同版 AMD ISA、编译目标及 lane 到 fragment 布局核定。 |
| A13a | `K/anti-strategy/nvidia/blackwell/triton/any/nvidia.b200.triton.pitfalls.sm100-sparse-decode-split-k-pitfalls.12-input-precision-ieee-is-a-no-op-for-bf16-bf16-tl-dot-on-sm-100.json` · `ebf355e075cd` | 剔除 | Programming | `payload.observed:55`。B200 BF16×BF16 `tl.dot` 的同输出及无明显时差，不能确定由哪条 MMA 生成。剔除卡内对 WGMMA 和普遍无效果的推断。缺原输入、Triton 修订及该构建 PTX/SASS。 |
| A13b | `K/doc/ppu/zwm890p/triton/any/ppu.zwm890p.triton.any.triton-for-sail.json` · `5b046c14e899` | 仅引 | Programming | `payload.problem.target/sections` 的 AIU lowering coverage。ZW-M890P 报兼容 `sm_89`，只能定位 T-Head PPU 的 fork 与测试目录。AKA `reference-projects/triton-for-sail` 仅有 gitlink `43b5295484f94b1255aaafe467260eadd0f93a54`。缺目标源码/编译报告。 |
| A14a | `S/atrex-gpu-gateway/reference/collectives.md` · `9f21308a04dc` | 原段 | Microbench | `Reading results and comparing GPU counts:56–66`。→ A14a 的多 rank 集合通信测法，仅保留端到端时间及算法/bus 分子，物理链路吞吐待证。 |
| A15a | `K/technique-card/nvidia/hopper/any/hands-on/nvidia.hopper.any.kernel-opt.dsm-crossover-fp8-dequant.performance-data.json` · `f9f2a691f691` | 剔除 | Sota.Kernel | `payload.problem.target:47` 写 H20/H100/H200，`what:51` 表头写 H800。两 CTA DSM 协作的 FP8 反量化尚缺原实现、shape、利用率分母与报告。舍弃利用率和 TFLOPS 比较。 |
| A15b | `P/common/compute_utilization.py` · `4ce84fe29ce9` | 事实 | Hardware | `compute_theoretical_ceiling:357–394`。模型按 tile 的 FLOPs/字节选瓶颈，将 tile 时间乘 `ceil(blocks/units)`。计算支用整卡峰值算一个 tile，若恰一满波且每块工作相同，算回的 TFLOP/s 等于整卡峰值乘单元数。缺每块资源份额/驻留，不能采用输出为硬件上界或微测。 |

## 补取的固定原件

| ID | 同一 AKA 提交内的补件 | 去向 |
| --- | --- | --- |
| X01 | `docs/measurement-records.md` · `7c1a4fd237c7` | 114–128 的整算子重复测量说明。取 [X01](sources/R2-A/aka.md#x01) 的汇总段，与 X02 统计实现同读。 |
| X02 | `src/aka/evaluation/native_abba.py` · `6a4ad13cb9a2` | `summarize:237–257`。端到端毫秒样本与 shape 中位 µs 的实现原段见 X02。 |
| X03 | `src/aka/execution/skills/ppu-acu-joint-profile/scripts/merge.py` · `3ccb84da2b9b` | `_metric_summary:338–355`、334–335、697–717。ACU 不等长窗口按持续时间加权，合并判据见 X03。 |
| X04 | `gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-geforce/cuda/any/nvidia.blackwell-geforce.cuda.ref-docs.sm120-rmsnorm-mlp-pdl-fusion-report.json` · `71b30ef9e68e` | `payload.sections` 的 Whole-A PDL Handoff、Row-Chunk PDL Pipeline、C1 Wait-Cache。历史设计摘要 → W03。 |
| X05 | `gpu-wiki/kernel_wiki/records/doc/nvidia/generic/cutedsl/any/nvidia.generic.cutedsl.ref-docs.cutlass-cute-fundamentals.json` · `99120f78fe83` | `payload.sections` 的 Layout Basics、`payload.implementation.snippet` 的 4×2 坐标表。验算 → W04。 |

## 待核项去向

R4-A 可从 W01/W02 拆作业资源与 SKU 上界，从 W03–W06 和 A05a 拆 API、布局与特定构建。PTX 的目标后缀与同步协议、AMD SKU/ISA、Python helper 和 C++ EVT 具体修订仍需版本原件。R4-B/R5-A 可直接拆 A03、A11b、A14a 的方法，当前 AKA 选件无同次芯片微测原输出。模型 A15b 回 Hardware，整算子记录 K01/S01 归 Sota。

R5-B/R8-B 可分别使用 K01 的融合归并门和 S01 的宽块/写回设计。R5-B 的 Profile 来源为 A04、A10、A11a、X03 与 S01 同次 NCU 行。作者解析规则、单次报告和厂商版本化指标定义应分别标注。VeloQ 移植件与旧卡片只存署名事实。未配实际 target 的指令、未配同工况的负例耗时与未核权利的原文均保留当前降级。
