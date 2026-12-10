# GPU Wiki 第三轮最终验收

读者 A、B 独立核对了同一份发布物。给出 B300 目录和工程问题时，两人首次都能选到相关正文。单篇能否答全取决于题目需要几种工况：A 自拟八题有三题首篇答全，B 自拟六题有六题首篇答全。A 初读有一题未从 Wiki 带回对应的搬运字节和时长；补正后用同一题复验，能找到分子、分母和与原报数值的舍入差。两套问题分别记录，不据此估算对未知问题的通用命中率。[A 独立回执](audit3a.md) · [B 独立回执](audit3b_final_receipt.md)

## 只把 B300 目录交给读者

起点均为 `gpu_wiki/microbench/nvidia/b300/` 的 README。读者先自拟题、冻结题面，再通过索引点击。问题不提供 E 号、文件名或目标章节。“相关”要求首篇有针对所问题的证据，“答全”要求首篇能给出所问的单位、工况及边界。需要别篇的题也可能得到正确答案。

|读者及首次题库|从 B300 根起步|首篇相关|首篇答全|需补读或扩大搜索|全 Wiki 搜索|
|---|---:|---:|---:|---|---:|
|A 自拟 S1–S8|8|8|3|5 题首篇不足。S1 仍缺同格 moved/ms；S1、S2 各折返一篇无关正文；S8 搜过 B300 子树|1，S2|
|A 另给作者题|5|5|3|2 题需另一篇，分别问同步 trace 的静态证据和 dynamic shared 的硬件上限|0|
|B 自拟 H1–H6|6|6|6|0 题需第二篇正文。5 题一跳，SHFL 要经过算术子目录、猜 CREDUX 标签，两跳才到首篇|0|
|B 另给作者题|0|—|—|八道作者题给的是编程或 NCU 叶目录|—|

A 从 B300 根实际面对 13 题，初读 13 篇首选相关、6 篇答全。B 从同一根面对 6 题，初读 6 篇首选相关、6 篇答全。A 另有 2 道作者题从 B300 下的 memory、tensor 叶开局，首篇相关 2/2、首篇答全 0/2，不能并入“只给 B300 根”的分母。[A 的逐题初答](audit3a_initial.md) · [B 的逐题初答](audit3b_initial_blind.md)

实际从 B300 文件夹就能完成的操作包括：

- 只有“冷 HBM 顺序读有多少 GB/s、stride 后怎样”和 B300 地址，打开 README 选“顺序或连续读 HBM”。v4 顺序读给 592×256、每线程 16 B、536,870,912 有效 B、0.08723 ms，原报 6,154.52 GB/s，用印出的 ms 得 6,154.66 GB/s。若问题是每个 lane 各读一个 FP32，改点同一行的标量 sector 链；满 warp、起点 32 B 对齐，stride 1/2 在地址上覆盖 4/8 个 32 B sector。实际 DRAM 计数需要对应 launch。[A 的实读与重算](audit3a.md)
- 只有“warp 用 shuffle 交换一个标量需要几周期”和 B300 地址，在 README 找 `shuffle`，点“SHFL.BFLY / shuffle 蝶形交换与五级归约树”。单 warp、clock64 串行依赖、多次取最小，一步 53 cyc；五级 SHFL 加五次 IADD 的整树为 161 cyc。另一个 26.0 cyc 的 bfly 探针缺循环体和计时边界，不能拼成同批曲线。[B 的隔离路径](audit3b_jail.log) · [A 的交叉回源](audit3a.md)
- “peer 远端慢多少”必须先分端点。在 B300 README 的同卡/跨卡行，cluster_dim=2 的同卡依赖读，自己 CTA 与另一驻留 CTA 的 shared 分别为 38.01/201.01 cyc/load，缺两个 SM 的距离分档；跨卡 TMA 的 peer 是另一 GPU 的 DRAM，目的为本 CTA 的 shared。单 CTA、64 KiB tile、一次在途的远端读为 30.24 GB/s，不能据此给 DSMEM 赋值。[A 的 peer 路径与两套工况](audit3a.md)

