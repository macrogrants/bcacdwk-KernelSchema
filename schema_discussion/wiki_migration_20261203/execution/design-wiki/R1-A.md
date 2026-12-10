# R1-A · AKA 固定树的算子设计资料清单

来源为 `atrex-kernel-agent@bf5557ac04f6ff9988901d511cf25e1cbe61a1bc`，根 tree 为 `acec6bef9f54c8fffaa93674e6fa47c89f14cab8`。下文路径均相对此提交。以 `git ls-tree -rt bf5557ac` 的模式、类型、路径为准，另计根 `.`。共 **340 个目录、1,714 个 blob、25 个 gitlink**。blob 中 1,702 个模式为 `100644`，12 个为 `100755`。按目录检查直系条目，对记录读结构、来源字段，对混合资料读段落和函数。没有新测量。

**证据层次。** 固定树中的源码可证明测法、计算式或解析行为。30 条硬件记录的 `provenance.evidence_class` 全是 `architecture-analysis`。851 条算子记录的 `evidence.summary.confidence` 全是 `documented`，其中 847 条的 `evidence.raw.seed` 指向迁移前 Markdown，4 条 PPU 文档指向子模块调研。两个 `index.json` 均未计作独立记录。卡片中的 `observed`、`established_fact`、`source (verbatim)` 以及案例表格可用于追原案，本轮未从精读件配出一个带同次设备、测法版本和原始输出的微测数值。

**权利与归属。** 根 `LICENSE` 为 Apache-2.0，`NOTICE` 署 Alibaba Group 并列第三方声明。原作者对具体文件的署名、许可证和衍生来源分别核查。例见 A04 的 NCU 助手、A05 中另署 FlyDSL Project Contributors 的示例及卡片内转录的代码。第三方节选、手册和数据在权利未明时只给可披露的固定定位和自写事实。本岗仅交筛选记录。下列选件由 R2-A 定点取舍。

## 目录分组与去向

附录按 Git 原路径列出每个目录。表中是同组目录的代表件和筛选理由。精读仅限下一节明列的文件，其余“线索”供定位或说明缺件。

