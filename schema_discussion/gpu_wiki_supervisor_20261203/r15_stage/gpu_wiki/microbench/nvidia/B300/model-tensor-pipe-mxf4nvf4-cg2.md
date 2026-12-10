# CycleScope · tensor.pipe · mxf4nvf4 / CTA group 2

先按模型分支选 kind、CTA group 和 A 的来源，再匹配列出的形状。pipe 表达管线准入间隔，completion 表达完成字段。源登记只到字段级时，同一曲线的每个点只作为发布模型值使用。零、占位符和未登记来源均按字段原级别保留。 [返回主题](instructions.md#model-tensor-pipe) · [Wiki 入口](../../../README.md)

## 模型参数

[tensor.pipe.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.pipe.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-2f34f6a6e00f"></a>operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=smem | enabled = 1 | structural convention ·  · structural.umma.measured_domain.routing |
| <a id="v-ad8d6ec33c24"></a>operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=smem | operand_read_bytes_per_cycle = 128 | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.operand_read |
| <a id="v-e20f3dae33e2"></a>operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=tmem | enabled = 1 | structural convention ·  · structural.umma.measured_domain.routing |
| <a id="v-dbb8a45eed17"></a>operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=tmem | operand_read_bytes_per_cycle = 128 | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.operand_read |

## 按 N 查发布模型

[tensor.pipe.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.pipe.json)

| 固定形状及操作 | N → cycles（cycles） | 来源与解释 |
| --- | --- | --- |
| <a id="n-a3ae92b4b9ab"></a>A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0) | 16→19.0，32→21.0，48→23.0，64→25.0，80→27.0，96→29.0，112→30.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4nvf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4nvf4-cg2&#124;tensor_pipe.b300.r2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-853f1e22d196"></a>A=smem，M=256，K=64，normal，(major, max_shift) ∈ (0,0) | 16→39.0，32→39.0，48→41.0，64→43.333，80→46.0，96→49.335，112→56.0，128→64.0，144→72.0，160→80.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4nvf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4nvf4-cg2&#124;tensor_pipe.b300.r2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-4b7e66106e3b"></a>A=smem，M=256，K=96，normal，(major, max_shift) ∈ (0,0) | 16→59.0，32→59.0，48→62.0，64→65.0，80→68.0，96→71.0，112→74.0，128→78.0，144→82.0，176→88.663，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4nvf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4nvf4-cg2&#124;tensor_pipe.b300.r2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-59130d4b6de7"></a>A=smem，M=256，K=128，sp，(major, max_shift) ∈ (0,0) | 16→87.11712646484375，32→93.94216918945312，48→103.06820678710938，64→111.30856323242188，80→118.56497192382812，96→127.26083374023438，112→134.40829467773438，128→142.78948974609375，144→150.4981689453125，160→158.8770751953125，176→166.44491577148438，192→174.52151489257812，208→183.77297973632812，224→185.7183837890625，240→198.66107177734375，256→207.09310913085938 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4nvf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4nvf4-cg2&#124;tensor_pipe.b300.r2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-0f8a266dfcc0"></a>A=smem，M=256，K=96，normal，(major, max_shift) ∈ (0,0) | 160→168.73471069335938 | registry states retained beat 80; actual published point differs; unresolved ·  · mechtree.umma.full.umma-full1b-mxf4nvf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4nvf4-cg2&#124;tensor_pipe.b300.r2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-d2781f59ab31"></a>A=tmem，M=128，K=64，normal，(major, max_shift) ∈ (0,0) | 16→13.0，32→14.0，48→16.0，64→18.0，80→20.0，96→24.0，112→28.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4nvf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4nvf4-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-b8ba944a6052"></a>A=tmem，M=256，K=64，normal，(major, max_shift) ∈ (0,0) | 16→12.0，32→16.0，48→24.0，64→32.0，80→40.0，96→48.0，112→56.0，128→64.0，144→72.0，160→80.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4nvf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4nvf4-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-1647de7b6f68"></a>A=tmem，M=256，K=96，normal，(major, max_shift) ∈ (0,0) | 16→18.0，32→18.0，48→24.0，64→32.0，80→40.0，96→48.0，112→56.0，128→64.0，144→72.0，160→80.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4nvf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4nvf4-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
| <a id="n-4b5f5ff0130a"></a>A=tmem，M=256，K=128，sp，(major, max_shift) ∈ (0,0) | 16→55.75640869140625，32→64.00067138671875，48→72.21505737304688，64→81.33258056640625，80→88.2049560546875，96→95.37646484375，112→104.62750244140625，128→112.62298583984375，144→120.04815673828125，160→128.80133056640625，176→135.9825439453125，192→144.9739990234375，208→151.936767578125，224→160.58392333984375，240→169.25396728515625，256→177.75860595703125 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-mxf4nvf4-cg2&#124;mechtree.umma.full.umma-mxsp-mxf4nvf4-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3 |
