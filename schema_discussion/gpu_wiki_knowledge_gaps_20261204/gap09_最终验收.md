# GPU Wiki 九轮补缺验收

用户提交的起点为 KernelSchema `dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2`，其中 GPU Wiki 有 328 个文件、205 篇 E。R08 冻结后两位读者各自从 381 个文件、221 篇 E 开始盲读，回源发现缺答后由两位作者实修。最终 Wiki 有 **383 个文件、221 篇 E**。与 R08 比较，改动 30 个已有文件，新增 KDA decode 数据表和它的 Apache-2.0 许可。已核当前 HEAD 仍为用户起点，成果留在本地工作树，没有创建新提交。[项目入口](../../gpu_wiki/README.md) · [九轮原计划](三阶段九轮计划.md) · [R08→R09 增改清单](gap09_final_delta.tsv)

| 最终实物 | 签收值 |
| --- | --- |
| 仅含 Wiki 的冻结副本 | /var/tmp/gpu-wiki-gap09-release.XDFTqCVe/gpu_wiki。[可重新解开的交付包](gap09_frozen_wiki.tar.gz) |
| 383 文件逐项清单 SHA256 | be469cc0df1dbaba51299edbc7b4ae606dc77cbcfeb81ed1824f0a036486b6ad。[路径和 SHA](gap09_final_sha256.tsv) |
| 压缩包 SHA256 | 45e76f7463cfe7be6f8e0154e863bc05f502978b71cc4e5e2a8c0c28eb6f609a |
| 正文及本地导航 | [硬件 30](../../gpu_wiki/hardware/README.md)、[微测 94](../../gpu_wiki/microbench/README.md)、[NCU 19](../../gpu_wiki/profile/README.md)、[五个编程栈 78](../../gpu_wiki/programming/README.md)。另有 54 份目录 README、83 张同号 TSV、21 个示例/输入、4 个许可文件。根索引到达 383/383，目录 382 个直属项、1742 个本地链接、646 个片段引用均通过。公开引用 62 处、50 个不同 URL（含片段）。[结构检查](gap09_final_checks.json) · [链接](gap09_final_links.tsv) · [公开引用](gap09_final_citations.tsv) |

## 来源审计和技术覆盖

- **AKA 内部来源。** 正式主仓 e09aea9a，按各父 gitlink 向下固定版本，计 72 个挂载、65 个不同 pin、742 个分片、187661 个物理 blob 位置。另追迁移前446个文件及851条正式记录。720个分片有合格文本，原轮筛查156216个文字位置（60689种内容），另有31445个其他载体。原分层抽2715个位置，复审174个型号邻单位命中。346片的 R06 处置只是按当时方法未另外签出问题。R09 正在其中的 benchmark 分片恢复了三份 H800 实表。来源已定位和逐题能否给足答案是不同审核结果。[挂载与锁](gap01_a_mounts.tsv) · [分片原裁定](gap06_a_shard_verdicts.tsv) · [原源反查](gap09_a.md)
- **历史资料复核的分母。** R06A 661个区间、147个实际文件位置、146种 blob。R06B 的629个区间回联到 **119个实际文件位置、118种不同 blob**，物理位置按挂载、修订和路径区分。629中43个有实际技术增补或纠错、51个已有回答经复核、415个记来源角色、112个不属该轮目标、8个缺件。119个不同 blob 是早期摘要的计量错误。[独立回联](gap09_a_history_join.json) · [作者更正](gap09_fix_b.md)
- **ATH 只读来源。** 修订 4b36474c 公开接口的总体为6219（6177个非 pending 项及42个 pending）。实名并集从4909经4918、4930、4932升至 **4941**，尚有 **1278** 个没有取得实名。R09 两读者的正式查询没有增加新的实名。满足依赖时正式 verify 为8/8。目录身份、搜索命中和待复核项都不据以填实测字段。[各轮并集及余量](gap06_b.md) · [R09 正式回执](gap09_a_formal_initial.tsv) · [8 项门禁](gap09_a_ath_verify_env.json)
- **已签题的去向。** R03的103个输入中，95个以116条关系进入58份 R04/R05 工单（16、24、9、9），其余8个保留已有答、缺件等原处置。另有3个 R05 后补落点。净增16篇，硬件9、微测4、NCU 3。首建主源为内部固定项目12、本机 NCU SDK 2、ATH 2，程序栈内的增补落在原 E。R08 对16篇列出的147个 E—物件关联、110种 SHA 是修前来源账，R09 新表、源码和报告另有定版回执。外援六题独立对账。[候选最终去向](gap09_final_candidates.tsv) · [58单及后补](gap09_final_orders.tsv) · [新增 E 与首建来源](gap08_a_new_entries.tsv)

## 哪些工程答案在 R09 改变

