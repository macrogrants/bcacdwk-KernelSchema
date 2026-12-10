# 归档 Doxygen 中的历史类型与约束

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-1b6a8f644ee30d"></a> `SubTile::kW % ThreadShape::kW == 0`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [batched__reduction__traits_8h_source.html，l00128](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction__traits_8h_source.html#l00128)

<a id="source-99dd5645084b09"></a> `kThreads % 32 == 0`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [batched__reduction__traits_8h_source.html，l00130](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction__traits_8h_source.html#l00130)

<a id="source-5381b172e57269"></a> `OutputTile::kW % SubTile::kW == 0`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [batched__reduction__traits_8h_source.html，l00132](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction__traits_8h_source.html#l00132)

<a id="source-935647f61142ac"></a> `ReductionSize * ThreadShape::kW <= maxInReg`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [batched__reduction__traits_8h_source.html，l00134](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction__traits_8h_source.html#l00134)

<a id="source-655d2310240f49"></a> `ThreadShape::kW <= maxOutReg`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [batched__reduction__traits_8h_source.html，l00136](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction__traits_8h_source.html#l00136)

<a id="source-b1b43e10da9f23"></a> `kSharedMemAlignment == 8`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [default__epilogue__volta__tensor__op_8h_source.html，l00117](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__epilogue__volta__tensor__op_8h_source.html#l00117)

<a id="source-72c557263e08fe"></a> `kEpilogueElementsPerAccess == 1`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [default__gemm_8h_source.html，l00426](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm_8h_source.html#l00426)

<a id="source-40774d07118d7b"></a> `(Dividend % Divisor == 0)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [fast__math_8h_source.html，l00096](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/fast__math_8h_source.html#l00096)

<a id="source-f9287a38ec22f7"></a> `(Base::kStages==2)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [mma__pipelined_8h_source.html，l00122](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__pipelined_8h_source.html#l00122)

<a id="source-6549874ddf627e"></a> `(Base::kStages==1)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [mma__singlestage_8h_source.html，l00109](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__singlestage_8h_source.html#l00109)

<a id="source-72cd8342679322"></a> `!(N % 4)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [numeric__conversion_8h_source.html，l00563](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/numeric__conversion_8h_source.html#l00563)

<a id="source-b22326ae9afa46"></a> `!(N % 8)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [numeric__conversion_8h_source.html，l00640](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/numeric__conversion_8h_source.html#l00640)

<a id="source-f40e204aa28f92"></a> `kAccessWidth * kElementsPerAccess <= Shape::kColumn`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [output__tile__thread__map_8h_source.html，l00202](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/output__tile__thread__map_8h_source.html#l00202)

<a id="source-66a96ee18d945d"></a> `!(Shape::kContiguous % kElementsPerAccess)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [pitch__linear__thread__map_8h_source.html，l00079](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00079)

<a id="source-b5e3eed268001f"></a> `kElementsPerAccess == 1`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [pitch__linear__thread__map_8h_source.html，l00447](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00447)

<a id="source-d45628866ebab8"></a> `!(kElementsPerAccess % 4)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [pitch__linear__thread__map_8h_source.html，l00648](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00648)

<a id="source-a6224ff3125f19"></a> `!(ThreadAccessShape::kContiguous % 4)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [pitch__linear__thread__map_8h_source.html，l00653](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00653)

<a id="source-6b36f40f9868a9"></a> `!(Shape::kContiguous % ThreadAccessShape::kContiguous)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [pitch__linear__thread__map_8h_source.html，l00655](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00655)

<a id="source-10148439a2965d"></a> `kPredicatesPerByte <= 8`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [predicate__vector_8h_source.html，l00117](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicate__vector_8h_source.html#l00117)

<a id="source-f27021bebaaa53"></a> `kPredicateWordCount <= 4`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [predicated__tile__access__iterator_8h_source.html，l00116](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator_8h_source.html#l00116)

<a id="source-76594d1c9958c0"></a> `kPredicateWordCount <= 4`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [predicated__tile__access__iterator__2dthreadtile_8h_source.html，l00108](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator__2dthreadtile_8h_source.html#l00108)

<a id="source-3d755503f73250"></a> `!(WarpShape::kM % MmaSimtPolicy::WarpShape::kRow)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [simt__policy_8h_source.html，l00066](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/simt__policy_8h_source.html#l00066)

<a id="source-464ba5162a9d78"></a> `!(WarpShape::kN % MmaSimtPolicy::WarpShape::kColumn)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [simt__policy_8h_source.html，l00067](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/simt__policy_8h_source.html#l00067)

<a id="source-c1694178ccafc8"></a> `!(kElementCount % TransposeShape::kCount)`。该处模板要求这个布尔表达式为真。到相同作用域核约束，不推出所有硬件配置的限制。 [transpose_8h_source.html，l00050](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00050)

[返回归档 Doxygen 中的历史类型与约束专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)