| 附录分组 | 代表文件、资料类型与处置理由 |
| --- | --- |
| 根 | 五个直系文件全部可读。`README.md` 的 Overview、Acknowledgements 与 License 指向项目及归属，`LICENSE`、`NOTICE` 用于权利核对，`.gitmodules` 用于目标映射，`.gitignore` 只定忽略规则。全树仅这两个点文件，没有隐藏目录。根级 `scripts/`、`cases/`、`vendor/`，以及 NOTICE 提及的 `gpu-wiki/reference-kernels/`、构建器所引的 `gpu-wiki-md/docs/` 在此树均未见。实际脚本、样例和外部引用分别在下列子树。 |
| 文档图件 | `assets/operator-performance-comparison.png` 是整项比较图。`docs/measurement-records.md` 的 Optional repeated measurement 可解释整算子汇总，`docs/native-cuda.md` 说明评估接口。`docs/assets/session-capture-performance.json`、`docs/evaluator-outcomes/recovery-results.json` 分别量会话开销、评估恢复。发布说明和系统架构图剔除。上述图表未提供可隔离到芯片基本操作的计时。 |
| Wiki 入口与工具 | `gpu-wiki/README.md`、`schema/hardware/README.md` 的 Evidence grading、`schema/kernel/schema.json` 解释两个库的字段。`tools/build_hardware_records.py` 的 `provenance` 与 `tools/build_kernel_records.py` 的 `VERDICT_RULES` 说明来源和分类的生成方式。`tools/hardware_identity.py` 的 `HARDWARE_IDENTITIES` 是查询别名表。此行后三类相对 `gpu-wiki/`。构建、查询、计分工具只作溯源。`skills/opt-trace-mining/scripts/score_records.py`、session-trace-mining 和 query_bridge_agent、`skills/wiki-gate/` 属会话取材、评分或准入流程，剔除。 |
| 硬件记录 | `gpu-wiki/hardware_wiki/records/` 下 9 个 spec-sheet、10 个 arch-feature、11 个 instruction。前者按 SKU、架构或跨卡汇总，读 `identity.product`、`facts` 和 `provenance.sources`。`ampere.json` 虽按架构命名，摘要指 A100 80 GB SXM。`hopper.json`、AMD `generic.json` 与 `sm120.json` 仅作细化型号的入口。后两类均在 `nvidia/blackwell`，以 `tma.json`、`tcgen05-alloc.json` 为代表，查实际 target、机制和指令集合。优先 A01、A02、A12。 |
| 算子索引与文档 | `gpu-wiki/kernel_wiki/records/doc/` 的 195 条含 NVIDIA SM90、SM100、SM103、SM120、AMD CDNA3/4、通用和 PPU。`payload.sections[].heading/gist` 可定位议题。例有 Hopper 的 `hopper-cutedsl-sm90`、AMD 的 `ck-fmha-pipelines`、PPU 的 `triton-for-sail`。相近综述、converter、未锁版本的接口摘要只作线索。区分实现语言、文件夹标签与实际设备。 |
| 算子负例 | `anti-strategy/` 的 191 条分布于 7 个末级目录。MI308X 与 CDNA4 的 FlyDSL，SM120 的 CUDA/CuTe DSL/Triton，B200 的 Gluon/Triton 各自保留适用条件。`payload.attempted/lesson/observed` 提供失败尝试与作者解释。`verdict` 可能来自文本匹配。A07、A08、A13 代表分块失效、正确性与 lowering 误判。其余如 B200 `gl-barrier-is-listed-but-not-callable` 只提示查该构建的接口与同步语义。 |
| 算子技法 | `technique-card/` 共 452 条。AMD 的 CK 布局、MI300X Gluon 重排、MI308X FlyDSL MoE、CDNA4 Gluon attention、RDNA4 Wave32 各据原卡。NVIDIA 子树按 kernels、languages、migration、patterns、techniques 等拆章，含 Hopper DSM、Blackwell 双 CTA、SM120 缓存策略。以 `two-cta-cooperation.pattern-two-ctas-cooperating-on-one-tile` 为例，其 `payload.what` 只给两个示例路径。多张卡的 `evidence.raw.page_path` 相同则追同篇。泛化口诀、无工况的提速百分比不入选。 |
| 症状卡 | `symptom-card/` 共 13 条。`nvidia.blackwell.any.symptom.pipeline-stalls.json` 的 `payload.candidate_techniques` 给出候选调优方向，AMD 的 `register-pressure` 等同理。可提示查哪类观测，卡片所列原因与胜率不足以定义计数器或证实瓶颈。 |
| 外库指针 | `gpu-wiki/3rdparty/` 下 2 项为知识集合。`reference-projects/README.md` 可读，其同级 23 项为 CUDA/CuTe、AMD、PPU、Triton 等实现与编译器引用。对每一项目标 SHA 在 AKA 对象库及对应本地子模块位置检查，25 项均只读到 `160000` 指针，未读到该目标树。附录逐项列 SHA。`.gitmodules` 给出对应来源。`*-for-sail` 与同名非 SAIL 上游分列。 |
| 包装与示例 | `packages/` 的 5 个 `pyproject.toml` 是打包元数据。`plugins/gpu-wiki/adapter.py` 和查询 schema 是接入层。根级 `skills/atrex-aka-light/examples/native-atrex-bench-vector-add/{reference.py,shapes.json}` 只给参考算式和规模，`README.md` 中 L20D 用作调用示例。`tools/ncu_profile.py` 转入 A04。`tools/benchmark_wiki_attribution.py` 的 ns/op 度量 Wiki 归因开销。其余安装、发布与配置脚本剔除。例外为 `plugins/micro-analysis/skills/micro-analysis/SKILL.md` 的测法段 A11。 |
| 评估与性能源码 | `src/aka/evaluation/native_abba.py` 的 `summarize` 从每个 shape 的 `end_to_end_time_ms` 求中位数，`drivers/native_harness.py` 为整算子评估实现。仅供判读历史报告。`src/aka/execution/profiling/` 的 common、amd、nvidia、ppu 按测法和厂商筛。`common/measure_kernel_time.py` 的 `measure` 给 wrapper 的 p50/p20/p80。`nvidia/ncu_classification.py` 的 `classify` 是阈值推断。`ppu/profile_ppu.py` 的 `NVIDIA_TO_PPU` 是字段翻译。其余报告导出、汇总和调用工具只作线索。 |
| 执行技能 | `src/aka/execution/skills/` 的 CUDA 与 CuTe DSL timeline 后端、PPU recorder/ACU 采样说明含计时边界，选 A10、A11。`atrex-gpu-gateway/reference/collectives.md` 中有集合通信口径，选 A14。`scripts/collectives/{allreduce,allgather,reduce_scatter}.py` 是调用样例。`assets/eval-manifest/cuda-cutlass/kernel.cu` 仅以 `cutlass::plus` 实现 add-one。CUDA、Triton、reference 等并列目录演示提交格式，剔除。其余命令转发、部署与远程采集细节剔除。 |
| 资源副本与接口 | `src/aka/resources/reference/dsl/flydsl/0.3.4/guide.md` 单独选 A05。`src/aka/resources/tools/compute_utilization.py`、`src/aka/resources/reference/profile_guide.md`、timeline 和 ACU 的 `src/aka/resources/skills/` 各有相近入口，以 execution 下的实现或契约定位选段。两处文件版本可有差异，重复描述只算一个依据。规划、提示、日志、会话 schema 和整套 skill 的使用步骤剔除。 |
| 运行框架 | `observability/measurement_reader.py`、`contracts/measurement.py` 读写作业记录。`agent/tools/protocol.py`、`bootstrap/measurement_cli.py`、`core/registry.py`、`dashboard/static/index.html`、`execution/gateway/protocol.py` 属控制面。`experiment/measurement_files.py`、`observation/long_horizon/reader.py`、`task/source/formats/cuda_manifest.py`、`workflow/light/measurements.py` 与 legacy 目录负责实验管理、加载或调度。这些文件或其配置/静态资源不含本次所需的测法、算子实现或计数器定义。本行除 `observability/` 外的源码短路径均相对 `src/aka/`。 |

## R2-A 精读与选件优先级

共 15 组、31 个固定 blob。P0 优先核对，P1 补独立栈、负例与采样边界，P2 为有明确用途且易误用的对照。每个编号内按列出的文件逐一记选段、仅引或舍弃理由。下列路径省略的前缀为 `H/` = `gpu-wiki/hardware_wiki/records/`、`K/` = `gpu-wiki/kernel_wiki/records/`、`P/` = `src/aka/execution/profiling/`、`S/` = `src/aka/execution/skills/`。字段及行号均指上述固定提交。

### P0

**A01　卡级资源的归属。** Hardware。从 B300 卡片可核的是第三方分析将其标为 SM103、160 SM，并将每 SM 共享内存列为未知。B200 卡片将 148 SM 标为分析值。两处都没有 L20D 的 SKU 依据。系统峰值除以卡数、dense 与 2:4 sparse 分开记。

- `H/spec-sheet/nvidia/blackwell-ultra/b300.json`，`identity`、`facts.compute_units.{sm_count,provenance}`、`facts.unavailable`、`facts.peak_compute[]`。
- `H/spec-sheet/nvidia/blackwell/b200.json`，`identity`、`facts.compute_units` 与 `provenance.sources[]`。

**A02　TMEM、跨线程同步与目标架构。** Hardware / Programming。TMEM 卡片的 availability 只列 `sm_100`，指令卡将 fence 的语义压成一句话。B300 分析另列 K=96 FP4 的 2CTA 条件。取机制名、目标、出处，查 PTX 8.8 的指令形态、架构特化后缀、同步作用域与配套 CUDA 版本，再判断哪些设计可用。

