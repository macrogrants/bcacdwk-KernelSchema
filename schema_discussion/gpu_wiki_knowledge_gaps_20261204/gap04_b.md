# R04B 微测落款与 R06 复核入口

基线 Wiki `dd4836f7`。24 个 R04B 工单均落在原 E 号，9 份同目录 TSV 含 74 行数据。H200 原表 40 行另在原正文中逐行恢复方向。逐单记录的“原句短引或原行数值”列指向可读的原采样证据，相邻两列列明本次实际转写、除式与缺件。准入与来源局限也保留到读者页。[24 单的原行、落点和舍取](gap04_b_actions.tsv) · [可重运行的核对](gap04_b_check.py)

## 独立检查得出的额外问题

| 新的问题或原先只有概述的采样 | 可独立核实的证据 | 本轮处置 |
| --- | --- | --- |
| 单 warp 的半谓词 IMAD/HFMA2 换四个调度器，实际工作的 lane 率怎样变？ | ATH `4b36474c` 的 compute_units_ext.jsonl:957,981。GPU1/128 threads、四 warp、ILP8、每 warp 16 个 lane；IMAD 393216/995373、HFMA2 393216/1044525（目标 warp-inst/CTA cyc）。 | E20007 的同一张表把原先六个实测格补成八格。每个指令都有单 warp 和四 warp，同一处可算 6.3205 和 6.0235 的原报有效操作率。HFMA2 的 19 条静态回边中，指令直方图有 9 次 HFMA2，而发出的工作构造及核验均只把其中 8 条算作目标。 |
| 有了“LDGSTS 次数”和 512 B/warp 就能重算报道带宽吗？ | ATH 同修订，cp_async.jsonl:11 的 `measured_ldgsts_inst=303104`、16 B/lane、moved=310378496、ms=0.05072。其余三行的同列也表现出相同的二倍差。 | E20032 显式提示 303104×512=155189248 B，只到整核的一半。计数采样域/归一化未给。四格都用 grid×tiles/CTA×tile B 对照 moved，保留原印带宽与计数各自的作用域。 |
| TLB 扫描中，“工作集大小”究竟量虚拟足迹、触及的缓存线还是实际指针？ | `c:mmu_tlb/ec775aea` 正式 get 指向 mmu_tlb.jsonl:8。4096×2097152 B，D4 原报 footprintMB=8192、touchedDataKB=512、ptr(8B)，单 thread 每跳一页，288.51 cyc/hop。 | E20040#pointer-line-page-bytes 用同一格分别算出 8 GiB、512 KiB、32 KiB。数据可驻留与地址翻译饱和可以同时发生。未从跨度推 DRAM 带宽。 |
| SF copy 的 8 行 atom 究竟错在什么坐标？ | `f:tcgen05_cp/M059`，tcgen05_cp.md:72。SBO=0 的读回 `dp8c0 exp=32 got=0`，端到端约 2947/16384；改 32×16/SBO=128。 | E20029#scale-row-alias 补原失败坐标、地址别名的原因以及非均匀输入；只留确定义的数，未把原字符串“128/512 FAIL”改写成有歧义的失败计数。 |
| 只有 arrive 然后早退，能证明同名屏障不会阻塞吗？ | `f:named_barrier/M029`，named_barrier.md:41。没有等待者时退出；后来有消费者在同一 ID 上 sync 的成对试验超时。 | E20034 的原测试行补上前面的对照条件，留下 run + timeout 的证据类型。它与 13 点 grid barrier 的速度表各自成题。 |
| H100 的“每 SM 一块”和“shared 的 B/clk”能解释与 SHFL 或整数 REDUX 的共跑吗？ | QuACK `0735c7d4`，程序 374–412、446–514、872–892；笔记 40–100。独立 H100 整数归约约 0.5 warp-inst/clk，shared 读写各约 128 B/clk。 | E21101/02 校正网格，保留 SHFL 读写约 120/122 total useful B/clk 及 1.06/1.05；用每 CTA 的工作量复算整数 r4 约 51.2 M cyc、shared 各约 25.6 M cyc，读/写混跑对最大值的报告比约 1 与 1.2–1.25。没有逐 CTA 物理 SM 编号或 H100 板型。 |

