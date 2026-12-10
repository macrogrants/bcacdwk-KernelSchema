# R09 A 独立读者验收

## 冷读原件

2026-12-04 09:16:38 UTC 将 10 道无答案题和 7 道自拟题的首答冻结。第一轮只从 R08 离线导出的根 README、各层索引、正文和同目录附件读起；未接触作者答卷、另一位读者的回答、Git 原件或正式服务回包。17 道各自保留实际入口、读数、条件和可作的判断。首答 Markdown 的 SHA256 为 `8818fae02e9733c8ef2c360524449542978bf0b9e4e5f01a7773cfc4d23f9a7f`。[原题](gap08_a_blind_questions.tsv) · [17 道初答](gap09_a_initial.md) · [封存时间与校验](gap09_a_initial.sha256)

两种 HGX INT8、warp S8 双测窗、IMMA 正确性和新指令编译、TMEM x8 普通和半字、V100 误差、A100 的短形状负例、H800/H20Z 图文与两种转置均可由 R08 回答。自拟题改查 A2 TF32 TN、H100 混合 FP8、非首行 cuBLAS splitKreduce、PPU001 与 MI355X 的 bank、B300 的 PV 操作数、相同结果数是否代表两次 B200 运行。A05 虽答对 M64 两种对齐，却解不出原文 F8− 指什么；X04 的 FP4 模型来源被 INT8 标题和“同一接口”遮住；X07 的 573.36 需要区分跨周期计量与同时常驻数。三处交由负责者改写，初答未追改。X02 的 ILP8 活跃 MMA 仍不应填写确定带宽。

## 独立源物及回查

44 笔复核记录包含 21 笔父锁或独立原文件、6 份本机 NVIDIA SDK 实际 Session、7 件原厂在线资料和 10 件固定研究数据/程序/测量协议。记录含固定版本、文件或 URL、精确 SHA、位置和可由原物支持的结论。表中同一程序及其原数据可分别占行，不能按行数计算独立实测次数。另复读具名 MI355X 历史正文和 H20-3e 的 bench 中 FLA 比值的分子分母。[逐物件](gap09_a_sources_initial.tsv) · [复核程序](gap09_a_source_checks.py)

