# H100-PCIe · 指令与计时

按操作、输入或计时窗口选择结果。依赖链指令延迟、独立链发射率和全设备吞吐分别使用各自的分母。 [Wiki 入口](../../../README.md)


<a id="paper-method"></a>

### paper method



**作者实验方法与正文观察**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-e78dc15ca09b"></a>MMA completion | 1.65625 cycles | H100 PCIe / GH100 · ILP=1，1 warp · 依赖/完成时延 | [原文](https://arxiv.org/html/2507.10789v2#S5.SS4.p3) |



<a id="paper-s4-t3"></a>

### paper s4 t3



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-939e5bce6939"></a>S4.T3 · 2507.10789v2 · H100 PCIe / GH100 | GPUs = GH100；Pure INT32 = 4/16.69 cycles；Pure FP32 = 4/7.86 cycles；Mixed 1 = 31.62/16 cycles；Mixed 2 = 43.54/20 cycles；Pure FP64 = 8.04/13 cycles | GPUs=GH100；原表用 true/completion 成对报告，见 Fig.1 与 S4.SS1；GB203 名称来自同文表 I。 | [原文](https://arxiv.org/html/2507.10789v2#S4.T3)  tr=3 |



<a id="paper-s5-t6"></a>

### paper s5 t6



**Aaron Jarmusch 等论文的固定行**

[原文](https://arxiv.org/html/2507.10789v2#S5.T6)

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-0984f633ffc4"></a>S5.T6 · 2507.10789v2 · H100 PCIe / GH100 | Hopper = n/a | §V.C 的功耗。Data Formats=FP4 e2m1 | tr=2 |
| <a id="aaron-jarmus-41af302bd9c2"></a>S5.T6 · 2507.10789v2 · H100 PCIe / GH100 | Hopper = n/a | §V.C 的功耗。Data Formats=FP6 e2m3 | tr=3 |
| <a id="aaron-jarmus-90b241935b8f"></a>S5.T6 · 2507.10789v2 · H100 PCIe / GH100 | Hopper = n/a | §V.C 的功耗。Data Formats=FP6 e3m2 | tr=4 |
| <a id="aaron-jarmus-10ff0bd4a53a"></a>S5.T6 · 2507.10789v2 · H100 PCIe / GH100 | Hopper = 55.823 W | §V.C 的功耗。Data Formats=FP8 e4m3 | tr=5 |
| <a id="aaron-jarmus-c5bf82d5deaf"></a>S5.T6 · 2507.10789v2 · H100 PCIe / GH100 | Hopper = 55.786 W | §V.C 的功耗。Data Formats=FP8 e5m2 | tr=6 |
