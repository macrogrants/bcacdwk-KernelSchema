# GPU Wiki 独立交付审计 B · Programming 与 Profile

2026-12-04。下文所有正文位置从单独交付的 `gpu_wiki/` 根算起。目录内能查许多技术参数、原理、人工算例与已经抄录的结果。有些实际输入约定连判断所需的转换、舍入位置都没有写全。即使读者已安装 CUDA、NCU、Python/PyTorch，仍不能仅用目录复跑冻结候选、内部 CSV 或 ATH 原回执。三个操作层次有不同边界。

## 覆盖与计数

| 范围 | 页数 | 行数 | AKA 字面 | ATH 字面 | 并集字面 | 剔除英语误中后 AKA / ATH / 并集 |
|---|---:|---:|---:|---:|---:|---|
| programming/cuda-cpp | 51 | 43,627 | 7 | 3 | 9 | 7 / 3 / 9 |
| programming/cute-cpp | 45 | 24,507 | 1 | 0 | 1 | 0 / 0 / 0 |
| programming/cute-dsl | 19 | 11,566 | 3 | 0 | 3 | 3 / 0 / 3 |
| programming/ptx | 10 | 3,109 | 1 | 1 | 2 | 1 / 1 / 2 |
| programming/sass | 1 | 568 | 0 | 1 | 1 | 0 / 1 / 1 |
| profile | 16 | 2,790 | 6 | 2 | 6 | 6 / 2 / 6 |
| **合计** | **142** | **86,167** | **18** | **7** | **22** | **17 / 7 / 21** |

按页统计。全文去掉显式 HTTP(S) URL 字符，保留链接标签和代码，按 ASCII 标识符边界、不区分大小写匹配 `AKA|atrex-kernel-agent` 与 `ATH|athanor|b300kb`。唯一词义误中为 `programming/cute-cpp/documented-constraints-and-use-cases.md:441` 的英语 “aka anything in std::”。`programming/cuda-cpp/stream-event-and-validation.md:870` 的 `'author': 'atrex-aka'` 是真实署名，仍计入 AKA；该页的 ATH 指第 35 行的原工况。另两份交集页是 `profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md` 与 `profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md`。ATH 锚和返回键产生许多行命中，相关页也确有 ATH 或 athanor 正文。`aka_capture_0` 受下划线边界限制，不单凭它计页。

完整枚举、每页的命中行、代码块和若干转介模式见 `b_page_inventory.tsv`。排查覆盖 142 页文本并为所有 9 个含围栏的页面核对了 11 块代码输入。下文为逐问题追踪、跨全 W 搜同题/文件、读上下文后可下判断的案例。没有对 86,167 行的每一技术断言独立求证。实际 W 的 340 个普通文件都是 Markdown，无符号链接。没有读取受限包、兄弟仓、Git 对象或临时采集件，也没有联网或执行 GPU 编译/导入。

## 技术问题在包内答到哪一步

