# RTX A4500 · Nsight Compute Target 2023.3.0.0

[SM86 的采集版本](../README.md) › 2023.3.0.0

六份报告均为 NVIDIA 随 NCU 安装包分发的示教样例，采集端为 Target `2023.3.0.0`，使用 `2025.4.1.0` 导入。

| 条目或数据表 | 能回答的问题 |
| --- | --- |
| [E40018 Sobel、转置和 double3 的三对 action](E40018-rtx-a4500-sobel-transpose-and-double3-actions.md) | 为什么同样是 4 个全局 load sectors/request，转置仍从 1.421 ms 降到 0.998 ms？ |
| [E40018 六次采集的时间、输入和原指标](E40018-sample-actions.tsv) | 按样例核对报告创建时间、Target build、原始请求/sector/wavefront、DRAM 字节及 duration（ns）。 |