- 黑白对照表的 PDF 第 5 页右列单 GPU 为 307 sparse TOPS，左列另有 330；307/2=153.5。平台 HTML 8 卡一行给 3 sparse POPS，3×1000/8/2=187.5。原厂没有给差额缘由。M40 的 96 个 FP64 核为单板，V100 论文的 112.7 TFLOP/s 是另一 1.38 GHz 实验机的分母。W4A16 原 PDF 表 1–6 的 36 对显示值按 N、K、形状和顺序全部核对；A100 PCIe 40 GB 的 M=1,N=K=512 强行 split-K 会从 0.07 降到 0.01。
- CUTLASS 2.8 图实际四序列分别为 A100、A2、TitanV、2080Ti。A2 TF32 TN 的柱接近纵轴 100%，约 99–100%，分母是该卡该布局 cuBLAS。原图没有绝对频率或 M/N/K。R08 表 99% 与约一百分点读图精度相符。TF32 末两卡的空柱不能记为 0。3.5.1 图的混合 E4M3/E5M2 F32 Fast、TN/K8192 是相对 CUTLASS 3.2/CUDA12.2 的百分比增幅，不能转写成对 cuBLAS 的利用率。
- E10028 的两段 12.416+6.912=19.328 µs 从 Boehm 原页复核；文中另有 A100 曲线，未将同一 PDF 的每个数都归 A6000。B200 step 8/9 及 cuBLAS 从 gen_gemm_perf.py 的同一个数组核对。0.103529/0.094139≈1.100，cuBLAS 与 step9 的两项同值没有提供两个测量流。
- 本机 NVIDIA SDK 只核到所读原件。重新通过安装包 Report Interface 打开 A4500 六份一 range/一 action 原报告，另以 ncu --import 核 producer 2023.3.0.0 build 33266684、CC8.6、56 SM；读取器是 2025.4.1.0。另从父锁导入 cutex 的 H100 PCIe 原报告，见交叉复答。这部分不概括为跨厂商所有本机资料均已遍读。SDK 的 WarpStateStatistics.section 对状态图注明覆盖所有周期，热点时可以累计远高于物理 warp 数的等待 warp-cycles。B300 外作者参考表没有给原 producer。
- 自然语义追问旧“未另签”分片时，锁定 TileLang 的 benchmark 全 16 个位置，补出当时直接列入抽样文件却漏掉的三张实表。父锁 46f3d1c9 里 H800 SXM/driver560.35.05 的 FP16 与 FP8 各 7 行、Mamba2 6 行。两张 GEMM 的秒表头和示例算式均与表内 TFLOP/s 差三个数量级，按 ms 换算 14/14 吻合显示舍入。两篇 GEMM 与一篇 Mamba2 自报的 3 个运行提交均不在该本地对象库。同锁下当前程序的参数不能充作历史运行证明。Mamba2 PNG 像素内标题为 H800，网页 figcaption/alt 为 H100，正文环境为 H800 SXM，图的 CC0–CC5 没有显式逐行 seq_len。早期给作者的“图标题 H100”随后已根据固定 PNG 改为上述三方区分。
- 回查已经有正式落点的 cuLA 资料，发现 H20-3e 与 GB200 的原结果各 24 行有第三列 FLA v-last，R08 的 E50010 仅保留两列 cuLA。H20-3e 的 H8、N32 可从同一行说明相对 FLA 的方向翻转。程序明确两种比值都用 FLA v-last 时间作分子，FLA 配置中的状态布局与 cuLA k-last 不同。另抽 composable_kernel 的冷缓存教程、FlashMLA-for-sail 的输入清单、hpc-ops sampler 的 nsys/event 说明；分别有示意时间、下发参数和测量方法，没有可另签的固定设备运行数据。
- 对活跃 MMA 的四个 TMEM 曲线点，只从正式服务实际返回过的四个原子身份逐一 get。可确认 45.4、88.3、174.0、272.5，但第 4 条的 claim 没有 ILP8 或带宽单位，返回中也没有轴、单位或原工况字段。可单独确认的 ILP4=174.0，不能据顺序将末点发布成 ILP8=272.5 B/clk/SM。保留 E20006 的空格。[无原回包的校验](gap09_a_tmem_scope.tsv) · [查找范围](gap09_a_tmem_query.json)

## 范围与问题质量分别核算