已具名而原答已完整的对照也核过。cache_control.md:30 的 6 次热 32 MB 读、DRAM 1.21→1.05 GB，E20018 已有 (6−1)×32 MB；tcgen05_ld.md:33 里 `.ld.red` 对单 lane 的列做归约并返回向量，E20006 已有相同语义。另有 packed_half_math/PR023 的 MUFU.EX2.F16x2 速率属于上报待复核，未当作板上探针格转写。有关“8 个有效 lane”的检索实际命中 16-lane 谓词，仍按来源给 16。[本轮的正规调用与证据指纹](gap04_b_ath_receipts.tsv)

## 实名和原件范围

遵 ATH 根和组件使用说明通过正式只读 verb 按工程问题查询。16 次有界搜索、28 次 get，响应中结构化非请求身份 89 个（含已见身份和引用），其中 2 个超出 4930 基线。两者均是已完整 get 的 compute/cell。累计实名 **4932/6219**，尚有 **1287** 个未具名，按前轮实名集合并集分解为 compute cell 566、sync cell 409、各类 quantity 310、component 和 page 各 1。身份增量与问题数分开计。R06 若有别的新增先合并 UID 再求差。[两个新增身份](gap04_b_new_ids.tsv)

源命令、采集回执和编译产物在本轮获准的仓外目录；正式 Wiki 在本仓即可定位所有输入、样例及解释。技术事实、比较表、地址例和公式用自己的表述，未复制受限 ATH 探针或报告。QuACK 原文件 SHA256 `95ebb3e5bd5c539f1f1871cb9c034fbee26ea842a19ff6e57063d18135d4e38a`，LICENSE `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4`，树根没有 NOTICE；提交作者为 Tri Dao。收的是注明已改的五工况 150 行 C++17/CUDA 小例，附相同的 Apache-2.0 许可，适用范围是该来源文件。改写源 SHA256 `de79ec7458718f29da2b90a63dd70f9eb5cf3d7bfc2722fe044d33b77a597c00`。

以 nvcc 13.1.115 / g++ 13.3.1 / compute_103a→sm_103a 生成可执行文件，SHA256 `7ff6602a56eb8e7012ac845ae5a6ddcd5c1ebbd8c56a9055e2abeb1da27e295e`；cuobjdump 反汇编 SHA256 `e295db601521a84ccc5f4866cd5048c850a1c1b585139d8ebe55ee095b25f0a7`。逐函数核验纯 r4 有 CREDUX.MAX.F32、读+r4 有 LDS.128 和 CREDUX、写+r4 有 STS.128 和 CREDUX、两种纯 shared 的热循环各有相应向量操作。读工况的初始化还含 STS.128。README 中不指定 host compiler 的命令亦在本机默认 g++ 10.2.1 下成功编译。运行真正进入启动入口，未发现 CUDA 设备，退出 77；本文的硬件时长来自原作者。源码和编译命令都在 [instructions](../../gpu_wiki/examples/instructions/README.md#credux-paired)。

## R05/R06 交接

R04 截面，`python gap04_b_check.py` 确认 24 主锚、74 个附表行、H200 40 行的全部列与 39 条已发布跨链。40 条指定跨链中，E20007 → E40017#calibration 待 R05B 创建实页后回接，已向主管交接；校验程序在目标出现后会要求实链。B12–B14 的 NCU 校准按 R03 CAL 工单交 R05B，FP4 PTX 文本签名的另一入口交 R05A。R04B 没有在发布页创建跳向尚未产生原件的链接。R06 可抽 296 与 592 CTA 的相反顺序、独立 1184 CTA 两窗，H200 同样形状前后向、HFMA2 目标/助记符差，以及 303104×512 的不可互换分子。对于已给出边界的点，后续取得同条件原件再扩张范围。
