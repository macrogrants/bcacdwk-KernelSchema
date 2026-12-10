# E20101 张量管线准入的发布模型

CycleScope 的 pipe 模型按 kind、CTA group、A 来源和完整形状 guard 决定下一次 MMA 能准入的间隔。f16、group 1、A=smem、M32 K16、ws 的 N64/128/256 分别为 28/44/76 cycles；并列的 major/max_shift 对表示等价匹配条件。

**给定 kind、CTA group、A 来源和 N，模型采用哪个准入间隔？**

曲线以 kind、cta_group、a_source、M 和 K、normal/sp/ws/ws_sp、允许的 (major,max_shift) 对及 N 唯一定位。2730 点中 2729 点是字段级发布值；一处发布点与登记的 beat 80 冲突，表内单列状态，实际以该坐标及其标示解释。

[按工况查询完整 TSV](E20101-tensor-pipeline-issue-interval-by-kind.tsv)

<a id="model-guards"></a>

## 分支选择与来源等级

对于 `group 2、SS、M256N160K96、normal`，CycleScope 早期 r2/r3 登记曾记 beat 为 80，但 r3 两次复测（82.4 / 82.3）均未通过；固定发布树中该坐标的 pipe 格实为 `168.73471069335938`，completion 格为结构性零 `0`（不可当作设备完成时延）。两条登记、一对失败复测与实际发布坐标并列保留，目前仍缺该条件的原始 run、SASS、计时标定与 fit。

<a id="field-status"></a>

## 字段等级与未测项

**发布模型的守卫、字段与适用范围**

| 模型字段 | 字段性质 |
| --- | --- |
| tensor.pipe：enabled | 模型结构约定 |

| 模型分支与量 | 证据能支持的判断 |
| --- | --- |
| tensor.pipe：cycles | 作者以实验来源标定这些模型字段，应用到一个测量问题时须再配对操作数和原窗口。 |
| tensor.pipe：operand_read_bytes_per_cycle | 作者保留实验性等级，度量或拟合尚受原协议门槛限制。 |

<a id="f16-cg1"></a>

## f16，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=1，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=1，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=32，K=16，ws，(major, max_shift) ∈ (0,0), (0,1), (0,2), (1,0), (2,0), (3,0)：64→28.0，128→44.0，256→76.0。完整 N 点及状态在本页的 TSV 中。

<a id="f16-cg2"></a>

## f16，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=2，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=f16，cta_group=2，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=128，K=16，normal，(major, max_shift) ∈ (0,0), (1,0), (2,0), (3,0)：16→19.0，32→21.0，48→23.0，64→25.0，80→27.0，96→29.0，112→30.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0。完整 N 点及状态在本页的 TSV 中。

<a id="f8f6f4-cg1"></a>

## f8f6f4，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=1，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=1，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=32，K=32，ws，(major, max_shift) ∈ (0,0), (0,1), (0,2), (2,0)：64→28.0，128→44.0，256→76.0。完整 N 点及状态在本页的 TSV 中。

<a id="f8f6f4-cg2"></a>

## f8f6f4，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=2，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=f8f6f4，cta_group=2，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=128，K=32，normal，(major, max_shift) ∈ (0,0)：16→19.0，32→21.0，48→23.0，64→25.0，80→27.0，96→29.0，112→30.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0。完整 N 点及状态在本页的 TSV 中。

<a id="mxf4-cg1"></a>

## mxf4，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=1，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=1，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0)：8→39.0，16→39.0，24→39.0，32→40.0，40→42.0，48→44.0，56→46.0，64→48.0，72→50.0，80→52.0，88→54.0，96→56.0，104→58.0，112→60.0，120→62.0，128→64.0，136→68.0，144→72.0，152→76.0，160→80.0，168→84.0，176→88.0，184→92.0，192→96.0，200→100.0，208→104.0，216→108.0，224→112.0，232→116.0，240→120.0，248→124.0，256→128.0。完整 N 点及状态在本页的 TSV 中。

<a id="mxf4-cg2"></a>

## mxf4，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4，cta_group=2，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0)：16→19.0，32→21.0，48→23.0，64→25.0，80→27.0，96→29.0，112→30.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0。完整 N 点及状态在本页的 TSV 中。

