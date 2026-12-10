# R08A　HGX B300 的 INT8 分母、TMEM 行列与两种 warp 微测

## 三题的正式答案

| 读者问题 | 结果与适用边界 | 仓内入口 |
| --- | --- | --- |
| G1 单 GPU 与八卡平台的规格怎么选 | NVIDIA 4169750 Oct25 第 5 页右下 HGX B300 单 GPU 栏为 307 sparse TOPS，脚注 2 得 153.5 dense TOPS。HGX 网页八卡项 3 sparse POPS 按十进制除八为 375，再减半为 187.5。307×8=2.456 POPS。厂商没有给出能解释差额的条件。 | [E10001 单 GPU 与平台的两个原厂口径](../../gpu_wiki/hardware/nvidia/E10001-b300-hardware-specifications.md#hgx-int8) · [E20049 的选择与算术后果](../../gpu_wiki/microbench/nvidia/b300/tensor/E20049-tensor-peak-by-cta-group-and-operand-source.md#int8-denominators) |
| G2 普通/packed x8 及 M64 | 四版手册的 fragment、pack/unpack、Layout F 的逻辑行和地址图及 ld/st 表逐版列号。普通 x8 每线程八个 b32，对八列；pack 每字跨相邻两列，步长若沿用 8，在八步内只覆盖 72 列。M64 group ::1、非 .ws 的 m=37 可映到 lane 69 或 85；探针的高半读零仅属该次。 | [E80007 语义、等待与目标](../../gpu_wiki/programming/ptx/E80007-tensor-memory-allocation-and-completion.md#x8-fragment) · [E60009 CuTe 寄存器视角](../../gpu_wiki/programming/cute-cpp/E60009-tmem-transfer-register-width.md#x8-plain-packed) · [E20014 一字节写回](../../gpu_wiki/microbench/nvidia/b300/arithmetic/E20014-packed-conversion-rounding-and-control.md#row-major-quant-writeback) · [E20006 实测的行标记](../../gpu_wiki/microbench/nvidia/b300/tensor/E20006-tensor-memory-load-store-and-wait.md#tcgen05-ld-operands-and-participants) |
| G5 B300 warp dense INT8 的持续读数 | xzwgit 的 B300 整卡 CUDA event 报约 151 TOPS；AbiralShakya 的 B300 SXM6 AC 独立测得 503.814 整数 op/(SM·cycle)，与 148 SM、另窗校准 2032.39 MHz 合算 151.54408724808 TOPS。依赖链 73.9492 cyc/MMA；原正确性探针 128 项全对且无时间；同一 tcgen05 per-kind 探针的 BF16 成功、i8 在 sm_103a 被拒。二者均不回填 tcgen05 的空标量。 | [E20031 的两个发布者和测量窗口](../../gpu_wiki/microbench/nvidia/b300/tensor/E20031-warp-matrix-instructions-and-fragment-loads.md#dense-s8-warp) · [仓内三行原数与条件](../../gpu_wiki/microbench/nvidia/b300/tensor/E20031-dense-s8-windows.tsv) · [E90003 的模型空字段](../../gpu_wiki/programming/sass/E90003-instruction-classes-and-throughput-units.md#contract) |

INT8 的两个实测来源由 R07B 找到。读回许可树中的逐 SM JSON、核源码、时间计和 event 源码，逐字段对新 TSV，并核作者定点提交与同作者后版 README。整卡 event 缺正式迭代数、逐次 ms、SM 数与频率；逐 SM 发布物缺三次原 span 和动态时钟曲线，各自方法有独立的精度上限。G1/G2 的 NVIDIA 图、厂规原件及历史 ATH 返回均未放进 Wiki。远端链接用于追溯，离线正文及自写示例足以作答。[32 项源物与使用范围](gap08_a_sources.tsv)

对厂商重取 22 件。Oct25 PDF 的 438,824 字节和 SHA 与 R07A 相同；四版 PTX 的四份手册和各四幅图也逐件同 SHA。HGX 官网完整 HTML 两次请求与 R07A 的 SHA 均有差异，逐行核了本轮响应的 HGX B300 栏、8× SXM、3 POPS 与脚注 2，不能凭整页哈希判出另一个产品版本。[22 件复核](gap08_a_vendor_recheck.tsv) · [HGX 表中所比的单元与脚注](gap08_a_hgx_columns.tsv)

## 离线复算与版本准入

- 正规单 GPU 的 307/2、八卡规格的 3×1000/8/2 已按两张不同厂商表复算。以报告中四舍五入的 event 值 151 分别参照两种 dense 规格，可以得到约 98.4% 和 80.5%，不能用这两个比例认定规格差额的成因。
- S8 K32 每条 warp 指令有 2×16×8×32=8192 整数 op。逐 SM 侧按 16 个 warp、64 次外层、16 次展开、4 个独立组得到 65536 条/CTA。0.0615007×8192≈503.814；原数乘 148 和 MHz 再除 10⁶ 即得 TOPS。该结果和 event 的整数精度分别保持。
- M128 的普通 x8 主机例全量枚举 16384 个不同坐标。w=2、t=5、s=2、r=3 得 (69,19)，一字节行主序、128 B 行距时为 8851 B/sector 276。pack 同一步取得第 38/39 列。主机例使用标准库 Python，地址集合不代表旧 CUDA 核实测 sector 或 DRAM 流量。[仓内坐标样例](../../gpu_wiki/examples/layout/README.md#tmem-x8)
- 新自写 PTX 同时包含普通 ld/st 与 pack/unpack ld/st。PTX 9.1、ptxas 13.1.115 build 37061995，sm_103a/f 各以八字生成四条预期数据指令；七字在各自两个 ld 和两个 st 上拒绝。普通 sm_103 在八字及七字均拒该形状。六次静态组装只验证工具链，没有新 GPU 运行。[自写 PTX 及复编方法](../../gpu_wiki/examples/disassembly/README.md#tmem-x8-build) · [逐构建哈希和诊断](gap08_a_builds.tsv)

这三题合计改 8 篇已有 E 正文、15 份各级 README，新增 1 张同号数据表与 2 份自写例。独立副本中重跑坐标和编译检查，核 A 所改页渲染后的 476 条本地链接。原 R04A/B、R05A/B、R06A/B 六项程序在合并树重跑，R05A 含 --assemble。旧程序对历史 SHA 的相等数量仍按实际输出记录，复核方法与 R08 冻结摘要各自保存。[26 文件的改前/后 SHA](gap08_a_files.tsv) · [按表检查](gap08_a_verify.py) · [结果](gap08_a_checks.json) · [6 项回归实际输出及指纹](gap08_a_regression.tsv)

## 16 篇新增正文与 58 单、6 个外题

将 R01 的 205 个 E 文件与现树 221 个 E 文件做差集，恰为保留的 16 号。其首建主要取材为 H1 锁定项目正文、图表或代码 12 篇，本机 NVIDIA SDK 原报告 2 篇，H2 ATH 2 篇。按域是硬件 9、微测 4、NCU 3。RTX 2080 Ti 微测原文与 SDK 示意图分角色；RTX A4500 的 E10029 和 E40018 共用同六份报告，分别回答可见硬件和单 action 负载；E40017/19 共享方法树，分别按指标定义和具名 workload 作答。这两篇各有本轮 H3 实物增补。G1/G2/G5 均合并进原有编号。[每篇的独立问题及来源轴计数](gap08_a_new_entries.tsv)

16 篇的账有 147 个条目/来源关联，按各物件 SHA 全局去重为 110 个。H1、H2、本机 SDK、H3 的关联行分别为 60、49、16、22，对应 50、31、10、19 个不同 SHA。此分母涵盖作者报告、数据、代码、图表、工具物件、共同方法和选定查询回执，不能当做 110 次独立的运行。R05 的共同方法包在表里明确署为关联证据。[逐物件的原账、所在行与角色](gap08_a_new_entry_sources.tsv)

按原 16 篇的卡型和条件复核 32 条入口，包括近名设备、板型未注和跨设备实验。型号索引增加 B200 整核、H20/H200/L20/5090 attention、分板型 W4A16、A4500 actions 的直达锚。E21701 的 SM100 @power 仍无商业 SKU，H20Z 图题冲突仍按原有条件保存。[逐入口与目标](gap08_a_card_routes.tsv)

R04A 16、R04B 24、R05A/B 各 9，共 58 份内部工单的原锚逐一打开，登记当前 SHA、锚后文字及历史验法；与 B 对齐后将 G1–G6 的主要、第二落点和缺件另作 6 行。R05A 补 NIB、GRP-extra、DL-extra 是三个后补落点，不另占 58 个原工单。G4 的同版本完整八项原 action 和 G6 的同条件多读 warp、固定指令 ILP/压力转折仍缺，已经收录的其它窗口可各自作答。[64 行答题覆盖](gap08_a_coverage.tsv) · [与基线、源物和目录的联结程序](gap08_a_coverage.py)

R06 的 742 个分片中，346 个分片属于“原生用途已筛，未签额外问题”。本次对接的是已签问题、按 SHA 复用的工件和公开实物；对这种分层筛查的 346 片没有追加逐语句核签。R9 给新读者只分发冻结 Wiki 与无答案的问题，待双方封存后再给出本账。[独立提问稿](gap08_a_blind_questions.tsv) · [R06 分片原裁定](gap06_a_shard_verdicts.tsv)
