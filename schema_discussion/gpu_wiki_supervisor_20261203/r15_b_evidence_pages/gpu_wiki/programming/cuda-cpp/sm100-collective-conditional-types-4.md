# SM100 collective · 复合类型与条件选择（4）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-6dde1b2cf1c4900"></a> `::check_input_datatypes`。（输入属于 FP4/FP6/FP8 混合家族）或（输入属于其他家族）。 [原特化第 146 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L146)

<a id="pred-7d3c3ed6da2b464"></a> `::check_input_datatypes`。（输入属于 FP4/FP6/FP8 混合家族）或（输入属于其他家族）。 [原特化第 146 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L146)

<a id="pred-591a4f2b393c44f"></a> `::check_input_datatypes`。（输入属于 FP4/FP6/FP8 混合家族）或（输入属于其他家族）。 [原特化第 146 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L146)

<a id="pred-a5decc6143dcbfa"></a> `::check_input_datatypes`。（输入属于 FP4/FP6/FP8 混合家族）或（输入属于其他家族）。 [原特化第 146 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L146)

<a id="pred-fc3dafadff91b38"></a> `::check_input_datatypes`。（（`KernelScheduleMxf8f6f4Sm100`、`KernelScheduleType` 必须满足“为后者的基类”）或（`KernelSchedulePtrArrayMxf8f6f4Sm100`、`KernelScheduleType` 必须满足“为后者的基类”））或（选择自动指令策略）。 [原特化第 239 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L239)

<a id="pred-fe6839466741c65"></a> `::check_input_datatypes`。前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4)) 生效时，（（（（`KernelScheduleMxf8f6f4Sm100`、`KernelScheduleType` 必须满足“为后者的基类”）或（`KernelSchedulePtrArrayMxf8f6f4Sm100`、`KernelScheduleType` 必须满足“为后者的基类”））或（`KernelScheduleMxNvf4Sm100`、`KernelScheduleType` 必须满足“为后者的基类”））或（`KernelSchedulePtrArrayMxNvf4Sm100`、`KernelScheduleType` 必须满足“为后者的基类”））或（选择自动指令策略）。 [原特化第 271 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L271)

<a id="pred-21d0e72ce3fc8e7"></a> `::check_input_datatypes`。前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支，前项的 else 分支 生效时，选择自动指令策略。 [原特化第 297 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L297)

<a id="pred-a58703c986e32b9"></a> `::check_input_datatypes`。条件分支 ((SfVectorSizeA == 0) || (SfVectorSizeB == 0)) 生效时，排除以下情形（选择自动指令策略）。 [原特化第 189 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L189)

<a id="pred-c8fb900a5aaef16"></a> `::select_instr`。前项的 else 分支，前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> >= 6 && sizeof_bits_v<ElementA> <= 8) && (sizeof_bits_v<ElementB> >= 6 && sizeof_bits_v<ElementB> <= 8))，前项的 else 分支，前项的 else 分支，条件分支 (sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4)，条件分支 (UmmaMajorA == UMMA::Major::K && UmmaMajorB == UMMA::Major::K)，前项的 else 分支 生效时，（`ElementSF`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）且（（（`ElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）且（`ElementB`、`cutlass::float_e2m1_t` 必须满足“类型相同”））或（（`ElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）且（`ElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）））。 [原特化第 400 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L400)

<a id="pred-9025ef4146ac539"></a> `MmaParams::TransformParams::mma`。此特化执行编译期谓词 `size<2>(tCrA) / K_BLOCK_MMAS_PER_SCALE_K`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 959 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L959)

<a id="pred-8ebbe498eb6e270"></a> `Sm100FmhaLoadTmaWarpspecialized::to_underlying_arguments`。采用变长表示；实际模板参数 `tuple_element_t<0, ProblemShape>`。 [原特化第 98 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_tma_warpspecialized.hpp#L98)

<a id="pred-3556212fa7a4835"></a> `Sm100FmhaLoadTmaWarpspecialized::to_underlying_arguments`。采用变长表示；实际模板参数 `tuple_element_t<1, ProblemShape>`。 [原特化第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_tma_warpspecialized.hpp#L99)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-b41b573db)
