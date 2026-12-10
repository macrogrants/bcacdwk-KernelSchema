# R3 独立读者 A · 终版目录检索与全树复签

终版指定的实际起点为 `/tmp/gpu-wiki-followup-r3-final-z52vfr3e/gpu_wiki/microbench/nvidia/b300/`。在同级 `start` 创建的只读无网 chroot 中读该 README、沿链接查具体段落。读者从零拟定的八题和作者提供的十一题已经冻结。终版重走同样的 19 个问题，并另做两道先写题面的相邻问题。原件复算在目录阅读之后进行。[八道原题](audit3a_initial_questions.md) · [冻结的逐题初答](audit3a_initial.md) · [初答 SHA](audit3a_initial.sha256) · [初测原件与六叶检查](audit3a_stage.md)

## 首选与答全

首选相关表示打开第一篇 E 正文后找到了问题的证据。首篇答全要求在这一个文件内就能选定单位、输入、时间窗和可用边界。需要到另一页才能辨明另一个量的题不计入首篇答全。全库搜索仅指查正文时跨全 Wiki 的内容搜索；复签时对 385 文件做哈希与渲染不计入寻路。

| 题组 | 初测相关 / 题数 | 初测首篇答全 | 终版同题复读相关 / 题数 | 终版同题首篇答全 |
| --- | ---: | ---: | ---: | ---: |
| 自拟，起点 B300 根 | 8/8 | 3/8 | 8/8 | 6/8 |
| 作者题，起点 B300 根 | 5/5 | 3/5 | 5/5 | 3/5 |
| **只给 B300 根目录** | **13/13** | **6/13** | **13/13** | **9/13** |
| B300 根加两个叶目录 | 15/15 | 6/15 | 15/15 | 9/15 |
| 其余四个指定目录 | 4/4 | 3/4 | 4/4 | 3/4 |
| **全部同题** | **19/19** | **9/19** | **19/19** | **12/19** |

初测 17/19 只经过起点索引，S3、S6 各经过第二层。两次无关正文折返分别在 S1、S2。S2 搜全 Wiki 一次，S8 另搜过 B300 子树一次。初答的关键数值或否定范围 19/19 与回源相容，按工程条件严格判 **18/19** 可独立使用，S1 未带回给定顺序读对应的 `moved/ms`。终版同题按原路线或新的直链，仍有 17/19 只经过一个索引，另外两题经过调度子目录；无关正文折返 0、全库或 B300 子树搜索 0。按相同证据要求，补读相关页后 **19/19** 能给出已有结果或明确的证据边界。复读者已经知道第一次的寻路结果，这两组变化报告的是对既有问题的修复效果。

| 原题 | 终版首选 E 页与必要补读 | 首篇答全 |
| --- | --- | --- |
| S1、S2 | B300 根“顺序或连续读 HBM / stride”分别直达 E20017 `global-ld-conditions`、`warp-sector-coverage`，有效字节、原报时长和几何/同条件硬件计数齐备 | 两题是 |
| S3 | scheduling→E20016 的 wave 与 grid-sched 工况，0.20168 顺序相关不提供下一 SM 的保证 | 是 |
| S4 | 根的流水入口→E20032，1 GiB 四级同步/ca/cg/TMA 与冷 `.cg` 复测同页。确定 32 KiB 单发等待的起止和 consumer 是否参与需 E20027 `bulk-tile-windows` | 否 |
| S5、S6 | 根→E20007 `fma-rn-f32`；scheduling→E20034 的具名 barrier 参与者。4.06 cyc/op 单依赖链，单 CTA 的到达/等待与两 warp 握手均有范围 | 两题是 |
| S7 | E20048 `matched-shapes` 给实机 GEMM，E20049 `ss-ts-peak` 给供数条件与模型上界 | 否 |
| S8 | 根“同卡另一 CTA 的 shared”→E20023 `local-and-remote`，同卡远端 CTA 与跨卡 DRAM 两个端点及物理距离缺项明示 | 是 |
| A01、A02 | E20020 `atomic-contention-curve`；E20107 `control-branch` 与同文 CTA release，另读 E20034 的 B2R 静态证据 | 是 / 否 |
| A03、A04 | memory→E20039 实测与 E20103 模型；E20043 驻留台阶与 E10001 每块默认/opt-in 额度 | 否 / 否 |
| A05、A06 | E20005 的矩阵和两流同时带宽在同一页；E20022 的 `tma-gather4-conditions` 给有用字节和原报速率、明确链接另一个 32 KiB 完成窗 | 两题是 |
| A07、A08 | Cute→E60021 SM90 Auto / TMA 条件；PPU001→E21601 旧卡 AIU 实例，加 E10021 的 M890 地址与能力 | 是 / 否 |
| A09、A10、A11 | H100 PCIe→E21403 图注及原表；B200→E21002 两种基线同页；B300/tensor→E20003 每发/成组，E20048 M64 整核 | 是 / 是 / 否 |