| 位置 | 读者需要回答什么 | 已有内容与缺口 |
|---|---|---|
| `programming/cuda-cpp/attention-cache-contracts.md:15,17,31,33` | 原 `fmha_bf16`、`fmha_fp8_per_token_head` 的 LSE 返回 ln 还是 log2？ | 分别只说“对数底要按此题转换”“按本接口的底数检查”。给出的原定义是两份不随包的 `problem/reference.py:75`、`:71`。全 W 按两个完整算子标识符搜，只有本页该题与其窗数清单。L55 的自然对数转 log2 是另一题 `mla_expanded_fp8`。这是缺少实现/验收数值合同；原测量隐私并非回答底数的必要组成。 |
| `programming/cuda-cpp/attention-cache-contracts.md:23,25` | `fmha_fp16` 与自己参考对比的具体误差门限 | 只告知阈值不能照抄 BF16，给原包 reference 位置。全 W 该完整名字只在这两行出现。未把未知阈值猜成常见容差。 |
| `programming/cuda-cpp/moe-routing-and-combine.md:7,9` | 按原 `bf16_fused_moe` 合同复现两次投影间的 BF16 舍入 | 页内写了 expert 结果按 score 加回、就地写和返回 `None`，但“各自在参考规定的位置转换成 BF16”没交代转换相对激活、加权等运算的精确顺序。该精确标识只在两行出现；L9 指向未附 `moe/bf16_fused_moe/problem/reference.py:80`。 |
| `profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-classifier-decisions.md:3,9,11,14,20,24,26` | 已填若干别名后可否解释判据？能否由任意 report 严格复演原分类？ | 表内 18 分支，可手验 F 的缺键/阈值和高寄存器数的 K 分支。第 24 行的 `not already_has_mem` 只解释为“已匹配 memory 类别”，没列哪些前置标签设此状态。完整 `already_has_mem` 在 W 只出现此处，D 的 `st_bytes_ratio` 也只出现 L11。要复演所有分支、实际 metrics 读入和派生量，L26 只给 `e09aea9a:src/aka/execution/profiling/nvidia/ncu_classification.py`；该脚本文件名在全 W 无直接 URL。现成百分比/阈值可读；Wiki 不是自行可运行的原分类器。 |
| `programming/sass/b300-blockscaled-mma.md:324–338,353` | 单独一个无单位的吞吐数可否用作归一分母？ | L326 明说若原 unit 为空“按派生过程核单位”，表中 BF16 行写 TFLOPS，但 FP16 的 2291、dense FP4 的 4582、block-scale 的 9164 行只有裸数。表给候选和差异，指向 UID；未给这些空单位原字段各自的推导链，精确结论应限制在“保存的数值”。INT8 的 L337 另写“原条目没有标量结果”，属于来源缺值。 |
| `programming/cute-dsl/python-input-and-layout-conditions.md:35,851,967,1011,1018,1049`；`programming/cuda-cpp/runtime-status-and-buffer-calls.md:402` | 表中路径能否照抄执行或对照？ | `remote_abba_script` 的三个候选路径未给定位函数；`gate_index` 提示运行 `build_kernel_records.py` / `tools/build_hardware_index.py`；`session_root` 取 `DSH_HOME` 或 `.dsh/aka-sessions`，`startup_token` 引用 `aka.contracts.startup`。后页列 `python3 tools/sandbox.py --kind evaluate --mode correctness_only --no-sync`，已标“作者调用/选项范例”。所有脚本/模块均不随 W，`remote_abba.py`、`tools/build_hardware_index.py`、`tools/sandbox.py` 未发现直接 URL。L1049 举的 CCCL / conv2d 固定源码也不对应服务模块。它们是原项目内部逻辑的摘录，不是公共 CuTe DSL 命令。 |

宽泛转介也要点开上下文看。`见所列原定义/使用条件` 共 570 次、395 行、4 页：`programming/cuda-cpp/communication-build-and-error-paths.md` 120 次，`communication-requests-and-window-lifetimes.md` 228 次，`communication-source-inputs.md` 183 次，`programming/cute-cpp/client-layout-and-type-contracts.md` 39 次。`见此 section 的主语` 出现于两页 13 次。部分表格仅列词或残句，未引进必要上下文，例如 `client-layout-and-type-contracts.md:74` 的几种 Schedule 都只是名字，L92 是两条选定源码示例；`communication-requests-and-window-lifetimes.md:58` 的 GIN put 行同样只转介，但同页 L151 等行提供了信号、接收 CTA 和 wait 条件。不能因每个转介行而认定整页或底层定义必然私有。88 页含 49,007 个带 `decision-` 锚的原代码摘要；对这些逐行还原/直接回源能力不作整批保证。

## 原文给出结论、原样重放依赖外部资料

