# E20102 张量完成周期的发布模型

completion 按形状选择模型完成周期。f16、group 1、A=smem、M32 K16、ws、(major,max_shift)=(0,0) 时 N64/128/256 为 24.234/23.617/20.266 cycles。全表中 337 个零属于未测结构回退，不表示操作零耗时。

**同一形状的完成字段是校准、结构性回退还是未测零？**

表中 4359 个 N 点归入 338 组曲线，其中 4022 个为字段级发布值，337 个为 unmeasured-structural-fallback。遇到零先看 field_status；未测回退的零不能作为完成周期使用。

[按工况查询完整 TSV](E20102-tensor-completion-latency-by-kind.tsv)

<a id="field-status"></a>

## 字段等级与未测项

**发布模型的守卫、字段与适用范围**

| 模型字段 | 字段性质 |
| --- | --- |
| tensor.completion：enabled | 模型结构约定 |
| tensor.completion：cycles | 模型结构约定 |

| 模型分支与量 | 证据能支持的判断 |
| --- | --- |
| tensor.completion：cycles，tensor.pipe：cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| tensor.completion：cycles，tensor.pipe：cycles | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |

<a id="f16-cg1"></a>

## f16，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=32，K=16，ws，(major, max_shift) ∈ (0,0)：64→24.234，128→23.617，256→20.266。完整 N 点及状态在本页的 TSV 中。

<a id="f16-cg2"></a>

## f16，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=128，K=16，normal，(major, max_shift) ∈ (0,0)：16→28.822，32→33.125，48→38.222，64→41.504，80→43.91，96→45.98，112→53.674，128→58.488，144→57.564，160→58.17，176→54.944，192→56.095，208→57.185，224→56.571，240→56.15，256→54.9。完整 N 点及状态在本页的 TSV 中。

<a id="f8f6f4-cg1"></a>

## f8f6f4，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=32，K=32，ws，(major, max_shift) ∈ (0,0)：64→24.234，128→23.556，256→20.252。完整 N 点及状态在本页的 TSV 中。

<a id="f8f6f4-cg2"></a>

## f8f6f4，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=128，K=32，normal，(major, max_shift) ∈ (0,0)：16→28.822，32→33.125，48→38.222，64→41.504，80→43.91，96→45.98，112→53.674，128→58.488，144→57.598，160→58.17，176→54.944，192→56.095，208→57.185，224→56.571，240→56.15，256→54.9。完整 N 点及状态在本页的 TSV 中。

<a id="mxf4-cg1"></a>

## mxf4，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0)：8→18.483，16→22.812，24→27.259，32→30.289，40→32.783，48→30.696，56→39.701，64→38.68，72→39.251，80→43.153，88→47.057，96→45.79，104→51.731，112→51.535，120→52.27，128→56.75，136→54.82，144→56.363，152→56.4，160→56.655，168→55.408，176→55.537，184→55.407，192→56.499，200→57.989，208→56.861，216→57.905，224→55.903，232→55.212，240→56.444，248→53.564，256→51.638。完整 N 点及状态在本页的 TSV 中。

unmeasured completion / structural fallback · tensor_pipe.structural.completion_unmeasured_points。

<a id="mxf4-cg2"></a>

## mxf4，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0)：16→31.498，32→33.784，48→40.147，64→44.423，80→48.531，96→53.27，112→55.419，128→60.268，144→60.401，160→59.054，176→58.244，192→59.129，208→60.586，224→57.63，240→58.591，256→60.923。完整 N 点及状态在本页的 TSV 中。

unmeasured completion / structural fallback · tensor_pipe.structural.completion_unmeasured_points。

<a id="mxf4nvf4-cg1"></a>

## mxf4nvf4，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0)：8→18.483，16→22.812，24→27.259，32→30.289，40→32.783，48→30.696，56→39.701，64→38.68，72→39.251，80→43.153，88→47.309，96→45.79，104→51.731，112→51.535，120→52.27，128→56.75，136→54.82，144→56.273，152→56.4，160→56.655，168→55.408，176→55.537，184→55.407，192→56.235，200→57.989，208→56.861，216→57.905，224→55.903，232→55.212，240→56.725，248→53.337，256→51.638。完整 N 点及状态在本页的 TSV 中。

unmeasured completion / structural fallback · tensor_pipe.structural.completion_unmeasured_points。

<a id="mxf4nvf4-cg2"></a>

## mxf4nvf4，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段、tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0)：16→31.498，32→33.106，48→40.147，64→44.423，80→48.531，96→53.27，112→55.419，128→60.268，144→60.401，160→59.054，176→58.244，192→59.129，208→60.586，224→57.632，240→58.591，256→60.923。完整 N 点及状态在本页的 TSV 中。

unmeasured completion / structural fallback、tensor_pipe.structural.completion_unmeasured_points。

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

unmeasured completion / structural fallback · tensor_pipe.structural.completion_unmeasured_points。

<a id="mxf8f6f4-cg1"></a>

## mxf8f6f4，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=128，K=32，normal，(major, max_shift) ∈ (0,0)：8→18.483，16→22.812，24→27.259，32→30.289，40→32.783，48→30.651，56→39.701，64→38.68，72→39.251，80→43.153，88→47.057，96→45.79，104→51.731，112→51.535，120→52.27，128→56.75，136→54.82，144→56.363，152→56.4，160→56.655，168→55.408，176→55.537，184→55.407，192→56.499，200→57.989，208→56.861，216→57.905，224→55.903，232→55.212，240→56.444，248→53.337，256→51.638。完整 N 点及状态在本页的 TSV 中。

unmeasured completion / structural fallback · tensor_pipe.structural.completion_unmeasured_points。

<a id="mxf8f6f4-cg2"></a>

## mxf8f6f4，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=128，K=32，normal，(major, max_shift) ∈ (0,0)：16→31.498，32→33.106，48→40.147，64→44.423，80→48.531，96→53.27，112→55.419，128→60.267，144→60.401，160→58.959，176→58.244，192→59.129，208→60.586，224→57.632，240→58.833，256→60.923。完整 N 点及状态在本页的 TSV 中。

unmeasured completion / structural fallback · tensor_pipe.structural.completion_unmeasured_points。

<a id="tf32-cg1"></a>

## tf32，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=32，K=8，ws，(major, max_shift) ∈ (0,0)：64→24.234，128→23.552，256→20.266。完整 N 点及状态在本页的 TSV 中。

<a id="tf32-cg2"></a>

## tf32，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |

发布模型值，来源登记到字段 · tensor_pipe.structural.completion_unmeasured_points。

曲线例：A=smem，M=128，K=8，normal，(major, max_shift) ∈ (0,0)：16→28.822，32→33.125，48→38.222，64→41.504，80→43.91，96→45.98，112→53.674，128→58.4，144→57.564，160→58.17，176→54.944，192→56.095，208→57.185，224→56.571，240→56.15，256→54.9。完整 N 点及状态在本页的 TSV 中。

## 相关实验与规格

[张量管线准入的发布模型](E20101-tensor-pipeline-issue-interval-by-kind.md) · [TMEM 分配与数据服务模型](E20109-tensor-memory-allocation-copy-and-service.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)

本表按 CycleScope Blackwell 发布模型重新组织形状、字段与曲线。Copyright (c) 2026 The CycleScope authors。[本地 MIT 许可全文](../../../../profile/nsight-compute/nvidia-sm103/2026.1.1.0/CycleScope-LICENSE.txt)