## 终版从目录取得的答案

- **连续读与跨距。** E20017 给 592×256、offset=0、每线程 16 B 的冷 DRAM→reg 顺序读。536870912 有效 B、0.08723 ms、原报 6154.52 GB/s，按印值算 6154.66。缺同次 launch 实际 DRAM 读写计数；结果不能当 D2D 拷贝。256 MiB buffer 上 v4 stride1/2 的有效量为 268435456/134217728 B，原报 4202.71/2898.62 GB/s，16/32 sectors/request。若 32 个 lane 各读一个 FP32、起点 32 B 对齐，逻辑载荷都是 128 B，stride1/2 地址覆盖 4/8 个 32 B sector；只把连续起点移 4 B 就变为 5。复跑索引链接到的地址枚举 `covered` 得相同结果。标量 stride2 精确条件的硬件请求计数仍缺。
- **同名 peer。** E20023 的 cluster_dim=2，单 GPU 内 32-bit 依赖链读自己/另一驻留 CTA 的 shared 为 38.01/201.01 cyc/load；两测格没有 SM 物理距离分档。NVLink 的 peer 在另一 GPU 的 global DRAM，目标为本 CTA 的 SMEM。单 CTA 128 线程、每 tile 64 KiB、一次在途，200 tiles，本地为 138.71 GB/s、472.5 ns/call，远端为 30.24 GB/s、2167.5 ns/call。E20005 的原格把这些端点和双向 CE 的每方向字节分开。
- **相同配置的两个窗口。** E20032 的 592 CTA × 64 tile/CTA × 8192 B，每次都是 310378496 B。四级 `.cg` 两条整核记录的 0.05021/0.05072 ms 各对应原报 6181.85/6119.45 GB/s、占用率 46.56%/47.25%；以已舍入 ms 重算各为 6181.61/6119.45。两格 LDGSTS 计数都是 303104，直接乘 512 B 只有整核载荷一半，缺统计域说明。E20027 另一个大 tile 的 32 KiB 同址/跨址为 616/1516 cyc，线程 0 从 expect_tx 前等到 parity 成功后，程序没有消费 warp。
- **mbarrier 的两个 56。** 从根的 E20036（在 scheduling 索引也可直达 `participants-and-bytes`）可查旧 `mbarrier_latency_cyc` = 56 只是弃用的混合别名；具名 count=1 的 arrive→观察相位翻转实验也恰为 56 cyc，作者以该次往返代理 commit-and-observe。487 cyc/stage 是 clock64 的纯 ping-pong 往返，无法把它们填给单条 commit 或单次 TMA。此为早先六叶扩查问题的复测，未加入 19 道盲题。
- **另一位作者的 SHFL 修订。** 根“SHFL.BFLY / shuffle 蝶形交换与五级归约树”→E20001 `dependency-variants`。单 warp 1×32、clock64 串行依赖、重复取最小，一步 SHFL 为 53 cyc、五级 SHFL 加法树为 161 cyc/整树（五 SHFL 加五 ADD），一条 REDUX.SUM 为 71 cyc。另次 2026-07-10 legacy bfly 链报告 26.0 cyc 并缺循环和计时边界。独立 `get f:warp_reduction/M030` 与 `get q:l2/gpu.gpc.tpc.sm.subpartition.shfl_sync%2Ebfly_dep_chain_latency_cycles` 各对应自己的来源；这道跨组核验首篇答全。

