# R07A　B300 厂规、TMEM 图与 Nsight Compute 2026.1

本轮于 2026-12-04 直接取 NVIDIA 厂规 PDF、产品页、四版 PTX 原文与图、Nsight Compute 两套发行包以及官方版本手册。以下三篇可分别用于 R08 的 E10001/E20049、E20014/E60009/E80007、E40017/E40019，每篇独立给出读者可重算的条件。

| 原问题 | 已可离线回答 | 仍缺的实验或历史材料 |
| --- | --- | --- |
| G1 HGX 单 GPU 与八卡的 INT8 是哪一行 | 同 SHA 的 4169750 Oct25 第五页右下栏 **INT8 Tensor Core² 307 TOPS**，由脚注求 **153.5 dense**。八卡 **3 POPS** 确在另一份 HGX 官网表；均摊 **375/187.5 TOPS**。同 PDF 上半只列平台 FP4 与 FP8/FP6。 | 两个原厂载体均没有解释 307×8 与 3 POPS 的数差；无该卡原时钟/SM 数，无单机实测持续 warp IMMA。 |
| G2 .32x32b.x8 如何对齐行、寄存器、列 | 四个版本的 fragment、pack/unpack、Layout F 图均实取。普通 x8 每线程 8×b32 对八列；pack 每寄存器取相邻两列的 16 位分量。M64 非 .ws，逻辑行每 warp 16 个，物理可选每 32 lane 的上或下半，对齐 0/16。 | 一次标记探针仅实测低半有效、高半读零。全版本、全部初始化状态的零值不受规范保证；地址推导不提供历史 global sectors。 |
| G3 NCU 2026.1 的比率怎么读 | 两版真正的 ncu 在 GB110 字典列出全部六个 shared 与两种 tensor 百分比，并证实 TC 单列。shared 先定总/读/写的事件集合；Tensor active/elapsed 分别用活跃/总周期的持续峰。公开规则和 section 的 CC_103 过滤有所不同。 | 缺旧 ATH Session、producer/build、逐 action、各 pass、设备 UUID、原时钟和重复分散度；其不可反算项在正文列出。 |

[两套 INT8 分母与跨列读法](gap07_a_hgx.md) · [四版 fragment 与 Layout F](gap07_a_ptx.md) · [两版 Nsight Compute 与采集模板](gap07_a_ncu.md) · [逐源 URL、版号、章节、尺寸与 SHA](gap07_a_sources.tsv) · [23 个完整指标](gap07_a_metrics.tsv) · [8 次编译正负对照](gap07_a_builds.tsv) · [纯 Python 重算](gap07_a_recompute.py)

保留的下载只在 H3 的 gap07_a 子目录。两个版本各有两个 NVIDIA 规则源码文件，保留了允许源码再分发的原始 BSD 三条款与免责全文。厂商 PDF、网页、PTX 图、临时渲染、DEB、解包的二进制和原始查询 CSV 均仅供临时核读。可刊内容采用作者自己的算例、事实和定位，正式库无需 H3 或任何原图。R07A 未改正式 W 或 Git。
