# H100-PCIe · 访存工况

按数据源、目的层、工作集和并行度找工况。比较带宽时对齐逻辑载荷口径，比较指针链时对齐实际依赖访问数。 [Wiki 入口](../../../README.md)


<a id="paper-working-sets"></a>

### paper working sets



**作者实验方法与正文观察**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-d34a4e81c27e"></a>L1 pointer chase | 30–40 cycles | H100 PCIe / GH100 · Fig.6 的 L1 区段 · 依赖/完成时延 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS2.p2) |
| <a id="v-2aaf4cdcafd4"></a>L2 pointer chase | 273 cycles | H100 PCIe / GH100 · 常规命中，约数 · 依赖/完成时延 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS3.p3) |
| <a id="v-6ad0bad3bfd1"></a>L2 pointer chase | 508 cycles | H100 PCIe / GH100 · 31–45 MB，约数 · 依赖/完成时延 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS3.p3) |
| <a id="v-a1d610363b31"></a>sustained read | 15.8 TB/s | H100 PCIe / GH100 · Fig.10；持续传输，流量层回原图 · 整次持续读/写 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS4.p1) |
| <a id="v-f7852a3c3a4e"></a>sustained write | 2.2 TB/s | H100 PCIe / GH100 · Fig.10 · 整次持续读/写 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS4.p1) |
| <a id="v-4651d7e7b45c"></a>global pointer chase | 658.7 cycles | H100 PCIe / GH100 · Fig.6；超 55 MB · 依赖/完成时延 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS4.p1) |