| 范围 | 自行核算的分母 | 适用边界 |
| --- | --- | --- |
| H1 当前父锁 | 72 个挂载、65 个不同 pin。按各父树 gitlink 锁递归定址，再对 742 个分片从 ls-tree 逐个计数，合 187,661 个 blob 物理位置；每一分片与历史范围账相等。 | 720 个分片有合格文字；原筛 156,216 个文本位置、60,689 个不同内容，另 31,445 其它载体。原阶段分层抽 2,715 处、复核 174 个型号/数值邻位。346 个分片的原裁定是“未签额外题”，此次即在其中找到 H800 三张实表，不能给剩余正文逐句签过。 |
| 既有历史位置 | R06A 的 661 个区间来自 147 个 (实际挂载,锁,路径)、146 个 blob；629 条 R06B 行经 R06A 行号回联，来自 119 个实际文件位置、**118 个不同 blob**。 | “119 个不同 blob”是历史摘要单位写错。43 个技术增补/纠正、51 处已答、415 个来源角色、112 处非该轮目标、8 处缺件合 629，均为区间坐标，不是 629 个问题或 E。 |
| 内部工单 | R03 的 103 个输入，95 个产生 116 条映射到 58 单，另外 8 个保留原处置。R04A/B 16/24；R05A/B 9/9；NIB、GRP-extra、DL-extra 三个后补落点单列。R06 后另接 G1–G6。 | 58 个 R06 实锚及 3 个后补定位经渲染实际存在。旧 205→221 个正文，新建 9 卡档、4 微测、3 报告；16 个新增问题的首建主源 H1/本机SDK/ATH 为 12/2/2。147 个 E×来源关联共 110 个不同 SHA，不表示110次独立运行。[新E索引](gap09_a_routes_initial.tsv) |
| H2 正式接口 | 从旧实名并集、四张增量身份表重建 4909→4918→4930→4932→4941。四个阶段新增 9/12/2/9，总增32；原 R06B 的 101 次正式回执返245身份，只有9个彼时首次。此读者在 R09 做 2 个自然搜索、2 个派生查询、另一个 TMEM 检索及已见 4 项 get，相对4941新增0。 | ATH 4b36474c 的 6219=6177+42，4941已具名、1278未具名。默认 Python 缺 PyYAML 的 verify 为6/8，A1/A2明记 skip。换固定 Python3.13.12、PyYAML6.0.3 同一正式 verify 为8/8。没有读受限目录、猜键、以计数代原件。[回执摘要](gap09_a_formal_initial.tsv) · [满足依赖后的 verify](gap09_a_ath_verify_env.json) |
| 本机与第三方 | 本机实际导入 6 份原 NCU 示例，正式公开的实表选择取下表 G1–G6 指明的证据。一台设备可有多种独立窗，同一授权数据的版本镜像不增作者/测量数。 | 已检查的 GPU Wiki 是读者导出。外部来源检索、运行环境与原机证据覆盖分别记录，不把可访问网页、同卡型号或同个软件版本自动计入内部覆盖。 |

| 专题 | R06 的内部原有内容 | 本轮外部实际可答 | 仍缺 |
| --- | --- | --- | --- |
| G1 | 原资料中的厂规摘录 | 固定 Oct25 下半单 GPU 307、官网八卡3POPS和两处脚注；两种 dense 原分母 | 307×8与3POPS差额成因、旧机板态 |
| G2 | 旧单次 M64 探针、已有手算 | 四个 NVIDIA PTX 版本的 fragment/pack/Layout F/ld-st 表号逐个核；本机13.1.115、sm103/a/f、8/7字六格；主机128列0/16对齐及写回偏移 | 原 action 的 sector/transaction、其它初值的真实设备结果 |
| G3 | 旧 matmul 的489064/642651442，GPU2 BF16 active两窗 | 固定版官方字典与规则可解释指标；作者账中的两版 collector 各核484名，不能当新 action。独立读固定版 Profiling Guide、实际示教报告和 SDK 规则 | 原机 UUID/精确 build、replay/cache/clock、原始 pass 与逐 action 分母 |
| G4 | 旧 NCU 数据 34 distinct，28 有 DRAM 读写、34 有 duration，无一具备所问八字段 | 固定 Apache 文件逐行对20/20 launch 的时长与3×20 stall，shared stride比29.49×；GPU1旧窗有效带宽比另计 | 同版完整原 Session、同 action 下无方向冲突/wavefront 等8项目标字段 |
| G5 | 旧 128 个 S8 结果0错、tcgen05 i8 拒编及BF16正例 | xzwgit 4096252f 的两个具名整数分支、整卡 event约151TOPS，与另一发布者 dc22efcf 的 73.9492cyc依赖和 503.814×148×2032.39/10⁶=151.54408725 TOPS | 各次 span/event、同次时钟轨迹、原 S8 SASS，tcgen05 i8的持续率 |
| G6 | 同段竞争1/4/16KiB、在途1/4/16等具名条件 | 独查10个完成点和3个流式点，64KiB 热/跨址875/1770cyc，32KiB单SM 84.5816 B/cyc 与整卡7164.56 GB/s；两份MIT调度协议另计 | 同/异段多读warp、固定FFMA的ILP/写压拐点与逐PC/warp底表 |

