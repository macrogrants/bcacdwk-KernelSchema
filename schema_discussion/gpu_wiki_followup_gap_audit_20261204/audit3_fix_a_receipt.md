# R3A　冷读后的正式修订

R3A 冷读时，只拿 B300 根的 13 题首篇全部相关，其中 6 题由首篇独立答全。S1 为查顺序读字节和时窗折返到屋顶线页；实际全 Wiki 搜索出现在 S2 标量跨距题，另一次 B300 子树搜索出现在 S8 的跨 CTA 距离题。修前题面和初答、R2 的包与逐件 SHA 均保留。[原冷读记录](audit3a_initial.md) · [修前整树 SHA](audit3a_pre_repair_tree.sha256) · [修前冻结包](audit2b_wiki.tar.gz)

| 从目录看到的线索 | 修后选择及首文独立提供的知识 |
| --- | --- |
| HBM 顺序 / 连续读，有效载荷 | 根与 memory 叶 → E20017#global-ld-conditions。512 MiB、v4、592×256、stride1、offset0。536870912 B / 0.08723 ms 按印值约 6154.66 GB/s，原报 6154.52。两者差在计时舍入，同窗实际 DRAM 读写分子未知。 |
| FP32 scalar、合并、stride2，向量步长 | 根与 memory 叶 → E20017#warp-sector-coverage，同页指向实测段。32 B 对齐、32 个活动 lane 各 4 B 的地址覆盖从 4 到 8 sectors，偏 4 B 时 stride1 为 5。这个标量 stride2 无相配硬件计数。256 MiB v4 缓冲的实测按每 16 B 向量为单位，stride1/2 的 moved 为 268435456/134217728 B，计时 0.06387/0.04630 ms，原报 4202.71/2898.62 GB/s、16/32 sectors/request。含部分 L2 的 2334→1583 是另一套试验。v8 的 8 sectors/request 带 sector-group 标签，未有同窗 NCU 计数。 |
| cp.async.cg、同配置竟有两个结果 | 根及 memory 叶 → E20032#moved-bytes-and-time，或从 E20004 的同尺寸比较表点击两次原观测。两次均为 310378496 B、4 stages、8 KiB、592×256，各报 0.05072 / 0.05021 ms 和 6119.45 / 6181.85 GB/s，后一格的印出毫秒重算为 6181.61。两格同报 303104 LDGSTS/bypass，其归一化域不足以还原整核字节。比较 Moral 固定 64 KiB/SM 的 LDGSTS/TMA 与另一个 1 GiB 的四路 best-of-N 各有自己的入口。 |
| 同 cluster 的 peer shared、物理距离；GPU4↔6 的 peer DRAM | 根与 memory 叶 → E20023#local-and-remote。cluster_dim=2 的 32-bit 依赖返回为 38.01/201.01 cyc/load，未有配对的 SM 间物理距离档。原三段易混的跨卡读合成一段，明确两种源是本地/另一 GPU 的 DRAM、目的为本 CTA 的 SMEM。64 KiB TMA 在途 1、200 tiles，本地 138.71 GB/s、远程 30.24 GB/s。E20005#nvlink-p2p-conditions 与 E20023 双向分流。 |
| mbarrier、56、等一次阶段翻转或 ping-pong | scheduling 叶 → E20036#participants-and-bytes。通用 56 是旧构建中 arrive/test_wait/往返的混合别名，架构条目标弃用。另有独立**具名** 56 cyc 实验，init(count=1) 后 arrive→try_wait.parity 观察相位翻转，登记的 commit latency 只是同次往返的代理。原两条空窗“实测”合并到同一行。clock64 记录的 ping-pong 约 487 cyc/stage。 |

逐题回看其余分叉。S3 的满波、S5 的 FFMA、S6 的具名屏障和 A01 的 atomic 已能回答单一测题。S4 同时问固定在途的两路、同步/异步四路和单次完成，现在根可按所问的窗选段。S7 问整核与理论上限，E20048#matched-shapes 加到 BF16 SS/TS 分母的单次后跳。A02、A03、A04、A08、A11 各跨测量与模型、不同指令/设备或规格与实测，已存在适用条件明确的直达或二跳。A05、A10 各需同一正文两段。A06、A07、A09 的首文及其证据范围已有清楚结果。

取证经允许的 search/get 复核了 17 条记录，并用原有 warp 地址覆盖函数实算 6 个配置。A 涉及 10 页，其中 B300 根与 B 共享，A 的 SHA 分区只覆 HBM、peer 和 TMA 查询行。检查 220 个本地链接、113 个命名锚。12 条可见标签→答案段的回归在无网、没有外库资料的 chroot 内只读起始 README 和首选正文，均通过。它们是已知链接的回归，修前独立读者评分保留原样。未进行新增 GPU 实测或写 Git。[前后实体或分区 SHA](audit3_fix_a_changed.tsv) · [查询源与 SHA](audit3_fix_a_sources.tsv) · [12 条路径](audit3_fix_a_routes.tsv) · [复核输出](audit3_fix_a_verify.log)

收件时 385 个实体已逐个与共同冻结版核同。最终清单 SHA-256 为 f4f40cfb580975de960c0520e746f7e12181bcdbeef8eb56f61b5352d5a07a3c，压缩包为 dd924f5d717558f82578b6f67e8567129e6c93db1f23f2095f0ec0eb36f050d3。[最终冻结说明](audit3_final_freeze.json)
