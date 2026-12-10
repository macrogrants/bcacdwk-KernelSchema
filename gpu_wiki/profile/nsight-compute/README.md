# Nsight Compute（NCU）报告：按架构与设备选择

[性能工具](../README.md) › nsight-compute

按报告 Session 中的设备名、CC 和**采集端** NCU 版本选择目录（后续离线导入使用的版本不影响归类）。

| 目录 | 收录的采集版本与核心内容 |
| --- | --- |
| [NVIDIA SM103 · B300 / L20D](nvidia-sm103/README.md) | B300 的 `2025.4.0.0`（单 action 带宽、占用、过滤重放与 PC 映射）、`2026.1.1.0`（500 个活跃周期参考）、`2026.1`（GB110 词典、指标分母校准与自测）；以及原报告设备名为 L20D 的 `2025.4.1.0`（20 算子五窗时长）。 |
| [NVIDIA SM90 · H100 PCIe](nvidia-sm90/README.md) | `2025.1.1.0` 采集（`2025.4.1.0` 导入）的一次 attention 报告：含单次 duration、理论驻留、waves 与 SDK/raw 导出差集，明确记录 DRAM 字节与实得占用的缺项。 |
| [NVIDIA SM86 · RTX A4500](nvidia-sm86/README.md) | `2023.3.0.0` 采集（`2025.4.1.0` 导入）的六份 SDK 示教报告：Sobel、转置与 double3 三组对照，按请求、sector 和 wavefront 复算访存差异。 |

需要运行本地复算脚本、处理自备 CSV 或读取自己的 `.ncu-rep` 时，见[性能报告样例](../../examples/profiling/README.md)。
