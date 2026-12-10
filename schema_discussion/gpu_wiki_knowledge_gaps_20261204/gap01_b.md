# R01B · ATH 正式可见量、当前正文缺口与分片

Wiki 基线为 `dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2`，当前目录有 205 篇编号正文、58 份同号 TSV。ATH 为 `main@4b36474c3b9525e96d13427d5a241792c306bb60`，本地跟踪 `origin/main`；源仓状态干净，未联网核远端。R18 使用同一 ATH 代码修订，**Wiki 已换成新的 E 正文**。旧身份集仅供集合差分。本次不改 Wiki、源仓或 Git。

## 活的分母和目前可证实的差额

| 对象 | 全量可见分母 | 本轮正式实返 | 已解读事实或处置 | 明确差额 |
|---|---:|---|---|---|
| 源原子 | 6,219 = 6,177 探针带及其结构/导航/模型记录 + 42 待复核 | `verify` 全部 8/8 pass，skip=0；10 次主题查询给 35 格 topic×kind 的总数与合计 150 个样本行 | 413 个 pristine 文件、393 个不同内容的完整性门禁通过，只用于确认源版本状态。6181=6177+4 是组件 README 的旧队列，根 README 的 5840 属更早布局。 | 实返结构化、去重、已明确身份 499，本轮完整 get 43 个。其余源原子没有在本轮逐一重读。 |
| 跨轮身份 | 6,219 | R18 历史实名 4,909（含 1 个纯导航）；本轮结构化 UID 与之交 490，另 9 个公开接口实际返回并逐个 get 核实，累计 **4,918** | 新身份为 4 个有计算量的 cell、3 个启动拒绝 cell、1 个 B300 校准代码系数和 1 个 Hopper 型号族名称。身份增加的 9 项包含已有结论的校准/别名。 | **1,301 仍未具名**。旧 1,310 减 9；不把 1,301 报成新增知识、硬件特性或缺少探针的数量。 |
| cell | 2,206 个 cell，另计 3 个 schema 行得 2,209 原 memory JSONL 行 | 历史 1,211，本轮增 7，累计 1,218 个具名 cell；工程搜索中部分命中与问题不贴合，按真实内容重新归属 | BFFMA2 单链拟合与时长端点、四 warp 的元素率、FADD 的饱和窗口、三组寄存器拒绝均可给出原参数。 | 988 个身份待核，其中 compute/cell 574、sync/cell 414。 |
| quantity | 1,688 个 quantity；1,195 个 arch 节点、435 个可点号寻址路径、1,208 个文件/路径对各有单独分母 | 历史 1,375，加 2 为 1,377；另有已具名 quantity 的布尔、空顶层值和源段抽样 | 布尔 false 背后有新可迁数据（732.9/738.7；23.25/24.09）。顶层为 null 的 carveout、group size 和 launch 曲线可含明示的物理轴。 | 311 个身份待核，chip 9、compute 224、sync 77、formats 1。 |
| 其余种类 | 1,468 findings/32 族；144 指令；313 mapping；137 component；112 page；82 deadpath；24 technique；3 schema；42 pending | 以上分母由正式 verify 和 topic 重核；历史实名除 component 136/137、page 111/112 外其余均已对名。本轮仅抽有实际题目的条目。 | NCU 校准 mapping 含实际分子分母，probe-contract mapping 给测试轴，recipe 给技术关系，cross-reference 给反证；其中接口词汇、查询计划、变体只通过/待复核均有独立用途。 | 另 2 个身份为 chip/page 1、compute/component 1。未宣称所有已实名条目的语义都进入当前 E 正文。 |

原生 144 opcode、184 CSV 数据行及 1,468 findings 是不同粒度；42 个 pending 由单独队列守恒，包含可信度标签，不纳入七项原材料锚量。B4 报 13 个多文件合并原子、5 个弃置值已登记、0 未登记、44 个带 conflict 原子。核对一对旧/新值的 provenance，比重新把 4,909 个键做一次 get 更能区分条件。

[35 格当前分母和历史实名差分](gap01_b_topic_kind.tsv) · [九个新增身份及现版去向](gap01_b_new_ids.tsv) · [读者问题、证据键和拟入 E](gap01_b_questions.md)

