# CUDA 的数据路径、启动配置与验收 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[PORTABLE 调用与架构选择](#category-827dc408d) · [BLACKWELL 输入、累加、布局和寄存器接口](#category-1c09fb176) · [HOPPER 输入、累加、布局和寄存器接口](#category-68531528e) · [PORTABLE 输入、累加、布局和寄存器接口](#category-1a18788cd) · [SM100 输入、累加、布局和寄存器接口](#category-175f8a7c1) · [SM120 输入、累加、布局和寄存器接口](#category-d01936de9) · [SM70 输入、累加、布局和寄存器接口](#category-94e9adf3e) · [SM75 输入、累加、布局和寄存器接口](#category-165a204da) · [SM80 输入、累加、布局和寄存器接口](#category-dee710a99) · [SM90 输入、累加、布局和寄存器接口](#category-28819e579)

<a id="category-827dc408d"></a>

## PORTABLE 调用与架构选择

- [PORTABLE conversion 源码用法（1）](portable-conversion-source-usage-1.md)　`double one〈double〉 … four_minus_pi〈double〉`

- [PORTABLE conversion 源码用法（2）](portable-conversion-source-usage-2.md)　`float one〈float〉 … four_minus_pi〈float〉`

- [PORTABLE conversion 源码用法（3）](portable-conversion-source-usage-3.md)　`tfloat32_t one〈tfloat32_t〉 … four_minus_pi〈bfloat16_t〉`

<a id="category-1c09fb176"></a>

## BLACKWELL 输入、累加、布局和寄存器接口

- [BLACKWELL attention FwdRunner](blackwell-attention-operand-bindings.md)　`FwdRunner … ::fmha_mla_reference_kernel`

- [BLACKWELL primitives MlaFwdRunner](blackwell-primitives-operand-bindings.md)　`MlaFwdRunner … ::ssd_reference_impl`

<a id="category-68531528e"></a>

## HOPPER 输入、累加、布局和寄存器接口

- [HOPPER attention BwdRunner](hopper-attention-operand-bindings.md)　`BwdRunner … SmemTransposeFP8_64x64`

- [HOPPER primitives Options](hopper-primitives-operand-bindings.md)　`Options … ExampleRunner`

<a id="category-1a18788cd"></a>

## PORTABLE 输入、累加、布局和寄存器接口

- [PORTABLE attention ::compute_dq_dk_dv_1colblock](portable-attention-operand-bindings.md)　`::compute_dq_dk_dv_1colblock … MlaSm100`

- [PORTABLE primitives RegularTileIterator<Shape_, Elemen](portable-primitives-operand-bindings-1.md)　`RegularTileIterator〈Shape_, Element_, layout::ColumnMajor, Advan … EllPredicatedTileIterator〈Shape_, Element_, layout::PitchLinear,`

- [PORTABLE primitives EllPredicatedTileIterator<Shape_,](portable-primitives-operand-bindings-2.md)　`EllPredicatedTileIterator〈Shape_, Element_, layout::RowMajor, Ad … HostTensor`

- [PORTABLE primitives HostTensorPlanarComplex](portable-primitives-operand-bindings-3.md)　`HostTensorPlanarComplex … RandomUniformFunc〈float_ue8m0_t〉`

- [PORTABLE reduce ReduceSplitK](portable-reduce-operand-bindings.md)　`ReduceSplitK … Reduction_ReduceSplitK / f32_f32_f32_2_4x64`

<a id="category-175f8a7c1"></a>

## SM100 输入、累加、布局和寄存器接口

- [SM100 attention Sm100FmhaBwdMlaKernelTmaWarpSpecia](sm100-attention-operand-bindings.md)　`Sm100FmhaBwdMlaKernelTmaWarpSpecialized … Sm100FmhaMlaKernelTmaWarpspecialized`

- [SM100 primitives KdaChunkFwdIntraKernelSm100](sm100-primitives-operand-bindings.md)　`KdaChunkFwdIntraKernelSm100 … SsdKernelTmaWarpSpecialized`

<a id="category-d01936de9"></a>

## SM120 输入、累加、布局和寄存器接口

- [SM120 attention ::run_flash_fwd](sm120-attention-operand-bindings.md)　`::run_flash_fwd … Flash_fwd_kernel_traits`

- [SM120 primitives SM120BlockScaledBuilder](sm120-primitives-operand-bindings.md)　`SM120BlockScaledBuilder … SM120BlockScaledGemmKernel`

<a id="category-94e9adf3e"></a>

## SM70 输入、累加、布局和寄存器接口

- [SM70 primitives ColumnMajorVoltaTensorOpMultiplica](sm70-primitives-operand-bindings.md)　`ColumnMajorVoltaTensorOpMultiplicandBCongruous … RegularTileIterator`

<a id="category-165a204da"></a>

## SM75 输入、累加、布局和寄存器接口

- [SM75 primitives ColumnMajorTensorOpMultiplicandCon](sm75-primitives-operand-bindings.md)　`ColumnMajorTensorOpMultiplicandCongruous … TensorOpMultiplicandRowMajorInterleaved`

<a id="category-dee710a99"></a>

## SM80 输入、累加、布局和寄存器接口

- [SM80 attention FlashAttnBwdSm80](sm80-attention-operand-bindings.md)　`FlashAttnBwdSm80 … FlashAttnFwdSm80`

- [SM80 primitives ColumnMajorTensorOpMultiplicand64b](sm80-primitives-operand-bindings.md)　`ColumnMajorTensorOpMultiplicand64bCrosswise … RegularTileAccessIterator〈 Shape_, Element_, layout::TensorOpMul`

<a id="category-28819e579"></a>

## SM90 输入、累加、布局和寄存器接口

- [SM90 attention FlashAttnBwdSm90](sm90-attention-operand-bindings.md)　`FlashAttnBwdSm90 … FlashAttnFwdSm90`

- [SM90 primitives FlatBuilderKdaFwd](sm90-primitives-operand-bindings.md)　`FlatBuilderKdaFwd … SsdKernelTmaWarpSpecialized`

[返回CUDA 的数据路径、启动配置与验收 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
