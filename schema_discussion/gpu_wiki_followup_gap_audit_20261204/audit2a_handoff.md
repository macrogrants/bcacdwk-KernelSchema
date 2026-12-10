# R2A　单目录入口与知识修订

B300 根现在有 10 个按用户用词选段的提问、6 个子目录和原有 66 篇 E 号入口。比如一份 trace 同时含 BSYNC 和 BAR.SYNC.DEFER_BLOCKING，前者链接到分支 taken 条件，后者链接到 CTA 到达队列、晚到 warp 和直接中位数。同一行还可选 BAR.RED.POPC 的结果寄存器。每一条都可在读者第一次打开的正文中核工况。[B300 起始目录](../../gpu_wiki/microbench/nvidia/b300/README.md)

## 修前与修后走法

下列修前路径出自 R1A 已冻结的初答与 R1B 的居驻题。根前两列为原读者实际选择；括号明确指出原题在文内即可答的对照。修后检查只给指定目录、点题相关文字；29 条逐条列出来源目录、可见链接、完整目标和核到的值。[R1A 单目录初答](audit1a_dir_initial_answers.md) · [R1B 单目录初答](audit1b_directory.md) · [修后路径实录](audit2a_routes.tsv)

| 起点与词 | 修前首次落点与限度 | 修后首个段，所入知识 |
| --- | --- | --- |
| B300 / memory，atomicAdd、直方图、同址 | E20020 找对正文，#atomic-return 的曲线丢掉 3 个 C 键 | E20020#atomic-contention-curve 明示 C 是线程/地址，13 档按 C 排序，C16/32/64 为 574/517/461 Gatom/s。带返回旧值的相关链和无返回的 RED 各有原工况。 |
| B300 / models / scheduling，BSYNC、晚到 warp、规约 | E20107#control-branch 与 #synchronization-cta-release 可读 guard 与 14/2/5。全文精确查后缀易落到只给 SASS 的另页 | E20107 分支与 CTA 各自链接；W=1/4/8/16/32 直接中位数为 53.20/59.19/67.18/84.19/118.25 cycles；16 中晚 8 的 16.31 barrier +3.02 not_selected 是停顿组件。E20034#named-barrier-assembly-targets 查同后缀的谓词计数/B2R.RESULT。 |
| B300 / memory / models，LDC(U)、LDG.E.CONSTANT | 初答寻模型可从 E20103 的混合大表按拼写找；E20039 导言误以 155.81 cyc/load 描述常量读，而同页表行确属只读 global | 默认 64 KiB、u32、4096 次迭代只在这三格成立。E20039#constant-cache-conditions 将一 lane 的 ld.const 117.44、ld.global.nc 155.81、32 lane 分歧的 ld.const 2513.79 cyc/load 分开；修 E20017 的同源一句。E20103#constant-load-service 给谓词开、LDC/LDCU 为 0/1/1 的结构字段，2-cycle 返回间隔、2/4 return_chain 及仅 LDC 的 SM 服务间隔。实测/模型双向可达。 |
| B300 / memory，peer、CE/SM、two directions | E20005 中需跨过规格表才能到矩阵，再找双向项；旧目录仅写“双卡 NVLink” | E20005#peer-direction-matrix 查 512 MiB 的独立各向中位；#nvlink-p2p-conditions 查两 stream 同窗，128 MiB 为双向合计 1422.76 GB/s，711.38 是合计折半；#gpu004-transfer 给分别计时取 min。64 MiB 同时双向仍无格。 |
| B300 / scheduling，dynamic shared、opt-in | R1B 读 E20043#carveout-threshold 后在九档 L1 工作集之后找到驻留台阶 | E20043#dynamic-shared-residency 直达 75/76、113/114 KiB，明确 cudaOccupancyMaxActiveBlocksPerMultiprocessor、driver 580.105.08、nvcc 13.2.51。值是该核最大可驻留块数，实际活跃需另测。E10001#execution-limits 还给函数 opt-in 和 SM 总额；E40006#resources 给单 action 实配与理论上界。 |
| B300 / memory / tensor / arithmetic / measurement，TMA、单链、发射、整核 | gather4 已有每格实值（R1 精读纠正）；指令体积与模型取指、FlashKDA 行与整核原可答 | E20022#tma-gather4-conditions 按 random4、行宽、四级和 grid 148 选有效字节与带宽，不借另一试验 1967 GB/s。E20027 的单次 32/64 KiB、单 SM/整卡四级有独立段。FFMA、逐 SASS 的 issue/result、CTA 组 MMA 和整核 GEMM 直接选窗；保留既有取指与分相负对照。 |
| programming/cute-cpp，SM90、Auto、TMA alignment | E60021#contract 只有通则，顺查 E60011/E60012 仍不足 | E60021#sm90-epilogue-schedule 同段给 Auto 的精确 fusion 类型和 NoSmem 分派，显式 TMA schedule 的完整家族、C/D 各自 void 或元素位宽×alignment 的整除式、96 B helper 例外及运行时条件。 |
| microbench/t-head/ppu001、hardware/t-head，PPU001/0015、AIU、stride | E21601#aiu-transfer 与 E10021#shared-memory 给范围/宽度；旧样例不支持该组合易被误读为整代无 AIU | E21601#aiu-transfer 给 rows×64×2 B、每 16 行一 warp、1 次热身/1000 次完整 kernel；#access-patterns 是 6 个 stride 和每次 262144 B，stride8 是 4 banks×8 不同字。E10021#ppu0015-aiu 区分 M890/tc02 2D 实现、5D 文档能力、64 B 请求块、128/256 B hint 和 1024 B 地址跨度。 |
| microbench/nvidia/rtx-5080 或 h100-pcie，D-GEMM、Mixed1/2 | 各卡的 #measurement-protocol 给单 warp MMA、workspace；#mixed-alu-chains 有周期但没写混合的 PTX | 两卡可直接进 E21403#dense-fp8-gemm。v2 表 VII 的 5 形状原印值，图 11 RTX 5080 8192³ 的 4.710 ms，2MNK/t 重算 233.44 TFLOP/s，与表的 0.233 TFLOP/s 冲突。两卡的 ALU 段给 INT32 mad / FP32 fma、true/completion 定义与平均协议；保留不可重建的混合顺序。 |
| microbench/nvidia/b200，nvCOMP、SpMV、3.16× | E21002#decompression-inflight-chunks 原只有表 III 图注定义；“同卡整算子可查”未给矩阵或链接 | E21002 的 chunk 段同时指明方法/图注的 85% 分母差异与 5% 饱和。#compressed-spmv 给三个矩阵的 GFLOP/s 与 ms、表题和正文对软件压缩估算的措辞分歧。尚无逐矩阵未压缩时间与 DE 硬件调用归因。 |