## 可进入的资料与权限

| 来源/接口 | 这次实际读到什么 | 对 Wiki 的作用和边界 |
|---|---|---|
| ATH 根 AGENTS、README、SKILL 和公开的旧迁移审计说明 | ATH 描述 cc10.3、148 SM、nvidia-smi 的 L20D 标签；根 CLI 列出 plan、techniques、calibrate、structure、sass_chain、hwprobe、critical_path、profile 等，支持针对使用者提供的 CUDA/ELF/报告、图、模型和实测做不同工作。旧审计在其自己固定的提交分析迁移，指向校准与 probe-contract 的正式类名。 | 根说明与 CLI help 能识别入口；不能将工具存在、静态模型、原件路径或旧审计的总量赋给一张卡。现版本地数据用组件接口。 |
| `b300kb/AGENTS.md`、其 README 和 `tools/query.sh` | 每次一个问题，使用 verify、topic、recipe、get、derive、search、instr、cells、technique、dead、page。组件各次响应有长度上限，get 的 claim 可完整而 source_text 仍只给有限段。 | 主接口可摘有限事实、单位、配置、分母与原键；祖先路径、索引、API、原始文件和缓存均不充作旁门。未调用会写入的 propose/build_index，未打开受限目录或私有原报告，未复制原文/代码入本讨论目录。 |
| `recipe --list` 及四种任务 | gemm 19、attention 14、reduction 9、elementwise 9 个步骤。attention 的具体问题是 P 从 tcgen05.st 还是 cp 到 TMEM；GEMM 的写回需要算 lane→行→global sector；reduction 的单 warp、原子与尾波、elementwise 的转换与字节率由各自的回答佐证。 | 四份计划不是四种新测量。优先补操作之间的数据依赖、共同带宽以及发起者/等待的边界，不把计划全文或命令写成读者指南。 |
| `topic`、`cells`、`instr`、`page`、`dead` 的有界呈现 | compute 有 2,320 个对象，topic 只展示 3 个普通样本并保留关键约束。grid_sched 实返 count=538、showing=20；请求 m5_latency_cyc 时未返聚合，不能声称 538 行都有该字段。真正的 latency 族 max 正式报 797.51 cyc、有效 10/10。`page tcgen05_cp --outline` 得一个页 ID、sections 空。两次 dead 均可能没有本族 deadpath 行而有反证/待复核段。 | 展示上限、聚合值、实返实名和实际技术结论分别统计。latency 的最大条件需另查有效 cell；空 outline 或 0 个同名指令不推导资料不存在。 |
| `search` 及 `get` 的源段、并列观测、反证 | 31 次问题搜索实返 276 行、233 个不同直接结果 ID；30 次 mode=partial，一次为严格类名检索。跨 102 次 KB 回执只统计实际结构化身份，计入指向可识别原子的 read_with、also_measured 的具名引用及返回候选，不计请求回显、命令字符串和摘要里的猜测。43 次 get 43 个不同首选原子，34 measured、3 unknown、3 blocked、1 vendor-spec、1 pending-review、1 reference-derived。 | 部分命中可揭示相邻机制，也会偏题。例如“同调度器共跑”找到的 FADD 新格实际 exclusive。模糊 get 父路径 `issue_cost.mma.default.back_to_back_cyc` 解析成旧 `curve[0]`；父请求名没有算作新 UID。历史合计没有重下全库。 |
| 根 `athanor techniques` 与 KB technique | 根端列 7 个 axis、24 个原理，详细读 MLP 和波次；KB 也能按 t:mlp、t:warp_specialization 返回适用条件、公式和资源约束。 | 两处常为同一个原理投影，不叠加试验。波次已由 E20016 给例；按请求粒度和在途数估算 MLP 可补 E20002/E20046。 |
| profiler/Nsight 接口，旧审计提示的 `wf_metric_calibration`、`wf_probe_contract` | 前者搜索严格命中总数 12，限额实返 8；对 bank conflict、FFMA ceiling、local loads、issue-active、gld efficiency 回读。后者实际碰到 7 个关联结果并回读 capacity_depth，旧审计所称 8 种合同不计作本轮全部解读。sass_chain、hwprobe、critical_path 的本地帮助确认需要调用者的二进制、核或报告；未触及运行缓存。 | 知识可以是归一化的测法、失败判别或校准条件。同一工具的 report 版本、动态 PC 与 Session 缺失时只能写给出的程度。若编者一定要给完整 report 复跑或真实 cubin，列缺件/合规导出，另行定点补。 |
| 根 `tests/datasets/README.md` 和公开只度量模式 `athanor calibrate --dataset` | 正式附带的 synthetic 样例 8/8 可用。MAPE 39.22%，方向正确率 92.9%，Spearman 0.958，几何偏差 0.6056；这四列都是模型对人工点的度量。仅执行不写回的度量。 | 可用自造两点示范排序和偏差；此目录无真实卡性能数据。plan 是跑算子工作流的入口，本轮未给算子，不启动建模、编译或采样。 |
| 跨架构与其他卡 | Hopper 型号名正式 get 为 vendor-spec，E10004/E10007 已可读。旧根审计的 hwinfo 架构表说明其余多为厂规参数；本轮没有取到 H100/H200 或 MI355X 新的核级测量。 | 不从 B300 的 L20D 别名倒推 Ada L20；不把部分自然语言匹配搬成另一卡结果。后续外援只在 B300 实缺上定点。 |

