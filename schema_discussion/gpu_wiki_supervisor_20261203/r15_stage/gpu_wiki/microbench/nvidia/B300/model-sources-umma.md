# CycleScope 的模型字段如何追到作者依据

先找要核的模型字段，再看作者如何为它取证。同一来源可以支撑多个模型字段，多个登记也可以共同支撑一条曲线。这里只记录字段级联系；原样本仅有私有位置时，本版模型的具体坐标仍属于发布配置。 [返回主题](instructions.md#timing-windows) · [Wiki 入口](../../../README.md)

## 模型结构约定

[固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json)

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID |
| --- | --- | --- |
| <a id="v-00bfff7cc85c"></a>tensor.completion：enabled | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | blackwell.structural.tensor_completion_zero |
| <a id="v-b67293c3aedf"></a>tensor.pipe：enabled | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | structural.umma.measured_domain.routing |
| <a id="v-9e75341ea02d"></a>tensor.completion：cycles | 这些字段供模拟器决定路由、开关或模型回退；不能把结构值解释为设备测得的周期。 | tensor_pipe.structural.completion_unmeasured_points |

## 登记为实测依据

[固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json)

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID |
| --- | --- | --- |
| <a id="v-2b958c2186b6"></a>tensor.pipe：cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 | mechtree.umma.full.umma-full1-f16-cg1，mechtree.umma.full.umma-full1-f8f6f4-cg1，mechtree.umma.full.umma-full1-f8f6f4-cg2，mechtree.umma.full.umma-full1-mxf8f6f4-cg1，mechtree.umma.full.umma-full1-mxf8f6f4-cg2，mechtree.umma.full.umma-full1-tf32-cg1，mechtree.umma.full.umma-full1b-f16-cg2，mechtree.umma.full.umma-full1b-mxf4-cg1，mechtree.umma.full.umma-full1b-mxf4-cg2，mechtree.umma.full.umma-full1b-mxf4nvf4-cg1，mechtree.umma.full.umma-full1b-mxf4nvf4-cg2，mechtree.umma.full.umma-full1b-tf32-cg2，mechtree.umma.full.umma-full2-f8f6f4-cg1，mechtree.umma.full.umma-full2-f8f6f4-cg2，mechtree.umma.full.umma-mxsp-mxf4-cg1，mechtree.umma.full.umma-mxsp-mxf4-cg2，mechtree.umma.full.umma-mxsp-mxf4nvf4-cg1，mechtree.umma.full.umma-mxsp-mxf4nvf4-cg2，mechtree.umma.full.umma-mxsp-mxf8f6f4-cg1-retry1，mechtree.umma.full.umma-mxsp-mxf8f6f4-cg2 |
| <a id="v-1b12938b9473"></a>tensor.completion：cycles；tensor.pipe：cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：runs run-{a,b}/&lt;kind&gt;_cg&lt;g&gt;/umma_factors.jsonl; SASS 作者的运行产物 | tensor_pipe_forms.b300.r2 |
| <a id="v-7064c18da41f"></a>tensor.completion：cycles；tensor.pipe：cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：run 作者的运行产物,run-b,checks.json,build/sass} | tensor_pipe_forms.b300.r3 |
| <a id="v-a83ea341bec8"></a>tensor.completion：cycles；tensor.pipe：cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：runs run-{a,b}/umma_factors_{f16,tf32}_cg{1,2}/umma_factors.jsonl; SASS 作者的运行产物 | tensor_pipe_forms.b300.r4，tensor_pipe_forms.b300.r5 |
| <a id="v-b1ceec16aa4b"></a>tensor.completion：cycles；tensor.pipe：cycles | 作者以实验来源标定这些模型字段；应用到一个测量问题时须再配对操作数和原窗口。 原登记限定：runs run-{a,b}/umma_factors_tf32_cg{1,2}/umma_factors.jsonl; SASS 作者的运行产物 | tensor_pipe_forms.b300.r6 |

## 作者列为实验性

| 实际使用这些来源的机制与量 | 证据能支持的判断 | 实见来源 ID | 出处 |
| --- | --- | --- | --- |
| <a id="v-cbb850be8ffa"></a>tensor.completion：cycles；tensor.pipe：cycles | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | tensor_pipe.b300.r2，tensor_pipe_forms.b300.r2.experimental | [固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json) |
| <a id="v-fe4239ed98aa"></a>tensor.pipe：operand_read_bytes_per_cycle | 作者保留实验性等级；度量或拟合尚受原协议门槛限制。 | tmem_pipeline.b300.operand_read | [固定版来源登记](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/sources.json) |
