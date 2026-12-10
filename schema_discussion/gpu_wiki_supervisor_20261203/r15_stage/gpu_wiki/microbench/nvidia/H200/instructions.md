# H200 · 指令与计时

按操作、输入或计时窗口选择结果。依赖链指令延迟、独立链发射率和全设备吞吐分别使用各自的分母。 [Wiki 入口](../../../README.md)


<a id="paper-s6-t5"></a>

### paper s6 t5



**Aaron Jarmusch 等论文的固定行**

[原文](https://arxiv.org/html/2512.02189v3#S6.T5)

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-f0a536f2e547"></a>S6.T5 · 2512.02189v3 · Hopper / H200 (paper comparison) | Instruction = wgmma；Tile Shape = m64n64k16；Scope = Warp-group；SI-LAT (cycles) = 32.0 cycles | Instruction=wgmma；Tile Shape=m64n64k16；Scope=Warp-group；FP16，TMEM 作累加（Blackwell）；作者 dependency-chain SI-LAT，非管线深度。原方法 S6.SS1.p4，固定 FP4/FP6 方法 S4.SS1.SSS4.p1。 | tr=2 |
| <a id="aaron-jarmus-8244e0a12c76"></a>S6.T5 · 2512.02189v3 · Hopper / H200 (paper comparison) | Instruction = wgmma；Tile Shape = m64n128k16；Scope = Warp-group；SI-LAT (cycles) = 64.0 cycles | Instruction=wgmma；Tile Shape=m64n128k16；Scope=Warp-group；FP16，TMEM 作累加（Blackwell）；作者 dependency-chain SI-LAT，非管线深度。原方法 S6.SS1.p4，固定 FP4/FP6 方法 S4.SS1.SSS4.p1。 | tr=3 |
| <a id="aaron-jarmus-9d00f5884426"></a>S6.T5 · 2512.02189v3 · Hopper / H200 (paper comparison) | Instruction = wgmma；Tile Shape = m64n256k16；Scope = Warp-group；SI-LAT (cycles) = 128.0 cycles | Instruction=wgmma；Tile Shape=m64n256k16；Scope=Warp-group；FP16，TMEM 作累加（Blackwell）；作者 dependency-chain SI-LAT，非管线深度。原方法 S6.SS1.p4，固定 FP4/FP6 方法 S4.SS1.SSS4.p1。 | tr=4 |



<a id="paper-s6-t7"></a>

### paper s6 t7



<details>
<summary>Aaron Jarmusch 等论文的固定行（9 组）</summary>

[原文](https://arxiv.org/html/2512.02189v3#S6.T7)

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-b848ff926e5a"></a>S6.T7 · 2512.02189v3 · B200 / H200 (per row) | H200 = 34.0 TFLOPS（表 VII 标题；INT8 需单核） | Precision=FP64 | tr=2 |
| <a id="aaron-jarmus-ced4e49d597b"></a>S6.T7 · 2512.02189v3 · B200 / H200 (per row) | H200 = 378.4 TFLOPS（表 VII 标题；INT8 需单核） | Precision=FP32 | tr=3 |
| <a id="aaron-jarmus-7411538a6190"></a>S6.T7 · 2512.02189v3 · B200 / H200 (per row) | H200 = 756.9 TFLOPS（表 VII 标题；INT8 需单核） | Precision=TF32 | tr=4 |
| <a id="aaron-jarmus-9fa6e1dc901f"></a>S6.T7 · 2512.02189v3 · B200 / H200 (per row) | H200 = 1513.5 TFLOPS（表 VII 标题；INT8 需单核） | Precision=BF16 | tr=5 |
| <a id="aaron-jarmus-15ffa8565175"></a>S6.T7 · 2512.02189v3 · B200 / H200 (per row) | H200 = 1515.2 TFLOPS（表 VII 标题；INT8 需单核） | Precision=FP16 | tr=6 |
| <a id="aaron-jarmus-abbc62aea290"></a>S6.T7 · 2512.02189v3 · B200 / H200 (per row) | H200 = 3026.9 TFLOPS（表 VII 标题；INT8 需单核） | Precision=FP8 | tr=7 |
| <a id="aaron-jarmus-7ef1b9fde1df"></a>S6.T7 · 2512.02189v3 · B200 / H200 (per row) | H200 = N/A TFLOPS（表 VII 标题；INT8 需单核） | Precision=FP6 | tr=8 |
| <a id="aaron-jarmus-c9e5b58aa5a3"></a>S6.T7 · 2512.02189v3 · B200 / H200 (per row) | H200 = N/A TFLOPS（表 VII 标题；INT8 需单核） | Precision=FP4 | tr=9 |
| <a id="aaron-jarmus-fff0a4ae7690"></a>S6.T7 · 2512.02189v3 · B200 / H200 (per row) | H200 = 3088.4 TFLOPS（表 VII 标题；INT8 需单核） | Precision=INT8 | tr=10 |

</details>
