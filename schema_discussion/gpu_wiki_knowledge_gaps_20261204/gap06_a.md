# R06A　固定 AKA 来源的分片复查与补写

以 KernelSchema `dd4836f7` 为用户基线、AKA `e09aea9a` 为主锁。R06A 的 33 个正式文件包括 20 篇原编号 E、10 份目录和 3 张新表。18 个差量键中有一项是与 R06B 共用的出处校勘及导航，其他键有新增条件、数值或纠错。同一 PDF、设备或代码版本可支持多个问题，18 不是新增篇数。[逐题此前能答什么、现在补了什么](gap06_a_delta.tsv) · [52 条固定原件坐标与摘要](gap06_a_sources.tsv) · [文件前后指纹](gap06_a_files.tsv)

## 742 个分片实际查了哪些东西

对 72 个挂载逐级从父 commit 取子 gitlink，65 个不同 pin。重列原生路径及 blob 后与 R3 的 187,661 个位置守恒。按原生文件名和完整 OID 比较，600 组分片内容不同；142 个与前组的原生路径/内容完全相同。其中两处重新做了版本调用，故最终主处置中只有 140 项列为“同片复用”。R6 新筛不依赖工作树文件名的假定版本。[全量三键、原格式、已有卡/编程筛查及 E 候选](gap06_a_shards.tsv) · [最终主处置](gap06_a_shard_verdicts.tsv)

| R3 原处置 | 分片 | R6 深核问题 | 同片复用 | 原生非目标 | 前轮问题回验 | 原义项与现 E 操作数 | 原测缺件 | 完成筛查、未另签 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 原件/实现已签 | 69 | 12 | 9 | 0 | 48 | 0 | 0 | 0 |
| 同名版本/背景 | 27 | 9 | 4 | 0 | 0 | 8 | 0 | 6 |
| 原词或邻图命中 | 290 | 4 | 39 | 8 | 5 | 35 | 0 | 199 |
| 原两范围未签 | 356 | 2 | 88 | 105 | 1 | 18 | 1 | 141 |
| 合计 | 742 | 27 | 140 | 113 | 54 | 61 | 1 | 346 |

- **原生正文。** 将 Markdown、表、源程序、XML、HTML、SVG、notebook 等原件按固定 blob 筛六轴，含具体计时/报告 API、原始量与单位、特定接口和反例。720 个分片有合格正文，156,216 个物理正文位置实际读取，60,689 个不同内容。该文件选择下没有大于 3 MiB 或前缀含 NUL 的正文；另 31,445 个位置按原载体另列。共 59 个分片含 174 处“型号与工程单位相距不超过约 220 字节”的物理位置，重新取得全部 174 个原段、含 168 种 pin+路径组合。这里的数是筛查位置，仍要区分源内的真测量、教学设置与误命中。例如 Gluon 教程里的 t4 是导入名，FlyDSL 的 8.1 是章节号。另一个命中是 H200 上约 1.7 ms 的同步设备属性查询，复核构造函数后已解释只缓存 device 0。[742 个分片全文筛查的分母](gap06_a_body_scan.tsv) · [174 处的原行、可用性和去向](gap06_a_close_decisions.tsv)
- **程序及图/附录。** 从所有分片的源实现/测试、正文表、容器和配置分层选择 2,715 个原件位置，包含 1,690 个 OID，重新读取并核当前对象；精确的源行与 R16→R17→重组后 E 锚及附表逐一重连时另记操作数。命中变量名只是导航证据，不能证明旧压缩已保存整段意思。只有确有读者问题的原件另进事实表。R3 的 356 组中，例如 Step 7 附录的计数和 cutex 旧 epilogue 实现能补缺；290 组中，QuACK 六张不是六次独立观测，FlashMLA 的返回 1 秒甚至是工具接管时的占位。带截图、论文和成套旧表的已有题另经 R04/05 工单回验。[分片代表原件和本体片段](gap06_a_native_samples.tsv) · [构造函数和 epilogue 的固定版回执](gap06_a_cutlass_versions.tsv)
- **历史工具。** 把 R05B 的 661 个 R11 坐标，包括 629 个上轮只留原处置的位置，返回 147 份固定文件取原区间。569 个旧章区间、47 个由旧章生成迁移记录的坐标、45 个工具坐标分别取 SHA。跨条目比对数字和指标名作导航，表中明确标出仅标题、其他编程域、同词或同数值尚不能归源的区间。旧稿举两个不同 K，K=4096 的 4160/576 早在 E50006；真正缺的是 K=8192 的 4 MiB×4096=16 GiB，原文写成 16 TB。[661 处区间的实际摘要、旧结论及现页入口](gap06_a_history.tsv)

346 行的窄结论是“该分片经分层筛查没有签出额外独立问题”，并不声称已经人工证实其中每个设备、API 或比较都能在 Wiki 作答。收到的 31,445 个其它载体也不能凭目录断言已读取每个图像像素或执行每个二进制。旧工程记录只用于其已冻结的输入、快照与义项。原件级深读、同 blob、数值重算、无原测和弱线索在上述账中各自可查。

## 新增或纠正的答案

