# R09 独立读者 A 复测回执

正式 `gpu_wiki/`、最终隔离副本、仓外候选三者分别从磁盘读出所有文件，按路径分量排序，逐项重算长度与 SHA256。三者的 328 行物理清单逐字节相同，摘要均为 `b39ed108fe9f69bb8ba4c388c28b47de6122be04427780f8945c395923575921`。R08 原初答仍为 `fbf1028c7611ed24db0b3cf7f154f121fbaae9f7ae10ac774eea5b56a5990a27`。本次先把从正式目录得出的答案单独锁定，再核外部科研材料与原采集。未修改正式交付文件或 Git。[复答](opt09_reader_a_answers.tsv) · [复答摘要](opt09_reader_a_answers.sha256) · [独立物理清单](opt09_reader_a_physical.tsv) · [三树复算](opt09_reader_a_freeze.json)

| 复测问题 | 结果 |
| --- | --- |
| stmatrix、ldmatrix 的最低目标 | 根→编程→PTX，关键词直达 E80003 的目标表。根据正文操作数顺序另写最小模块，以 PTX 8.8 + ptxas 13.1.115 组装 x1/x4、load/store、7 个目标共 28 组。sm75/80 的 4 个 store 负控皆拒，sm90/90a/100a/103a/120a 通过，SASS 分别为 STSM.16.M88 或 .4。load 两形态均从所测 sm75 接受。 |
| CuTe stride、SHFL | E60002 的 Python 原样运行出 0/1/4/5/8/9、跨度 10，步长 2 给连续 6 个地址。最后一列两项 8、9 超出 6 项缓存。E20050 的标准 CUDA 程序针对 sm103 反汇编得到单链 1 个、四链 4 个 SHFL.BFLY，同窗比较无需第三方项目；计新周期才需 GPU。 |
| 等待与吞吐工况 | E20110/E20050 明确 try_wait 已阻塞、基线扣除、2,048 样本/卡和合并 87.78 cyc。E20019 的 128 B/cyc/SM 对应 16 warp×至少 2 路独立操作，115.4 FMA/cyc/SM 对应 8×64，独立对照 4×32 得 113.6。重新用 CycleScope 固定 JSON 和两个授权单项查询验值。 |
| 本地技术互链、编号、ROC | 旧标签对照的 27 个悬空的段尾在全域精确扫描中归零。32 项修后的链接/删项实物逐条核到对应目标和锚，包含 float4 尾块、paged decode 双协议、B300 设备身份与分层 GEMM 单测。从根按 E2 可进入微测。MI308X/MI355X 给出原生 kernel trace 命令，后者的 Python 验过 16×128=2048 个坐标。延伸检查发现 E21501 ATT decoder 的变量被单反引号截断；作者修正后以带空格的两个路径跑 bash -n 与 argv 断言，得到 `--att --att-library-path [完整目录] -- [完整程序]`。 |
| L20D 真实五窗 | 从根直达 E40002，或从 SM103→2025.4.1.0 的本层 README 点进逐窗 TSV。对 20 份历史 result.json、20 份输入表、200 个原始 CSV 按 capture ID、NVTX range、长度、ns、逐个 kernel 名和顺序重新核对了全部 1,900 次；每个工况 5 窗，共 505 单 launch 窗、495 多 launch 窗。末行 dual_cache_latent_bf16 case 9 是 shared_prefix/scattered、16 heads，五窗 148.512/146.080/146.400/146.432/145.792 µs，真中位 146.400 µs。MoE case 8 的空路由为 4.160 µs。仓内人工多 launch CSV 的 3.5 µs 单列。 |
| FlashAttention 分支 | 从 E50031 目录选包含 combine 的 TSV。对原 flash_api.cpp 中 if/else-if/else 的六个分支逐条核模板实参、split 宏和 dv 边界。非 FP32、BF16 且 dv>64 为 bfloat16_t,float,128，非 BF16 同尺寸为 half_t,float,128。 |
| CuTe TMEM 与架构 | 从 STORE/LOAD 完整名查 E60009。74 对的 STORE src/dst/ref 均对到原配对 LOAD 成员，又向下核实两个实际 layout 和 RefLayout 归属。末对 32dp32b128x_16b 的寄存器侧 Shape<32,4096>、stride<4096,1>，TMEM 侧 Shape<32,131072>、stride<0,1>。从 E60020 查非首行 SM103 ULTRA 2×1SM SS 的 B/C 表达式，分别按 N/2、M/2 切分，原 CUTLASS 特化一致。 |
| FlashInfer API 与数值 | E50025 的共享阈值与逐行张量、top_k_first/joint、返回 ID 可与固定 Python 接口配对。E70010 给 logits=[0,2] 时 T=1/2 的第二类概率 0.880797/0.731059，独立从指数和得到相同结果。fused_add_rmsnorm_quant 的原输入构造确实分配 FP8 out，JSON 的输出标签却为 bfloat16，正文已说明实际输出缓冲和原位 residual。 |

按当前 Markdown 的实际渲染，50 个目录 README 完整列出 327 个直接子项。205 个唯一 E 正文、1,565 张表、3,023 个显式锚与 1,270 次本地链接均通过。17 次可选站外链接只指向六个公开 URL，正常示例输入随库。GPU 周期和真实 ROCm 采集未重跑；本轮验证了 CUDA 离线编译、实物测量数据、ROCm 命令结构和 CPU 输出。[逐目录](opt09_reader_a_directory_coverage.tsv) · [逐页](opt09_reader_a_page_coverage.tsv) · [渲染统计](opt09_reader_a_navigation.json) · [独立静态/CPU输出](opt09_reader_a_probes.log) · [逐项原件](opt09_reader_a_source_checks.tsv) · [200 个历史 CSV 对账](opt09_reader_a_capture_raw.tsv)

A-I01…A-I05、B01、B08、B09 原题及 E21501 延伸反例已关闭；B02…B07 经上述独立跨域抽核通过。正常读者只用仓内材料和示例指定的公开运行环境即可得到这些答案。
