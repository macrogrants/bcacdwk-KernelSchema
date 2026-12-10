# R16 来源归属独立评审二

**R17 应继续转写与核准。现有证据尚不足以在 R18 签收“全量有用知识”。** R16 已正式发布的技术页可以使用。按 R2/R14 的范围，一个读者需要得到归因、数值或分派会随哪个条件改变，并能回到同一工况的原证。本次在正式页、固定 Git 对象、公开实验包和本机已有的 NCU 接口间复核，找到了实际可补的判断，也证实一批迁移字段只承担来源角色。本评审没有修改正式 Wiki；全部证据和候选表独立于另一位评审。[R2 范围与验收](r02_修订方案.md) · [R14 仲裁](r14_仲裁与执行记录.md) · [候选正文](r16_scope_max2_fact_candidates.tsv)

| 轴 | R16 按最终产物重数 | 本次可交 R17 的具体判断 |
|---|---|---|
| H1 源级关系 | 805,644 个物理成员。正式具名 141,289、仅来源 210,456、范围 168,250、待判 285,649 | R16 早一版报告曾写待判 287,044。独立复读在当前待判中逐一列出 **9 个**确有可写命题的原成员。另有可写源码条件完全落在关系提取器所列行外。 |
| 旧正文 | 324 篇、23,198 个历史区间，其中已写 212、仅来源 801、范围 12,156、待判 10,029 | 10,029 项已按真实原件重新计算 SHA-256，可逐件进入 3,065 个标题/内容类型组。其中 **24 个**待判区间逐个确认含可写命题；另外 **9 个**实为同一示意图的轴、标签或笔画，已明确指向承担结论的独立旧区间。 |
| 迁移记录 | 全部 851 个 JSON。375 个已收录主记录的附属字段独立分母 1,658；正文 8、仅来源 1,286、待判 364 | **364/364** 已在原生成器中重算，全部可关闭为“来源投影”。按这项建议，字段账为正文 8、来源 1,650、待判 0；对应旧源码或旧文的技术内容仍须按实核清。 |
| R11 Profile | 原分母 4,111，R16 尚待判 661 | 全部 661 坐标逐项恢复，其中 569 个旧区间、47 个旧记录、45 个工具文件。569 个中有 227 个在旧文编程轴被排除，工具轴仍需独立判断。 |
| 独立复读材料 | **33 个读者问题**、78 个固定 Git 原文区间、149 条参数/算术/宿主回执、3 个真实 CUTLASS 宿主实例、3 份已取得的报告中 18 个原字段 | 正文候选与 205 个旧区间、94 个 H1 位置相交。相交表可定位余义，不能将这些位置统一登记为已经回答。硬件和软件原缺件、版本不明、权限未明及外部二手数值各留原边界。 |

[三轴正式余额](r16_b_balance.tsv) · [33 个已确定含待写内容的物理坐标](r16_scope_max2_confirmed.tsv) · [全体候选及适用界线](r16_scope_max2_fact_candidates.tsv) · [固定对象与原行](r16_scope_max2_fact_evidence.tsv) · [各题和原成员的重叠](r16_scope_max2_fact_positions.tsv.gz)

## 迁移能证明什么

我用旧树 `ebce3d75` 的实际 Markdown、同树 manifest 和主树 `e09aea9a` 的迁移器对象 `304401d6d4f0dfa65c57f3f97fd592d1b3944f4e`，在内存调用构造、汇总及去重函数。**847 份 payload 全对象相等**，包括 191 份 doc、452 份 technique-card、191 份 anti-strategy 和 13 份合成 symptom-card。后者以触发词和排名产生候选方法，没有测得成功率。另外 4 份 PPU 条目逐件核到主树 mode 160000 的 gitlink，保留原先范围及二手记录身份。不能把主记录的导航 ID、回溯还原的字段或原章节算成三次独立研究。[逐记录双向 SHA 和原挂载](r16_scope_max2_851.tsv.gz) · [只读复放脚本](r16_scope_max2_migration.py)

