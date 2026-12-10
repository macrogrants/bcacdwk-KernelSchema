# R08 出版冻结与读者交接

两岗合流后的 Wiki 有 **381 个文件**。SHA256 清单逐一核对正式树、独立只读副本和压缩包的每个文件。副本根目录为 `/var/tmp/gpu-wiki-gap08-release.ExJWR1cf/gpu_wiki`，上层只含这个目录，往上没有 Git 仓库。压缩包只有同一个 `gpu_wiki/`，不含讨论账、原报告、厂商图像或源仓。可另解包到空目录。此次发布通过文件系统导出，未执行用户仓库的 Git 写操作。[冻结压缩包](gap08_frozen_wiki.tar.gz) · [逐文件 SHA256](gap08_final_sha256.tsv)

| 对象 | 冻结数 / SHA256 |
| --- | --- |
| `gap08_frozen_wiki.tar.gz` | 1,187,982 B，`6282423f6987bb771749bc99ea6ff073ac230fac48f7c932ce5e331e655156bf` |
| `gap08_final_sha256.tsv` | `5aae7b6c401a8c53d12e0a4acb2f4b84e7a534a1fe01568a8b280db22e9e3a72` |
| 221 个唯一 E 正文 | 硬件 30、微测 94、NCU 19、编程 78 |
| 其余文件 | 54 个目录 README、82 张同号同目录 TSV、21 个示例文件（源码、输入或摘录）、3 个独立许可文本 |
| 两岗相对 R08 起点的合计 | 34 个已有文件改动 + 6 个新文件 = 40 个文件；沿用现有 E 号。B 的 16 个文件中含两岗共用索引。 |

## 冻结核验

从冻结根 README 按渲染后的 GFM 导航，可到达 381/381 个文件。54 个目录逐层查了 380 个直属子实体（目录通过自己的 README 进入，直接文件必须列入当前目录）；221 个 E 的文件与标题号唯一，82 张同号表均由正文直接链接。所有 1,701 处本地链接可读，带 fragment 的 610 处逐一对应 3,155 个显式锚中的实物。还检验了 TSV 行宽、UTF-8、嵌入图片、私有路径/受限查询与讨论文件指针；独立副本内只含常规文件和目录。许可不明的 FastPair 八张表及另外的验证包只保留在 R07 讨论定位，未在出版物中引用或变换重发。[全树检查](gap08_final_checks.json) · [全部本地链接](gap08_final_links.tsv) · [独立验收脚本](gap08_freeze_check.py)

56 处可选公开引用去重为 44 个 URL（含 fragment），分属 29 个文档地址。本次核了 29 个目标；官方文档锚核 HTML id，单卡规格 PDF 核第 5/7 页，GitHub 内容用固定提交的公开 contents API 核文件及行号。预检发现一处 TMA 源码引用超过文件末行，已在正式页修到 167 并从冻结版复验。读者可以在离线正文中找到复算所需的工况、量纲和结论。[外部引用的读取方式、HTTP 状态与指纹](gap08_final_citations.tsv) · [各引用出现位置](gap08_final_outlinks.tsv)

在冻结副本的正常入口运行了 **11 个 Python 程序、3 个 CUDA 编译/链接实例、4 个 PTX 输入**。35 条独立回执含既有 CLI 的额外输入、同 cubin 的 SASS 核对、主机 pointer-chase 自检和 sm_80 不支持 multimem 的负例；A 另核过 TMEM x8 的目标与寄存器数矩阵。使用 CUDA 13.1.115、GCC13、Python 3.13，未发起 GPU kernel。这些检查不能给出新的设备吞吐或历史版本的运行结果。[35 条冻结副本输出](gap08_final_examples.tsv) · [运行脚本](gap08_examples.py) · [TMEM 编译矩阵](gap08_a_builds.tsv)

## 编辑与作者核验

