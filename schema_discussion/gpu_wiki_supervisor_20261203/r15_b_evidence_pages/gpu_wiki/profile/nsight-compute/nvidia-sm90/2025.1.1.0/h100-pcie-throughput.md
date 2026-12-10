# 既有 H100 PCIe 报告与其他工具的读法



<a id="same-launch"></a>

## 一份 roofline set 是否保证有读写总字节

CuTeX 原件 txl_fa_profile.ncu-rep 的设备为 H100 PCIe / CC9.0，采集 2025.1.1.0，本机导入 2025.4.1.0。raw 逻辑第 1、2、3 行对应表头、单位和唯一 launch。其 SM、DRAM、memory composite 是三个具有各自 sustained 分母的指标。精确 DRAM 总/读/写 byte 和 achieved active warp 四个键在该表缺失。原件含主机信息，按原受众回源。

CuTeX `txl_fa_profile.ncu-rep`，collect 2025.1.1.0，设备 NVIDIA H100 PCIe / CC 9.0。用本机 2025.4.1.0 导入，session 显示 roofline set，raw 逻辑第 1/2/3 行是字段、单位、唯一 launch。第 236、240、1262 列为 memory composite、DRAM 和 SM 吞吐率，各以自己的持续峰值按 elapsed 归一。第 247 列为 ns，第 466 列为 pass。寄存器与 shared 限制第 353/354 列的单位为 block。三个精确的 DRAM 总/读/写 byte 键和精确的 achieved-active-warp 键均缺。这个真实例说明选了 roofline 不保证有物理 DRAM 字节或实际 occupancy。仅在原授权处读取具体计数和 Session；报告的 MIT 软件许可未单列嵌入主机信息及原始报告的再发布。 原件 SHA-256 为 `6f28aa71689562a696090665fa568a660088ee8c894ed5bcaf5f6fab7051a50a`，固定 CuTeX `1690d578bd07f7cb01de46616510646b9bef63c1`。

<a id="other-cards"></a>

## 已有旧卡的观察怎样复用

原 SM120 GDN 笔记用 global LSU load lookup_hit 与 lookup_miss 重算子集比率，分母有别于综合 L1 sector 命中率。现存 Jetson Orin / SM8.7 的 decode 文字即使在 B200 目录也归原板型；单 kernel 与框架累计开销分别读。保留真实原卡、版次和作者方法；只给方法的资料只作旁注。

QuACK 的既有 H100 SXM、M=16384、N=32768、BF16 Hadamard 段比较每线程元素数 EPT。三个配置皆为 1 CTA/SM。EPT 32 的 1,024-thread CTA 与 EPT 64 的 512-thread CTA 的作者有效带宽分别为 2,512、2,102 GB/s；后者报告更高的 long scoreboard 和更少的活跃 warp。局部 shared 访存工作量减少未换来整核提速，分母还需看每 SM 的并行度与延迟隐藏。H100/HBM3 的 softmax 文另有 `16K×131K` 工作负载及作者的 DRAM 图与计量，两个作者手稿各用自己命名的卡和方法。它们与上一段的 H100 **PCIe** 二进制不是同一实验。QuACK 原段、固定源码与方法

<a id="other-tools"></a>

## 时间线和 dispatch counter 各能回答什么

Nsight Systems 的 GPU projected duration 可按 NVTX 步骤量 graph 重放的时间线；eager event 的起止位置另查。已有 ROCprofiler 原章只能在原 AMD dispatch、counter、单位与采集范围内解释。未取得独立原报告与采集版的旧方法不另建目录。

