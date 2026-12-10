# R09 作者修订与最终冻结

R08 的 381 文件封卷保留。两岗在读者回源后改了 30 个已有文件，新增一张 48 行的 KDA decode 对照表及发布该表的 cuLA 原许可文件。统一只读副本在 `/var/tmp/gpu-wiki-gap09-release.XDFTqCVe/gpu_wiki`。向上无 Git，父目录中没有相邻源仓。压缩包的 383 个实际文件逐件与正式 Wiki 及该副本核 SHA。[冻结清单](gap09_final_sha256.tsv) · [可独立解包的 Wiki](gap09_frozen_wiki.tar.gz) · [相对 R08 的 32 个文件改动](gap09_final_delta.tsv)

| 冻结项 | 结果 |
| --- | --- |
| SHA256 清单 | `be469cc0df1dbaba51299edbc7b4ae606dc77cbcfeb81ed1824f0a036486b6ad` |
| 压缩包 | 1,202,604 B，`45e76f7463cfe7be6f8e0154e863bc05f502978b71cc4e5e2a8c0c28eb6f609a` |
| 正文 | 221 个唯一 E：30 硬件、94 微测、19 profile、78 编程 |
| 其余文件 | 54 个目录 README、83 张同号 TSV、21 个示例源/输入/摘录，4 个许可文件 |
| 离线导航 | 1,742 处本地链接，646 处带锚；382 个直属实体逐目录核对，根 README 可达 383/383 文件。无需访问私有路径或嵌入的原图。 |
| 正常入口 | 35 个样例回执，含 11 个 Python 程序、3 个 CUDA 源和 4 个 PTX 源；不执行 GPU kernel。另有修订专用的原报告导入与 CPU 对照。 |

最终件替代预检用的 `sqk8lpEH` 副本。外部引用检查指出 TileLang 的固定 248 行脚本曾被链接至第 251 行。已在 E21701 改到源代码第 238–247 行，覆盖 FLOP 与 TFLOP/s 算式，并为两位读者另发最终路径、清单与包 SHA。最终核 35 个文档中的 50 个不同公开 URL（含 fragment）；一份 GitHub commit 网页读取超时，改用同一项目的提交 API 对完整 SHA 验证。R09A 作者的固定源检查也已在最终副本重新运行。独立读者各自的裁决以其自己的复答为准。[预检的旧指纹](gap09_provisional_sha256.tsv) · [超界行号回执](gap09_fix_b_citation_failure.tsv) · [最终公开引用定位](gap09_final_citations.tsv) · [结构验收](gap09_final_checks.json) · [冻结样例](gap09_final_examples.tsv)

## 五个被旧摘要漏掉或误述的问题

