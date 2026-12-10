# RTX-5080 · 指令与计时

按操作、输入或计时窗口选择结果。依赖链指令延迟、独立链发射率和全设备吞吐分别使用各自的分母。 [Wiki 入口](../../../README.md)


<a id="paper-method"></a>

### paper method



**作者实验方法与正文观察**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-d38f44fe4b72"></a>IV-C FP64 Execution Units | S4.SS3.p3 仅执行两条相依 FP64 指令时，RTX 5080 的片段为 37.5 cycles；1024 条链另见表 III。 | RTX GeForce 5080 / H100 PCIe（逐卡见自述） · 37.5 cycles · 原文讨论/方法 | [原文](https://arxiv.org/html/2507.10789v2#S4.SS3.p3) |
| <a id="v-8cd8ae8a0977"></a>VII-A Dense GEMM | S7.SS1.p3 GEMM 的 32 MB workspace 和每形状 100 次均值，功耗用 nvidia-smi。 | RTX GeForce 5080 / H100 PCIe（逐卡见自述） · 原文讨论/方法 | [原文](https://arxiv.org/html/2507.10789v2#S7.SS1.p3) |
| <a id="v-47d501c1be5a"></a>FP64 dependent instructions ×2 | 37.5 cycles | RTX GeForce 5080 / GB203 · 两条相依指令；与 1024 条链分开 · 依赖/完成时延 | [原文](https://arxiv.org/html/2507.10789v2#S4.SS3.p3) |
| <a id="v-e220ac2e69d3"></a>MMA completion | 1.21094 cycles | RTX GeForce 5080 / GB203 · ILP=1，1 warp · 依赖/完成时延 | [原文](https://arxiv.org/html/2507.10789v2#S5.SS4.p3) |



<a id="paper-s4-t3"></a>

### paper s4 t3



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-492baab588e8"></a>S4.T3 · 2507.10789v2 · RTX GeForce 5080 / GB203 | GPUs = GB203；Pure INT32 = 4/16.97 cycles；Pure FP32 = 4/7.97 cycles；Mixed 1 = 15.96/14 cycles；Mixed 2 = 26.28/18 cycles；Pure FP64 = 63.57/11 cycles | GPUs=GB203；原表用 true/completion 成对报告，见 Fig.1 与 S4.SS1；GB203 名称来自同文表 I。 | [原文](https://arxiv.org/html/2507.10789v2#S4.T3)  tr=2 |



<a id="paper-s5-t5"></a>

### paper s5 t5



**Aaron Jarmusch 等论文的固定行**

[原文](https://arxiv.org/html/2507.10789v2#S5.T5)

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-dbdfb340dc46"></a>S5.T5 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Format = e2m1；D-Types = FP4；PTX Instruction = .m16n8k32.row.col.f32.e2m1.e2m1.f32 | Format=e2m1 | tr=2 |
| <a id="aaron-jarmus-57225db3cb60"></a>S5.T5 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Format = e3m2；D-Types = FP6；PTX Instruction = .m16n8k32.row.col.f32.e3m2.e3m2.f32 | Format=e3m2 | tr=3 |
| <a id="aaron-jarmus-7f9d4ca4d868"></a>S5.T5 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Format = e2m3；D-Types = FP6；PTX Instruction = .m16n8k32.row.col.f32.e2m3.e2m3.f32 | Format=e2m3 | tr=4 |
| <a id="aaron-jarmus-3e6566950b9f"></a>S5.T5 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Format = e4m3；D-Types = FP8；PTX Instruction = .m16n8k32.row.col.f32.e4m3.e4m3.f32 | Format=e4m3 | tr=5 |
| <a id="aaron-jarmus-6b38457a6a89"></a>S5.T5 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Format = e5m2；D-Types = FP8；PTX Instruction = .m16n8k32.row.col.f32.e5m2.e5m2.f32 | Format=e5m2 | tr=6 |



<a id="paper-s5-t6"></a>

### paper s5 t6


论文给出的五种输入分别消耗多少瓦，原作者用哪一段解释了该表？

<a id="reading-paper-watts"></a>

Jarmusch 等表 VI 的两列为功耗，单位 W。§V.C 的结果段直接把 FP4 的 16.753 释为约 16.75 W，又说明 FP6、FP8 的约 39/46 W 与 GH100 的约 55 W。GB203 的五格为 16.753、39.383、46.723、46.661、46.806 W。GH100 的两个 FP8 格为 55.823、55.786 W。 原表的输入格式与功耗列分别列于表 VI，§V.C 将 FP4、FP6、FP8 的该项数值解释为 W。


**Aaron Jarmusch 等论文的固定行**

[原文](https://arxiv.org/html/2507.10789v2#S5.T6)

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-0914afab4dab"></a>S5.T6 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Data Formats = FP4 e2m1；Blackwell = 16.753 W | §V.C 的功耗。Data Formats=FP4 e2m1 | tr=2 |
| <a id="aaron-jarmus-1d3034b4c4d9"></a>S5.T6 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Data Formats = FP6 e2m3；Blackwell = 39.383 W | §V.C 的功耗。Data Formats=FP6 e2m3 | tr=3 |
| <a id="aaron-jarmus-c0a180d0d896"></a>S5.T6 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Data Formats = FP6 e3m2；Blackwell = 46.723 W | §V.C 的功耗。Data Formats=FP6 e3m2 | tr=4 |
| <a id="aaron-jarmus-04384565712f"></a>S5.T6 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Data Formats = FP8 e4m3；Blackwell = 46.661 W | §V.C 的功耗。Data Formats=FP8 e4m3 | tr=5 |
| <a id="aaron-jarmus-f8e7144a7f58"></a>S5.T6 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Data Formats = FP8 e5m2；Blackwell = 46.806 W | §V.C 的功耗。Data Formats=FP8 e5m2 | tr=6 |