[返回 GPU Wiki 目录](../../../../README.md#by-tool)

| 固定来源 | 代码决定的采集窗口及用途 |
|---|---|
| AKA 根 `src/aka/evaluation/ncu_profile.py:223–281`，`tools/ncu_profile.py`、`src/aka/resources/tools/ncu_profile.py` | 两个 launcher 进同一实现。worker 按 kernel-name、launch-skip/count 运行 NCU 并移除旧同名文件，要求产生新报告，然后在 worker 导入 raw。命令默认 full 并传 `--kill yes`，所以目标进程末尾的校验须另有可靠证据。降序选时长最大的已解析 launch 送 scalar 类别器，不能让摘要替代所有 launch。 |
| 同根 legacy `src/aka/execution/profiling/nvidia/profile_nvidia.sh:279–317`，`ncu_helpers/source_evidence.py` | full 与可选 source 各执行一次；source manifest 组合 disasm、warp_stalls、source_metrics。对两份结果，核输入、warm-up、序号、几何和模块再比较。公共 B300 例能在一份原报告逐 PC 读到 PTX/SASS，优先使用该证据。 |
| `ncu_helpers/ncu_utils.py:124–162,269–298,671–769`，`row_key.py` | 选 action 时，若未命中指定 kernel，helper 可回退到 range 0/action 0。多 launch 需列遍 range/action 并逐个调 `action.name()` 检查。对 report A 与 B 同名/同几何的多次调用记 occurrence。读取 per-instance 数据要核类型，helper 的通用转换失败可能写 0，因此用原 raw 或 Python API 的单位/缺值复核。 |
| 同目录 `analyze_reports.py:48–93`、`disasm.py:325–381`、`source_metrics.py:117–198`、`warp_stalls.py:159–216` | 首个脚本选 B200 预置键，缺键会留下空值。反汇编可选到回退 cubin，函数出现与映射需核。源码汇总只累加可加计数，保存未映射/出界样本。warp_stalls 用总量守恒核对。README 有上游 ncu-report-skill 来源说明，已登记上游并未证这几个 helper 为相同 blob。 |
| `src/aka/evaluation/ncu_profile.py:32–158`、`src/aka/evaluation/source_diagnostics.py`、session-trace-mining 下的 `metrics.py` | (PID, ID) 是本次解析表内的分组键；拼多报告必须再加报告身份。宽表读单位行，长表读 Metric Unit。显式 DRAM 总字节优先，否则同时有读和写才相加；L2 已给 byte 就不再加 sector，明确的总 sector 可乘 32 B。解析器的 raw/导出/返回均有尺寸边界，检查 `metrics_omitted`、文件大小及 truncated。同一真实 BF16 raw 进入该实现也得到 1,307.584 GB/s。 |
| DeepGEMM `scripts/run_ncu_mega_moe.sh:48–84`、`tests/test_mega_moe.py:132,280,299`、`scripts/quick_plot_pm.py` | 先暖 JIT 缓存，启 lineinfo，给每个 rank 启动 application replay、`PmSampling` 及 SourceCounters，固定单个 SM100 kernel、1 次匹配、peer 数和锁步。profile-only 路径跳过 correctness，plot 脚本的 chip 默认 gb100；两个条件均须在复用时改按当前任务核对。 |
| FlashMLA 的 `tests/kernelkit/utils.py:23–31`、DeepGEMM `deep_gemm/testing/bench.py` | 测试 helper 以环境变量检测 nsys、ncu、sanitizer。嵌套 profiler 遇 CUPTI 冲突时先检查 harness 是否自动避开第二个采集器。该检测只说明测试代码走的分支。 |
| cuLA 的 8 个 `benchmarks/bench_*.py`、FlashInfer 的 SSU、rope quantize/append 等已锁 benchmark | cuLA 的 --ncu 路径通常将 warmup/iters 收为 1/1；FlashInfer 两个 SSU sweep 明记单 invocation、无 warm-up/计时，rope benchmark 用 NVTX 标范围。按每个脚本的开关和实际输入核查。对 cuLA GB300 event/作者汇总与 FlashInfer 示例输出，只引用原计时窗口；未随这些入口提供真实同次 NCU 指标。 |
| CUTLASS 现有 SM103 Python 示例 `examples/python/CuTeDSL/cute/blackwell/kernel/blockscaled_gemm/sm103_dense_blockscaled_gemm_persistent.py:96–107` | 原命令请求 Float4E2M1FN/Float8E8M0FNU、scale vector 16、tile 256×256、cluster 2×4，warmup 1、iterations 10，显式 skip_ref_check。命令和当前检出的真实文件路径还需对齐。需要声称正确时先用同一输入开启参考校验，随后只采已匹配的普通 launch。该示例文件自身头为 BSD-3-Clause，另行安装的 CuTe DSL 软件依其发布协议。 |
| `src/aka/execution/profiling/ppu/ncu` 与 CCCL/CUTLASS 构建配置、NCCL exporter、仪表板 | PPU 下同名脚本最后 exec 同目录的 `profile_ppu.py`。命令拼写或构建文件中的 profiler 搜索、仪表板配置只能定位平台/依赖。其他卡原件按自身权限和设备进入 Profile。 |

[逐原题的已有卡的测法](h100-pcie-throughput-other-tools.md)。

## 其他采样器如何命名端点和缓存事件



| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
|

[原工况和例中指令](h100-pcie-throughput-other-tools-source-observations.md)。

[其他平台旧测法 · 记录原键与统计范围（1）](older-profiling-methods-1.md)。

[其他平台旧测法 · 记录原键与统计范围（2）](older-profiling-methods-2.md)。

[已有采集脚本怎样选择测量范围（1）](../../../../programming/cuda-cpp/profile-harness-inputs-1.md)。

[已有采集脚本怎样选择测量范围（2）](../../../../programming/cuda-cpp/profile-harness-inputs-2.md)。

[已有采集脚本怎样选择测量范围（3）](../../../../programming/cuda-cpp/profile-harness-inputs-3.md)。

<a id="history-profiler-4251f6c34c594a"></a> 旧版 `ensuring-reproducible-results` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 281–283 行使用 `--clock-control`（设置 NCU 采样时的时钟控制）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-96c9cec432c8d3"></a> 旧版 `1-tool-overview-nsight-systems-vs-nsight-compute` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/nsight-profiling-practice.md` 第 17–17 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-eff6676d5659bd"></a> 旧版 `pm-sampling-and-source-hotspots` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profile-driven-optimization-workflow.md` 第 159–163 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）, `--csv`（以包括单位的 CSV 形式导出）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-e2f718cefc7ccd"></a> 旧版 `6-ncu-common-commands-quick-reference` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 288–289 行使用 `--section`（按具名 section 选择要采的指标）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-3750f91d3658bb"></a> 旧版 `evidence` 段在 `gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-ncu-l1-hit-rate-shared-pollution.md` 第 62–63 行使用 `--csv`（以包括单位的 CSV 形式导出）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-b79d2dc3a1ecaa"></a> 旧版 `key-nsight-compute-sections` 段在 `gpu-wiki/docs/nvidia/common/kernel-opt/profiling-tools-by-arch.md` 第 12–13 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-1f30b4d74ef34f"></a> 旧版 `key-nsight-compute-sections` 段在 `gpu-wiki/docs/nvidia/common/kernel-opt/profiling-tools-by-arch.md` 第 15–16 行使用 `--section`（按具名 section 选择要采的指标）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-1ec2899a3dee73"></a> 旧版 `2-1-measuring-with-ncu` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md` 第 68–68 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-e9521bfec3308b"></a> 旧版 `full-baseline-capture` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profile-driven-optimization-workflow.md` 第 83–84 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）, `--csv`（以包括单位的 CSV 形式导出）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-688d54a7b6dcae"></a> 旧版 `candidate-using-the-same-harness` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profile-driven-optimization-workflow.md` 第 111–112 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）, `--csv`（以包括单位的 CSV 形式导出）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-b77f76912dba06"></a> 旧版 `simplest-command` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 18–19 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-0ab0d9ad9fcc66"></a> 旧版 `output-formats` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 28–28 行使用 `--csv`（以包括单位的 CSV 形式导出）, `--page`（选择输出的 raw、session 或其他报告视图）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-c6a0b9dd6f6b64"></a> 旧版 `quick-reference-for-useful-commands` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 439–440 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-674cf658185b01"></a> 旧版 `3-1-basic-commands` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/nsight-profiling-practice.md` 第 122–123 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-fda3368caa13cf"></a> 旧版 `2-1-view-report-summary` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 99–100 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-3662c0eff015e4"></a> 旧版 `3-2-sass-instruction-identification-optimization-mapping` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 209–210 行使用 `--import`（离线导入已有报告）, `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-049193b3e550db"></a> 旧版 `q-ncu-run-fails-with-permission-denied-or-err-nvgpuctrperm` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 229–230 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-1417183553e6e7"></a> 旧版 `6-ncu-common-commands-quick-reference` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 294–295 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-f0e1fd10e32407"></a> 旧版 `key-nsight-compute-sections` 段在 `gpu-wiki/docs/nvidia/common/kernel-opt/profiling-tools-by-arch.md` 第 18–19 行使用 `--section`（按具名 section 选择要采的指标）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-6f184e77e884ee"></a> 旧版 `query-and-selection` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 134–137 行使用 `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-ab825c766f0248"></a> 旧版 `pm-sampling` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 373–374 行使用 `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-057a553c10d3cd"></a> 旧版 `quick-reference-for-useful-commands` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 445–446 行使用 `--csv`（以包括单位的 CSV 形式导出）, `--page`（选择输出的 raw、session 或其他报告视图）, `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-fe67dec1e6c38b"></a> 旧版 `6-ncu-common-commands-quick-reference` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 282–283 行使用 `--section`（按具名 section 选择要采的指标）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-963525624e4373"></a> 旧版 `query-and-selection` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 130–132 行使用 `--section`（按具名 section 选择要采的指标）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-d510145de5de54"></a> 旧版 `pitfall-11-ncu-profiling-must-first-identify-the-correct-kernel-launch-index-general` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/pitfalls.md` 第 262–263 行使用 `--import`（离线导入已有报告）, `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-0844618f7d66c9"></a> 旧版 `6-ncu-common-commands-quick-reference` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 285–286 行使用 `--section`（按具名 section 选择要采的指标）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-9e3c2107fc2e6a"></a> 旧版 `verification-detecting-bank-conflicts` 段在 `gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/swizzling.md` 第 132–135 行使用 `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-0a4f53f2f4f185"></a> 旧版 `7-1-key-metrics` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md` 第 489–496 行使用 `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-82d62be679fff9"></a> 旧版 `candidate-using-the-same-harness` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profile-driven-optimization-workflow.md` 第 122–140 行使用 `--target-processes`（确定子进程是否随当前进程采集）, `--kernel-name`（只选匹配的 kernel 名）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）, `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-e95a4cf2623b4f"></a> 旧版 `3-3-kernel-roofline-analysis` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/pytorch-performance-profiling-tuning.md` 第 117–128 行使用 `--target-processes`（确定子进程是否随当前进程采集）, `--metrics`（按精确键采集；支持情况依架构和工具版）, `--csv`（以包括单位的 CSV 形式导出）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-4488669a42da81"></a> 旧版 `4-3-three-parameter-swizzle-model-swizzle-b-m-s` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/smem-swizzling-bank-conflicts.md` 第 288–290 行使用 `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-ca288eeadeb6d0"></a> 旧版 `diagnostic-method` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/common_optimizations.md` 第 180–183 行使用 `--import`（离线导入已有报告）, `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-6156ccd3b0ee3a"></a> 旧版 `diagnostic-methods` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/common_optimizations.md` 第 247–250 行使用 `--import`（离线导入已有报告）, `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-f54cbbba572ebb"></a> 旧版 `1-3-collect-only-specific-metrics-faster` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 82–89 行使用 `--metrics`（按精确键采集；支持情况依架构和工具版）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-4fb2619f06171d"></a> 旧版 `2-1-view-report-summary` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 102–105 行使用 `--import`（离线导入已有报告）, `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-428a466a2f2848"></a> 旧版 `q-how-to-obtain-achieved-flops-bandwidth` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 260–265 行使用 `--import`（离线导入已有报告）, `--metrics`（按精确键采集；支持情况依架构和工具版）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-38be5b0f09f7b6"></a> 旧版 `no-kernels-were-profiled-two-unrelated-causes` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-measurement-discipline.md` 第 141–148 行使用 `--kernel-name`（只选匹配的 kernel 名）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-024f8b5b3bdd31"></a> 旧版 `filter-by-launch-count` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 56–58 行使用 `--launch-skip-before-match`（按所有 launch 跳过指定次数后再匹配）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-e13f407675769a"></a> 旧版 `filter-by-nvtx-range` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 73–75 行使用 `--nvtx`（启用 NVTX 范围过滤或相关信息）, `--nvtx-include`（只保留指定的 NVTX 范围）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-678f82561e4821"></a> 旧版 `kernel-replay-default` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 168–168 行使用 `--replay-mode`（在 kernel/application 等重放方法之间选择）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-c356cd18ec8cdf"></a> 旧版 `application-replay` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 176–176 行使用 `--replay-mode`（在 kernel/application 等重放方法之间选择）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-740b2593187316"></a> 旧版 `range-replay` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 186–186 行使用 `--replay-mode`（在 kernel/application 等重放方法之间选择）, `--nvtx`（启用 NVTX 范围过滤或相关信息）, `--nvtx-include`（只保留指定的 NVTX 范围）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-30edb6c166a462"></a> 旧版 `application-range-replay` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 194–194 行使用 `--replay-mode`（在 kernel/application 等重放方法之间选择）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-f8faead0619269"></a> 旧版 `ensuring-reproducible-results` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 278–279 行使用 `--clock-control`（设置 NCU 采样时的时钟控制）, `--cache-control`（决定采样前是否清缓存等状态）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-aa461e3803e46b"></a> 旧版 `ensuring-reproducible-results` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 285–286 行使用 `--clock-control`（设置 NCU 采样时的时钟控制）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-a04af4588e2eba"></a> 旧版 `quick-reference-for-useful-commands` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 451–452 行使用 `--replay-mode`（在 kernel/application 等重放方法之间选择）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-7b1d607aae8216"></a> 旧版 `quick-reference-for-useful-commands` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 454–455 行使用 `--replay-mode`（在 kernel/application 等重放方法之间选择）, `--nvtx`（启用 NVTX 范围过滤或相关信息）, `--nvtx-include`（只保留指定的 NVTX 范围）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-49a04cd699dda9"></a> 旧版 `quick-reference-for-useful-commands` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 466–467 行使用 `--clock-control`（设置 NCU 采样时的时钟控制）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-093c150686f50a"></a> 旧版 `remaining-bottlenecks` 段在 `gpu-wiki/docs/nvidia/blackwell-geforce/ref-docs/cuda/sm120-nvfp4-split-k-gemv-bf16-optimization.md` 第 117–121 行使用 `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-1064bf6278491e"></a> 旧版 `7-1-key-metrics` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/hierarchical-reduction-memory-bound.md` 第 486–487 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--kernel-name`（只选匹配的 kernel 名）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-80d2008c9319b0"></a> 旧版 `filter-by-kernel-id` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 66–67 行使用 `--kernel-id`（按 context、stream、函数或发生顺序筛选一次 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-bbc4f5a05f8ba0"></a> 旧版 `single-node-full-rank-profiling` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 300–300 行使用 `--target-processes`（确定子进程是否随当前进程采集）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-a37a93357d90ea"></a> 旧版 `using-a-wrapper-to-profile-only-specific-ranks` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 312–317 行使用 `--target-processes`（确定子进程是否随当前进程采集）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-9b95ccb13800f8"></a> 旧版 `3-1-basic-commands` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/nsight-profiling-practice.md` 第 125–126 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--kernel-name`（只选匹配的 kernel 名）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-e6eba964a96f4a"></a> 旧版 `key-steps` 段在 `gpu-wiki/docs/nvidia/hopper/kernel-opt/gluon/optimization-guide.md` 第 259–259 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-aca5025b81d541"></a> 旧版 `pitfall-11-ncu-profiling-must-first-identify-the-correct-kernel-launch-index-general` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/pitfalls.md` 第 244–244 行使用 `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-b55f759e435b71"></a> 旧版 `pitfall-11-ncu-profiling-must-first-identify-the-correct-kernel-launch-index-general` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/pitfalls.md` 第 255–256 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-c38a699cb8ad8b"></a> 旧版 `1-1-collect-full-profile-data` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 48–53 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-513cc6cb49f6b3"></a> 旧版 `1-2-filter-kernel-by-name-alternative` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 71–76 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--kernel-name`（只选匹配的 kernel 名）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-e047e0d40919b3"></a> 旧版 `3-2-sass-instruction-identification-optimization-mapping` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 205–207 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-b41e28001c476c"></a> 旧版 `q-multiple-kernel-launches-how-to-locate-the-target-gluon-kernel` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 250–251 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-5922a12723bb9a"></a> 旧版 `q-multiple-kernel-launches-how-to-locate-the-target-gluon-kernel` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 253–254 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--kernel-name`（只选匹配的 kernel 名）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-3030ca041465c9"></a> 旧版 `6-ncu-common-commands-quick-reference` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 276–277 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-ce4eadae44ed98"></a> 旧版 `6-ncu-common-commands-quick-reference` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 279–280 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-4371c4fa318d43"></a> 旧版 `full-baseline-capture` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profile-driven-optimization-workflow.md` 第 69–81 行使用 `--target-processes`（确定子进程是否随当前进程采集）, `--kernel-name`（只选匹配的 kernel 名）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）, `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--section`（按具名 section 选择要采的指标）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-266dacf668e0d6"></a> 旧版 `candidate-using-the-same-harness` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profile-driven-optimization-workflow.md` 第 97–109 行使用 `--target-processes`（确定子进程是否随当前进程采集）, `--kernel-name`（只选匹配的 kernel 名）, `--launch-skip`（在已匹配到的 kernel 中跳过给定次数）, `--launch-count`（只采指定次数的匹配 launch）, `--set`（选一组预定义 sections，会影响可得指标和遍数）, `--section`（按具名 section 选择要采的指标）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-da2b11f4cadc37"></a> 旧版 `report-page-types` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 39–40 行使用 `--page`（选择输出的 raw、session 或其他报告视图）, `--csv`（以包括单位的 CSV 形式导出）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-bb25c238cd3522"></a> 旧版 `quick-reference-for-useful-commands` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ncu-profiling-guide.md` 第 448–449 行使用 `--page`（选择输出的 raw、session 或其他报告视图）, `--section`（按具名 section 选择要采的指标）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-c39e8f254fa7ad"></a> 旧版 `6-1-viewing-ptx` 段在 `gpu-wiki/docs/nvidia/common/ref-docs/ptx-sass-programming.md` 第 446–447 行使用 `--set`（选一组预定义 sections，会影响可得指标和遍数）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-4138ed89a51307"></a> 旧版 `quick-diagnosis` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/common_optimizations.md` 第 69–72 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-79179480bb4faf"></a> 旧版 `diagnostic-methods` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/common_optimizations.md` 第 244–245 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-c726ab4de2726b"></a> 旧版 `diagnostics` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/common_optimizations.md` 第 304–305 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-20af60afaa61df"></a> 旧版 `pitfall-11-ncu-profiling-must-first-identify-the-correct-kernel-launch-index-general` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/pitfalls.md` 第 259–260 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-d0c827a7933985"></a> 旧版 `3-1-extracting-sass` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 163–164 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-1445fa27d92ed9"></a> 旧版 `3-2-sass-instruction-identification-optimization-mapping` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 215–217 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="history-profiler-0479759e73ac24"></a> 旧版 `6-ncu-common-commands-quick-reference` 段在 `gpu-wiki/docs/nvidia/hopper/ref-docs/gluon/profiling_guide.md` 第 291–292 行使用 `--import`（离线导入已有报告）, `--page`（选择输出的 raw、session 或其他报告视图）。使用其他工具版本时，先在本版 help/原采集器核同名开关。

<a id="tool-8fd7946291bb4c"></a> 该固定工具输入包含 具名指标。原键 `gpu__time_duration.sum`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/references/lessons.md#L148)

<a id="tool-87da358e1f2c4b"></a> 该固定工具输入包含 `--csv` 以包括单位的 CSV 形式导出（38 行）。原键 `gpu__time_duration.sum`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/metrics.py#L6)

<a id="tool-4e3dfdd50d4887"></a> 该固定工具输入包含 `--clock-control` 设置 NCU 采样时的时钟控制（112 行）。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/atrex-gpu-gateway/reference/evaluation.md#L112)

<a id="tool-7d120251348d92"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（178 行）。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/extract_nvidia_asm.py#L23)

<a id="tool-33ff352990d13d"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（19 行），`--section` 按具名 section 选择要采的指标（19 行）。原键 `smsp__pcsamp_warps_issue_stalled_long_scoreboard`, `smsp__pcsamp_warps_issue_stalled_short_scoreboard`, `smsp__pcsamp_warps_issue_stalled_wait`, `smsp__pcsamp_warps_issue_stalled_math_pipe_throttle`, `smsp__pcsamp_warps_issue_stalled_mio_throttle`, `smsp__pcsamp_warps_issue_stalled_lg_throttle`, `smsp__pcsamp_warps_issue_stalled_not_selected`, `smsp__pcsamp_warps_issue_stalled_dispatch_stall`, `smsp__pcsamp_warps_issue_stalled_drain`, `smsp__pcsamp_warps_issue_stalled_no_instructions`, `smsp__pcsamp_warps_issue_stalled_selected`, `smsp__pcsamp_warps_issue_stalled_branch_resolving`, `smsp__pcsamp_warps_issue_stalled_barrier`, `smsp__pcsamp_warps_issue_stalled_tex_throttle`, `smsp__pcsamp_warps_issue_stalled_sleeping`, `smsp__pcsamp_warps_issue_stalled_misc`, `smsp__pcsamp_warps_issue_stalled_membar`, `smsp__pcsamp_warps_issue_stalled_`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/extract_stall_hotspots.py#L19)

<a id="tool-e6b80f031e3345"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（27 行），`--section` 按具名 section 选择要采的指标（27 行）。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/source_metrics.py#L16)

<a id="tool-764e2114aeef7a"></a> 该固定工具输入包含 具名指标。原键 `smsp__pcsamp_`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/warp_stalls.py#L18)

<a id="tool-bd05331e90f161"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（317 行）。 [原脚本位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/benchmarking.rst#L301)

<a id="tool-a70830cafa6a94"></a> 该固定工具输入包含 具名指标。原键 `gpu__time_duration.sum`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/classify_ncu.py#L17)

<a id="tool-91d44429116496"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（295 行），`--metrics` 按精确键采集；支持情况依架构和工具版（366 行），`--import` 离线导入已有报告（401 行），`--page` 选择输出的 raw、session 或其他报告视图（401 行），`--csv` 以包括单位的 CSV 形式导出（412 行），`--launch-skip` 在已匹配到的 kernel 中跳过给定次数（535 行），`--launch-count` 只采指定次数的匹配 launch（535 行）。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/profile_guide.md#L5)

<a id="tool-b730eb63e08643"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（295 行），`--metrics` 按精确键采集；支持情况依架构和工具版（366 行），`--import` 离线导入已有报告（392 行），`--page` 选择输出的 raw、session 或其他报告视图（392 行），`--csv` 以包括单位的 CSV 形式导出（403 行），`--launch-skip` 在已匹配到的 kernel 中跳过给定次数（526 行），`--launch-count` 只采指定次数的匹配 launch（526 行）。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/reference/profile_guide.md#L5)

<a id="tool-f8840f4cbe67a2"></a> 该固定工具输入包含 具名指标。原键 `smsp__pcsamp_sample_count`, `smsp__pcsamp_warps_issue_stalled_long_scoreboard`, `smsp__pcsamp_warps_issue_stalled_short_scoreboard`, `smsp__pcsamp_warps_issue_stalled_wait`, `smsp__pcsamp_warps_issue_stalled_barrier`, `smsp__pcsamp_warps_issue_stalled_math_pipe_throttle`, `smsp__pcsamp_warps_issue_stalled_mio_throttle`, `smsp__pcsamp_warps_issue_stalled_lg_throttle`, `smsp__pcsamp_warps_issue_stalled_not_selected`, `smsp__pcsamp_warps_issue_stalled_dispatch_stall`, `smsp__pcsamp_warps_issue_stalled_drain`, `smsp__pcsamp_warps_issue_stalled_no_instructions`, `smsp__pcsamp_warps_issue_stalled_selected`, `smsp__pcsamp_warps_issue_stalled_branch_resolving`, `smsp__pcsamp_warps_issue_stalled_membar`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L15)

<a id="tool-705d68b100528b"></a> 该固定工具输入包含 `--kernel-name` 只选匹配的 kernel 名（86 行），`--set` 选一组预定义 sections，会影响可得指标和遍数（285 行），`--import` 离线导入已有报告（433 行），`--page` 选择输出的 raw、session 或其他报告视图（433 行）。 [原脚本位置](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/profile_nvidia.sh#L17)

<a id="tool-6a2b4b9988c23a"></a> 该固定工具输入包含 `--kernel-name` 只选匹配的 kernel 名（866 行）。 [原脚本位置](git@github.com:t-head/DeepGEMM-for-sail/blob/f89eae10c0e90c20630b50e4314448f01321bfba/tests/utils.py#L842)

<a id="tool-732f566e58e969"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（31 行）。 [原脚本位置](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_chunk_delta_h.py#L30)

<a id="tool-0cdd5cd69b9e8f"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（36 行）。 [原脚本位置](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_fwd_o.py#L35)

<a id="tool-5bad27e84bf748"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（28 行）。 [原脚本位置](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_intracard_cp.py#L27)

<a id="tool-5daa969b41a843"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（32 行）。 [原脚本位置](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda.py#L31)

<a id="tool-34a1343cb2df49"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（32 行）。 [原脚本位置](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_bwd_wy_dqkg_sm100.py#L31)

<a id="tool-2249889764780a"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（40 行）。 [原脚本位置](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_fused_fwd.py#L39)

<a id="tool-baa1b91b9fd40b"></a> 该固定工具输入包含 `--set` 选一组预定义 sections，会影响可得指标和遍数（36 行）。 [原脚本位置](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_fwd_bwd_e2e.py#L35)

<a id="tool-f112e32d7890f0"></a> 该固定工具输入包含 `--target-processes` 确定子进程是否随当前进程采集（42 行）。 [原脚本位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L19)

<a id="tool-bb624bba7a8c2c"></a> 该固定工具输入包含 `--section` 按具名 section 选择要采的指标（2542 行），`--nvtx` 启用 NVTX 范围过滤或相关信息（2542 行）。 [原脚本位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cudax/stf.rst#L2504)

<a id="tool-7397de51b57a4b"></a> 该固定工具输入包含 `--metrics` 按精确键采集；支持情况依架构和工具版（351 行）。原键 `l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L351)

