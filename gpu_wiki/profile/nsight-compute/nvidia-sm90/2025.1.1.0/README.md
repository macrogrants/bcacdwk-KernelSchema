# H100 PCIe · Nsight Compute 2025.1.1.0

[该平台的采集版本](../README.md) › 2025.1.1.0

采集卡为 H100 PCIe（CC 9.0），采集端为 `2025.1.1.0`，后续导入使用 `2025.4.1.0`。用于核对同一 launch 的已有计数、时长与缺项。

<a id="action"></a>

## attention 单次启动

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E40008 H100 PCIe 的 attention 报告能算出哪些量？](E40008-h100-pcie-traffic-and-stall-metrics.md) | [同一 action 的 18.75% 理论驻留和 35.9298 waves](E40008-h100-pcie-traffic-and-stall-metrics.md#h100-launch-residency)、单次 duration、SDK 独有 8 个 breakdown 字段与 tensor elapsed；明确缺 DRAM 总/读/写字节和 achieved active warps。 |

同页另附跨卡口径对照：[SM120 V2-TMA 的总体与 global-load 命中计数](E40008-h100-pcie-traffic-and-stall-metrics.md#sm120-tma-sectors)。