364 项来自 146 个原文件。217 个 implementation 是原生成器用三反引号正则匹配内容、按顺序拼接，加上固定 format；1,028 个匹配中有 2 个只是同一行六个反引号（H334 的 L100、114）。其余非空代码行都能回到已有旧区间。125 个 sections 字段以同名 H2 的标题、锚与 gist 三个子值复算，12 个 what、1 个 when 和 9 个 summary 也均按原函数复得。保留 1,175 段见证，总共触及 2,931 个不同 R13 区间，其中正文、排除和待判各有原状态。**一项字段重算成功，证明的是迁移表示的来源，无从替代底层技术判断。** 例如 H253 的 implementation 正则在旧 GEMM L96 的结束反引号处停下，反引号后的实质数字未进入该 snippet。[364 字段](r16_scope_max2_fields.tsv) · [1,175 个原段及 R13 关联](r16_scope_max2_field_spans.tsv.gz)

## 原树中超出关系提取器的内容

固定旧 `gpu-wiki/docs` 有 446 个 Markdown。324 个挂 B 的 23,198 旧区间，20 个独立硬件文件挂 A 的 30 个既有来源指针。其余 102 个为 101 个 README 和一个 RELATIONS，已给全部 881 个非空行保留原位置和作用。在这些旧目录入口中，B200、B300 和 SM120 的继承/隔离说明仅支撑路由，报告自身的设备键优先。D-1 的挂起、D-2 尚未试等情况，则需把实质标题和后来修正一并读全。[446 个文件的去向](r16_scope_max2_old_files.tsv) · [旧导航非空行](r16_scope_max2_old_routers.tsv.gz) · [A 的原硬件文件](r03_a_historical_sources.tsv)

在 324 篇旧正文中，仍有 **11,607 个非空物理行没有 R13 区间号**。其中 5,436 行形似标题、3,736 行是普通围栏或语言标记、2,334 行是分隔符，**101 行把围栏和其他文字写在同一物理行**。这 101 行包含统计、条件、标题，也有坏格式碎片，要逐条读。5,429 个有一致标题上下文的条目另附章界，另 7 个在旧稿损坏的围栏内存在歧义。原始物理行作为证据单位可以保住这些例外。[全部未编号行及前后区间](r16_scope_max2_old_unindexed_lines.tsv.gz) · [原题头和下属区间](r16_scope_max2_old_headings.tsv.gz)

- 旧 cuTeDSL 目录的 `cutlass-conv-implicit-gemm.md` L348 在 R13 #16400 与 #16401 之间。实际是 C++ 的操作方向：用固定顶层 CUTLASS `e8ecfad7` 的真实 2D ConvProblemShape，activation=(2,5,7,3)、filter=(11,3,2,3)、单位 stride/dilation、无 padding，输出=(2,3,6,11)。fprop 的 A/B/C 是 activation/filter/output，dgrad 是 output/filter/activation，wgrad 是 output/activation/filter；最后一条的 get_shape_A() 为 (11,36)。三组均用 nvcc 13.1.115 的宿主可执行文件验证。该头文件在顶层锁及 DeepGEMM 子锁的 H1 物理位置各只有 L69–74 的六项，真正绑定发生在 L358–379，getter 更靠后。锁定源可读而 R3 没选中的条件，需要有新的来源坐标。[三组实际输出](r16_scope_max2_conv.tsv) · [运行入口](r16_scope_max2_conv.py) · [原头](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/convnd_problem_shape.hpp#L345-L380)
- 旧 `gemm-optimization-guide.md` L96 在 #8753 与 #8754 之间。它给带宽 15→110 GB/s、算率 300→约 2000 GFLOP/s，前文将其写作约 70 篇社区资料的汇编，当前行没有对应设备、原测或独立授权出处。R17 可用代码的 lane 地址说明变更，历史数字保留为有归属限制的二手线索；不能拿去给 B300 填数。[原章说明](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/generic/ref-docs/gemm-optimization-guide.md?plain=1#L1-L5) · [未编号的原行](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/generic/ref-docs/gemm-optimization-guide.md?plain=1#L85-L96)
- 旧 pipeline 深度图 #21010–21016 曾被当作七个候选表格行。固定 L363–378 是一幅 ASCII 图，5 行只有笔画，另 2 行给曲线标签。加上轴和刻度共 9 个未判位置能有据归到 #21018 的定性解释。图中 2 到 7 没有测量纵轴，所以无从读出“实测最佳 stage”。全部 10,029 项的分片保留精确文字指纹、题头、真实列头或完整代码围栏、迁移来源及下一项核验。[这九个来源成员](r16_scope_max2_old_structural.tsv) · [逐区间分片](r16_scope_max2_old_tasks.tsv.gz) · [按原题与类型分组](r16_scope_max2_old_groups.tsv.gz)