<a id="tool-ff405ede2c93bf"></a> 该固定工具输入包含 `--metrics` 按精确键采集；支持情况依架构和工具版（1942 行）。原键 `l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1942)

<a id="tool-01564cd73a48f7"></a> 该固定工具输入包含 `--metrics` 按精确键采集；支持情况依架构和工具版（639 行）。原键 `l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L639)

<a id="tool-ed8f0928c2c41b"></a> 该固定工具输入包含 `--metrics` 按精确键采集；支持情况依架构和工具版（491 行）。 [原脚本位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L491)

<a id="tool-4a6807d95c583f"></a> 该固定工具输入包含 `--metrics` 按精确键采集；支持情况依架构和工具版（675 行）。 [原脚本位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L675)

<a id="tool-7b3171c960db2c"></a> 该固定工具输入包含 `--metrics` 按精确键采集；支持情况依架构和工具版（722 行）。 [原脚本位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L722)

<a id="tool-5c7c02a3b782aa"></a> 该固定工具输入包含 `--metrics` 按精确键采集；支持情况依架构和工具版（45 行）。原键 `l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld.sum`, `l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld`, `sm__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_ldsm`, `smsp__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_ldsm`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L1)

<a id="tool-b6e917dbad4c8a"></a> 该固定工具输入包含 `--metrics` 按精确键采集；支持情况依架构和工具版（14 行）。原键 `l1tex__data_bank_reads`, `l1tex__data_bank_writes`, `l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld`, `l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_st`, `sm__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_ldsm`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/README.md#L9)