## 最终只读树的复答

最终从 `/var/tmp/gpu-wiki-gap09-release.XDFTqCVe/gpu_wiki/README.md` 重进。上一份 sqk8lpEH 导出的一条 TileLang 源码尾行越界，作者把它改到固定文件 238–247 行；下面的签字只给 XDFTqCVe。每份导出的数字和入口都在各自快照验证。

| 复答 | 从哪个目录、段与表进入 | 可以实际答出的条件或反例 |
| --- | --- | --- |
| F01 | 根 → hardware/nvidia → E10001 #fp4-operand-peak → E20049 #ss-ts-peak | 148 SM、1.902 GHz 的有条件峰值模型。A/B 为 shared 的 K64 block-scaled 9164 TFLOP/s；同一种运算若需把 A 从 shared 经 cp 送到 TMEM，9164×64.4/72≈8196.69。非 blockscale E2M1 的 K32、4582 TFLOP/s 是另一模型项。HGX 厂表的产品额定没有这组测窗或供数承诺。 |
| F02 | 根 → programming/ptx → E80007 #layout-f → E20006 ld参与者 | 基础问题是用 m-tag 标识非 .ws、CTA::1、M64 的 D 的行。m=37 的 TMEM lane 可为69或85，全 warp 发 aligned 读。该次低半有效、高半零。由标签不能定具体输入 dtype，也不能保证所有未取用 lane 为零。 |
| F03 | 根 → 具名 H800 SXM → E21701 #h800-sxm-gemm | 14/14 对均回原表。采用作者所报 H800 SXM/560.35.05、8192²，FP16/FP8 署不同运行提交；K=256 按 ms 计算 385.82 /569.32 TFLOP/s，K=16384 为 765.90/1540.73。各自原表印386/569与766/1541。不得用原印 s 单位推导这些值；保留原印和量纲复核，不擅加 SXM 代或同批运行。 |
| F04 | 同一具名设备入口 → E10009 #h800-sxm-chunk-scan | B8、H80、G1、chunk256、dim64、dstate128，N=1024 有 21,474,836,480 FLOP。除以显示的 0.169 ms 得127.070，表给126.477。6/6 原数可查；329µs等其它格也按各自实表。PNG 写 H800、文字图注和 alt 写 H100，CC0–CC5没有给点对点运行标识；不可把其它后端柱当成同次校验。 |
| F05 | 根 → MI355X → 该卡微测 E21504 | gfx950 的 ds_read_b128 对每 lane 的16B可用四个 bank分量解释。0/12号lane在同一服务相，从0/256B取不同word，同为bank0…3；若将第二地址交lane4，到了第三相，二者不能形成同相冲突。ROCm7.1.0、E4M3FN输入/FP32累加的4096³整核0.271→0.276ms长约1.85%，双缓冲另为0.118ms；13行原均值逐一核回历史正文，缺指令冲突计数。 |
| F06 | 根 → NVIDIA具名设备 → H20-3e → E50010 #kda-decode-fla-layouts 及新同号TSV | H20-3e/CUDA12.8、H8/N32、HV128/T1/K128/V128，cuLA v/k与FLA v为0.2864/0.2259/0.2575ms。FLA/cuLA为0.8991/1.1399，换布局后跨过1。H64/N1为0.0327/0.0315/0.0491。30次热身，200次后取排序中央100次均值；新TSV给两块具名卡各24行、每个基线/比值已核，不能迁给H20、H20Z或未指名产品。 |
| X07、B侧报告题 | 根 → profile → B300 2026.1 E40017/E40019；H100 PCIe 2025.1.1.0 E40008 | 573.36 的分子包含整窗因 MIO 等待的 warp·cycles，分母是 SMSP issue-active cycles；静止多个周期的同一warp被多次计入。在原 reference 行没有冲突整数。GB110的常规模板同时请求 shared_ld、shared_st、ldsm 的计数。H100 原件经父锁与 SDK 重新导入，有1303字段；168 regs/thread、寄存器/shared/屏障/warp/block 对CTA限制为1/1/6/5/32；384/32=12，12/64=18.75%；4096/114=35.929825波。原action缺achieved active warps。[独立H100回读](gap09_a_h100_cross.json) |
| B14 移植题 | 根 → CUDA C++ → E50028 NMS → 原表和同号表 | 两实现阈值0.5，2048框各keep1838，扩展末三项2045/2046/2047，torchvision为2044/2045/2047；4096框各keep3598，扩展4092/4093/4095，对照4093/4094/4095。相同保留数下已证明集合不同，另两行只显示相同三项，完整集合未知。原输出与py/cu父锁核到，主机同步围住100次调用的墙钟含CPU归集，不能当独立GPU kernel duration。[独立源物指纹](gap09_a_nms_cross.json) |

