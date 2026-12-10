# RTX-5080 · 访存工况

按数据源、目的层、工作集和并行度找工况。比较带宽时对齐逻辑载荷口径，比较指针链时对齐实际依赖访问数。 [Wiki 入口](../../../README.md)


<a id="paper-working-sets"></a>

### paper working sets



<details>
<summary>作者实验方法与正文观察（14 组）</summary>

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-76dcb1220615"></a>V-D Warp Scaling and Shared Memory Access | S5.SS4.p3 一 warp、ILP=1 的低精度 MMA，RTX 5080 为 1.21094 cycles，H100 PCIe 为 1.65625 cycles；作者称 completion。6 ILP、32 warp 的吞吐另计。 | RTX GeForce 5080 / H100 PCIe（逐卡见自述） · 1.21094 cycles；1.65625 cycles · 原文讨论/方法 | [原文](https://arxiv.org/html/2507.10789v2#S5.SS4.p3) |
| <a id="v-230712cecb34"></a>VI-A Memory Hierarchy Overview | S6.SS1.p4 作者用 128/256 KB、30/60 MB 量级标识三个工作集区间。 | RTX GeForce 5080 / H100 PCIe（逐卡见自述） · 128KB；256KB；30 MB；60MB · 原文讨论/方法 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS1.p4) |
| <a id="v-f0e6d914c731"></a>VI-A Memory Hierarchy Overview | S6.I1.i1.p1 两个 L1 区间端点的近似分段；见同页总段。 | RTX GeForce 5080 / H100 PCIe（逐卡见自述） · 128KB；256KB · 原文讨论/方法 | [原文](https://arxiv.org/html/2507.10789v2#S6.I1.i1.p1) |
| <a id="v-0365be481a37"></a>VI-A Memory Hierarchy Overview | S6.I1.i2.p1 两个 L2 区间端点的近似分段；见同页总段。 | RTX GeForce 5080 / H100 PCIe（逐卡见自述） · 30 MB；60MB · 原文讨论/方法 | [原文](https://arxiv.org/html/2507.10789v2#S6.I1.i2.p1) |
| <a id="v-afff490ad5bc"></a>VI-B Shared Memory and L1 Cache Behavior | S6.SS2.p2 两卡在 Fig.6 所示 L1 区域的 pointer chase 约 30–40 cycles。 | RTX GeForce 5080 / H100 PCIe（逐卡见自述） · 30-40 cycles · 原文讨论/方法 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS2.p2) |
| <a id="v-5d036f04b9f8"></a>VI-B Shared Memory and L1 Cache Behavior | S6.SS2.p3 H100 PCIe 与 RTX 5080 的合并 L1/SMEM 报 256、128 KB/SM。 | RTX GeForce 5080 / H100 PCIe（逐卡见自述） · 256 KB；128 KB · 原文讨论/方法 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS2.p3) |
| <a id="v-da8a3045de92"></a>VI-B Shared Memory and L1 Cache Behavior | S6.SS2.p4 动态申请 SMEM 约 227 KB/SM（GH100）和 99 KB/SM（GB203），文中静态默认均标 48 KB/SM。 | RTX GeForce 5080 / H100 PCIe（逐卡见自述） · 227 KB；99 KB；48 KB · 原文讨论/方法 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS2.p4) |
| <a id="v-1bebe4b6bbca"></a>VI-C L2 Cache | S6.SS3.p3 常规 L2 命中 RTX 5080 约 358 cycles、H100 PCIe 约 273；H100 PCIe 在 31–45 MB 报约 508 cycles。分区机理是作者解释。 | RTX GeForce 5080 / H100 PCIe（逐卡见自述） · 358 cycles；273 cycles；508 cycles；31 MB；45 MB；65 MB；50 MB · 原文讨论/方法 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS3.p3) |
| <a id="v-273dcef0a05d"></a>VI-D Global Memory | S6.SS4.p1 持续读 H100 PCIe/RTX 5080 为 15.8/8.2 TB/s，写为 2.2/1.6；Fig.6 的 H100 超 55 MB 约 658.7 cycles，RTX 5080 超 71 MB 约 876.7 cycles。流量层需回原图。 | RTX GeForce 5080 / H100 PCIe（逐卡见自述） · 15.8 TB/s；8.2 TB/s；2.2 TB/s；1.6 TB/s；71 MB；55 MB；876.7 cycles；658.7 cycles · 原文讨论/方法 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS4.p1) |
| <a id="v-c00f4b528538"></a>L1 pointer chase | 30–40 cycles | RTX GeForce 5080 / GB203 · Fig.6 的 L1 区段 · 依赖/完成时延 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS2.p2) |
| <a id="v-fa917700b6f7"></a>L2 pointer chase | 358 cycles | RTX GeForce 5080 / GB203 · 常规命中，约数 · 依赖/完成时延 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS3.p3) |
| <a id="v-7ab0af065382"></a>sustained read | 8.2 TB/s | RTX GeForce 5080 / GB203 · Fig.10；持续传输，流量层回原图 · 整次持续读/写 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS4.p1) |
| <a id="v-4cdf77ab325e"></a>sustained write | 1.6 TB/s | RTX GeForce 5080 / GB203 · Fig.10 · 整次持续读/写 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS4.p1) |
| <a id="v-f768c2950eee"></a>global pointer chase | 876.7 cycles | RTX GeForce 5080 / GB203 · Fig.6；超 71 MB · 依赖/完成时延 | [原文](https://arxiv.org/html/2507.10789v2#S6.SS4.p1) |

</details>
