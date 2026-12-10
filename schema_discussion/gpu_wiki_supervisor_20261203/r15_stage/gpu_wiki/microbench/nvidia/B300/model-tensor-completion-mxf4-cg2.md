# CycleScope · tensor.completion · mxf4 / CTA group 2

先按模型分支选 kind、CTA group 和 A 的来源，再匹配列出的形状。pipe 表达管线准入间隔，completion 表达完成字段。源登记只到字段级时，同一曲线的每个点只作为发布模型值使用。零、占位符和未登记来源均按字段原级别保留。 [返回主题](instructions.md#model-tensor-completion) · [Wiki 入口](../../../README.md)

## 模型参数

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-0e3c8c9533c6"></a>operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=smem | enabled = 1 | structural convention · [tensor.completion.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.completion.json) · blackwell.structural.tensor_completion_zero |
| <a id="v-778d3591d868"></a>operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=tmem | enabled = 1 | structural convention · [tensor.completion.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.completion.json) · blackwell.structural.tensor_completion_zero |

## 按 N 查发布模型

[tensor.completion.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.completion.json)

| 固定形状及操作 | N → cycles（cycles） | 来源与解释 |
| --- | --- | --- |
| <a id="n-a96a7931d662"></a>A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0) | 16→31.498，32→33.784，48→40.147，64→44.423，80→48.531，96→53.27，112→55.419，128→60.268，144→60.401，160→59.054，176→58.244，192→59.129，208→60.586，224→57.63，240→58.591，256→60.923 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-f173a855e342"></a>A=smem，M=256，K=64，normal，(major, max_shift) ∈ (0,0) | 16→39.57，32→43.572，48→48.224，64→56.165，80→58.478，96→62.744，112→63.396，128→60.889，144→63.171，160→65.802，176→58.982，192→65.948，208→60.161，224→64.979，240→60.636，256→68.887 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-24a2e073826c"></a>A=smem，M=256，K=96，normal，(major, max_shift) ∈ (0,0) | 16→41.329，32→43.469，48→48.996，64→50.208，80→59.409，96→64.206，112→66.841，128→73.844，144→78.713，160→80.626，176→80.56，192→87.601，208→82.562，224→76.952，240→82.366，256→85.998 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-372eb6094ea6"></a>A=smem，M=256，K=128，sp，(major, max_shift) ∈ (0,0) | 16→0.0，32→0.0，48→0.0，64→0.0，80→0.0，96→0.0，112→0.0，128→0.0，144→0.0，160→0.0，176→0.0，192→0.0，208→0.0，224→0.0，240→0.0，256→0.0 | unmeasured completion / structural fallback ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-c6826c4d46ec"></a>A=tmem，M=128，K=64，normal，(major, max_shift) ∈ (0,0) | 16→31.047，32→32.05，48→32.811，64→37.396，80→38.909，96→36.854，112→37.806，128→36.009，144→35.22，160→34.427，176→35.342，192→36.194，208→37.167，224→37.023，240→34.763，256→35.536 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-ac8db0f8f49a"></a>A=tmem，M=256，K=64，normal，(major, max_shift) ∈ (0,0) | 16→32.047，32→30.05，48→31.396，64→28.854，80→28.009，96→26.427，112→28.194，128→29.126，144→29.749，160→29.785，176→33.582，192→33.158，208→33.143，224→33.018，240→33.21，256→33.787 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-c157a34991a6"></a>A=tmem，M=256，K=96，normal，(major, max_shift) ∈ (0,0) | 16→30.352，32→32.811，48→34.909，64→33.806，80→31.22，96→31.342，112→33.167，128→30.763，144→32.634，160→33.056，176→33.067，192→32.444，208→35.874，224→33.263，240→34.918，256→35.7 | published model coordinate; attribution by field only ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-b66aa48921e7"></a>A=tmem，M=256，K=128，sp，(major, max_shift) ∈ (0,0) | 16→0.0，32→0.0，48→0.0，64→0.0，80→0.0，96→0.0，112→0.0，128→0.0，144→0.0，160→0.0，176→0.0，192→0.0，208→0.0，224→0.0，240→0.0，256→0.0 | unmeasured completion / structural fallback ·  · tensor_pipe.structural.completion_unmeasured_points&#124;tensor_pipe_forms.b300.r2 |
