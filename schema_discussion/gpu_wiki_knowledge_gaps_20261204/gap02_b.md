# R02B 内部反查与写入工单

Wiki 为 KernelSchema dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2，AKA 正式 e09aea9a1c888171d188559398e9d9ebe5b9eadf，ATH 4b36474c3b9525e96d13427d5a241792c306bb60。讨论库记来源，正式库按题给数。没有改 Wiki、源仓、checkout 或 Git。所有新生成的原件、汇编、报告导出、查询响应只放在独立采集区 ~/gpu_wiki_gap_collect_20261204/gap02_b。

[五栈 P01–P12](gap02_b_programming.md) 有现 E、原版本/源行、数字、正反项与边界。[NCU Q01–Q13 及本机旁证 V01–V04](gap02_b_profile.md) 有实际量、同名对象、可用问题与证据等级。P12 与 P03 共用一个工单。P01、P05、P08、Q01、Q06、Q12 各自延展 R1 的 A05、A08、A09、A10/A11、bank、st_ffma，合并这些主张。Q05/P09/V04 是同一读者问题的编程/工具两面。按原键或行数相加会重复。

### 实际覆盖

| 分母与原件 | 已执行的反查 | 处置、边界 |
| --- | --- | --- |
| AKA 72 个挂载、65 个唯一 commit、742 个原生顶层分片、187661 个物理 blob 位置 | 每一挂载按父锁重列对象。对不超过 1 MiB 的指定源文本、配置和记录正文扫六组技术维度，121801 个物理文本位置，跨共享 blob 后 57808 个唯一文本对象；699 分片有合格输入。维度为 SM103、NCU 原指标、ABI/资源 API、布局打印与 scale、测试守卫、效率分母；再人工检查实际函数、输入、原图或输出。 | [742 分片逐行](gap02_b_shards.tsv)。55 分片有关联问题或同名版本坐标，308 命中后只作线索，336 个有文本但所列词无命中，43 个没有合格文本。55 不是候选数，43 不是不可访问。未形成题的分片没有宣称专家逐行读完。 |
| 未纳入第一遍正文筛选的 65860 物理位置 | [52 个 >1 MiB 的合格后缀及 OID](gap02_b_oversize.tsv)；其余按文件名分为很可能的 Doxygen HTML 29246、其他 HTML 1810、图像/PDF 2336、预编译/归档/报告等19、其他格式32397。各类均按顶层挂载回填。 | 分片处置保留与 R2A 图、源码表和卡档交叉。文件名启发式不把所有 HTML 降为无意义，1 MiB 是本轮宽筛界，深读按具体题解开。cutex 的原生 ncu-rep 即从二进制类实际导入。 |
| AKA 移动前 ebce3d754c46287d8008352c0a012b12f4f0651c 有 446 个文件；正式 851 条已清洗 records | 所有历史文件实际取 blob 运行同一维度筛选，170 有命中；正式所有 851 记录重新解 JSON，127 命中。新记录 vendor 分布 573 NVIDIA、249 AMD、25 generic、4 PPU。源身份和文本大小见 [446 旧章](gap02_b_old446.tsv)、[851 条正式记录](gap02_b_records851.tsv)。 | 直接审例一：旧 ncu-measurement-discipline 的13.15/0.9与11.58/1.5，在8节正式 JSON 的字节中已消失，基线 E 也读不出→Q11。反例：旧 ncu-rule-est-speedup 的27.52和5.8不在8节正式 JSON，但 E50005:577 与 E50023:77 已有 101888→590288、41083→42996 等原对照，不能计整章遗漏。旧 sm120-ncu-l1-hit-rate-shared-pollution 的49.93 也不在现记录，但 E50023:71 已给 990/880 与49.93，已有不增。 |
| R18 的选择器、R09 的 E 号迁移 | 以 R18 原实编与旧链接作为检索入口，14 个 CUTLASS 挂载逐 pin 对当版 SM103 builder、例89源码、packed x2 说明与 green95 定位，实际编译只针对 e8ecfad7。核新 E60001 直接回答旧/新例89 tile 及默认 cluster；E60012 的 N=64 层级题已有。 | [同名版本字段表](gap02_b_cutlass_versions.tsv)。文件缺特征仅说明此次文件/表达式不存在；不推出整个发布不支持某架构。原手工 StageCount 的模板失败、P03 的实际 K/M/N 比“已有选择器表”更细。 |
| ATH 开发侧自测与 KB | 阅读 ATH 根 AGENTS/README/SKILL、KB AGENTS/README。只使用正式只读 verb 查 KB；用 12 个正式命中的 calibration id 作 12 次 get，不猜键；另按正式 reduction/elementwise recipe 取原理、模型、量与版本冲突。仅用根开发侧可读的 profiler/selftest 的报告、源码和已随库提供的结果/manifest，未访问引用所指运行缓存。 | [正式查询指纹](gap02_b_receipts.tsv) 与 [60 个摘要行](gap02_b_profiles.tsv) 的分母分立。后者为三个快照各20行（18输入regime，最后一项重复三次），真实 GPU1 baseline、GPU2 两份 final；同架构不等于同次或同设备。所有可移动的论断是条件化事实。没有读取 KB 内容/索引/证据/缓存目录或非正式 API，没有调用写 verb。 |
| 既有 Wiki 用过的本机 NVIDIA 工具与 SDK 样例 | 对已存在的 NCU 2025.4.1.0 包六份示教原报告确实导入，读 session + API + 源输入，并与安装版手册自身的章节、四张具名 2080 Ti 图对照。 [字段、报告哈希](gap02_b_sdk_samples.tsv) | V01–V04 为既有工具例的本机厂商旁证，与 AKA/ATH 的内部候选分列；正式页如采用自写表和算例。未为非 B300 寻找新外源，未使用联网，此轮不触发外购资料。 |