<a id="tool-639f6852ea4d5d"></a> 该固定工具输入包含 `--metrics` 按精确键采集；支持情况依架构和工具版（563 行）。原键 `l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld`，核该卡的 query-metrics 和 raw 单位后再使用。 [原脚本位置](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L563)

<a id="tool-f74b8a201e4546"></a> 该固定工具输入包含 `--target-processes` 确定子进程是否随当前进程采集（218 行），`--section` 按具名 section 选择要采的指标（230 行）。 [原脚本位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L157)

<a id="tool-b8b8333fc17b07"></a> 该固定工具输入包含 `--profile-from-start` 控制是否在应用起点即开始采集（150 行）。 [原脚本位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/docs/sm120_ncu_profiling.md#L1)

<a id="impl-cee269484e5b"></a>AMD 计数 TCP_TOTAL_READ 是所引资料的 L1 cache read 计数，用来调查缓存访问。 | 作者对该实现的说明 | [profile_guide.md L196](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/profile_guide.md#L196) · [profile_guide.md L196](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/reference/profile_guide.md#L196) |
| <a id="impl-fc24a09a7749"></a>AMD 计数 TCP_TCC_MISS 用于观察通往 L2 的 miss；解释前核具体 GPU 与计数范围。 | 作者对该实现的说明 | [profile_guide.md L197](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/resources/reference/profile_guide.md#L197) · [profile_guide.md L197](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/profile_guide.md#L197) |
| <a id="impl-5ae65b53d009"></a>NCCL Inspector 的 P2P Recv 图按接收方向展示 bus 带宽和执行时间，区分 NVLink-only 和多节点。 | 作者对该实现的说明 | [README.md L17](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/grafana/README.md#L17) |
| <a id="impl-0ab7440a82d4"></a>NCCL Inspector 的 P2P Send 图按发送方向展示 bus 带宽和执行时间，区分 NVLink-only 和多节点。 | 作者对该实现的说明 | [README.md L18](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/grafana/README.md#L18) |
