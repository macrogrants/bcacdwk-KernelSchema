# R1B　给目录地址的导航实跑

技术验证与目录导航单独计数。链接步数指从给定 README 到正文，页内搜索不另计；“全库检索”只计导航阶段。初答六题是普通 README 起步，已经知道部分 E 号，不能用作目录速度成绩。另三题先写进 initial_directory_questions，再读三个 README，仅依入口文字选正文；随后独立加一题 PTX。编程项的初读污染在表内注明。

| 给定地址、用户用词 | 所选入口与首个正文 | 步数、无关正文、跨库检索 | 首次回答与来源限度 |
| --- | --- | --- | --- |
| microbench/nvidia/b300；200 KiB dynamic shared、能否保留两 CTA | 略过“访存与数据搬运/shared”和“模型参数”，以“CTA 驻留预算”直接打开 E20043；读“九档 carveout”下方的独立 1 KiB 扫描 | 1，0，无；本页内查 CTA、KiB | 首文命中。每块 200 KiB 加预留 1 KiB = 205824 B，233472 B/SM 容一块。原启动扫描两个 CTA 的边界 113→114 KiB；对具体 kernel 仍需函数资源及 opt-in。ATH derive(regs=40,threads=256,smem=204800) 给出 1 CTA、8 个 warp、12.5% 理论占用；API/运行状态与理论另看。 |
| programming/cute-cpp；SM103 AB/SF 两环及每次 barrier 等多少字节 | “流水、collective 与 epilogue”里带数字的 E60008#stages | 1，0，无 | 首文命中，1SM/2SM 为 4/7、6/7，2SM AB/SF 事务为 65536/9216 B。较早读过 E60001 提到级数，并非全新数值，作为索引回归保留；独立的语言叶另见下一行。 |
| programming/ptx；跨 GPU 的 FP32 求和要寄存器结果，获取/发布是否都可汇编 | 看见三个相邻词：E80003 的 multimem_st 包装、E80004 的 multimem 映射、E80006 的 multimem_red；先开 E80004#multimem-code-and-address | 1，0，无；首文内查 ld_reduce、sem_acquire | 命中操作角色、映射及 wrapper 枚举；示例只覆盖 half/BF16 v4，不能从该例辨认 FP32 加载后区分 acquire/relaxed 的指令。原件实际编译见审查 P5。现目录有“FP16/BF16”，缺“跨 GPU / FP32 / 返回和 / acquire”。 |
| profile/nsight-compute/nvidia-sm103/2026.1；Tensor 计数近零，找 GEMM 正控、区分路径与 opcode | 以“Tensor 的分母”和“TC 图与规则”开 E40017#gb110-tensor-chart-and-rule，再沿正文开 E40019 的经典 MMA 窗 | 1+1，0，无；没有跨进 2026.1.1.0 | E40017 第一篇解释 aggregate，给 GPU2 93.78/93.74% active 的经典 MMA 正控；第二篇解释 4 链 1184 CTA/1 链 148 CTA，单次 NCU 与应用 event 不同。若题目严格要“同一物理 GPU 上完整 GEMM，证相关 opcode、正负、同窗 raw”，仅能部分答。GPU1 有验身份，GPU2 只存 ordinal；该核是寄存器 mma.sync 合成负载，只有哨值写回，无完整 GEMM 输出；20 个摘取行又缺该 active。不可合并成同设备整算子 SASS 证据。ATH 真实源码  k_mma.cu:18–53、after_final.json 的 C_tensor_sat 等与当前解释相符。 |

## 导航工单与验法

1. B300 根问题表的驻留行目前问 carveout / 尾波 / 屏障，关键词却是大 tile、SM 流水 / SMSP。保留编号表“CTA 驻留预算”，并在问题行或 scheduling/README 增加“每 CTA 动态 shared、1 KiB 预留、113/114 KiB 两块分界 → E20043#carveout-threshold”；“200 KiB”只作用户输入，不固化为新测点。同一行区分“每 CTA 上限/opt-in → E10001#execution-limits”和“实测单次分配/理论 occupancy → E40006#resources”。复测只给 B300 路径和 114 KiB，不查仓库全局，第一次正文须读得 1 块及 driver/nvcc 条件。
2. PTX 内存区给同族词小串：ld_reduce=读各副本且返回单值，red=规约到各副本且无旧值，st=广播存。挂到 E80004#multimem-code-and-address 或其下稳定标记；可点出非归约单播 STG 与输出多播 st 的不同目标 VA。用两个动词“取回和”“就地规约”验两次，第一正文能分清。E80003 包装表与 E80006 red 的角色可保留。
3. 具体 NCU 2026.1 的目录将“经典 BF16 warp MMA 正控、同一 reason/active 分母、合成核”与“真实 GEMM / Session”补在各自入口，不因用户说“GEMM”就推 C 为全功能 GEMM。另在 2025.4.0.0 叶将“campaign ncu 里 00/01 重名，按完整核名查几何/bytes/clock → E40006#identities”置入 E40006 行，与 E40007 的 launch/PC 相关 ID 明确分列。检验只给两个版本之一，“两个 00 都是 ID=0”直接找到两个不同 action 的字段。
4. 编程叶索引中 E50032/E50003 把“自动分配还是复用 FP4Tensor”“LSE 填入而不返回”“in-place LSE 没变/stride-2 mask”列作入口；CuTe DSL E70008 补“SM90 稀疏 Q=160 可配 M80；SM103 普通 backward 的 sparse Q = 256 与切换 2CTA”。不用搜索其他语言目录找同名 C++ example 77。E60001 加 K 不整 atom 的 padding、batch stride 到同一 anchor。
