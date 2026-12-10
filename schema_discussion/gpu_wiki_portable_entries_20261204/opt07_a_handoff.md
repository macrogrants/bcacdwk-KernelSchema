# R07 A　正式工作树安装与单目录复验

已安装到固定工作区 `/home/shaohanyong.shy/KernelSchema/gpu_wiki/`。读者可从[Wiki 首页](../../gpu_wiki/README.md)选卡、指令、工具或编程问题，也可从[示例入口](../../gpu_wiki/examples/README.md)打开相应命令、源码与数据。R08 受测清单为 `a955a16c906aa0113fdd28f3179e6ad3501d723b72019eae0a3ef9f1ae617881`。[正式目录最终文件 SHA-256](opt07_a_final_sha256.tsv)

## 已发布的文件

| 核对范围 | 结果 |
| --- | --- |
| 安装前的工作树、索引、提交、旧件 | 逐一读取用户提交 `8d6cf9bf66f76dd45dfa20a05550e67f7d04c3af` 的 340 个 Wiki blob，计算 SHA-256，与现有索引、工作树及 R01 基表比对。32 个目录、340 个实体文件及权限一致，Wiki 内另增、未跟踪、被忽略、符号链接、异常模式均为零。 |
| 准备与切换 | 仓外候选、同盘准备目录与 R06 冻结的 `e435944949437437727adc20e5766f9b254e2ad612af433ce737bcb251cdc9ac` 匹配。切换前再次核两树与 Git 状态，Linux `renameat2(RENAME_EXCHANGE)` 将准备目录与正式根原子交换。安装后从正式目录独立重算相同 SHA。 |
| 原位置与恢复 | 原根完整保存在 `/home/shaohanyong.shy/gpu_wiki_portable_work_20261204/r07_previous_8d6cf9b/gpu_wiki/`，复核等同旧提交。正式位置仅有新树。交接时，对旧 Git 索引扫描得到 `339 D`、`326 ??`、`1 M`，共同文件名为根 README。10 个旧目录名退出，28 个新目录名加入。 |
| 同期工作 | 首次调查已存在 `schema_template/README.md`、`schema_template/tools/rules/values.py`、`schema_template/tools/tests/test_schema.py` 的改动。切换后宿主根 README 出现集成修改，由 B 单独核查。A 的正式写范围是 Wiki。Git 分支为 `main`，HEAD 同上，索引前后均为 `15662a7743f2896e8d8642c25744ee71cd9b99a2ead594489e74297622671f8c`，暂存差异为空。 |
| 成品与候选 | 正式目录与仓外 `gpu_wiki_portable_work_20261204/gpu_wiki` 全量一致，327 个普通文件共 4,636,097 B，全部 0644。50 个目录全部 0755。50 份目录 README、205 篇有唯一编号/主题文件名/单个 H1 的正文、57 张正文 TSV、14 份示例源件或输入、1 份许可。 |

[安装前后记录](opt07_a_installation.json) · [R18 blob、SHA 与文件模式](opt07_a_old_files.tsv) · [原子安装时的 R06 指纹](opt07_a_installed_sha256.tsv) · [目录进出](opt07_a_directories.tsv) · [377 个节点的权限](opt07_a_installed_modes.tsv) · [两树与 Git 最终复核](opt07_a_crosscheck.json)

## 现场发现的知识缺口

13 篇正文完成与主管、B 协调的发布修订。314 个 R06 文件逐字一致。B200 卡档按 load/store 给出 mbarrier 字节和 bulk group，链接到本地 mask 与 CuTe DSL 对照。对 256 B/元素、任意 FP32 类型转换、必需 SW128 等历史写法就地注明编码或证据条件。H100 SXM、H200、H20、MI300X、MI308X、MI355X 的 39 个 roofline 软件参数行按浮点 TFLOPS、INT8 TOPS 解读，保留原数值与模型范围。MI300X 卡档直接给稠密/带稀疏的 2,614.9/5,229.8 TOPS。MI308X 保留两套不同的软件假设。

E20009 直接给出所试 BF16x2 SAT 的 ptxas 拒绝条件。E20050、E20110 逐项保留独立发射窗，另给 HADD2/HMUL2 与 HFMA2 的混合观测、FFMA2 变输入对照。E20003 的 BF16 B 描述符补入 N/K 和 LBO 范围，接同库 FP4 布局。E50024 给出算法比较要锁定的输入和计时窗。E70010 连到同页带权/无权分母、CE 编译分支、输入类型表及另测的 softmax 线程选择。[每篇前后 SHA 与修改理由](opt07_a_revisions.tsv) · [R06→R07 逐行差异](opt07_a_revisions.diff)