<a id="mxf4nvf4-cg1"></a>

## mxf4nvf4，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=1，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=1，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0)：8→39.0，16→39.0，24→39.0，32→40.0，40→42.0，48→44.0，56→46.0，64→48.0，72→50.0，80→52.0，88→54.0，96→56.0，104→58.0，112→60.0，120→62.0，128→64.0，136→68.0，144→72.0，152→76.0，160→80.0，168→84.0，176→88.0，184→92.0，192→96.0，200→100.0，208→104.0，216→108.0，224→112.0，232→116.0，240→120.0，248→124.0，256→128.0。完整 N 点及状态在本页的 TSV 中。

<a id="mxf4nvf4-cg2"></a>

## mxf4nvf4，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCOMMA | umma_kind=mxf4nvf4，cta_group=2，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=128，K=64，normal，(major, max_shift) ∈ (0,0)：16→19.0，32→21.0，48→23.0，64→25.0，80→27.0，96→29.0，112→30.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0。完整 N 点及状态在本页的 TSV 中。

registry states retained beat 80，actual published point differs，unresolved。

<a id="mxf8f6f4-cg1"></a>

## mxf8f6f4，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=1，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=1，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=128，K=32，normal，(major, max_shift) ∈ (0,0), (2,0)：8→39.0，16→39.0，24→39.0，32→40.0，40→42.0，48→44.0，56→46.0，64→48.0，72→50.0，80→52.0，88→54.0，96→56.0，104→58.0，112→60.0，120→62.0，128→64.0，136→68.0，144→72.0，152→76.0，160→80.0，168→84.0，176→88.0，184→92.0，192→96.0，200→100.0，208→104.0，216→108.0，224→112.0，232→116.0，240→120.0，248→124.0，256→128.0。完整 N 点及状态在本页的 TSV 中。

<a id="mxf8f6f4-cg2"></a>

## mxf8f6f4，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=2，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCQMMA | umma_kind=mxf8f6f4，cta_group=2，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=128，K=32，normal，(major, max_shift) ∈ (0,0)：16→19.0，32→21.0，48→23.0，64→25.0，80→27.0，96→29.0，112→30.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0。完整 N 点及状态在本页的 TSV 中。

<a id="tf32-cg1"></a>

## tf32，CTA group 1

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=1，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=1，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=1，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=1，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=32，K=8，ws，(major, max_shift) ∈ (0,0), (0,1), (0,2), (2,0)：64→28.0，128→44.0，256→76.0。完整 N 点及状态在本页的 TSV 中。

<a id="tf32-cg2"></a>

## tf32，CTA group 2

**发布模型的守卫、字段与适用范围**

| 匹配的操作或分支 | 守卫和坐标 | 模型字段与值 | 字段性质 |
| --- | --- | --- | --- |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=2，a_src=smem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=2，a_src=smem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=2，a_src=tmem | enabled = 1 | 结构约定 |
| operation_class=UTCHMMA | umma_kind=tf32，cta_group=2，a_src=tmem | operand_read_bytes_per_cycle = 128 | 发布模型值，来源按字段登记 |

曲线例：A=smem，M=128，K=8，normal，(major, max_shift) ∈ (0,0), (1,0), (2,0), (3,0)：16→19.0，32→21.0，48→23.0，64→25.0，80→27.0，96→29.0，112→30.0，128→32.0，144→36.0，160→40.0，176→44.0，192→48.0，208→52.0，224→56.0，240→60.0，256→64.0。完整 N 点及状态在本页的 TSV 中。

## 相关实验与规格

[张量完成周期的发布模型](E20102-tensor-completion-latency-by-kind.md) · [TCGEN05 MMA 的发射、完成和供数](../tensor/E20003-tcgen05-mma-issue-and-completion.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)

本表按 CycleScope Blackwell 发布模型重新组织形状、字段与曲线。Copyright (c) 2026 The CycleScope authors。[本地 MIT 许可全文](../../../../profile/nsight-compute/nvidia-sm103/2026.1.1.0/CycleScope-LICENSE.txt)