1. **历史原包，共八页含 `kernel_wiki/`。** `programming/cuda-cpp/{attention-cache-contracts,grouped-and-quantized-gemm,moe-routing-and-combine,recurrent-state-contracts}.md:5` 及 `programming/cute-dsl/operator-entry-points.md:5` 均明示“原输入、原始时长和部署字段仍在原权限位置”；这五页合计有 47 行“原包”路径。前四页用 20261030 原树，四题 DSL 另用 20261019 原树。另三页是 `programming/cuda-cpp/b300-mxfp4-gemm.md:3,48,56,62,76,92`、`profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md:5–11,21–30,38–47`、同目录 `l20d-capture-accounting.md:3,7–26`。冻结 `problem/reference.py`、形状/工厂、选中候选、证书、CSV/JSON 都不在 W。第一个 MXFP4 页写明原 case 几何的可整除条件，精确尺寸明确保留在原库。Profile 脚本通过外部 KernelSchema Git 对象 `git show` 取 `result.json`、`0.csv`、`2.csv`；只安装 NCU/Python 无法提供这些对象。汇总表可以手算或用程序核计数，不能据此恢复各窗时长。
2. **ATH 回执。** 三个查询页 `programming/cuda-cpp/kernel-optimization.md:266–272`、`programming/ptx/b300-blockscaled-mma.md:140–149`、`programming/sass/b300-blockscaled-mma.md:351–357` 明示“原授权读者”，分别 104、4、104 个正文条件与返回键表行，共 212 行。本地“原键”链接跳的是本页表。真正查询须 athanor 指定提交的 `bash b300kb/tools/query.sh get <UID>`，脚本与库未提供。`kernel-optimization.md:15` 仍能读出 tiling 条件；PTX L95、106 有 5/5、0/5 及区别；`programming/cuda-cpp/launch-and-data-movement.md:246` 标 ATH 且给两组 µs 和 Wiki 内探针锚；`profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md:73,79,81` 提供 nvJet 解码示例、单位和人工边界题，另指有权限者的 `get p:data/knowledge/nvjet-kernel-naming.md`。这些是可读结论和外部独立取证两件事。
3. **未给可用 URL 的个别原件。** `profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md:7` 明说 H100 报告含主机信息并“按原受众回源”，没有该 `txl_fa_profile.ncu-rep` 的直接 URL 或 W 内工件。该页可答实际板型、工具版本、哪些 byte/occupancy 键缺失；读者无法独立 import 该 launch。章末其他互联网链接不能代替此报告。另例 `programming/cute-dsl/historical-techniques.md:30` 与 `programming/cute-cpp/selecting-a-collective.md:125` 都提 `mxfp8-b200-high-performance-memory-bound-kernel.md`；后一处已给 128×128、512 B、布局及坐标算式，但该文件裸名在 W 中没有直接 URL，也没有该名文档。
4. **旧章位置并非一律裸名。** 三份 `{cuda-cpp,cute-dsl,ptx}/historical-techniques.md:5` 点名定版 atrex-kernel-agent。在 CUDA 历史页 L13–14 等确有逐章 HTTPS，另有 22 行 `.md@行` 裸名。CuTe DSL 历史页有 34 行裸名，例如 L13、30。两份 Profile 还有 3 行 `ebce3d75:…md@行`（BF16 L56、168；H100 L34）。两份 SM120 页 `programming/cuda-cpp/sm120-serving-and-pipeline-controls.md:3,9–51` 和 `programming/cute-dsl/sm120-state-and-copy-controls.md:3,9–69` 合计 19 行“原权限位置”+裸源名。部分原件在同页后文或 W 另一页有同名固定 URL，例如 `gdn-chunk-fwd-pitfalls.md`。同名 URL 仍需核提交与章节。术语本身没有触发公共字面计数的页也可能明确依赖旧树，如 `programming/cute-cpp/shared-layout-for-tensor-operands.md:69`。两目录共有 49 页含指向 `https://github.com/alibaba/atrex-kernel-agent/` 的 URL；仅此不能认定本机依赖或已验证匿名可达。
5. **可读构建结果与原始产物。** `programming/ptx/sm103-assembler-compatibility.md:3,9–14,33,83,86` 给出 480 次构建、314 对象、166 拒绝和按操作数/版本的格子。表中的 `add.rn.f32x2 t,b,c` 或几条指令的箭头序列不是含目标、寄存器、入口及协议的独立汇编文件；本页、W 都不提供上述 480 个原件/构建日志，不能仅凭表逐字核当时的输入。例 89 的公开复编另有完整输入位置，见下节。