| 问题 | 修后可作的判断 |
| --- | --- |
| H800 SXM 的两组 GEMM 和 chunk-scan | 两组 8192² GEMM 各7个K，原表头印 s，按 ms 复算14行取整全部吻合。chunk-scan 的6个长度中，1024 点按所列0.169 ms 得127.070 TFLOP/s，原报126.477。图内 H800、图注 H100，缺 CC0–5 到长度的配对。[GEMM](../../gpu_wiki/microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h800-sxm-gemm) · [chunk-scan](../../gpu_wiki/hardware/nvidia/E10009-h800-sxm5-hardware-specifications.md#h800-sxm-chunk-scan) |
| MI355X 的同相 LDS 冲突 | 四组16 lane覆盖wave64，0和12各读字节0、256会在同相触及相同4个bank。0和4分属两相。另恢复同章13行整核均值，4096³ 加 swizzle 从0.271到0.276 ms，整核时长不能反推指令冲突数。[具体相位、地址与整核结果](../../gpu_wiki/microbench/amd/mi355x/E21504-lds-swizzle-and-attention-dispatch.md#ds-read-b128-phases) |
| H100 的驻留与 B300 的 stall | H100 PCIe 原 action 的 registers 和 shared 均限1 CTA/SM，384线程对应理论18.75%，achieved 字段缺。B300 stride=32 的573.36是整窗累计等待 warp·cycle 除以 issue-active 周期。它不给瞬时常驻 warp 数。同窗采集模板补齐3个 shared requests 计数。[H100 原 action](../../gpu_wiki/profile/nsight-compute/nvidia-sm90/2025.1.1.0/E40008-h100-pcie-traffic-and-stall-metrics.md) · [B300 stall](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1/E40019-workload-preconditions-and-profiler-windows.md#shared-stride-reference) · [采集模板](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1/E40017-calibration-denominators-and-metric-scope.md#one-action-collection) |
| NMS 索引与 KDA 布局 | 2048和4096框时，双方 keep 相等但最大三个索引已不同。稳定降分排序后的保留位置仍须映回原输入索引。H20-3e 与 GB200 两环境各24行 KDA 现在可逐行比较 FLA 与 cuLA 两种布局，H20-3e H8/N32 的比率可从0.90×变成1.14×，时间是包装调用的 event 窗。[NMS 原日志和反例](../../gpu_wiki/programming/cuda-cpp/E50028-matrix-and-index-timings.md) · [KDA 两台卡](../../gpu_wiki/programming/cuda-cpp/E50010-attention-timing-windows.md#kda-decode-fla-layouts) |
| B300 的 FP4 峰值模型、M64 与 SASS | 已独列 148 SM/1.902 GHz 模型的两种 FP4 指令口径，K64 block-scaled 需 cp 供 A 时约8196.7 TFLOP/s，K32 非块缩放另有4582。M64 原标签属于 D 的行标记探针，输入 dtype 没有记录。固定 cubin 两个函数各8处，首相对位置0xc080/0xf380的静态结论复验成立。[FP4 模型](../../gpu_wiki/hardware/nvidia/E10001-b300-hardware-specifications.md#fp4-operand-peak) · [M64 规律](../../gpu_wiki/programming/ptx/E80007-tensor-memory-allocation-and-completion.md#layout-f) · [配对对象](../../gpu_wiki/programming/sass/E90001-cubin-function-offsets.md#same-cubin) |

## 外援回答到哪里

R07/R08 取得原厂单卡307 sparse TOPS 与八卡3 sparse POPS两个 INT8 规格。四版 PTX 的 TMEM fragment、pack 和 Layout F。两个精确 NCU 2026.1 产品构建、两套字典各484个名字与对应规则。Apache-2.0 的20个 B300 单核工况。两套 S8 MMA 测法（整卡 event 报约151 TOPS，另一组原始周期率与同程序校钟折算151.544 TOPS）。十个大 tile 完成点、三档4-stage流式窗口和 MIT 调度协议。各来源只用于其明示的平台、版本和工况。FastPair 的结果缺覆盖数据的公开转发授权，仅留讨论定位，未在 Wiki 发表其数值、原表或等价推算。[G1–G6 与所缺逐项对照](gap08_b_boundaries.tsv) · [外援物件及许可](gap07_b_sources.tsv) · [B 读者重取两个实际 collector](gap09_b_sdk.tsv)

仍缺原 ATH 的 UUID、具体 collector build、原 report/重放与时钟设置、部分底数及重复分布。没有可公开重发的同版同 action 八项目标计数。不同读 warp 数的同段写竞争阈值、固定 issuer/worker 的同一 FFMA ILP 密扫、若干逐 PC 或逐 warp 底表及原 S8 的同窗 SASS/实钟仍缺。TMEM 末点272.5的原返回没有轴和单位。H20Z 16K 的卡名、部分早期表的设备/完整输入、稳定性和原始 CSV 也不能凭近名硬件补齐。以上保留可查条件和后续所需实物。[独立反证](gap09_a_tmem_scope.tsv) · [各题缺项](gap09_b_readback.md)

## 独立签收

A 在 R08 树封存 10 道原题、7 道自拟题，B 分别为12道、3道。初答先封存，回源查错后另做修后复答。修前的判断仍可逐题回查。两位读者各自以 XDFTqCVe 副本核对同一最终清单、归档和工作树。A 从设备与微测反查并交叉查 H100、NMS、KDA。B 从五栈与原报告反查并交叉查 H800、MI355X、FP4 及 M64。本轮复算、导入报告、主机上运行小例及静态编译，没有新增设备计时。[A 初答](gap09_a_initial.md) · [A 独立结论](gap09_a.md) · [A 最终清单核验](gap09_a_final_manifest.json) · [B 初答](gap09_b_initial.md) · [B 独立结论](gap09_b.md) · [B 最终清单核验](gap09_b_final_checks.json) · [35项离线运行及编译回执](gap09_final_examples.tsv)