另选 15 个有实际待解问题的固定源码，Python 按全部具名函数/方法，C++ 按已核选取的构造、分派和使用段建立第二份原实体清单。229 个实体中有 161 个没有任何同父、同路径、同 blob 的重叠 H1 关系。此数包括辅助函数，不能当独立知识数，也不能按此比率外推整个库。对全量签收具有决定意义的是其中已有经编译证实的真遗漏。[15 文件与 H1 原跨度](r16_scope_max2_source_files.tsv) · [229 个原实体和交集](r16_scope_max2_source_entities.tsv.gz)

## 读者可直接检验的新增内容

| 读者题 | 原物与实际结果 | 正式稿处置 |
|---|---|---|
| 普通 CuTe DSL 入口有梯度就一定走双遍吗 | QuACK 的正常 cross_entropy_fwd 在 return_dx 时物化 dx，编译器选 online_softmax=not has_dx。autograd.forward 请求 lse、保留 x/target/lse/weight、另走 backward。直接类的 online 分支还有自己的 return_exp_x 分支。带权 mean 的两行例子除权重 1+3 得 0.562335；使用默认 ignore_index，全部忽略时实际外层 mean 得 NaN。 | 补现有 bias-and-loss 的调用层次及聚合分母。CPU 运行实际 wrapper 聚合，设备叶层由 CPU reference 代入；不算 GPU 重跑。 |
| k<=N 的 TopK 能否直接用？ | 固定普通入口后还有 N/k 各为 2 幂、N≤4096、k≤128 条件。正有限 FP32、N=64，低六位编码索引，按原位运算复算：列 0 是 0x3f800000、列 1 是 0x3f800001，其余为零时第一列胜；第二项改为 0x3f800040 时第二列胜。空 M 的早退不证明同 N 的非空情况。 | 四个原 H1 断言 #67781–67784 各有见证。输出、精度与排序的反例并入 CuTe DSL 正常入口。 |
| 在 SM120 改行宽 8192→8193 的影响 | 固定 Softmax/SoftmaxBackward、FP32：8192 时前后向均 128 threads/row、cluster 1；8193 时前向 128/1，反向 256/2。原函数宿主复放跨 SM80/90/100/120 以及多组边界，保留当前输入的排程层次。 | 可把正式 99 KB 的原注接到可计算的前后向边界。 |
| CUDA 的 swizzle 代码和计数属于哪张卡？ | 原 host/device 函数对 16 行的 0/8 两组起点给出每四行维持/交换的结果，32 个坐标经 nvcc 编译、宿主实跑。1024³ 的日志只具名 CC8.9：naive 两核 LDSM 冲突 sum 2097152→0，warp-tiled 另两核 2359296→0，末模板参数也改变。下一节 RTX 3080 Laptop 的 4096³ 是不同计时窗。 | 把现有 vector-copy 的对齐、生产/消费映射和两组真实作者记录分开，注明未知生产版本。 |
| 名称为 B200 的文件能否当 B200 证据？ | H281 实际是 Jetson AGX Orin/SM8.7。旧表给 wall-x 3B、BF16、640×480 一张图、最多 64 新 token、3 次预热和 10 次计时，平均 8681→6360 ms；isolated prefill 在 batch=1、16 heads、D=128、S=420 时另给 0.075/0.127/0.306 ms。按每步表 97.2−29.7=67.5 ms，除 wall 为 69.44%。约 4.3 GB/25.7 ms÷168 GB/s=99.59%，复不出同段的 72%。 | 现有 B300 BF16 页仅给旧路径和概括；交叉导航可保留，实际旧案例归原设备的作者观察。没有原报告和生产版就保留缺件，不能确认全余量均为 Python。 |
| B200 的 clock-corrected MFU 为何与旧公式相反？ | 将同一工作量改除实际频率对应的峰值，线性近似应乘参考频率/实际频率。46.63%×1965/1939≈47.26%，58.50%×1965/1586≈72.48%；原章公式反向，表中两行用正向。另两组 HMMA/UTCHMMA 除各自 TC active cycles 得 512/2048 FLOP/active-cycle，单次差异不证明内部通道数。 | 既有 B200 附注可引公式、量和冲突；旧作者汇总的证据等级低于可重放原报告，不并入 B300。 |
| NCU 2025.4.1.0 能用旧章两组 lockstep 命令吗？ | 本地 37053803 的真实 CLI 拒绝 --communicator-num-peers 4、shmem 以及 --communicator-shmem-num-peers 2。--communicator tcp --communicator-tcp-num-peers 4 的参数解析返回成功。application replay 默认 grid/balanced 的匹配键、strict 全同序与 relaxed 丢弃未配对也分别回到实际 CLI。 | 写在对应工具版本的操作说明。本项只验证解析，没有报告或 MPI 实跑。 |
| 数字 correlation ID 与 Grafana 标题各代表什么？ | 用 NVIDIA Python Report API 读取公开包 01、06 与 campaign-2/03。G06 原 action 的 launch block x=192，相关 ID 为 0；寄存器 occupancy 模型有 257 个实例（起始 0/1/2）；同 action 的 DRAM 完整字节没有 PC 实例。独立 NCCL Inspector panel 244 标题为 NVLink Only，但查询筛 Send 且 n_nodes 不等于 1，按消息大小、rank 数、节点数求均值。其 schemaVersion=42 是仪表盘格式。 | 原 R16 已写部分实例语义，给可复现反例；NCCL 规则以其他工具资料约束，20 个实际查询有 JSON 指针，不能冒充该 H100/B300 的生产报告。 |