- `H/arch-feature/nvidia/blackwell/tmem.json`，`identity.availability`、`facts.what/related_instructions`。
- `H/instruction/nvidia/blackwell/tcgen05-fence-after-thread-sync.json`，`identity.mnemonic`、`facts.syntax/semantics`、`provenance.sources`。
- `K/doc/nvidia/blackwell-ultra/any/any/nvidia.blackwell-ultra.any.ref-docs.blackwell-tensor-core-analysis-b300.json`，`payload.sections` 第 2 节 K=96 FP4 Mode、第 3 节 Tensor Memory Load-Reduce。

**A03　同规模复制的两种分子。** Microbench 方法。Gluon 按 `N=int(total_bytes/element_size)` 分配，用一读一写的 `2×N×element_size / t秒 / 10¹²` 表示有效 TB/s。HIP 分支调用 CDNA3 buffer 操作。另一件用 BF16 的 `num_bytes//2` 个元素做 `copy_`，CUDA events 圈住多次复制，按请求的单向字节数和每次平均耗时报 GB/s。奇数字节请求还涉及取整。前者的 `do_bench` 参数单位与默认统计量随 Triton 版本核实。两件均缺同次卡名、版本、工作集/缓存条件与输出行。

- `P/common/measure_bandwidth_ceiling.py`，`measure_bandwidth_ceiling`，行 98–146、148–192。
- `P/common/bench_bandwidth.py`，`measure_memcpy_bw`，行 35–62。输出字段行 75–85。

**A04　DRAM 字节与 warp 样本的归属。** Profile。解析器按 Process ID、launch ID 取时长和单位。DRAM 总数缺失时才合并读写字节，字节/ns 对应十进制 GB/s。另一个助手对一个 action 的周期 warp-state 样本按 PC/reason 计数，保留未发射、未定位和越出 cubin 的样本。停顿样本份额只说明采样分布。核对匹配版本的 Nsight Compute 指标定义、采样配置与同一次 launch。助手文件头另注明其 VeloQ 移植来源。

- `src/aka/evaluation/ncu_profile.py`，`metric_rows/kernels`，行 32–80、94–126。
- `P/nvidia/ncu_helpers/warp_stalls.py`，文件头行 16–31，`aggregate` 行 54–91、`_assert_reconciles`。

**A05　FlyDSL 0.3.4 布局与 LDS。** Programming。指南锁定 ROCm/FlyDSL `6bb37ba4e23c3a2729e3af244251b55fc5938237` 及 CPython 3.12 Linux wheel 摘要。精取 `recast_layout` 位宽参数、tiled copy 的线程/元素布局与 LDS allocator 的静态/动态条件。MI308X/gfx942 是文内示例，具体 shape 的 lowering 另需构建证据。`reference-projects/FlyDSL` 的目标是另一提交。

- `src/aka/resources/reference/dsl/flydsl/0.3.4/guide.md`，开头“来源／固定身份”、第 5.1、5.2、7 节、末尾“固定来源”S1/S6/S8。

### P1

**A06　Python CuTe DSL 与 C++ CUTLASS。** Programming。首件给 `cutlass.utils.sm100` helper 的用途和本地摘要，需按发布版核签名及调用线程条件。第二件虽在 `cutedsl` 目录，内容是 C++ EVT 模板树。融合 epilogue 时检查 leaf、子树和输出类型的组合。其样例不可作为 Python API 依据。

- `K/doc/nvidia/blackwell/cutedsl/any/nvidia.blackwell.cutedsl.ref-docs.cutedsl-sm100-helper-api.json`，`payload.sections` 第 1、2 节及 `payload.summary`。
- `K/doc/nvidia/generic/cutedsl/any/nvidia.generic.cutedsl.ref-docs.cutlass-epilogue-visitor-tree.json`，`payload.summary`、`payload.sections` 第 2、3 节、`payload.implementation`。

**A07　SM120 的 NVFP4 Split-K 选择。** Sota.Kernel / 设计线索。CUDA C++、内联 PTX 的 decode GEMV 摘要给出小 N 长 K 的 CTA 数、拆 K 后网格及资源开销。负例指出其他形状的调度选择。只取按 shape 分派及合并代价。卡片给的是既有方案的摘要，Sota.Kernel 的性能须配原实现与同形状报告，Sota.Schema 仍需可直达的原设计。

- `K/doc/nvidia/blackwell-geforce/cuda/any/nvidia.blackwell-geforce.cuda.ref-docs.sm120-nvfp4-split-k-gemv-bf16-optimization.json`，`payload.sections` 的 Algorithm baseline、Kernel resource footprint、Final perf vs baseline，`implementation.snippet` 位于 `payload` 内。
- `K/anti-strategy/nvidia/blackwell-geforce/cuda/any/nvidia.blackwell-geforce.cuda.pitfalls.nvfp4-split-k-gemv-pitfalls.1-treating-split-k-as-an-all-shape-replacement.json`，`payload.problem/attempted/lesson`，`evidence.raw.page_path`。

**A08　AMD FlyDSL 的两种失败。** Sota / Programming。MI308X 反向 attention 拆成 dV、dK 两遍，需把寄存器占用的改善和重复计算的成本一起看。标题中的 46% 只见案例转述。CDNA4 Chunk-GDN 的反例将多个 LDS 缓冲区表示成一个 SmemPtr memref，记录了错误访问。要核当时版本、地址映射及编译产物。不要把旧版入口的限制推广到 A05。

- `K/anti-strategy/amd/cdna3/flydsl/any/amd.mi308x.flydsl.pitfalls.attention-backward-dkdv-pitfalls.1-two-pass-split-dv-dk-loops-regresses-46-despite-improving-occupancy.json`，`payload.attempted/observed/root_cause`、`evidence.raw`。
- `K/anti-strategy/amd/cdna4/flydsl/any/amd.cdna4.flydsl.pitfalls.chunk-gdn-pitfalls.1-silent-corruption-caused-by-a-single-large-smemptr-memref.json`，`payload.attempted/root_cause/implementation.snippet`、`evidence.raw`。

