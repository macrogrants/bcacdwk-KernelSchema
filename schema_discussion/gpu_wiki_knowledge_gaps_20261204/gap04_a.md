# R04A　卡档、跨卡算子与 B200 整核计时

16 单均已写入 Wiki，新增 E10022–10030 九份独立设备档、E21701–21703 三篇跨卡比较、E21008 一篇 B200 微测。五张同号 TSV 集中在 cross-card，卡页链接到各自问题。全部 36 个改动路径中，19 个新增（13 个 E、5 张表、1 个目录索引），17 个原地修改。开始时这批路径的已存在文件与 R01 的用户提交冻结字节相同；共用的根/厂商索引按冻结时双方的实际状态记账。正式页没有复制原图、PDF、报告二进制或第三方代码。本轮没有运行 GPU 实验。[16 单的实际 E#锚、表、读数与前后 SHA](gap04_a_orders.tsv) · [逐文件两端 SHA、大小和变更类型](gap04_a_files.tsv) · [63 件内部原物的 pin、路径、页/行、字节和 SHA-256](gap04_a_sources.tsv)

## 从卡与表能查到什么

| 入口 | 已写入、可复核的差别 |
| --- | --- |
| [NVIDIA 型号、板型与实验图例](../../gpu_wiki/hardware/nvidia/README.md#by-measured-device) | K40 到 V100 各自保留 19 个原厂参数。P100 保留 720 与另一版“最高 732 GB/s”；V100 的单板 125、实验 1.38 GHz 理论 112.7、cuBLAS N8192 实测 83，以及八卡 1 PFLOP/s 分开。A100 的 40 GB SXM4、40 GB PCIe、80 GB SXM 跨链；NCCL 示例把总字节除 1024³ 后标作 GB。A4500 的 CUDA 可见字节、A6000 的 shared/SM、2080 Ti 的两流重叠与四张指南图各有原物。 |
| [CUTLASS 的图例卡型和各版分母](../../gpu_wiki/microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#by-card) | 3.0/2.8/2.2 共有 232 个图格，213 个可读、19 个未画。五张发行图另有 152 个坐标，含 3 个相对基线处无可辨增量、3 个柱顶到达显示上缘。复取 11 个 SGEMM NT 的像素高度，A2 81.4%、A40 85.3%、L40 86.3% 等只支持原图精度。叶级索引、NVIDIA 厂商与硬件层的具名入口均可达原问题。 |
| [Attention 按设备和方向](../../gpu_wiki/microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#by-device) | R2 三图 12 个输入，加重查四图 22 个输入，合计七图 34 个 case、136 个柱标。含 4 个文件名/图题不一致的 16K case。58 个原报告摘要行去重：17 行 H200 CuTe D512 对照在 E21202 已有、正文另保留 6.00/6.05 冲突；H20/L20 重复或按梯度精度分别列示的 3 行合并；剩 38 行，加 §4.3 的 5090 两行，正式条件表共 40 行。T4 的三图分别检读，另外两幅重标题的 15 个柱顶一致。 |
| [W4A16 三板型](../../gpu_wiki/microbench/nvidia/cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#shape-and-device) | 从固定论文 PDF p3–5 再提取六表，各 6 行。36 个 M/N/K × 2 路 TFLOP/s 与附表全部对齐。H100 PCIe 表 3/6 的作者部署标签与表 9 填错的 132 SM/HBM3 保持分级。A100 PCIe/40 GB 的短 M=1/N512，split-K 比 DP 慢；两块 A100 均有按作者所示精度相等的 M=1/N1024 行。 |
| [B200 4096³](../../gpu_wiki/microbench/nvidia/b200/E21008-fp16-gemm-tile-and-consumer-timings.md#full-problem) | 6 个图中原始毫秒从作者程序的数列直接读回；70 ms 全问题朴素基线、未计时步骤、教学 smoke 各自说明。0.103529/0.094139≈1.09975×；末项 cuBLAS 与多 consumer 的 0.094139 来自同一个数组。锁频数值未给。 |
| [H100 SXM5](../../gpu_wiki/hardware/nvidia/E10006-h100-sxm-hardware-specifications.md#compute) · [PCIe](../../gpu_wiki/hardware/nvidia/E10005-h100-pcie-hardware-specifications.md#hopper-peak-domains) · [HGX B300 单 GPU 和整板](../../gpu_wiki/hardware/nvidia/E10001-b300-hardware-specifications.md#eight-gpu) | 扫描版 H100 白皮书 V1.04 p20/39 确认普通 FP64 33.5/25.6 与 FP64 Tensor 66.9/51.2 TFLOP/s，p40 带宽行保有 Not Finalized。早版预估、旧工具字段保留原有身份。B300 恢复两个迁移残句的主语，修清 INT8 307/153.5 与八卡折算 375/187.5 的单位、FP4 的 14/13.5，保留 DGX 2.1 TB/2.3 TB 两个文件的范围。 |

## 对未签出分片的复核

R03 的 290 行“词命中/邻图”和 356 行“两次范围扫描未签”中，本轮选取了七个确有具体问题或邻近原件的分片。逐行记原位置数、实际读过的文件和页内范围。在 234 项的 LeetCUDA kernels 中，对 35 份文档/表以卡名和时长筛查，深读 merge 的原表、测试程序及服务日志。QuACK 的 20 项 benchmarks 只按具名 SM120 问题签两件。其余 639 个未签分片、这两个较大目录中未深读的文件留 R06 按已答工况抽查。[实际复核去向](gap04_a_shard_review.tsv)

- **L20 合并两个 attention 状态。** 旧 E50008 解释按 LSE 合并两个局部输出；R18 的原卡资料和已有 E10010/E21301 没有这张单卡计时表。核 30 行（FP16 的 18 行，BF16 的 12 行）的 Triton/CUDA 比值和同锁 2 次热身、20 次 event 平均程序，选 4 个固定 token/D 的原值写入正文。例如 4,096 tokens、16 heads、D=128 FP16 是 0.08289/0.01981 ms，48 heads 是 0.30397/0.23511 ms。4K/1K 部署下的平均 TTFT 降约 0.59%，统计的是 32 个成功请求。[L20 的实际计时和部署边界](../../gpu_wiki/microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#l20-merge)
- **H800 SXM5 稠密长度与稀疏 top-k。** 复读 FlashMLA 两篇原说明，对照 R18 硬件问题和 E10009。既有 E 已给 250/410、460、580/660 TFLOP/s 和 656 B；本次补 top-k=2048 稀疏对稠密约 3,000 tokens 的相近时长，以及独立稠密 BF16 压 K 分块的九次 TMA 共 73,728 B。benchmark 原树的两个文件分别写出结果和读取 CSV 绘图，未附可还原交点毫秒的该次 CSV。[H800 的序列交点及载荷](../../gpu_wiki/hardware/nvidia/E10009-h800-sxm5-hardware-specifications.md#mla-task-length)
- **B200 中间步骤的工作量。** 读 async 章 step 5/6 的 grid、tile、调度和示例初始化：1,024 个输出 tile 与 148 个持久 CTA，平均约 6.92；代码里的 SM_COUNT 属示例配置。performance 章的约 2 PFLOP/s、8 TB/s 是算例屋顶，没有新增原始设备时长。[B200 的持久 tile](../../gpu_wiki/microbench/nvidia/b200/E21008-fp16-gemm-tile-and-consumer-timings.md#persistent-tiles)
- **重复与无数据原件。** QuACK 的具名 5090 原表和 I/O 程序与 R18 修前卡档及 E21404 的两 dtype、六个 N、七个操作逐格一致。84 个位置含 5 个 SMEM 标记（BF16 一格、FP32 四格），不重复成表。LeetCUDA 的独立 docs 原生分片只有 .gitignore。FlashMLA 的排程示意图没有独立设备测点。[已有 5090 原问题](../../gpu_wiki/microbench/nvidia/rtx-5090/E21404-reduction-width-and-shared-memory-ceilings.md)

另在已签 FFPA docs 分片中重读未被旧三图表覆盖的四幅定量图。D=320 的 H800 PCIe、L20 以及 RTX 5090 的 D=640/1024 都有明确 F/B/SDPA/FFPA 整数标签。RTX 5090 的 D=1024 自注意图确有 133/78 和 83/32 TFLOP/s，而同锁 PDF §4.3 说其 D=1024 条件下 SDPA 编译失败或 spill 严重。该 PDF 叙述与图的 dtype、版本和后端无法按原运行对齐。本文限定到各自来源，不把图当成复跑论文。[RTX 5090 的两个测窗](../../gpu_wiki/microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#rtx-5090)

## 验收与交接

对 9 个固定 PDF 重新从 Git blob 取字节核全 SHA，H100 复看无文本层的 p20、39、40。R04 的脚本逐行校验 W4A16 原 PDF 的 36 对结果、新旧绘图表的坐标、11 个 SGEMM NT 柱及重题图的 15 个柱顶。6 个独立 SDK 报告均重新用 Nsight Compute 2025.4.1 的 SDK 和 CLI 打开，核实每个为一个 range/一个 action、全部已列计数、四项设备属性、生产 build、设备名及可见内存。另目读 RTX 2080 Ti 四张示例图。GFM 渲染并检查这批 31 页全部 219 条仓内链接和显式目标锚，16 单正文锚均已存在。[运行脚本](gap04_a_verify.py) · [实际运行值](gap04_a_checks.json) · [74 条计划交叉边与现有 href](gap04_a_crosslinks.tsv)

- R05B 的 E40018 尚待生成。E10029 已直连 E40007#measurement，E40018 建成后补 E10029→E40018#samples 及报告回链。74 条 R04A 计划边中其余 73 条均落到现有文件或锚。E10027 已有四组原始分母，R05B 可在原锚补报告诊断，不需另贴原图。
- R06B 可复核其余 FFPA 图中 RTX 5090 不同 N/方向的速度图与本文的 TFLOP/s 图是否可按同参数配对。T4/“GTX 3090”两份独立 raw run、H20Z/H200 冲突图、D1024 的具体 SDPA 后端和 dtype、P100 720/732 差异原因、B200 实际锁频仍需原实验的独立物证；现有原文足以限定适用范围。
- R07A 的 B300 厂规题 G1 可重取 NVIDIA 4169750 Oct25 p5，按旧 SHA 对照原 PDF 的左右列和脚注。本轮查到三份历史凭据及原系统 JSON，没有取得原文件字节。外援仅核厂规与版本；B300 的实际 IMMA 整卡稳态吞吐另归 G5，不能以 153.5 或 187.5 充填。[原外援缺件与取证条件](gap03_a_r7.tsv)