[逐题自写正文、建议既有页与证据限制](r16_scope_max2_fact_candidates.tsv) · [固定原文和对应 URL](r16_scope_max2_fact_evidence.tsv) · [149 条宿主、算术、版本接口结果](r16_scope_max2_probes.tsv) · [3 份报告、18 个字段](r16_scope_max2_report_api.tsv) · [实际安装版的 CLI 和计量手册](r16_scope_max2_vendor_origins.tsv) · [仪表盘 20 项查询](r16_scope_max2_inspector_panels.tsv)

## 可普遍执行的处置门禁

1. 固定 R2 已准入项目的父/子锁、路径、Git 对象与文件许可，每个重要输入同时保留生成物的父对象和版本。H1 成员、旧章、迁移记录、R11 问题、原报告/事件和独立事实各用自己的主键。用集合覆盖和双向差集检查对象全体，在迁移表上消掉一个投影只记该轴的一笔。
2. 用原物建立工程“主体+条件+结果”的分母。Python 至少覆盖 public entry、正常调用至叶层、选择和拒绝分支、计算或写回、测试参数及测试断言；C++ 至少覆盖编译目标/宏、模板特化和静态门槛、布局、资源、同步或最终输出。同表达式的全部语义环境（父锁、include、常量、类型、运行前提）未对齐就保留不同成员。日志/基准按真实输入、卡、方法、统计、计量分母、观察或推导分开。已有讲法覆盖全命题才能“已写”，独立可作答的新条件为“可写未写”。
3. 对每个旧文件把所有非空原行与段、列、围栏及上下文做并集。标题、公式、表头单位、图例、围栏尾部和脚注都可承载适用条件。原值来自另一段的字段，逐 JSON 值再现并登记从字段到全部原段的多对多关系；只有原文语义本身可作答、已在正式锚给出，才能随后清掉那个原段。物理分片出现多个条件时按不同事实分别处置。
4. 来源角色要给代表或者所服务的具体主行/原段/部署方法。例如纯笔画指向 #21018，会议 Q&A 的相同 NCU 举例在两份真实父锁有相同原 blob，模板的 profiler 下拉值回到实际实现。若是通用编程练习、目录链接或已排除前端，登记其原语义；文件内的独立 NCU、原卡或微测事实另接该轴。ROCprof decoder 的 headers 与二进制许可不同，只有命令示意、无生产版和报告时保留来源及缺口。[R11 Profile 全 661 项交叉](r16_scope_max2_profile_661.tsv.gz)
5. 验证硬件时窗或结论的哪个环节能复现。原作者已测只推出原工况；CPU oracle、宿主分派、编译、汇编接受、真实 GPU launch、作者汇总和无附件旧说各用明确层次。生产版本应取生产件，读取报告的 2025.4.1.0、dashboard schema 或路径所写 B200 单独入字段。私有受限报告仅按已有授权回原件，原厂文档/外部论文只写已获准的技术提要，不复制不明权利的内容。
6. 对剩余明确记录条件、未获材料、对读者有什么影响、能否依法回正式接口或固定原件。已可写的补正文并重跑，能够作为来源的按准确原因归并。在没有卡、生产版、原报告、目标后端或权限时保留边界；不为某卡或工具创建没有事实的条目，也不将原范围扩为新一轮主要资料搜集。

