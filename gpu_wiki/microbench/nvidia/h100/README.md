# H100（板型未注明） 微基准

[GPU Wiki](../../../README.md) › [microbench](../../README.md) › [nvidia](../README.md) › h100

本目录收录未注明 SXM/PCIe 或按 H100 80 GB HBM3 / SXM 分段记述的访存与归约测量；具名 GH100 PCIe 80 GB HBM2e 实验进[H100 PCIe](../h100-pcie/README.md)。

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E21101 H100 地址与 shared bank](E21101-warp-address-sectors-and-shared-memory-banks.md) | 两组 16 sectors 的读如何覆盖不同 half-line，列读怎样减少冲突？ | 16 B/lane、64 B half-line、标量 pitch32/33 |
| [E21102 H100 的 SHFL 与 shared](E21102-shuffle-shared-memory-and-mixed-reduction.md) | 一轮混合归约消耗多少交换，哪个资源限制持续服务？ | warp 内 SHFL、整数 REDUX、最慢 CTA 计时及混跑分母 |
| [E21103 H100 带宽、spill 与主机传输](E21103-bandwidth-accounting-spills-and-host-transfer.md) | 怎样分开算法字节、DRAM 实际读写和主机 PCIe 流量？ | 有效读加写、local spill、主机端点 |

## 可复现实例

E21101 按 lane 枚举 sector、half-line 和 bank：[源码](../../../examples/memory/warp_addresses.py) · [运行方法与输出](../../../examples/memory/README.md)。
