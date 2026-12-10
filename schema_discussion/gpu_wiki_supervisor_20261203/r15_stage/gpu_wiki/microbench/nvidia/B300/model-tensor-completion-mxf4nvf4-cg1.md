# CycleScope · tensor.completion · mxf4nvf4 / CTA group 1

先按模型分支选 kind、CTA group 和 A 的来源，再匹配列出的形状。pipe 表达管线准入间隔，completion 表达完成字段。源登记只到字段级时，同一曲线的每个点只作为发布模型值使用。零、占位符和未登记来源均按字段原级别保留。 [返回主题](instructions.md#model-tensor-completion) · [Wiki 入口](../../../README.md)

## 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-e6c4f8646cbe"></a>operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=1，a_src=smem | enabled = 1 | structural convention · [tensor.completion.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.completion.json) · blackwell.structural.tensor_completion_zero |
| <a id="v-80fc8bd0ca30"></a>operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=1，a_src=tmem | enabled = 1 | structural convention · [tensor.completion.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.completion.json) · blackwell.structural.tensor_completion_zero |

## 按 N 查发布模型

[tensor.completion.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.completion.json)

| 固定形状及操作 | N → cycles（cycles） | 来源与解释 |
| --- | --- | --- |
| <a id="n-2a1801760054"></a>A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0) | 8→18.483，16→22.812，24→27.259，32→30.289，40→32.783，48→30.696，56→39.701，64→38.68，72→39.251，80→43.153，88→47.309，96→45.79，104→51.731，112→51.535，120→52.27，128→56.75，136→54.82，144→56.273，152→56.4，160→56.655，168→55.408，176→55.537，184→55.407，192→56.235，200→57.989，208→56.861，216→57.905，224→55.903，232→55.212，240→56.725，248→53.337，256→51.638 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-0fefc0f12b9e"></a>A=smem，M=128，K=96，normal，(major, max_shift) ∈ (0,0) | 8→16.103，16→24.511，24→28.098，32→30.649，40→28.487，48→33.15，56→32.911，64→34.905，72→36.942，80→36.709，88→37.922，96→40.714，104→38.555，112→38.745，120→41.636，128→42.316，136→45.94，144→46.665，152→48.81，160→50.456，168→49.239，176→51.271，184→52.821，192→53.768，200→53.661，208→51.658，216→58.179，224→53.523，232→52.226，240→59.734，248→62.605，256→63.723 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-55254b3bf3ef"></a>A=smem，M=128，K=128，sp，(major, max_shift) ∈ (0,0) | 8→0.0，16→0.0，24→0.0，32→0.0，40→0.0，48→0.0，56→0.0，64→0.0，72→0.0，80→0.0，88→0.0，96→0.0，104→0.0，112→0.0，120→0.0，128→0.0，136→0.0，144→0.0，152→0.0，160→0.0，168→0.0，176→0.0，184→0.0，192→0.0，200→0.0，208→0.0，216→0.0，224→0.0，232→0.0，240→0.0，248→0.0，256→0.0 | unmeasured completion / structural fallback ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-af9dac2314cf"></a>A=tmem，M=128，K=64，normal，(major, max_shift) ∈ (0,0) | 8→19.542，16→21.228，24→26.127，32→26.502，40→27.241，48→27.191，56→27.634，64→26.386，72→28.975，80→27.279，88→27.419，96→26.26，104→22.45，112→26.089，120→26.838，128→24.886，136→27.371，144→28.555，152→28.339，160→28.18，168→27.005，176→28.139，184→27.404，192→25.411，200→26.71，208→25.021，216→25.129，224→23.533，232→24.807，240→26.128，248→25.299，256→24.772 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-8d7aafb0a8b9"></a>A=tmem，M=128，K=96，normal，(major, max_shift) ∈ (0,0) | 8→14.215，16→20.928，24→26.752，32→30.309，40→33.655，48→33.897，56→34.78，64→33.109，72→34.393，80→31.679，88→30.477，96→29.148，104→32.86，112→31.261，120→28.692，128→31.366，136→36.535，144→36.13，152→35.005，160→36.136，168→35.404，176→33.411，184→34.71，192→33.024，200→33.129，208→31.855，216→32.807，224→33.623，232→33.299，240→32.771，248→32.588，256→34.873 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-2c001c162e34"></a>A=tmem，M=128，K=128，sp，(major, max_shift) ∈ (0,0) | 8→0.0，16→0.0，24→0.0，32→0.0，40→0.0，48→0.0，56→0.0，64→0.0，72→0.0，80→0.0，88→0.0，96→0.0，104→0.0，112→0.0，120→0.0，128→0.0，136→0.0，144→0.0，152→0.0，160→0.0，168→0.0，176→0.0，184→0.0，192→0.0，200→0.0，208→0.0，216→0.0，224→0.0，232→0.0，240→0.0，248→0.0，256→0.0 | unmeasured completion / structural fallback ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
