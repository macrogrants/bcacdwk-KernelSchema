# L20D · Nsight Compute 2025.4.1.0

[该平台的采集版本](../README.md) › 2025.4.1.0

本目录按**采集端**版本 2025.4.1.0 归档，原报告设备名为 NVIDIA L20D（CC 10.3），按算子和输入编号查原始 kernel 时长、五窗聚合与中位数。

<a id="captures"></a>

若你是用 2025.4.1 SDK 离线读取 B300 的 `2025.4.0.0` copy / UMMA 同号报告，请前往采集端目录的[完整文件名与 action](../2025.4.0.0/E40006-occupancy-and-counter-rollups.md#identities)。

## 每个 case 的五个 capture

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E40002 L20D 的多次 launch 怎样合成一个 capture？](E40002-l20d-capture-medians.md) | 20 个算子 × 10 个 case × 5 窗，共 1,000 窗、1,900 次 launch。正文用 MoE case 7 的 35 次 launch 复算 133.152 µs，并给单 launch 窗对照与自备 CSV 复算命令。 |
| [E40002 表 · 200 个工况的逐窗时长](E40002-l20d-capture-times.tsv) | 以 `operator` 和 `case` 查输入条件、各窗逐 launch 纳秒数、窗内总和与五窗中位 µs。 |