- **卡与研究数据。** H100 的 114/132 个 SM 分别有 29,184/33,792 KB 寄存器；从 DDR 的 1,593/2,619 MHz 可复算 2,039/3,352 GB/s。厂规 L2 50 MB 为每卡，已纠正 PCIe 卡档读者易误用的论文表头。A6000 工作记录的封面汇总没逐行列卡，第 21 页将 19.7→21.7 TFLOP/s 归到 A100，已取消 R04A 全九行“同卡”的说法，并补第 22 页 N=256 的双核 19.328 µs。V100 的 FP16 残差把 ±16、4096² 的 max error 从 8.32 降至 0.24。P100 与 GTX Titan 的 CUB 两组输入分别给 591/583 和 255.1/228.7 GB/s，型号索引可从 GTX Titan 进入。[H100 资源](../../gpu_wiki/hardware/nvidia/E10005-h100-pcie-hardware-specifications.md#physical-resource-totals) · [A6000/A100 的实验身份](../../gpu_wiki/hardware/nvidia/E10028-rtx-a6000-ampere-device-and-measurements.md#cublas-shape-trace) · [V100 的两种补偿](../../gpu_wiki/hardware/nvidia/E10025-tesla-v100-hardware-specifications.md#half-input-refinement) · [P100 与 GTX Titan 的归约](../../gpu_wiki/hardware/nvidia/E10024-tesla-p100-hardware-specifications.md#cub-reduce-device-rates)
- **实际测窗。** W4A16 除表 1–6 外补图 9/10 与表 7/8 的 13 项观察，可以分别算延迟比约 1.90 和 issued IPC active 比约 2.29。FFPA 的十张倍率图共 80 个 case、152 个有效方向；RTX 5090 8K/16K decode 两种方向各异，L20 的 1K 图只给反向。另核绘图器的纯演示模式会写 RTX 5090 标签、保留固定速度比、没有原始时间或吞吐图。QuACK 的 19/22 个前/反向 BF16 形状共有 82 个近似速度比，两套对照的 epsilon 合同不同。图未给设备名，保留在归约技术页。B200 的 18 个 paged decode 形状、45 个有效后端组合有实报均值；MI355X 的 HCA 由 8 wave 改 4 wave，34.9→30.4 µs。[W4A16 单次 A100](../../gpu_wiki/microbench/nvidia/cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#split-factor-and-profile) · [FFPA 倍率表](../../gpu_wiki/microbench/nvidia/cross-card/E21702-figure-speedups.tsv) · [RMSNorm 测窗](../../gpu_wiki/programming/cute-dsl/E70010-normalization-and-reduction-operators.md#rmsnorm-timing-windows) · [B200 后端分表](../../gpu_wiki/microbench/nvidia/b200/E21006-paged-decode-backends.tsv) · [MI355X 原测工况](../../gpu_wiki/microbench/amd/mi355x/E21504-lds-swizzle-and-attention-dispatch.md#hca-compression-decode)
- **测试、负例和历史参数。** CUDA 13.1.115 离线编 2SM grouped VS32，宿主实调 void-C 时 beta=1、指向零值的 beta_ptr、指向两项空指针的 beta_ptr_array 均拒绝。14 个 CUTLASS 挂载的 12 个独立版本分别查 ordinary DLPack producer 的接受/异常回退。旧新 epilogue helper 对 C 开关与 FP6 拒绝一致，显式 (4,1) warp 配置只有新锁接受。FlashMLA 原聚合函数在自写时间线上真正返回每轮 5、每 launch 2.5、端到端 9 µs。Step 7 附录的单线程初始化和 128 到达分开；CUTLASS 例 47 的五种同形状调度不能套同一分母或把 1005 MHz 写成卡的额定值。[2SM 实例的返回矩阵](../../gpu_wiki/programming/cute-cpp/E60016-gemm-test-shapes-and-fixtures.md#grouped-void-c) · [跨版本传参](../../gpu_wiki/programming/cute-dsl/E70007-jit-targets-and-ffi-inputs.md#dlpack-version-matrix) · [epilogue 的 N 与 stride](../../gpu_wiki/programming/cute-dsl/E70003-async-copy-and-pipeline-completion.md#epi-width-and-stride) · [计时分母](../../gpu_wiki/programming/cuda-cpp/E50010-attention-timing-windows.md#flashmla-kernel-timer) · [例 47 的实报数据](../../gpu_wiki/programming/cuda-cpp/E50006-grouped-gemm-tiles-and-mask.md#streamk-original-timings)

## 复验和 R07

R04A 16 单、R04B 24 单、R05A/B 各 9 单的正式锚及当轮检查已全部重新执行。R05A 脚本比较的旧文件指纹有合乎预期的差异，计数另列在本轮签收；旧文件指纹没有被改写。独立 Wiki 副本上检查 407 条本地链接，按 45 个 B200 输出复算数据字节和带宽，对十幅图的 152 个倍率标签另以像素柱长核读，最大偏差 0.056×，受图标签的一位小数和像素刻度限制。R06 未运行新 GPU 实验；原报告、数字标签、合成行为、CPU 准入、离线编译和设备执行各有边界。[58 单逐项签收](gap06_a_r45_tickets.tsv) · [R4A](gap06_a_recheck4a.txt) · [R4B](gap06_a_recheck4b.txt) · [R5A](gap06_a_recheck5a.txt) · [R5B](gap06_a_recheck5b.txt) · [离线验收](gap06_a_checks.json) · [FFPA 图形校验](gap06_a_ffpa_pixels.txt)

R07 仅接 B300 的具名问题。厂规历史版、PTX 的定版 fragment 图、NCU 2026.1 指标定义分别与实际 B300 action、持续 warp IMMA INT8 测窗、扩展竞争扫点分开。G6 已有 1/4/16 KB 和 NB 1/4/16，G2 已有 M64 Layout F 探针上半 lane 的结果，旧范围已缩窄。无法凭第三方补回的旧 Session、T4/3090 原机运行、H800 同次 trace、RMSNorm 六图的设备或各笔记时钟留在原证据边界。[各题通过/失败条件](gap06_a_r7.tsv) · [ATH 一侧的最新采集边界](gap06_b_r7.tsv)