## R18 可签收的证据

**全量核算。** 对 H1 原目录与递归依赖、实际发现的源码和旧文语义实体、H2 已授权接口、H3 已登记缺口分别给冻结分母、可读范围、主行、来源去向、排除/受限及未核。逐项双向验证。每件原物应有明确的最小技术命题，命题在正式行和上下文有答案，正文还应能回到准确的原行、报告 action 或字段。核对主张相同但架构、测量窗、单位、模板门槛和限制条件不同的碰撞，有一项未覆盖就留下余额。执行本次的普通源码位置和原行校验命令可复验分母；161 个无 H1 命中的抽选实体并非库级缺口数。若尚有可写项或可读但未作实质判断的材料，终稿分别报告实际完成量和余额。[固定源/正文配准检查](r16_scope_max2_gate.py) · [逐历史来源入口](r16_scope_max2_old_tasks.tsv.gz)

**新人复读。** 两位新读者各自从正式首页开始，先留初答和所选主行，后读原件补上核验步骤。复读题可覆盖非首行 SM120/FP32 N=8193 的前后向选择；合法 2 次幂换非 2 次幂的 TopK；卷积 fprop 改 wgrad 的 3 个输入/输出角色；Orin 的 69.44% 从谁除以谁；真实 B300 非方阵报告 06 上相同 action 的实例 ID；换 MPI communicator 和 NCU 版本后命令能否解析；NCCL panel 244 的过滤究竟是什么。读者各给改变结果的输入、版本/量纲、原件坐标和证据层级。抽查通过独立证明可读准确，不能代替全量源对象的盘点。[供仲裁和读后核验的出处](r16_scope_max2_fact_evidence.tsv)

**复现顺序。** 在本讨论目录依次执行 `python -B r16_scope_max2_migration.py`、`python -B r16_scope_max2_old.py`、`python -B r16_scope_max2_facts.py`、`python -B r16_scope_max2_profile.py`、`/opt/venv/python3.13.12/bin/python -B r16_scope_max2_probes.py`、`python -B r16_scope_max2_conv.py`、`python -B r16_scope_max2_gate.py`。使用现有固定原件、本机 nvcc 与 NCU、已安装 PyTorch 和公开报告。宿主实际复放及本文均未对 285,649 个 H1 待判断言作全局语义裁定，也没有把 10,029 个旧区间全部声称已清洗。上述门禁、分片、候选、可写下界与原值冲突交第三名 xhigh 取证仲裁。