## 来源、复核和边界

- 在 A 的 37 个 Wiki 页面上核了 553 条本地 Markdown 链接，含 272 条段落链接，没有失效项。从给定目录的 29 条脚本回归都只打开 README 和其中选中的首个段，另在关闭网络且无额外资料的 chroot 内逐条按可见链接重放并核实际值。读者路径来自 R1 问题；本轮作者已知内容，29/29 只代表这些给定路径可以复验，不作独立盲测成绩或耗时。[检验输出](audit2a_verification.log) · [逐段核验](audit2a_directory_check.py) · [隔离重放](audit2a_reader_check.py)
- 核过 33 个原始实体，包括依权限经 search→get 返回的曲线、常量 load、gather4、peer、occupancy；CycleScope 固定版的三个叶与两项校准说明；GPU0/1 正式矩阵和样本数；定版源码、论文 HTML/PDF。对两篇论文分别按 arXiv 版本核图注/原表/方法。未持有 BAR 全部逐次原始采样、未取得 PPU 板卡时间、未重新跑这些 GPU。矩阵 512 MiB 的两个方向各独立 7 样本；双向另一部署的 per-dir 是合计折半。源码中的 PPU 2D 设备分支没有替代为板卡性能验收。[实体版本与 SHA-256](audit2a_source_entities.tsv) · [可重复取证](audit2a_sources.py)
- CUTLASS e8ecfad75b44d1ad56264f5001d877e9e47fe080、nvcc 13.1.115、sm_90a。编译正例通过 Auto 与 NoSmem 类型相等、显式 TMA 不同、void 及 6-bit helper。对 C4/D16、C8/D4 显式 TMA 真实实例化分别命中 C/D 对齐断言，自定义融合的 Auto 真实实例化命中 Auto 的融合断言，三次预期失败均为 rc 2。运行时逐函数还审了 can_implement。复编命令为 `nvcc -std=c++17 -arch=sm_90a -I<固定 CUTLASS>/include -DPROBE=N -c audit2a_sm90.cu -o /tmp/audit2a-sm90-N.o`，N 从 0 到 3。[编译检查源](audit2a_sm90.cu) · [四次结果](audit2a_sm90_results.txt)
- 同类检查覆盖 B300 内的裸 C 键、E20017 与 E20039 的同数异指令、BSYNC 与 BAR.RED 同后缀、TMA 三档的不同实验和 PPU 的重复方法表；两张被比较卡均从自己的目录查同一整核表，亦能从硬件卡档反向进入。网格/功耗等其余页面没有作全量数据再采。Wiki 新加的是自写条件、短数据表和内部链接。
- A 改动 37 个页面，36 个整文件实体含修订前后 SHA，一个分区为共享 CuTe C++ 索引的 E60021 行（含换行），B 的 E60001 行由 B 计。完整树有 385 文件，与 B 的统一制包、A 的副本及工作树逐文件相同。统一清单 SHA-256 为 `7d18f08cf1b1b3f80f4e771e488cf21015844d97fdb6cca6f2c39ec2e7a2016a`。A 期间未作 Git 写操作。[A 责任实体](audit2a_changed_entities.tsv) · [全树实体](audit2b_path_sha256.tsv)
- R3 冻结了 11 题，含 75/76 KiB、64 KiB 双指令、每向 16 MiB、宽 D 窄 C、rows=128、非立方 GEMM 与 circuit5M 等输入。题单无答案。交 R3 时只给起点和题面，回答封存后再与上述对照。[无答案题单](audit2a_round3_questions.md) · [题单 SHA-256](audit2a_round3_questions.sha256)
