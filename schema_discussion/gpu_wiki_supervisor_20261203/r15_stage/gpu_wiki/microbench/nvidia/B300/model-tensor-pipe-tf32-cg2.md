# CycleScope · tensor.pipe · tf32 / CTA group 2

先按模型分支选 kind、CTA group 和 A 的来源，再匹配列出的形状。pipe 表达管线准入间隔，completion 表达完成字段。源登记只到字段级时，同一曲线的每个点只作为发布模型值使用。零、占位符和未登记来源均按字段原级别保留。 [返回主题](instructions.md#model-tensor-pipe) · [Wiki 入口](../../../README.md)

## 模型参数

[tensor.pipe.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.pipe.json)

| 适用操作或分支 | 守卫和坐标 | 模型字段与值 | 字段证据 |
| --- | --- | --- | --- |
| <a id="v-f89cdfcd9041"></a>operation_class=UTCHMMA | umma_kind=tf32，cta_group=2，a_src=smem | enabled = 1 | structural convention ·  · structural.umma.measured_domain.routing |
| <a id="v-4b43c0d7d19f"></a>operation_class=UTCHMMA | umma_kind=tf32，cta_group=2，a_src=smem | operand_read_bytes_per_cycle = 128 | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.operand_read |
| <a id="v-d72c5d1b9b99"></a>operation_class=UTCHMMA | umma_kind=tf32，cta_group=2，a_src=tmem | enabled = 1 | structural convention ·  · structural.umma.measured_domain.routing |
| <a id="v-d3e3703a933f"></a>operation_class=UTCHMMA | umma_kind=tf32，cta_group=2，a_src=tmem | operand_read_bytes_per_cycle = 128 | published model coordinate; attribution by field only ·  · tmem_pipeline.b300.operand_read |

## 按 N 查发布模型

[tensor.pipe.json](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell/leaves/tensor.pipe.json)

| 固定形状及操作 | N → cycles（cycles） | 来源与解释 |
| --- | --- | --- |
| <a id="n-858963aec278"></a>A=smem，M=128，K=8，normal，(major, max_shift) ∈ (0,0), (1,0), (2,0), (3,0) | 16→19.0，32→21.0，48→23.0，64→25.0，80→27.0，96→29.0，112→30.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-tf32-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3&#124;tensor_pipe_forms.b300.r6 |
| <a id="n-5838e0ad5f60"></a>A=smem，M=128，K=16，sp，(major, max_shift) ∈ (0,0), (1,0), (2,0), (3,0) | 16→23.0，32→28.0，48→34.0，64→39.0，80→44.0，96→50.0，112→56.0，128→64.0，144→72.0，160→80.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-tf32-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3&#124;tensor_pipe_forms.b300.r6 |
| <a id="n-2cb2a786b718"></a>A=smem，M=256，K=8，normal，(major, max_shift) ∈ (0,0), (1,0), (2,0), (3,0) | 16→39.0，32→39.0，48→41.0，64→43.0，80→45.333，96→49.333，112→56.0，128→64.0，144→72.0，160→80.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-tf32-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3&#124;tensor_pipe_forms.b300.r6 |
| <a id="n-767030a84af2"></a>A=smem，M=256，K=16，sp，(major, max_shift) ∈ (0,0), (1,0), (2,0), (3,0) | 16→39.0，32→43.0，48→47.0，64→51.0，80→55.0，96→60.0，112→66.0，128→71.0，144→76.0，160→82.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-tf32-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r3&#124;tensor_pipe_forms.b300.r6 |
| <a id="n-ac07bc01a7ba"></a>A=tmem，M=128，K=8，normal，(major, max_shift) ∈ (0,0), (1,0) | 16→13.0，32→14.0，48→16.0，64→18.0，80→20.0，96→24.0，112→28.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-tf32-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r6 |
| <a id="n-dc798107fac4"></a>A=tmem，M=128，K=16，sp，(major, max_shift) ∈ (0,0), (1,0) | 16→14.0，32→18.0，48→24.0，64→32.0，80→40.0，96→48.0，112→56.0，128→64.0，144→72.0，160→80.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-tf32-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r6 |
| <a id="n-93cdaaf22157"></a>A=tmem，M=256，K=8，normal，(major, max_shift) ∈ (0,0), (1,0) | 16→11.982，32→16.0，48→24.0，64→32.0，80→40.0，96→48.0，112→56.0，128→64.0，144→72.0，160→80.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-tf32-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r6 |
| <a id="n-4396deb1fc35"></a>A=tmem，M=256，K=16，sp，(major, max_shift) ∈ (0,0), (1,0) | 16→14.0，32→18.0，48→24.0，64→32.0，80→40.0，96→48.0，112→56.0，128→64.0，144→72.0，160→80.0，176→88.0，192→96.0，208→104.0，224→112.0，240→120.0，256→128.0 | published model coordinate; attribution by field only ·  · mechtree.umma.full.umma-full1b-tf32-cg2&#124;tensor_pipe_forms.b300.r2&#124;tensor_pipe_forms.b300.r6 |