### 另拟相邻工程题

H1、H2 在同一读者已熟悉 B300 索引后、打开这两篇正文前另存题面。两题从 B300 根起点各 1 层、首篇相关和答全均 **2/2**，无折返或跨文件搜索。没有将此小样本计作独立盲测。[补充题原文](audit3a_final_holdout_questions.md)

| 题 | 首选及可用结论 | 核对原件 |
| --- | --- | --- |
| H1，复用数据的 persisting L2 收益 | E20018 `l2-policy-comparisons` 和同页工况。82,837,504 B ×8，开启/默认 10,480.45/11,492.44 GB/s，配对比 0.911943；另一个 64 MiB ×32、2,147,483,648 有效 B 的连续读为 18,693.28 GB/s。后一格不能作为前一格的开启/关闭分母。单独的 32 MB ×6 热窗口可分别计 197/85 与 197/133 的周期比。 | ATH `c:cache_control/2a3db2f5`、`/c68e5518`、`c:global_ld/027b0d8d` |
| H2，主机小消息 | E20024 `endpoint-startup` 与同页 `copy-engine-conditions`，1 stream、pinned 4096 B 的 H2D 为 10.080 µs / 0.41 GB/s，D2H 为 13.056 µs / 0.31 GB/s。需指定固定页/普通主机内存及方向。64 GB/s 是另一板链路理论参照；理想序列化时间是字节除以速率，且小消息仍有固定代价。 | ATH `c:copy_engine/b424b747`、`/e5b658ab` |

## 全树与发布包签名

- 在最终 chroot 内实际逐文件运行 `sha256sum`，并检查 `/home` 不存在、没有 git 命令、README 不可写。在宿主从最终目录另行枚举 385 个普通文件、按相对 POSIX 路径排序并逐文件 SHA，与 chroot、发布包内解出的 385 项逐项相同。
- 独立重建 `path\tsha256\n` 协议的清单 SHA256 为 `f4f40cfb580975de960c0520e746f7e12181bcdbeef8eb56f61b5352d5a07a3c`；GNU `hash  path` 协议为 `51813f72e726b6cbad45d06c852c28c18ace0ada24aefdfb32a02e124028c1b6`。发布包 SHA256 为 `dd924f5d717558f82578b6f67e8567129e6c93db1f23f2095f0ec0eb36f050d3`。[385 项独立清单](audit3a_release_tree.sha256)
- 用 `cmarkgfm` 实际渲染 275 个 Markdown。解析 HTML 后验证 1897 个本地链接、其中 812 个带锚点的目标全可达，1641 个表。另有 81 个外链仅按 href 登记；无网测试未在线请求。B300 根的 E20017 两个入口以及 E20023、E20032、E20027、E20001 的入口均已从渲染所得的 href 解析到相应 ID。[独立复签程序](audit3a_release_verify.py) · [复算、渲染与签名运行记录](audit3a_release_verify.log)
- 这个签名确认的是给定副本中的证据和可走通的目录。前一阶段已在本机实际编译 SM90 的正、负例与 SM103/103a 的 barrier SASS，并为 pointer_chase 跑 CPU 自检。设备入口返回 77；没有在本机复现 B300、PPU001 等设备的历史计时。未改正式 Wiki，未运行 Git。