## 编程和采集版本叶目录

|首次题库|起点和数量|首篇相关|首篇答全|实际补读和搜索|
|---|---|---:|---:|---|
|A 其余作者题|CuTe C++、PPU001、H100 PCIe、B200 各 1|4/4|3/4|PPU001 的旧卡 AIU 实例须另读后继卡的地址和能力页。全库搜索 0|
|B 自拟 H7–H10|PTX、CuTe DSL、SM103 NCU 2025.4.0.0 与 2026.1 各 1|4/4|2/4|两题要第二篇或表。H8 从布局转到有真实 copy 谓词的正文；H9 在本版本搜一次并到相邻标准名查证。H10 自拟把版本目录写成不存在的 2026.1.0.0，经父目录纠正为 2026.1。全库搜索 0|
|B 另给 B01–B08|CUDA C++ 2、CuTe DSL/C++ 各 1、PTX 1、2025.4.0.0 一题、2026.1 两题|8/8|5/8|B01 要 campaign 行，B03 要 cascade 实际 mask 路径，B07 要另读 collector 字典与真实 GEMM Session。三题需补页/表，全库搜索 0|

A 的 19 道初答全部首选相关、9 道首篇答全，按完整工程条件检查有 18 道最终可用。B 以身份、依赖形态、更新位置、分母区别相近题，完整盲答保留了每个首选与实际翻页，不把 grep 命中或链接可达算作答对。[A 冻结记录](audit3a_stage.md) · [B 冻结记录](audit3b_initial_blind.md)

## 修后复测

- A 重走原 19 题，首篇答全从 9 到 12；其中从 B300 根起步的原 13 题从 6 到 9，自拟 3/8→6/8、作者 3/5→3/5。补读相关页后 19/19 能回答或明确指出缺测。无关正文折返由 2 次到 0，全库搜索由 1 次到 0。修了顺序 HBM 与 scalar sectors、同配置 cp.async 两个计时窗、同卡与跨卡 peer、mbarrier 的两个 56 周期，且整核 GEMM 能追到峰值所需的操作数条件。A 另拟两题分别查 persisting L2 的反向收益、4 KiB pinned 主机拷贝的启动代价，首篇均答全；A 此时已熟悉目录，单列 2/2。[A 修后逐题路线与补充题](audit3a.md)
- B 的三处初读摩擦均有新直链，`shuffle`、动态 M/N 尾块、scheduler 的 eligible/issue 成对全名各可一跳找全。三处技术补正也已复核：FlashAttention 前后向 sparse kwargs 独立，只有前向元数据时普通后向仍走 dense；FlashInfer NVFP4 的 0.0 比例过 Python 的非 None 检查后，给 CUDA runner 的实参为 −1.0；NCU 合成正控的 128 线程 CTA 中四个 warp 均运行热循环，每条 warp MMA 计 4,096 FLOP，C 工况共 378,880,000 条 warp MMA。B 定向查 7 个入口（含 SHFL 的算术叶入口），六个问题又各从无网只读 chroot 走了一次。没有把它们计成另一组冷读。[B 路径记录](audit3b_recheck.log) · [B 隔离回归](audit3b_jail.log)
- 旧构建的 `mbarrier_latency_cyc=56` 是弃用混合别名。具名 count=1、arrive→观察 parity 的另一次往返也报 56 cyc；487 cyc/stage 对应纯握手 ping-pong。对冷 `.cg` 的两笔数据，592×64×8,192=310,378,496 B，用 0.05021/0.05072 ms 分别重算约 6,181.61/6,119.45 GB/s，原报 6,181.85/6,119.45。两笔 LDGSTS 计数相同，反算仅覆盖一半载荷，文中明确缺少计数采样范围。A 用原项查证，B 复查最终页的数值和边界。[A 原件与修复证据](audit3a.md)
- 第一次提出的两项 P2 也覆盖到正常工程判定。ptxas 13.1.115 对 SM103a、SM100、SM90a 的 FP32 multicast load-reduce，relaxed/acquire 的 LDGMC 相同，acquire 后多 CCTL.IVALL，release 读三次均组装失败；无跨卡运行。原 compare.py 对 250→275 GB/s 和 80→92 ns 优先报应用窗 +10%，仅能比时长时报 −15%，0/0 仍可能显示 EFFECTIVE，有效正确性样本数为零。[组装输出](audit3b_compilecheck.log) · [原比较器与调用输出](audit3b_hostcheck.log)