- **G3。** 两个固定 NVIDIA deb 重新取得并验完整包 SHA，执行各自的 collector。2026.1.0.0 build 37166530 和 2026.1.1.0 build 37634170 在 GB110 的完整 484 行同为 `ad7c2ebd0d0b0d02a0bacb21020f1dde1791b3015d04e9133b94ad938ff1cf51`。重新构造全部 11×4×11 名称并对 23 条正式校准名取子集，按 SDK 指纹及源行核 CC103 图表和两版规则的差异。叶页给方向冲突占比、requests/路数、Tensor 的两个持续峰值分母及同 action 收集模板。GPU1 和 GPU2、公开 collector 与原 ATH 采集身份均分列。[实际 collector 回执](gap08_b_collector_receipts.tsv) · [正式词典与同窗收集](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1/E40017-calibration-denominators-and-metric-scope.md#gb110-collector-dictionary)
- **G4。** 逐行从许可证明确的固定 20 个 launch 复核过滤条件、几何、时间、三个 stall ratio，以及八项在每行的缺失；两个 stride 工况为两个不同的单核采集，各项计数在各自的同一行。正式表附作者、版号和 Apache-2.0 许可。29.49× 是整核耗时比，适用原地址模式，并不能给出共享冲突整数。[同核 stride 对照](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1/E40019-workload-preconditions-and-profiler-windows.md#shared-stride-reference)
- **G6。** 核了 10 个完成窗口、3 个四级流水点和 MIT 的两份调度协议。读者可以分辨单次同步、单 SM 流式、全卡 event、各 CTA 中位周期与 PC 采样。大 tile 的新增观测没有多读 warp；R06 已签过的 1.00/1.10/6.21× 维持原归属。没有用无读 warp 的单发起线程测试给竞争阈值。[大 tile 的四级流式分母](../../gpu_wiki/microbench/nvidia/b300/scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#bulk-four-stages) · [更换 warp 放置和指令的相邻观测](../../gpu_wiki/microbench/nvidia/b300/scheduling/E20015-warp-placement-and-contended-scheduler-issue.md#placed-warp-observations)

B 的确认脚本直接核了 8 份固定公开数据、程序与协议文件的 SHA，重跑两个 collector；大安装包与解包的 SDK 仅作临时取证。A 的 G1/G2/G5 测量、模型、编译、源原件与限用项分别由 A 的记录签收。[B 文件前后指纹](gap08_b_files.tsv) · [固定实物复验程序](gap08_b_recheck.py) · [A 的文件与来源定位](gap08_a_files.tsv) · [两岗 G1–G6 的逐题边界](gap08_b_boundaries.tsv)

## R03 工单、R06 分母与外援边界

103 个 R03 输入中有 95 个实际分配给工单，另外 8 个以已答/暂缓/无独立测量的原处置逐行保留。正向、反向对账共有 116 条输入→工单边，收敛到 58 单（R04A 16、R04B 24、R05A 9、R05B 9）。每单从原计划锚接实际写入、R06 签收、R08 文件内容/锚；另列 R05A 对 NIB、GRP、DL 的 3 次补写，单数仍为 58。六个 G 是在 R06 缩窄范围之后额外受理的专题，不替代 58 单。新增的 16 个 E 从旧 205 变为 221，均有独立正文、问题与来源对应。[103 个输入与最终 SHA](gap08_final_candidates.tsv) · [58 单和附锚的事实接续](gap08_final_orders.tsv) · [58+6 主答与锚后正文](gap08_a_coverage.tsv) · [16 个新 E 来源](gap08_a_new_entry_sources.tsv)

| R06 原范围 | 内部统计及其所能支持的判断 |
| --- | --- |
| H1 原生坐标 | 72 个挂载、65 个 pin、742 个分片、187,661 个物理位置。720 个分片有合格正文；156,216 个文本位置实筛（60,689 个不同内容），另 31,445 个其他载体。174 个型号邻单位命中逐段复核，分层取 2,715 个原件位置。346 个分片仍只支持「这组筛法未另签新题」。 |
| H1 历史资料 | 661 个区间坐标来自 R06A 的 147 个固定文件；R06B 交叉看先前留原处置的 629 个坐标、119 个不同 blob。在该 629 个工具轴位点中，43 项有技术新增或校正，51 项复核已有答案，415 项记录来源角色，112 项本轮非目标，8 项缺件。它们不是 629 个互异 E。 |
| H2 正式接口 | 总体 6,219 = 6,177 个非 pending 项 + 42 个 pending。R06B 的 48 次 search、50 个完整 get 与 3 个 verify 合计 101 份回执；返回 245 个不同具名身份（9 个首次）。实名并集 4,941，剩余 1,278 个尚未具名。R08 的公开厂商查询和独立研究数据未计入这项并集。 |
| 不可由六项外援补写的原实物 | 旧原机的身份、原时钟、原 Session 和重复；T4/3090 原机实跑、H800 同次 trace、六张 RMSNorm 图的卡名与某些历史原始 CSV 仍需各自原件。官方上限、静态编译、场景相近的公开测量均保留自己的适用范围。 |

[R06A 分片与纠错](gap06_a.md) · [R06B 读数、身份与分母](gap06_b.md) · [R08 各外援新增与所缺逐项对照](gap08_b_boundaries.tsv)

## 给 R09 的两份独立输入

两位新读者各使用相同冻结字节，从根 README 开始。分发时仅给各自题面和独立 Wiki 副本，两人都封存自己的首轮答案后再看对方答卷、作者账与原源。每题保留第一跳、E#anchor、输入、单位、分母、窗口与缺项；打不开、无法作答或需出库的步骤也如实记。独立对原始材料逆查并交叉提出缺陷，修后另冻文件 SHA，分别用修后的离线副本复答。此处没有给读者封卷或签收结果。[A 题面](gap08_a_blind_questions.tsv) · [B 题面](gap08_b_blind_questions.tsv)