| 项 | 固定原物、实际核验 | 正式读者入口与保留边界 |
| --- | --- | --- |
| H100 理论驻留 | 重新导入 H100 PCIe 单 action 的原二进制，确认 NCU Target 2025.1.1.0 build 35528883，raw/SDK 的身份与 1,303 个 SDK 名字。各资源上限 1/1/6/5/32 CTA/SM；12/64=18.75%，4096/114=35.92982456 waves，197,752 B 与 allocated 197,760 B 分列。 | [E40008 资源和理论波数](../../gpu_wiki/profile/nsight-compute/nvidia-sm90/2025.1.1.0/E40008-h100-pcie-traffic-and-stall-metrics.md#h100-launch-residency)。该 action 仍缺 achieved active warps。 |
| GB110 同窗 requests | 对两个固定、核 SHA 的官方 deb 再运行 collector；从修订后的正常 shell 模板展开实际字段，逐一核 shared_ld、shared_st、ldsm 三项 .sum 在两版可查询，模板可同时报方向冲突和每请求 wavefront。 | [E40017 同次采集模板](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1/E40017-calibration-denominators-and-metric-scope.md#one-action-collection)。模板可离线核参数，未假设已经取得旧 ATH 原 Session。 |
| 573.36 的分母 | 两版 GB110 词典的 3 个 ratio、3 个 cumulative warp 计数及发射周期字段，两个 `WarpStateStatistics.section` 的 All Cycles 和 Cycles per Instruction。每发行版的以上字段连同 3 个 requests 及 inst_issued 查询 CSV 相同，SHA 为 `17f9cfc8e9c1f4b3c1cd1d5b83a6bac28b5d13e6122bd9a8d32dcdb91fa82530`。 | [E40019 整窗累计与每拍数量](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1/E40019-workload-preconditions-and-profiler-windows.md#shared-stride-reference)。32 周期各 8 个等待 warp、仅 2 个发射周期，归一值为 128；不能反求银行冲突比。外部采集的 build 继续缺。 |
| NMS 的集合、编号及时间 | 固定 GPL-3.0 项目 a7d8838d，逐格复核 8 个均值/keep 和打印索引。取该版实际 C++ 设备函数体、输出归集循环，在宿主按固定顺序逐 idx 执行；CPU torchvision 0.25.0 对相同两框的两种评分顺序分别给 [1]、[0]，原索引归集返回排序位置均 [0]，另有等分不重叠的对照。 | [E50028 末三个索引与墙钟](../../gpu_wiki/programming/cuda-cpp/E50028-matrix-and-index-timings.md#nms-output-indices)。只转述事实与自设输入；CPU 对照不重演 GPU 并发或旧随机输入，原记录不足以断定哪个缺陷造成哪一组差异。 |
| KDA decode 的 FLA 基线 | 固定 Apache-2.0 版本 6cacc37f，两份作者报告各 24 行。48 行三列原毫秒和两列原比值共 240 个数逐格比对。核三种包装函数、每轮在 start 前重置 state，正常 30 次热身/200 样本、中间 100 个的平均。按原构建分别标设备、CUDA、torch 和 Python。 | [E50010 内联对照及 48 行附表](../../gpu_wiki/programming/cuda-cpp/E50010-attention-timing-windows.md#kda-decode-fla-layouts)。同一 H20-3e H8 N32，布局可使 FLA/cuLA 从 0.90× 到 1.14×。这是恢复旧表的参照，没有新设备运行。 |

[B 岗文件](gap09_fix_b_files.tsv) · [固定物件、行与 SHA](gap09_fix_b_sources.tsv) · [NCU 原报告与工况复验](gap09_fix_b_checks.json) · [各 stall 的计数族及分母](gap09_fix_b_gb110.tsv) · [NMS 同代码 CPU 结果](gap09_fix_b_nms_cpu.json) · [核验脚本](gap09_fix_b_verify.py) · [重取两只官方包](gap09_fix_b_collect_ncu.py) · [NMS 宿主复验脚本](gap09_fix_b_nms_cpu.py)

## 对 R06 统计的更正

按“旧台账名＋原物理行号”回联 R06A，再区分文件位置与内容 OID。R06B 的 **629 个区间坐标 → 119 个实际 (mount, parent_lock, path) 文件位置 → 118 个不同固定 blob**。R08 把 119 称为不同 blob，此处更正。R06B 的处置为 43 个新增/校正、51 个实核已有答案、415 个来源角色、112 个非目标、8 个缺件，仍合计 629。R06A 全集的另一分母为 **661 个坐标 → 147 个实际文件位置 → 146 个不同 blob**。旧投影标签的 144 个不同组合并非这两组的实际文件位置。历史 R06 与 R08 冻结记录保留原字节。[逐行回联与集合复算](gap09_fix_b_verify.py) · [独立读者的回联](gap09_a_history_join.json)

此次纠正未改变 H1 的 742 个分片、187,661 个物理位置或 H2 的 6,219 个可见项（4,941 个具名，1,278 个尚未具名）。118 个不同 blob 也不代表已逐段解释所有版本或工况。来源需保留未经实测、报告缺字段及公开许可的边界。R03 仍为 103 个候选、116 条对应边连接 95 个已分单候选与 58 单；其余 8 个保留原处置，R05 的 3 个补写单列。[按 R09 SHA 的输入去向](gap09_final_candidates.tsv) · [逐工单与补写落点](gap09_final_orders.tsv)