## 技术核验及余下界限

- B 离线读取 34 份原 NCU action。24 份 campaign 的文件名、SHA、核名与寄存器实例逐份一致；240 个实值和 48 个 NA 对照原报告无差异。C3 的两个 01 同属 range/action 0/0，copy 报 17,226,168,832 B 读、5,159,936 B 写、5,688,960 ns，得 3,028.907 GB/s，UMMA 报 2,019,462,981.414 cycle/s 平均 SM 时钟。二者互缺对方字段。34 个 action 都未采此次 scheduler 两键。[原报告解码](audit3b_reportcheck.log)
- 2025.4.0.0 collector 自身可查到 eligible 的单位 warp 和 issue-active 的单位 %。对两个 NVIDIA 原包验 SHA 并离线执行，2026.1.0.0 build 37166530 与 2026.1.1.0 build 37634170 的 484 条 GB110 字典完全相同；另抽两个 scheduler 基名得到的 88 个派生项也完全相同。静态字段、GPU2 合成跑分和真实矩阵输出验证来自不同对象，只有匹配同一次 action 的字节、耗时能配对。[原包查询](audit3b_query.log) · [来源分界](audit3b_source_checks.md)
- B 用真实 PyTorch CPU 张量执行固定版 FlashInfer 的 Python 函数体并捕获 CUDA runner 实参，核对四态 LSE、(24,3) 的 stride、FP4 起始行与 BF16 S 临时存储。固定 CuTe 原头在 host 上枚举 K=17/96/144/192，Moral 原 CSV 另取四组共 360 个 UMMA 样本，QuACK、FlashAttention 均回查公开调用条件。[技术底账及未执行部分](audit3b_source_checks.md)
- 本轮两位读者没有在 B300 上新增计时。SHFL 两个不同实测窗、冷 HBM 的物理计数、DSMEM 物理距离、只有 minor 的自测报告、未知 case 的尾块行为仍各有边界。涉及复杂问题的跨页数不会降到零。A 另渲染 275 个 Markdown 核对 1,897 个本地链接、812 个锚点引用；81 个外链未在无网隔离环境请求。链接和渲染计数只说明导航完整。[A 渲染及全树记录](audit3a_release_verify.log)

## 两份签收与发布物

A、B 独立签的是同一隔离树 `/tmp/gpu-wiki-followup-r3-final-z52vfr3e/gpu_wiki`。385 个文件相对路径及内容与正式树、归档逐项一致。按相对 POSIX 路径排序，带表头的 TSV 清单 SHA-256 为 `f4f40cfb580975de960c0520e746f7e12181bcdbeef8eb56f61b5352d5a07a3c`，GNU 风格清单为 `51813f72e726b6cbad45d06c852c28c18ace0ada24aefdfb32a02e124028c1b6`，分发归档为 `dd924f5d717558f82578b6f67e8567129e6c93db1f23f2095f0ec0eb36f050d3`。[分发清单](audit3_final_path_sha256.tsv) · [发布归档](audit3_final_wiki.tar.gz)

A 回执 SHA-256 为 `2760cb588724d10b0b91d36470f35232b7d8d09480933bddc9888d03447bf654`，B 回执为 `2cd60e65064a671883b45a27dd264f827250191d4a9c85ee1f4403f98d9c3a94`。本索引由 B 在两份回执到齐后整理，逐题判断归各署名读者。[A 的复签文件](audit3a_final.sha256) · [B 的复签文件](audit3b_final_evidence.sha256)
