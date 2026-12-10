# R3B 读者验收回执

2026-12-04 UTC，B 已自行读取正式目录、无 Git 隔离树 /tmp/gpu-wiki-followup-r3-final-z52vfr3e/gpu_wiki 和最终 tar.gz 的每个成员。三者 385 个文件的相对路径和内容完全一致。按相对路径 UTF-8 排序，带 `path<TAB>sha256` 表头的逐文件清单 SHA-256 是 `f4f40cfb580975de960c0520e746f7e12181bcdbeef8eb56f61b5352d5a07a3c`。同序 GNU 风格清单 SHA-256 是 `51813f72e726b6cbad45d06c852c28c18ace0ada24aefdfb32a02e124028c1b6`。归档 SHA-256 是 `dd924f5d717558f82578b6f67e8567129e6c93db1f23f2095f0ec0eb36f050d3`。[B 自产清单](audit3b_final_tree.tsv) · [相对路径核对](audit3b_recheck.log) · [只读 chroot 与归档逐成员实读](audit3b_jail.log)

B300 目录收到的自拟题为 H1–H6 六题，另无该目录的 B 组作者题。余下自拟 H7–H10 四题，作者 B01–B08 八题。初读只在对应叶目录使用内部链接和同页查找。H9 扩大到同版本目录搜索，借相邻版本定位完整 issue 名。本轮 B 的全库检索依赖次数为 0。原题面 13:06:05Z、自答 13:07:33Z 冻结，SHA 分别为 `ffd65289ad3581f94c81c04fdffbd55abd7dbf34480534d6e95536ba47d5ca99`、`83a29f211174b76a1a002369d3ee08c4e0f73fed2b247d3ef58cd559e20370f7`。[自拟题面](audit3b_initial_questions.md) · [逐题初答与路径](audit3b_initial_blind.md)

|B 冷读题库|首篇相关|首篇能独立答全|还需其他正文/数据表|全库搜索|
|---|---:|---:|---:|---:|
|B300，6 自拟|6/6|6/6|0；H2 多过一级算术目录，5 题一跳、1 题两跳|0|
|编程和 NCU，4 自拟|4/4|2/4|2；H8 错落仅相关布局，H9 完整名分散；H10 还纠正了自拟的版本路径，未多读正文|0|
|其他叶目录，8 另给题|8/8|5/8|3；B01 要本组 TSV，B03 要 cascade 正文，B07 还要版本字典及真 GEMM session|0|

正式树定向回归查 7 个直达锚点（6 个问题，另含同一 SHFL 题在 arithmetic 叶的入口），均一跳，随后又在只读隔离 shell 重走每个问题的路线。三处初读导航障碍与三处实参/技术边界均已复查。分别是 B300 shuffle、CuTe M/N 尾块、NCU scheduler 命名，反向稀疏 kwargs、FP4 零 scale 转发、每 CTA 四个 warp 均跑 MMA。B300 同文还能区分另一次 26.0 cyc 的测窗与同批 53/161。不能将此复读计作新增盲题。没有新增 GPU 周期。[原件和复核边界](audit3b_source_checks.md)