**A09　MI300X causal attention 的 SE 负载均衡。** Sota 设计线索。按因果三角区各 query tile 工作量不等，案例给出重排 `start_m` 的映射片段，并比较再加 batch/head 重排的组合。两件指向同一 `se_level_zigzag.md`。实现栏里的片段与性能栏里的比较表分别登记。缺原 kernel、shape/并发及同次计时，百分比只作追源。

- `K/technique-card/amd/cdna3/gluon/any/amd.mi300x.gluon.kernel-opt.se_level_zigzag.solution-zigzag-remap.json`，`payload.what/implementation.snippet`、`evidence.raw.page_path`。
- `K/technique-card/amd/cdna3/gluon/any/amd.mi300x.gluon.kernel-opt.se_level_zigzag.performance-comparison.json`，`payload.what` 的 Approach / Busiest SE Load / Performance Improvement 表。

**A10　AMD、PPU 的采样单位与窗口。** Profile。rocprofv3 脚本限定 ATT 的 CU、SE 掩码、SIMD 与 dispatch，并在多次调用中分批收集 PMC。按文件大小选中的 stats 还要核 dispatch 身份。ACU 2.2 文档要求在同一 replay packet 和时间窗配对 KSD/KVD 命中率与访问活动，L2 命中率缺已验证的活动分母。PPU owner-local 范围与 kernel-start-relative 的 PM 窗只给可能/必然重叠区间。三处均是方法。原始报告、版本化计数器定义与目标设备仍待配对。

- `P/amd/profile_kernel.sh`，行 221–255、304–330，ATT 过滤与三批 PMC。
- `S/ppu-acu-joint-profile/references/acu_collection.md`，行 10–38、166–176，metric names 与有效样本。
- `S/ppu-acu-joint-profile/references/timeline_contract.md`，`Joint merge semantics`，行 149–167，`clockScope=owner_local` 与 replay。

**A11　计时探针与对照设计。** Profile / Microbench 方法。CUDA recorder 只给被选 writer 的区间事件、时间戳和 SM 标识，插桩开销另计。插件的方法段用串行依赖与独立链区分延迟和吞吐，用可观察结果与实际 lowering 检查待测工作是否保留。只取对照及证据边界，无任何卡上周期数。

- `S/autonomous-gpu-kernel-timeline/backends/cuda_backend/atrex_timeline.cuh`，`read_globaltimer_ns/read_smid` 行 108–120、`Recorder::emit` 行 192–216。
- `plugins/micro-analysis/skills/micro-analysis/SKILL.md`，`Choose a method for the question` 行 18–27、`Validate and interpret` 行 29–38。

**A12　AMD 型号与 Wave32 适用性。** Hardware / Programming。MI308X 卡的 `unit_kind` 和 `compute_units` 沿用 CUDA/Tensor/SM 字段名。MI355X 另立 SKU。回查 AMD 修订资料的 CU、精度、向量/矩阵路径和封装范围，勿直接用模板字段作峰值分母。RDNA4 卡把 Wave32 WMMA 的 target 标作 gfx1250。此配对待版本化 ISA 核定。

- `H/spec-sheet/amd/cdna3/mi308x.json`，`identity`、`facts.peak_compute[].unit_kind`、`facts.compute_units`。
- `H/spec-sheet/amd/cdna4/mi355x.json`，`identity`、`facts.peak_compute/memory/compute_units`。
- `K/technique-card/amd/rdna4/any/hands-on/amd.rdna4.any.kernel-opt.rdna4-wmma-optimization.pattern-wmma-wave32-matrix-multiplication.json`，`payload.problem.target`、`payload.implementation.snippet`。

### P2

**A13　编译器可表达性与实际 lowering。** Programming。B200 卡把 bf16 `tl.dot`、`input_precision` 的无效果和某条 WGMMA 归因一起写入 `observed`。只能提取待核问题，需 Triton 版本、输入 dtype 与对应 PTX/SASS。PPU 卡指出 ZW-M890P 报兼容 sm_89、SAIL fork 有 AIU lowering 测试。目标仅有 gitlink，需版本相符的测试源或编译结果，兼容标识不证明 NVIDIA Ada 资源。

- `K/anti-strategy/nvidia/blackwell/triton/any/nvidia.b200.triton.pitfalls.sm100-sparse-decode-split-k-pitfalls.12-input-precision-ieee-is-a-no-op-for-bf16-bf16-tl-dot-on-sm-100.json`，`payload.observed/established_fact.condition`。
- `K/doc/ppu/zwm890p/triton/any/ppu.zwm890p.triton.any.triton-for-sail.json`，`payload.problem.target`、`payload.sections` 的 AIU lowering coverage、`evidence.raw.page_path`。

**A14　集合通信的端到端带宽口径。** Microbench 方法的适用边界。只取单机多卡集合通信的定义。计时覆盖主机同步，取最慢 rank，再求迭代中位数。算法 GB/s 的分子为完整缓冲区，allreduce 的 bus 修正系数为 `2×(N−1)/N`。它可用于解释软件栈的端到端比较。物理链路利用率另需拓扑与同次流量。文内示例参数不构成测量结果。

- `S/atrex-gpu-gateway/reference/collectives.md`，`Reading results and comparing GPU counts` 行 56–66，止于命令示例前。

**A15　整算子比较与理论上界。** Sota / Hardware。Hopper DSM crossover 表把 H800 写在 TFLOPS 列头，索引 target 却列 H20/H100/H200。只追 H800 工况、原实现及利用率分母。另一件用 tile FLOPs/字节、表列峰值及 `ceil(grid_blocks/num_units)` 波数作模型，推导须检查整卡/单块资源分配假设和可并驻 block 数。表格、模型值均不列为微测数。

- `K/technique-card/nvidia/hopper/any/hands-on/nvidia.hopper.any.kernel-opt.dsm-crossover-fp8-dequant.performance-data.json`，`payload.problem.target` 对 `payload.what` 的 H800 表头。
- `P/common/compute_utilization.py`，`compute_theoretical_ceiling` 行 326–394，`HARDWARE_SPECS` 为脚本常量。