A01–A10 与 X01–X07 中的独立窗口、数值和边界在新副本复查。A05、X04、X07 的文字失分点均修复。X02 的缺件有界保留；追加的 20 行 H800、13 行 MI355X、48 行 cuLA 表既可经设备名查询，量纲和不可观察条件也能独立复答。[逐实际表的复测](gap09_a_retest.tsv) · [复测脚本](gap09_a_retest.py)

## 导出签字

- 清单 SHA256 为 `be469cc0df1dbaba51299edbc7b4ae606dc77cbcfeb81ed1824f0a036486b6ad`，归档 SHA256 为 `45e76f7463cfe7be6f8e0154e863bc05f502978b71cc4e5e2a8c0c28eb6f609a`。实解 tar 的 383 个普通文件、冻结目录、工作 Wiki 与 manifest 按路径+SHA 四向相等，W 独有/导出独有/同路径不同 SHA 均为0。R08 到最终为 30 改、2 增、0 删；初答与时间的 SHA 再验通过。[实物对账](gap09_a_final_manifest.json)
- 54 个 README，382 个直属子项，从首页可达383/383。GFM渲染 1,742 条本地链接，646 个带 fragment 均解析；15,466 行 Markdown 表含表头和分隔行、83 张同号 TSV 均查列宽。221 个 E 文各有唯一正文，硬件30/微测94/报告19/编程78。21个示例实物，4个许可（其中1个随样例）。新16篇均由本层入口直达；新 H800/H20-3e、MI355X 等问题复用已有编号。[终版导航与表](gap09_a_checks_final.json) · [16条实际路径](gap09_a_routes_final.tsv)
- 在进程树上以 seccomp 禁止 connect/sendto/sendmsg，并用本机 TCP 尝试确认 ENETUNREACH；从最终导出重跑 35 项，含11个标准库Python、3个CUDA编译/链接、4个PTX与主机自检/正反编译，均满足预期。另行对 TMEM x8 的 a/f/base×八/七寄存器复编六种组合。没有启动设备 kernel，也不据此替历史运行补吞吐。[终版35项](gap09_a_examples_final.tsv) · [六个准入组合](gap09_a_builds_final.tsv)
- 629历史行的119个实际文件位置与118个blob的区别已交主管、读者B登记。原有作者报告、两名读者的初答和旧冻结物保留原貌。[历史源行独立回联](gap09_a_history_join.json)
- 终版 50 个不同公开引用（含 fragment）、35 个不同文档地址独立回访。49 个引用在同次批检成功，xzwgit 固定提交当时读取超时；改用公开 GitHub commits API 重取同一提交为 HTTP 200，提交对象明列 int8_mma 151 TOPS。该恢复只核原文定位，不增加一组测量。[全引用回执](gap09_a_citations_final.tsv) · [同提交的重试](gap09_a_cite_retry.json)

读者 A 于 2026-12-04 UTC 对此最终清单复签。没有修改正式 Wiki、来源仓或 Git 状态；正文修订由两位制稿者完成。
