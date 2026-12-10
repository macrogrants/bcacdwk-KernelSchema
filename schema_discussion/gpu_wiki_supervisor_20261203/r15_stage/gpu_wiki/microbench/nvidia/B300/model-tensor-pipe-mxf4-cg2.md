# CycleScope · tensor.pipe · mxf4 / CTA group 2

先按模型分支选 kind、CTA group 和 A 的来源，再匹配列出的形状。pipe 表达管线准入间隔，completion 表达完成字段。源登记只到字段级时，同一曲线的每个点只作为发布模型值使用。零、占位符和未登记来源均按字段原级别保留。 [返回主题](instructions.md#model-tensor-pipe) · [Wiki 入口](../../../README.md)

## 模型参数

[tensor.pipe.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.pipe.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-ad94d2478d64"></a>operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=smem | enabled = 1 | structural convention ·  · structural.umma.measured_domain.routing |
| <a id="v-80de040f68a1"></a>operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=smem | operand_read_bytes_per_cycle = 128 | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.operand_read |
| <a id="v-0f502d3a4f9d"></a>operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=tmem | enabled = 1 | structural convention ·  · structural.umma.measured_domain.routing |
| <a id="v-736f687844b4"></a>operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=tmem | operand_read_bytes_per_cycle = 128 | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.operand_read |

## 按 N 查发布模型

[tensor.pipe.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.pipe.json)

| 固定形状及操作 | N → cycles（cycles） | 来源与解释 |
| --- | --- | --- |
| <a id="n-6f35b1506fcd"></a>A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0) | 16→19.0，32→21.0，48→23.0，64→25.0，80→27.0，96→29.0，112→30.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4-cg2&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-1d48c358ea44"></a>A=smem，M=256，K=64，normal，(major, max_shift) ∈ (0,0) | 16→39.0，32→39.0，48→41.0，64→43.333，80→46.0，96→49.335，112→56.0，128→64.0，144→72.0，160→80.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4-cg2&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-b672dd6b8ad8"></a>A=smem，M=256，K=96，normal，(major, max_shift) ∈ (0,0) | 16→55.0，32→57.0，48→60.0，64→63.0，80→66.0，96→69.0，112→72.0，128→76.0，144→80.0，160→84.0，176→88.67，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4-cg2&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-0031035630b7"></a>A=smem，M=256，K=128，sp，(major, max_shift) ∈ (0,0) | 16→87.11712646484375，32→93.95401000976562，48→103.04562377929688，64→111.304931640625，80→118.5718994140625，96→127.26132202148438，112→134.46627807617188，128→142.78997802734375，144→150.50131225585938，160→158.8831787109375，176→166.43096923828125，192→174.52130126953125，208→183.76596069335938，224→185.7200927734375，240→198.70986938476562，256→207.09194946289062 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4-cg2&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-a1dcca065a77"></a>A=tmem，M=128，K=64，normal，(major, max_shift) ∈ (0,0) | 16→13.0，32→14.0，48→16.0，64→18.0，80→20.0，96→24.0，112→28.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4-cg2&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-21872b56242f"></a>A=tmem，M=256，K=64，normal，(major, max_shift) ∈ (0,0) | 16→12.0，32→16.0，48→24.0，64→32.0，80→40.0，96→48.0，112→56.0，128→64.0，144→72.0，160→80.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4-cg2&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-22c19b9c8091"></a>A=tmem，M=256，K=96，normal，(major, max_shift) ∈ (0,0) | 16→14.0，32→16.0，48→24.0，64→32.0，80→40.0，96→48.0，112→56.0，128→64.0，144→72.0，160→80.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4-cg2&#124;tensor_pipe_forms.b300.r2 |
| <a id="n-59af02c3c399"></a>A=tmem，M=256，K=128，sp，(major, max_shift) ∈ (0,0) | 16→55.75640869140625，32→64.00067138671875，48→72.22637939453125，64→81.33258056640625，80→88.2049560546875，96→95.37646484375，112→104.61505126953125，128→112.62298583984375，144→120.04815673828125，160→128.80133056640625，176→135.9825439453125，192→144.9739990234375，208→151.936767578125，224→160.58392333984375，240→169.25396728515625，256→177.75860595703125 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4-cg2&#124;tensor_pipe_forms.b300.r2 |