## 待核项

- **卡型与运行身份（影响数值刊用）。** 在两个 records 树内检索 L20D 无命中。AKA 的 `gpu-wiki/tools/hardware_identity.py` 另列 Ada L20，根级 skill 中出现的 L20D 是使用示例。L20D 的额定 SM 数、容量、带宽、分区与同次运行原字段分别取证。A01 中相同的 SM 数或相近的型号名均不足以判定设备。MI308X/MI355X 的 CU 计数及 dense/sparse、H800 案例的板型同样需查原发布资料。
- **编译目标与接口（影响机制适用范围）。** A02、A06、A13 需对应发行版的 PTX、CuTe DSL、CUTLASS C++、Triton/SAIL 章节或实现。SM90/SM100/SM103/SM120、RDNA4/gfx1250 及 PPU 兼容标记分别核定。`ppu0015_bottlenecks.md`（`S/ppu-acu-joint-profile/references/`）的目标标签与 ZW-M890P 之间另缺型号映射。
- **原始输出与授权（按件降级）。** A03、A10、A11、A14 有方法，缺同次历史输出、卡/分区、栈与采样条件。A04 还缺匹配工具版本和报告。A07–A09、A15 的整算子表或片段有可读摘要，原作者报告、实现/设计修订、可披露权限须逐件核对。优先采用可复核的方法或有归属的有限观察。gitlink 缺目标内容者只保留路径与提交。

## 可机读覆盖附录

每条 DIR 对应一个实际 tree 路径或根。处置作用于目录内已筛的内容。列有 A 编号表示在该子树内有明列的精读件。每条 LINK 对应模式 `160000`。以下 25 项均为仅指针。