## 从 Wiki 入口实际核验

| 入口/位置 | 仅 W 可完成的动作 | 复跑所需的额外输入和性质 |
|---|---|---|
| `programming/cuda-cpp/b300-mxfp4-gemm.md:24–41,52–74` | 第一段纯标准库代码在与工作区无关的 `/` 路径启动隔离 Python，原断言通过，点积 28、0.5×28+1 为 15。第二段领域预期 28/14/15 与 16,512 元素也在正文。 | 第二段实际 `runpy.run_path("problem/reference.py")`，需要获准取得冻结算子包，CPU PyTorch 只是另一先决。正确性证书和新候选的重验另需 L76、92 的文件与环境。 |
| `programming/cuda-cpp/launch-and-data-movement.md:5–15`；`programming/cute-cpp/diagnosing-instantiation-errors.md:7,24–33` | 文中能回答按字节填充的位型和 CuTe layout 的 size/cosize。 | 前者明确是调用者提供 stream 和 4B 设备指针的函数片段，需 CUDA 头和调用者。后者是静态断言编译片段，需 CuTe 头；均不可当独立可执行应用。 |
| `programming/cute-cpp/b300-blockscaled-gemm-layout.md:22–41`、`programming/ptx/b300-blockscaled-mma.md:7–24`、`programming/sass/b300-blockscaled-mma.md:7–35` | 例 89 的偏移、预期输出、成功/拒绝、SASS 静态计数在正文。 | 公开定版 CUTLASS 源、声明的 `CUTLASS46`、nvcc/ptxas/cuobjdump；按所写命令可产生下一页使用的 `103a.ptx/.cubin/.sass`。它们不随包但有明确的公开输入和生成步骤；无需 AKA/ATH 或原工作站。未在本审计下载或重编。 |
| `programming/cute-dsl/b300-blockscaled-gemm.md:7–20,42,49,53–63` | 可读四个门禁预期、成功模块的类型/PC。 | 版本锁定并链接 PyPI、NVIDIA CUTLASS Python 示例，须切到外部定版目录才能导入 `sm103_dense_blockscaled_gemm_persistent`。L11 是 predicate 示例，没有用于 L42、55 三种模块的完整离线 descriptor 驱动或构建物；逐字比同一 cubin SHA 与读数不同。 |
| `profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md:9–30`、`b300-async-copy.md:7–17`、`b300-report-provenance.md:3–7`、`programming/sass/b300-blockscaled-mma.md:58–77` | 公开 Moral 报告的汇总字段、单位、算式、SHA/launch 都可离线读。例如 17,226,318,080 读字节、5,102,848 写字节、5,534,048 ns 可复算 3,113.710 GB/s。 | 实际导入依赖联网取得定版公开归档和 NCU。主文给下载 URL、包 SHA、解包、`study="$PWD/runs/..."` 和导入命令；SASS L61 的 `$study` 由该流程定义，单独 shell 需重设。L62 的 `/opt/nvidia/nsight-compute/2025.4.1/extras/python` 是装 NCU 的一个 Linux 路径，其他前缀需替换，和内部报告目录无关。 |
| `profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md:3,7–26` 与同目录 `b300-mxfp4-gemm.md:9–47,55–57` | 独立解析页内 20 个算子的 case 分组，核出 200 case、505 单 launch 窗、495 多 launch 窗、1,000 窗、1,900 launch。页内解释同窗 ns 求和再转 µs。 | 明示授权仓 Git 和原 CSV/JSON，具体时长不能在 W 检验。需要补采 DRAM 时，还需原候选、输入、计数权限和可匹配的目标；原 CSV 缺相关计数。 |
| `profile/nsight-compute/nvidia-sm103/2026.1.1.0/*-active-cycles.md:5` 与 `../2025.4.0.0/b300-bf16-gemm.md:210,214` | 七页分别 50/100/100/100/50/50/50 个 case（cuBLAS、CUTLASS、DeepGEMM、FlashAttention、FlashInfer、FlashMLA、Triton），给定版 CycleScope 工况/输入、参考行及正文周期。 | 每组有明确的 manifest HTTPS，逐 case 的原始 Session/rep 未取得。能复核公开摘要；不能承诺下载那 500 份 Session 重导。 |

