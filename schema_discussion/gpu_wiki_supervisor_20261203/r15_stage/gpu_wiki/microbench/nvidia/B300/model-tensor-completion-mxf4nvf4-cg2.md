# CycleScope · tensor.completion · mxf4nvf4 / CTA group 2

先按模型分支选 kind、CTA group 和 A 的来源，再匹配列出的形状。pipe 表达管线准入间隔，completion 表达完成字段。源登记只到字段级时，同一曲线的每个点只作为发布模型值使用。零、占位符和未登记来源均按字段原级别保留。 [返回主题](instructions.md#model-tensor-completion) · [Wiki 入口](../../../README.md)

## 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-84ff40725480"></a>operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=smem | enabled = 1 | structural convention · [tensor.completion.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.completion.json) · blackwell.structural.tensor_completion_zero |
| <a id="v-f17a8005f39c"></a>operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=tmem | enabled = 1 | structural convention · [tensor.completion.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.completion.json) · blackwell.structural.tensor_completion_zero |

## 按 N 查发布模型

[tensor.completion.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.completion.json)

| 固定形状及操作 | N → cycles（cycles） | 来源与解释 |
| --- | --- | --- |
| <a id="n-2c2f9fb403a4"></a>A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0) | 16→31.498，32→33.106，48→40.147，64→44.423，80→48.531，96→53.27，112→55.419，128→60.268，144→60.401，160→59.054，176→58.244，192→59.129，208→60.586，224→57.632，240→58.591，256→60.923 | published model coordinate; attribution by field only ·  · tensor_pipe.b300.r2&#124;tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-2ff18b34d779"></a>A=smem，M=256，K=64，normal，(major, max_shift) ∈ (0,0) | 16→39.57，32→43.571，48→48.224，64→56.54，80→58.478，96→62.744，112→63.396，128→60.889，144→63.171，160→65.195，176→58.982，192→65.948，208→60.161，224→65.225，240→60.636，256→68.887 | published model coordinate; attribution by field only ·  · tensor_pipe.b300.r2&#124;tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-2d833e7f882a"></a>A=smem，M=256，K=96，normal，(major, max_shift) ∈ (0,0) | 16→37.329，32→41.469，48→46.996，64→48.208，80→57.409，96→62.206，112→65.393，128→71.844，144→76.713，176→80.567，192→87.601，208→82.562，224→76.952，240→82.201，256→85.87 | published model coordinate; attribution by field only ·  · tensor_pipe.b300.r2&#124;tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-b98044a3abec"></a>A=smem，M=256，K=128，sp，(major, max_shift) ∈ (0,0) | 16→0.0，32→0.0，48→0.0，64→0.0，80→0.0，96→0.0，112→0.0，128→0.0，144→0.0，160→0.0，176→0.0，192→0.0，208→0.0，224→0.0，240→0.0，256→0.0 | unmeasured completion / structural fallback ·  · tensor_pipe.b300.r2&#124;tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-9bab6ed5c152"></a>A=smem，M=256，K=96，normal，(major, max_shift) ∈ (0,0) | 160→0.0 | unmeasured completion / structural fallback ·  · tensor_pipe.b300.r2&#124;tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-7c9d0136141d"></a>A=tmem，M=128，K=64，normal，(major, max_shift) ∈ (0,0) | 16→31.047，32→32.05，48→32.811，64→37.396，80→38.909，96→36.854，112→37.806，128→36.009，144→35.22，160→34.427，176→35.342，192→36.193，208→37.167，224→37.023，240→34.762，256→35.742 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-6689713ea979"></a>A=tmem，M=256，K=64，normal，(major, max_shift) ∈ (0,0) | 16→32.047，32→30.05，48→31.396，64→28.854，80→28.009，96→26.427，112→28.194，128→28.993，144→29.749，160→29.785，176→33.582，192→33.158，208→33.143，224→33.018，240→33.21，256→33.787 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-16995f908023"></a>A=tmem，M=256，K=96，normal，(major, max_shift) ∈ (0,0) | 16→26.352，32→33.895，48→33.656，64→35.325，80→33.075，96→33.166，112→35.004，128→32.886，144→37.785，160→41.582，176→40.375，192→41.143，208→41.018，224→41.21，240→41.787，256→36.979 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-ff733fbc0c82"></a>A=tmem，M=256，K=128，sp，(major, max_shift) ∈ (0,0) | 16→0.0，32→0.0，48→0.0，64→0.0，80→0.0，96→0.0，112→0.0，128→0.0，144→0.0，160→0.0，176→0.0，192→0.0，208→0.0，224→0.0，240→0.0，256→0.0 | unmeasured completion / structural fallback ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