```text
DIR	.	根/入口与权利
DIR	assets	文档图件/线索
DIR	docs	文档图件/线索
DIR	docs/assets	文档图件/剔除
DIR	docs/evaluator-outcomes	文档图件/剔除
DIR	docs/releases	文档图件/剔除
DIR	gpu-wiki	Wiki 入口与工具/混合，见精读子树
DIR	gpu-wiki/3rdparty	外库指针/仅指针
DIR	gpu-wiki/hardware_wiki	硬件记录/精读 A01、A02、A12
DIR	gpu-wiki/hardware_wiki/records	硬件记录/精读 A01、A02、A12
DIR	gpu-wiki/hardware_wiki/records/arch-feature	硬件记录/精读 A02
DIR	gpu-wiki/hardware_wiki/records/arch-feature/nvidia	硬件记录/精读 A02
DIR	gpu-wiki/hardware_wiki/records/arch-feature/nvidia/blackwell	硬件记录/精读 A02
DIR	gpu-wiki/hardware_wiki/records/instruction	硬件记录/精读 A02
DIR	gpu-wiki/hardware_wiki/records/instruction/nvidia	硬件记录/精读 A02
DIR	gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell	硬件记录/精读 A02
DIR	gpu-wiki/hardware_wiki/records/spec-sheet	硬件记录/精读 A01、A12
DIR	gpu-wiki/hardware_wiki/records/spec-sheet/amd	硬件记录/精读 A12
DIR	gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna3	硬件记录/精读 A12
DIR	gpu-wiki/hardware_wiki/records/spec-sheet/amd/cdna4	硬件记录/精读 A12
DIR	gpu-wiki/hardware_wiki/records/spec-sheet/amd/generic	硬件记录/线索
DIR	gpu-wiki/hardware_wiki/records/spec-sheet/nvidia	硬件记录/精读 A01
DIR	gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/ampere	硬件记录/线索
DIR	gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-geforce	硬件记录/线索
DIR	gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra	硬件记录/精读 A01
DIR	gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell	硬件记录/精读 A01
DIR	gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/hopper	硬件记录/线索
DIR	gpu-wiki/kernel_wiki	算子索引与文档/混合，见精读子树
DIR	gpu-wiki/kernel_wiki/records	算子索引与文档/混合，见精读子树
DIR	gpu-wiki/kernel_wiki/records/anti-strategy	算子负例/精读 A07、A08、A13
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/amd	算子负例/精读 A08
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/amd/cdna3	算子负例/精读 A08
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/amd/cdna3/flydsl	算子负例/精读 A08
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/amd/cdna3/flydsl/any	算子负例/精读 A08
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/amd/cdna4	算子负例/精读 A08
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/amd/cdna4/flydsl	算子负例/精读 A08
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/amd/cdna4/flydsl/any	算子负例/精读 A08
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia	算子负例/精读 A07、A13
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell-geforce	算子负例/精读 A07
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell-geforce/cuda	算子负例/精读 A07
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell-geforce/cuda/any	算子负例/精读 A07
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell-geforce/cutedsl	算子负例/线索
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell-geforce/cutedsl/any	算子负例/线索
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell-geforce/triton	算子负例/线索
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell-geforce/triton/any	算子负例/线索
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell	算子负例/精读 A13
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell/gluon	算子负例/线索
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell/gluon/any	算子负例/线索
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell/triton	算子负例/精读 A13
DIR	gpu-wiki/kernel_wiki/records/anti-strategy/nvidia/blackwell/triton/any	算子负例/精读 A13
DIR	gpu-wiki/kernel_wiki/records/doc	算子索引与文档/精读 A02、A06、A07、A13
DIR	gpu-wiki/kernel_wiki/records/doc/amd	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna3	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna3/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna3/any/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna3/flydsl	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna3/flydsl/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna3/gluon	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna3/gluon/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna4	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna4/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna4/any/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna4/flydsl	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna4/flydsl/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna4/gluon	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/cdna4/gluon/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/generic	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/generic/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/generic/any/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/generic/flydsl	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/amd/generic/flydsl/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/generic	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/generic/generic	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/generic/generic/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/generic/generic/any/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia	算子索引与文档/精读 A02、A06、A07
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-geforce	算子索引与文档/精读 A07
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-geforce/cuda	算子索引与文档/精读 A07
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-geforce/cuda/any	算子索引与文档/精读 A07
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-geforce/cutedsl	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-geforce/cutedsl/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-geforce/triton	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-geforce/triton/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-ultra	算子索引与文档/精读 A02
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-ultra/any	算子索引与文档/精读 A02
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-ultra/any/any	算子索引与文档/精读 A02
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell	算子索引与文档/精读 A06
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell/any/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell/cutedsl	算子索引与文档/精读 A06
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell/cutedsl/any	算子索引与文档/精读 A06
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell/gluon	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell/gluon/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/generic	算子索引与文档/精读 A06
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/generic/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/generic/any/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/generic/cutedsl	算子索引与文档/精读 A06
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/generic/cutedsl/any	算子索引与文档/精读 A06
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/generic/gluon	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/generic/gluon/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/generic/triton	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/generic/triton/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/hopper	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/hopper/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/hopper/any/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/hopper/cutedsl	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/hopper/cutedsl/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/hopper/gluon	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/nvidia/hopper/gluon/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/ppu	算子索引与文档/精读 A13
DIR	gpu-wiki/kernel_wiki/records/doc/ppu/zwm890p	算子索引与文档/精读 A13
DIR	gpu-wiki/kernel_wiki/records/doc/ppu/zwm890p/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/ppu/zwm890p/any/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/ppu/zwm890p/cuda	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/ppu/zwm890p/cuda/any	算子索引与文档/线索
DIR	gpu-wiki/kernel_wiki/records/doc/ppu/zwm890p/triton	算子索引与文档/精读 A13
DIR	gpu-wiki/kernel_wiki/records/doc/ppu/zwm890p/triton/any	算子索引与文档/精读 A13
DIR	gpu-wiki/kernel_wiki/records/symptom-card	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/amd	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/amd/generic	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/amd/generic/any	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/amd/generic/any/any	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/amd/generic/any/hands-on	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/generic	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/generic/generic	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/generic/generic/any	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/generic/generic/any/hands-on	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/nvidia	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/nvidia/blackwell	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/nvidia/blackwell/any	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/nvidia/blackwell/any/any	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/nvidia/blackwell/any/patterns	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/nvidia/generic	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/nvidia/generic/any	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/nvidia/generic/any/any	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/nvidia/hopper	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/nvidia/hopper/any	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/symptom-card/nvidia/hopper/any/hands-on	症状卡/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card	算子技法/精读 A09、A12、A15
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd	算子技法/精读 A09、A12
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/cdna3	算子技法/精读 A09
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/cdna3/any	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/cdna3/any/any	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/cdna3/flydsl	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/cdna3/flydsl/any	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/cdna3/gluon	算子技法/精读 A09
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/cdna3/gluon/any	算子技法/精读 A09
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/cdna4	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/cdna4/gluon	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/cdna4/gluon/any	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/generic	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/generic/any	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/generic/any/any	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/generic/any/hands-on	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/rdna4	算子技法/精读 A12
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/rdna4/any	算子技法/精读 A12
DIR	gpu-wiki/kernel_wiki/records/technique-card/amd/rdna4/any/hands-on	算子技法/精读 A12
DIR	gpu-wiki/kernel_wiki/records/technique-card/generic	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/generic/generic	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/generic/generic/any	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/generic/generic/any/hands-on	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia	算子技法/精读 A15
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/blackwell-geforce	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/blackwell-geforce/cutedsl	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/blackwell-geforce/cutedsl/any	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/blackwell	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/blackwell/any	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/blackwell/any/hands-on	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/blackwell/any/kernels	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/blackwell/any/languages	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/blackwell/any/migration	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/blackwell/any/patterns	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/blackwell/any/techniques	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/generic	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/generic/any	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/generic/any/any	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/hopper	算子技法/精读 A15
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/hopper/any	算子技法/精读 A15
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/hopper/any/hands-on	算子技法/精读 A15
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/hopper/gluon	算子技法/线索
DIR	gpu-wiki/kernel_wiki/records/technique-card/nvidia/hopper/gluon/any	算子技法/线索
DIR	gpu-wiki/schema	Wiki 入口与工具/线索
DIR	gpu-wiki/schema/hardware	Wiki 入口与工具/线索
DIR	gpu-wiki/schema/kernel	Wiki 入口与工具/线索
DIR	gpu-wiki/skills	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/opt-trace-mining	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/opt-trace-mining/assets	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/opt-trace-mining/assets/schema	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/opt-trace-mining/references	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/opt-trace-mining/scripts	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/query_bridge_agent	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/session-trace-mining	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/session-trace-mining/assets	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/session-trace-mining/assets/schema	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/session-trace-mining/references	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/session-trace-mining/scripts	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/wiki-gate	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/wiki-gate/references	Wiki 入口与工具/剔除
DIR	gpu-wiki/skills/wiki-gate/scripts	Wiki 入口与工具/剔除
DIR	gpu-wiki/tools	Wiki 入口与工具/线索
DIR	observability	运行框架/剔除
DIR	packages	包装与示例/剔除
DIR	packages/atrex-aka-dashboard	包装与示例/剔除
DIR	packages/atrex-aka-framework	包装与示例/剔除
DIR	packages/atrex-aka-legacy	包装与示例/剔除
DIR	packages/atrex-aka-light	包装与示例/剔除
DIR	packages/atrex-aka-observation-long-horizon	包装与示例/剔除
DIR	plugins	包装与示例/精读 A11
DIR	plugins/gpu-wiki	包装与示例/剔除
DIR	plugins/gpu-wiki/schemas	包装与示例/剔除
DIR	plugins/micro-analysis	包装与示例/精读 A11
DIR	plugins/micro-analysis/skills	包装与示例/精读 A11
DIR	plugins/micro-analysis/skills/micro-analysis	包装与示例/精读 A11
DIR	reference-projects	外库指针/仅指针，README 可读
DIR	skills	包装与示例/剔除
DIR	skills/atrex-aka-light	包装与示例/剔除
DIR	skills/atrex-aka-light/agents	包装与示例/剔除
DIR	skills/atrex-aka-light/examples	包装与示例/剔除
DIR	skills/atrex-aka-light/examples/native-atrex-bench-vector-add	包装与示例/线索
DIR	skills/atrex-aka-light/references	包装与示例/剔除
DIR	skills/atrex-aka-light/scripts	包装与示例/剔除
DIR	src	运行框架/本层剔除，含精读子树
DIR	src/aka	运行框架/本层剔除，含精读子树
DIR	src/aka/acceptance	运行框架/剔除
DIR	src/aka/agent	运行框架/剔除
DIR	src/aka/agent/backends	运行框架/剔除
DIR	src/aka/agent/execution	运行框架/剔除
DIR	src/aka/agent/tools	运行框架/剔除
DIR	src/aka/bootstrap	运行框架/剔除
DIR	src/aka/bootstrap/profiles	运行框架/剔除
DIR	src/aka/bootstrap/profiles/bundles	运行框架/剔除
DIR	src/aka/contracts	运行框架/剔除
DIR	src/aka/core	运行框架/剔除
DIR	src/aka/core/plugin_runtime	运行框架/剔除
DIR	src/aka/core/profiles	运行框架/剔除
DIR	src/aka/dashboard	运行框架/剔除
DIR	src/aka/dashboard/profiles	运行框架/剔除
DIR	src/aka/dashboard/profiles/compositions	运行框架/剔除
DIR	src/aka/dashboard/static	运行框架/剔除
DIR	src/aka/dashboard/static/fonts	运行框架/剔除
DIR	src/aka/evaluation	评估与性能源码/精读 A04
DIR	src/aka/evaluation/assets	评估与性能源码/剔除
DIR	src/aka/evaluation/drivers	评估与性能源码/线索
DIR	src/aka/execution	运行框架/本层剔除，含精读子树
DIR	src/aka/execution/gateway	运行框架/剔除
DIR	src/aka/execution/legacy	运行框架/剔除
DIR	src/aka/execution/local	运行框架/剔除
DIR	src/aka/execution/profiles	运行框架/剔除
DIR	src/aka/execution/profiles/bundles	运行框架/剔除
DIR	src/aka/execution/profiling	评估与性能源码/精读 A03、A04、A10、A15
DIR	src/aka/execution/profiling/amd	评估与性能源码/精读 A10
DIR	src/aka/execution/profiling/common	评估与性能源码/精读 A03、A15
DIR	src/aka/execution/profiling/nvidia	评估与性能源码/精读 A04
DIR	src/aka/execution/profiling/nvidia/ncu_helpers	评估与性能源码/精读 A04
DIR	src/aka/execution/profiling/ppu	评估与性能源码/线索
DIR	src/aka/execution/runtime_tools	运行框架/剔除
DIR	src/aka/execution/skills	执行技能/精读 A10、A11、A14
DIR	src/aka/execution/skills/aka-execution	执行技能/剔除
DIR	src/aka/execution/skills/aka-execution/references	执行技能/剔除
DIR	src/aka/execution/skills/atrex-gpu-gateway	执行技能/精读 A14
DIR	src/aka/execution/skills/atrex-gpu-gateway/assets	执行技能/剔除
DIR	src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest	执行技能/剔除
DIR	src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest/cuda-cutlass	执行技能/剔除
DIR	src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest/cuda-native	执行技能/剔除
DIR	src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest/cuda	执行技能/剔除
DIR	src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest/reference	执行技能/剔除
DIR	src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest/triton	执行技能/剔除
DIR	src/aka/execution/skills/atrex-gpu-gateway/reference	执行技能/精读 A14
DIR	src/aka/execution/skills/atrex-gpu-gateway/scripts	执行技能/线索
DIR	src/aka/execution/skills/atrex-gpu-gateway/scripts/collectives	执行技能/线索
DIR	src/aka/execution/skills/autonomous-gpu-kernel-timeline	执行技能/精读 A11
DIR	src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends	执行技能/精读 A11
DIR	src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend	执行技能/精读 A11
DIR	src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cutedsl_backend	执行技能/线索
DIR	src/aka/execution/skills/autonomous-gpu-kernel-timeline/references	执行技能/线索
DIR	src/aka/execution/skills/autonomous-gpu-kernel-timeline/scripts	执行技能/线索
DIR	src/aka/execution/skills/ppu-acu-joint-profile	执行技能/精读 A10
DIR	src/aka/execution/skills/ppu-acu-joint-profile/backends	执行技能/线索
DIR	src/aka/execution/skills/ppu-acu-joint-profile/backends/ppu_backend	执行技能/线索
DIR	src/aka/execution/skills/ppu-acu-joint-profile/references	执行技能/精读 A10
DIR	src/aka/execution/skills/ppu-acu-joint-profile/scripts	执行技能/线索
DIR	src/aka/execution/ssh	运行框架/剔除
DIR	src/aka/experiment	运行框架/剔除
DIR	src/aka/observation	运行框架/剔除
DIR	src/aka/observation/long_horizon	运行框架/剔除
DIR	src/aka/resources	资源副本与接口/精读 A05
DIR	src/aka/resources/agents	资源副本与接口/剔除
DIR	src/aka/resources/plugin_runtime	资源副本与接口/剔除
DIR	src/aka/resources/prompts	资源副本与接口/剔除
DIR	src/aka/resources/prompts/kernel-development	资源副本与接口/剔除
DIR	src/aka/resources/prompts/research-episodes	资源副本与接口/剔除
DIR	src/aka/resources/reference	资源副本与接口/精读 A05
DIR	src/aka/resources/reference/dsl	资源副本与接口/精读 A05
DIR	src/aka/resources/reference/dsl/flydsl	资源副本与接口/精读 A05
DIR	src/aka/resources/reference/dsl/flydsl/0.3.4	资源副本与接口/精读 A05
DIR	src/aka/resources/reference/kernel-development	资源副本与接口/剔除
DIR	src/aka/resources/skills	资源副本与接口/剔除
DIR	src/aka/resources/skills/KernelWiki	资源副本与接口/剔除
DIR	src/aka/resources/skills/autonomous-gpu-kernel-timeline	资源副本与接口/线索
DIR	src/aka/resources/skills/autonomous-gpu-kernel-timeline/references	资源副本与接口/线索
DIR	src/aka/resources/skills/gen-plan	资源副本与接口/剔除
DIR	src/aka/resources/skills/gen-plan/scripts	资源副本与接口/剔除
DIR	src/aka/resources/skills/gen-plan/templates	资源副本与接口/剔除
DIR	src/aka/resources/skills/gpu-kernel-baseline	资源副本与接口/剔除
DIR	src/aka/resources/skills/gpu-kernel-episode-loop	资源副本与接口/剔除
DIR	src/aka/resources/skills/gpu-measurement	资源副本与接口/剔除
DIR	src/aka/resources/skills/gpu-measurement/references	资源副本与接口/剔除
DIR	src/aka/resources/skills/ppu-acu-joint-profile	资源副本与接口/线索
DIR	src/aka/resources/skills/ppu-acu-joint-profile/references	资源副本与接口/线索
DIR	src/aka/resources/skills/runtime-records	资源副本与接口/剔除
DIR	src/aka/resources/skills/runtime-records/references	资源副本与接口/剔除
DIR	src/aka/resources/skills/runtime-report	资源副本与接口/剔除
DIR	src/aka/resources/skills/runtime-report/references	资源副本与接口/剔除
DIR	src/aka/resources/tools	资源副本与接口/线索
DIR	src/aka/resources/wiki	资源副本与接口/剔除
DIR	src/aka/resources/wiki/session	资源副本与接口/剔除
DIR	src/aka/resources/wiki/session/schemas	资源副本与接口/剔除
DIR	src/aka/task	运行框架/剔除
DIR	src/aka/task/candidate_workspace	运行框架/剔除
DIR	src/aka/task/problem	运行框架/剔除
DIR	src/aka/task/problem/prompts	运行框架/剔除
DIR	src/aka/task/source	运行框架/剔除
DIR	src/aka/task/source/formats	运行框架/剔除
DIR	src/aka/task/source/sol	运行框架/剔除
DIR	src/aka/workflow	运行框架/剔除
DIR	src/aka/workflow/legacy	运行框架/剔除
DIR	src/aka/workflow/legacy/profiles	运行框架/剔除
DIR	src/aka/workflow/legacy/profiles/compositions	运行框架/剔除
DIR	src/aka/workflow/legacy/profiles/compositions/bundles	运行框架/剔除
DIR	src/aka/workflow/legacy/review_rules	运行框架/剔除
DIR	src/aka/workflow/light	运行框架/剔除
DIR	src/aka/workflow/light/host	运行框架/剔除
DIR	src/aka/workflow/light/long_horizon	运行框架/剔除
DIR	src/aka/workflow/light/orchestration	运行框架/剔除
DIR	src/aka/workflow/light/orchestration/telemetry	运行框架/剔除
DIR	src/aka/workflow/light/profiles	运行框架/剔除
DIR	src/aka/workflow/light/profiles/compositions	运行框架/剔除
DIR	src/aka/workflow/light/profiles/compositions/bundles	运行框架/剔除
DIR	src/aka/workflow/light/support	运行框架/剔除
DIR	tools	包装与示例/线索
LINK	gpu-wiki/3rdparty/KernelWiki	2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1
LINK	gpu-wiki/3rdparty/modern-gpu-programming-for-mlsys	1949bde833c8e0f9081f751d99787a63a6526bf1
LINK	reference-projects/DeepGEMM	54e22612409371d6364144b69086735beb54e98b
LINK	reference-projects/DeepGEMM-for-sail	f89eae10c0e90c20630b50e4314448f01321bfba
LINK	reference-projects/FlashMLA	9241ae3ef9bac614dd25e45e507e089f888280e0
LINK	reference-projects/FlashMLA-for-sail	8290ad99c77ebe884a68a2582d6e4f34820d3742
LINK	reference-projects/FlyDSL	5cb28f6c9056389d6d32d98541618f5fd515d836
LINK	reference-projects/LeetCUDA	a7d8838dd18acc923a55d5584c1a3d69b3e8888a
LINK	reference-projects/actlize	129651181ed29ec3d3e61df786f610926b739a9b
LINK	reference-projects/aiter	6d0304e8ce88bddef4ec875bdd844804fd631089
LINK	reference-projects/composable_kernel	2089713f94fe2d23aa2ea94b90f38d09f6fbbded
LINK	reference-projects/cuLA	6cacc37fd420e72c859c1dec6c870a13dc2a0e9a
LINK	reference-projects/cute-gemm	37f3a01eeef7ac7f404343b2cc67e8f0c21018f2
LINK	reference-projects/cutex	1690d578bd07f7cb01de46616510646b9bef63c1
LINK	reference-projects/cutlass	e8ecfad75b44d1ad56264f5001d877e9e47fe080
LINK	reference-projects/flash-attention	6f644f9eb89c0572887986187cb0efca285a50f5
LINK	reference-projects/flash-attention-for-sail	1959645334d58fbd9b43006629066762f5add314
LINK	reference-projects/flashinfer	0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf
LINK	reference-projects/hggc-samples	ff1a055950ba70c308bf27357acf9bd4f7b61719
LINK	reference-projects/hpc-ops	383b07ad43201a2f691e07b0fbc723a4ef63ff34
LINK	reference-projects/quack	0735c7d47572bff49b334d5edf35731dffbd2465
LINK	reference-projects/sailify	0ad4b4cc96df8ec4b20871d319ca36f27268b78d
LINK	reference-projects/tilelang	46f3d1c92471d5abe6eaaa36e075ad78d98bd42f
LINK	reference-projects/triton	8007685889ad2c5bf8bafa5e0a34ea259d4915f5
LINK	reference-projects/triton-for-sail	43b5295484f94b1255aaafe467260eadd0f93a54
```