### 本地反查能复验的输入

1. 按例89的真实 collective 打印类型，宿主程序输出 P01；改手工 StageCount<4> 为失败负对照；按 grouped:61–97 取原 typedef 读 CTA 与对齐，再用原 testbed 的整除/取整复算 P03。主机实际执行的是只打印类型的程序，不是 GPU GEMM。编译组包括 stage.cu、smanual.cu、s32.cu、group.cu，工具参数 nvcc -std=c++17 --expt-relaxed-constexpr -arch=sm_103a、GCC 13，include 为固定 CUTLASS 的 include、tools/util/include、examples/common。
2. 将四个 b32 寄存器作为两条 BF16×8 多播指令的共同操作数，分别汇编 sm_80/90/103，cuobjdump 核 0x20 与0x50。将 suite 的 DLPack 1.3 C 头用于 FP16 假想视图得 14B；重编原布局可视化工具，RowMajor(2×3,ld=5) 打印10个槽；对 CuTe DSL 4.4.0 执行 QuACK 单独 canonicalizer 的7组正/负输入。原 QuACK 锁 4.6.0.dev0，额外的 4.4.0 MLIR 原生混版过程异常退出。错误不会抹去纯 Python 分支，也不构成锁定环境 MLIR 正例。
3. 运行真实 NCU 解析函数的宽/长 CSV 与双 ID 反例；对 cutex 单次报告，两 API 的差集8项；对六份厂商示例的 metric_names，均839个不同名字。原报告生产字段、安装包版本、命令路径版本三者照原字段分别保留。SDK 样例不是 ATH 2026.1 的原件。未重新发射任何 GPU 工作来生成这些历史计数。
4. 把 Q06 的两个原始整数、Q09 的 3 档 TB/s/slots、Q10 的前提阈值与真正输入对齐。R3 将 R1 的校准摘要与开发自测章节合并：同核同工况可合并，缺共同时钟/卡号/确切 build/原 action 时保留出处级别；将 NCU 百分比、归一化、打印单位、总流量与单个地址的属性分开。R5 若建 2026.1 目录，只以提供的 minor 标签命名；2026.1.1.0 CycleScope 原有500个 case 只与方法互链。
5. R6 独立盲题可指定 (grid=4×10, CTA N=192, 对齐=32) 求 grouped 的三组 N，给首两组 slice 正例和带 step=1 负例，用同 raw 的两个不同输出面求1303−1295。R9 可以要求分开回答哪个精确版本生产了已有 Sobel、哪个 build 只用于导入，一次 coalesced 转置有多少 shared wavefront 与多少 global sector，或索取 1.424× 的实际分母。

### 许可与应保留的缺件

- CUTLASS C++ 核其 BSD 许可，CuTe DSL 对应文件另标 LicenseRef-NvidiaProprietary/EULA；P06/P07 仅转述已呈现的接口事实及自写算例。CCCL DeviceRadixSort 头原行 SPDX BSD-3，DLPack 的根 LICENSE 为 Apache-2.0；FlashInfer 内嵌 TensorRT-LLM 的上述具体文件标 Apache-2.0，不把根仓许可自动延伸到所有子文件。AKA 代码作者与 Apache-2.0 标注、QuACK 许可按相应源路径核。厂商 SDK、截图和 ATH 开发侧正文/完整原表均留原处，正式知识无需作者账读权限。
- ATH 2026.1 校准没有给精确 NCU build 或逐 action 原始 report，已取得的报告是开发自测 JSON 摘要。若读者问题只求已给出的上述 ratios、反例与工况，现证足够。只有需要精确补丁版本、误差因果、未知原采样或每卡原 action 时才记为缺件。2025.4.1 ReleaseNotes 是本机权威旁证，不能证明某份 2026.1 摘要的内部计数路径。
- 本轮未取得 4.6.0.dev0 的相同依赖环境，未在异构设备、green context 或真实 NVLink multicast 映射上运行示例。这些缺件只影响相应 GPU 运行/特定绑定的验证，不影响已有编译、CPU 输入、设备报告与 API 合同。
