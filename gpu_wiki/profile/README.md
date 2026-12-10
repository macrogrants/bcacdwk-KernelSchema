# 按性能工具选择报告

[GPU Wiki](../README.md) › profile

本目录按**性能工具 → 架构与设备 → 采集端版本**组织，用于查实测计数、指标分母口径与可复用命令。

| 目录 | 覆盖的设备与问题 |
| --- | --- |
| [Nsight Compute（NCU）· E40001–E40019](nsight-compute/README.md) | 覆盖 SM103（B300 与原报告标为 L20D 的记录）、SM90（H100 PCIe）和 SM86（RTX A4500）。涵盖单 action 带宽与占用、多 launch 五窗中位、500 个活跃周期参考、指标分母校准、过滤与重放命令，以及六份 SDK 示教报告。 |

要直接运行本地复算脚本，或用 NCU Python Report Interface 读取自己的 `.ncu-rep`，见[性能报告样例](../examples/profiling/README.md)。