## 来源本身尚缺的项目

- `programming/ptx/b300-blockscaled-mma.md:95,112,119,125` 说明 E7 的每侧地址/时序仍缺，.ashift 两例缺逐字 PTX、小版本及融合点 cubin/SASS，FP32/F16 舍入假设尚缺同机输出。查 UID 是授权查已收材料；现有文字没有承诺 UID 能提供这些未取得输入。
- `programming/cuda-cpp/stream-event-and-validation.md:35` 和 `profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md:178` 标明 ATH 原失败格没有 CUDA error code；`programming/cuda-cpp/sm120-serving-and-pipeline-controls.md:111` 给出 K=8704 的整除算术但原记录跳过 S=2 的其他原因未取得。
- 原 L20D 包没有此次的二进制 Session、cubin、行表（`profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md:7,55`）。有权者可取历史 CSV/JSON，和能够逐 PC 解释此次机器码是不同条件。另有独立公开 BF16 报告的 161 个选中地址能读 SASS 却未取到 PTX/源行（`programming/sass/b300-blockscaled-mma.md:100–104`）。
- `profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md:7,21` 的 H100 PCIe rep 已有但限制原受众，L21 讲的是未取得独立原报告及采集版本的其他旧方法，不能合并。

## 可检索清单与排除规则

- `b_page_inventory.tsv` 逐页列路径、物理行数、去 URL 的命中行、是否确指项目、ATH 原查询、历史位置及转介行、代码块首行；没有人工判词的行表示文本筛查，不表示每项技术独立验证过。
- `b_literal_candidates.tsv` 载 48 页 352 个物理行上 447 条“疑似相对源码/脚本/数据/裸旧章名”线索，按 Wiki 页、行、名称过滤。候选来自路径状代码字面、部分裸名与历史 `.md`，移除了 Markdown 超链接后再找。附全 W 是否有**同 basename** 的普通文件/URL，不保证同版本、同目录或该行给直接原链。源操作字样、测试输出名可能形似文件，扫描不覆盖所有自由文本，不能把 447 当作缺陷数。
- 去除 URL 后，对本范围检查 `../schema_workflow`、`schema_discussion`、`gpu_wiki_collect`、`~/`、`/home/`、`/Users/`、`/workspace/`、`/root/` 均为零。绝对路径出现的实例还包括 NIXL 的 `/mnt/storage/testfile`（`programming/cuda-cpp/communication-build-and-error-paths.md:149–151`）和执行器的 `/tmp/libcxx.XXXXXXXXXX`（`programming/cute-dsl/python-fixture-and-oracle-conditions.md:525`），分别是上游存储范例和临时文件名。CUDA_HOME、NCCL_HOME、CMAKE_CURRENT_SOURCE_DIR 属相应项目/工具自身设定；只有需要特定未交付的本地材料时才列为依赖。
- `programming/cuda-cpp/stream-event-and-validation.md:1769` 的 `microbenchmarks/gpu_pipe_microbench.cu` 在 W 内没有这个源码文件，不过 `microbench/nvidia/B300/warp-collectives.md:95` 有该文件的定版互联网 URL。与没有对外入口的 `txl_fa_profile.ncu-rep`、ATH 库、冻结私包分别计。