## 正式文件与渲染结果

cmark-gfm 解析 255 份 Markdown，50 份 README 又经 Mistune 交叉检查。按真实文件系统建立每级直属集合，326 项均在本级渲染链接中出现，从根只走每级目录边即可达到 327 个文件。正文编号与 R02 冻结的 205 个语义路径逐一吻合。1,227 处本地链接和 3,022 个显式锚均可解析，81 次互链跨越硬件/微测与性能/编程两侧。四个根入口的第一条深链分别落到 B300 shared 上限、CREDUX 的延迟与发射率、GEMM 同一 action 的字节与时间、SM103 的 scale 布局。

57 个 TSV 均从本层 README 与同号正文直接可达。表头和各行字段数一致，13,425 个数据行。6 组示例的 14 个源码及输入均列在本层，有编号正文联系。17 次 HTTPS 引用指向 6 个归属、许可或公开规范地址。逐件扫描私有工作区、邻仓及已确认的悬空转介词，命中数为零。从已备份 R18 实物枚举 340 个页入口和 70,506 个显式片段，与 A/B 最终迁移账逐键相同，66,572 个保留坐标在成品命中实际文件/片段，4,274 个明确登记了移除理由。

[全部正文与渲染 H1](opt07_a_ids.tsv) · [目录直属项](opt07_a_children.tsv) · [四个根锚](opt07_a_root.tsv) · [正文、数据与样例关系](opt07_a_assets.tsv) · [全量本地链接](opt07_a_links.tsv) · [可选外链](opt07_a_external.tsv) · [实物核验](opt07_a_validation.json)

## 只携带成品时实际能运行什么

由上述固定正式目录复制到独立临时父目录，父目录仅含 `GPU Wiki`。在新的 Linux user、mount、network namespace 中挂载空的 `/home` 和 `/tmp`，仅保留回环接口、零 IPv4 路由以及系统安装的公开工具链。读者目录与其祖先没有 Git 元数据。验收器和 GFM 解析工具另置，示例的标准库路径用 Python 隔离模式运行。导出的文件清单及导航、数据和链接的所有审计输出与正式树逐字相同。

| 实际运行层级 | 可复算结果 |
| --- | --- |
| 无设备 Python 与人工输入 | H100 地址例中同为 16 sectors、8 lines 的两种配置分别覆盖 8 与 16 个 half-line。FMHA、MoE、MXFP4、scale layout、NCU 汇总/诊断及静态反汇编等 27 项命令及错输入对照通过。其中 VS16 映射覆盖 512/1,024 B，MXFP4 的 16,512 项分别给 28、14、15，五窗合并中位 3.5 µs。 |
| CUDA Toolkit 离线构建 | CUDA 13.1.115 按 `sm_103` 各实编 CUDA 可执行文件和 cubin。nvdisasm 与 cuobjdump 均检出 `LDG.E` 和 `SHFL.BFLY`。4 B 指针环 CPU 自检 65,536 节点、262,145 步，终点 40,917。ptxas 组装 `sm_103a` 教学 PTX，`probe_block16` 相对偏移 `0xb0`，两行摘录逐字一致。 |
| 真实二进制报告 | 用 NCU 2025.4.1 Report Interface 读取其公开附带的 Sobel 报告。long-scoreboard 原始计数 372、5 个非零 PC，`0x7ff17525d470` 占 274/372 = 73.7%，可读取该 PC 的 SASS 与 PTX。 |
| 设备启动 | 两个指针环步数和一次 warp issue 启动均实际返回 77，CUDA 报告驱动不足及可用设备数 0。历史周期、带宽与原报告中的值沿用相应设备/窗口，本机未重采。 |

[隔离导出、CUDA 与 NCU 原输出](opt07_a_offline.json) · [27 项命令对照](opt07_a_offline_controls.log) · [隔离复跑工具](opt07_a_offline.py) · [渲染复跑工具](opt07_a_verify.py) · [基线、成品和迁移复跑工具](opt07_a_crosscheck.py)

R08 可用最终文件清单锁定盲读样本。真实 GPU 周期、板型差异和未公开原始采集只能按各条目标出的输入与证据边界评估。宿主实际调用与有关测试由 B 独立交付。