[106 份结构化回执的命令、返回量、截断标志及指纹](gap01_b_query_receipts.tsv)。102 份来自组件正式只读 verb，4 份来自根 CLI（techniques 3、calibrate 1）。help、根说明和无 opdir 的 plan 提示不计入 106。合规保留的原始 stdout 仅在 SHY 独立采集区的 `gpu_wiki_gap_collect_20261204/gap01_b/`；讨论账只载事实、参数和定位。原说明未提供供跨项目公开再分发全部源码、claim、回执或 NCU Session 的许可。本任务范围内按查询事实自写、合并同源、保留修订和证据等级；需要转发原件时保留当前边界。

## R02–R06 可分片复核

| 轮次 | 可交付的读者问题 | 离开 ATH 后如何验收 |
|---|---|---|
| R02 | 新的 7 个计算格与 2 个量对 E20007/09/14/43 逐条件验一次，另从 E20015/E20043/E20016 选择有明确物理轴的源段。 | 从目的 E 读出 BFFMA2 拟合和端点的不同分母，复算 77×928 与按 warp 取整之差；按 carveout=50 直接给下界 128 KB 与转折区间。 |
| R03 | 张量、同步和量化编程。将 QK、PV 两条路径、N128 五形态、group size 与 mbarrier 深度、量化写回分别置回旧 E。 | 对 P 由 softmax 写 TMEM 的例子判定有没有 cp 周期；给定 step/reg 和行宽算 32 个 sector；能从表中区分 488.7 cyc/组与 394.5 cyc/MMA。 |
| R04 | 源端已有的工具/探针合同与反证。回核十二个 metric calibration 里与 B300 读者有关的条目，按正式返回范围记账；优先 bank 分母和 72.75/77.0，分开 2026.1 与 CycleScope 的 2026.1.1.0。 | 离线重算 0.07610% 和 94.5%；给出 local 数为零时能说明的工况、local 数非零时需查的编译证据。若新页，先用实际工具版本和共享方法界定其归属。 |
| R05 | 只为已具体指出的 B300 缺口定点：若需精确命名本机 calibration raw metric/build，或需核 32x32b.x8 跨 lane 映射和 sector 边界，核对 Nsight 对应版指标文档、PTX 对应版 tcgen05 布局、可公开重编的小例。 | 外部规范可证明语义，不能给缺失 Session 的旧 action 添上初始计数。不能取得报告则保留 B300/NCU 2026.1 的摘要与未给字段；不招揽新 SOTA、语言栈或全新卡来源。 |
| R06 | 在脱网抽检中把条件冲突、已答、未公开、搜索偏题作为对照，再抽包含大量映射与 curve 的已具名分片，验证下一轮新增知识价值。 | 读者能拒绝把 0 个 instr 变体写成不支持、把组深当组大小、把 538 个族命中报作 538 个时延；正文只从本地 E、参数和样例组织。 |
