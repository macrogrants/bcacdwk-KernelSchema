# PORTABLE gemm · 构建器与关联类型（12）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-f1b30e183817fa"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (has_scale)，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，前项的 else 分支，条件分支 (is_StrideA_Layout)`。

<a id="type-f1b30e183817fa-65b5ff"></a> 坐标到存储偏移的映射 `ActualLayoutA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L530)

<a id="type-f1b30e183817fa-828236"></a> 坐标步长 `ActualStrideA` 在此特化采用 `detail::TagToStrideA_t<ActualLayoutA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L531)

<a id="type-515a222ab7b402"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (has_scale)，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，前项的 else 分支，条件分支 (is_StrideA_Layout)，前项的 else 分支`。

<a id="type-515a222ab7b402-a73ea7"></a> 坐标步长 `ActualStrideA` 随 `CollectiveMainloop` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L536)

<a id="type-d4d2608f4fa0a6"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (has_scale)，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，条件分支 (is_StrideB_Layout)`。

<a id="type-d4d2608f4fa0a6-73efdc"></a> 坐标到存储偏移的映射 `ActualLayoutB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L515)

<a id="type-d4d2608f4fa0a6-cb38f4"></a> 坐标步长 `ActualStrideB` 在此特化采用 `detail::TagToStrideB_t<ActualLayoutB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L516)

<a id="type-23d14691514891"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (has_scale)，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，条件分支 (is_StrideB_Layout)，前项的 else 分支`。

<a id="type-23d14691514891-b2a9c0"></a> 坐标步长 `ActualStrideB` 随 `CollectiveMainloop` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L521)

<a id="type-393f19765efa39"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A && is_StrideB_Layout)`。

<a id="type-393f19765efa39-73efdc"></a> 坐标到存储偏移的映射 `ActualLayoutB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L570)

<a id="type-393f19765efa39-cb38f4"></a> 坐标步长 `ActualStrideB` 在此特化采用 `detail::TagToStrideB_t<ActualLayoutB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L571)

<a id="type-393f19765efa39-df76c1"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 随 `CollectiveMainloop` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L572)

<a id="type-2e6dc96f2103cc"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (wider_operand == Sm90MixedInputWiderOperand::B && is_StrideA_Layout)`。

<a id="type-2e6dc96f2103cc-65b5ff"></a> 坐标到存储偏移的映射 `ActualLayoutA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L577)

<a id="type-2e6dc96f2103cc-828236"></a> 坐标步长 `ActualStrideA` 在此特化采用 `detail::TagToStrideA_t<ActualLayoutA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L578)

<a id="type-2e6dc96f2103cc-3976ee"></a> 坐标到存储偏移的映射 `LayoutA_Reordered` 随 `CollectiveMainloop` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L579)

<a id="type-e91e02ebcd3105"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))`。

<a id="type-e91e02ebcd3105-485562"></a> 元素或操作数表示 `ElementWide` 在此特化采用 `std::conditional_t<wider_operand == Sm90MixedInputWiderOperand::A, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L450)

<a id="type-e91e02ebcd3105-f86060"></a> 元素或操作数表示 `ElementNarrow` 在此特化采用 `std::conditional_t<wider_operand == Sm90MixedInputWiderOperand::A, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L451)

<a id="type-e91e02ebcd3105-2a06a5"></a> 元素或操作数表示 `DummyElementScaleMainloop` 在此特化采用 `std::conditional_t< is_int4_x_fp8, typename Array<ElementWide, 8>, ElementWide >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L472)

<a id="type-e91e02ebcd3105-b87f6f"></a> 元素或操作数表示 `ElementScaleMainloop` 在此特化采用 `std::conditional_t< has_scale, typename CollectiveMainloop::ElementScale, DummyElementScaleMainloop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L477)

<a id="type-e91e02ebcd3105-a3dcc3"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `std::conditional_t< has_scale, typename UnderlyingElement<typename CollectiveMainloop::ElementScale>::type, ElementWide >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L482)

<a id="type-e91e02ebcd3105-ba7146"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `std::conditional_t< has_zero, typename CollectiveMainloop::ElementZero, ElementScale >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L489)

<a id="type-e91e02ebcd3105-3ee17b"></a> `MmaAtomShape` 的坐标映射在该实例绑定为 `Layout<Shape<_1,Int<NumShuffleAtoms>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L580)

<a id="type-e91e02ebcd3105-fed6e9"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<ElementWide, MmaAtomShape, ValueShuffle>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L581)

<a id="type-5de6207f4185dd"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))`。

<a id="type-5de6207f4185dd-485562"></a> 元素或操作数表示 `ElementWide` 在此特化采用 `std::conditional_t<wider_operand == Sm90MixedInputWiderOperand::A, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L438)

<a id="type-5de6207f4185dd-f86060"></a> 元素或操作数表示 `ElementNarrow` 在此特化采用 `std::conditional_t<wider_operand == Sm90MixedInputWiderOperand::A, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L439)

<a id="type-5de6207f4185dd-2a06a5"></a> 元素或操作数表示 `DummyElementScaleMainloop` 在此特化采用 `std::conditional_t< is_int4_x_fp8, typename Array<ElementWide, 8>, ElementWide >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L460)

<a id="type-5de6207f4185dd-b87f6f"></a> 元素或操作数表示 `ElementScaleMainloop` 在此特化采用 `std::conditional_t< has_scale, typename CollectiveMainloop::ElementScale, DummyElementScaleMainloop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L465)

<a id="type-5de6207f4185dd-a3dcc3"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `std::conditional_t< has_scale, typename UnderlyingElement<typename CollectiveMainloop::ElementScale>::type, ElementWide >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L470)

<a id="type-5de6207f4185dd-ba7146"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `std::conditional_t< has_zero, typename CollectiveMainloop::ElementZero, ElementScale >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L477)

<a id="type-5de6207f4185dd-3ee17b"></a> `MmaAtomShape` 的坐标映射在该实例绑定为 `Layout<Shape<_1,Int<NumShuffleAtoms>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L568)

<a id="type-5de6207f4185dd-fed6e9"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<ElementWide, MmaAtomShape, ValueShuffle>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L569)

<a id="type-e8e39e815f0055"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))`。

<a id="type-e8e39e815f0055-485562"></a> 元素或操作数表示 `ElementWide` 在此特化采用 `std::conditional_t<wider_operand == Sm90MixedInputWiderOperand::A, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L438)

<a id="type-e8e39e815f0055-f86060"></a> 元素或操作数表示 `ElementNarrow` 在此特化采用 `std::conditional_t<wider_operand == Sm90MixedInputWiderOperand::A, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L439)

<a id="type-e8e39e815f0055-2a06a5"></a> 元素或操作数表示 `DummyElementScaleMainloop` 在此特化采用 `std::conditional_t< is_int4_x_fp8, typename Array<ElementWide, 8>, ElementWide >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L460)

<a id="type-e8e39e815f0055-b87f6f"></a> 元素或操作数表示 `ElementScaleMainloop` 在此特化采用 `std::conditional_t< has_scale, typename CollectiveMainloop::ElementScale, DummyElementScaleMainloop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L465)

<a id="type-e8e39e815f0055-a3dcc3"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `std::conditional_t< has_scale, typename UnderlyingElement<typename CollectiveMainloop::ElementScale>::type, ElementWide >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L470)

<a id="type-e8e39e815f0055-ba7146"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `std::conditional_t< has_zero, typename CollectiveMainloop::ElementZero, ElementScale >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L477)

<a id="type-e8e39e815f0055-3ee17b"></a> `MmaAtomShape` 的坐标映射在该实例绑定为 `Layout<Shape<_1,Int<NumShuffleAtoms>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L568)

<a id="type-e8e39e815f0055-fed6e9"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<ElementWide, MmaAtomShape, ValueShuffle>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L569)

<a id="type-7dc9f429e02db5"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，前项的 else 分支，条件分支 (is_StrideA_Layout)`。

<a id="type-7dc9f429e02db5-65b5ff"></a> 坐标到存储偏移的映射 `ActualLayoutA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L545)

<a id="type-7dc9f429e02db5-828236"></a> 坐标步长 `ActualStrideA` 在此特化采用 `detail::TagToStrideA_t<ActualLayoutA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L546)

<a id="type-8c5bcbc1bd1cfd"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，前项的 else 分支，条件分支 (is_StrideA_Layout)`。

<a id="type-8c5bcbc1bd1cfd-65b5ff"></a> 坐标到存储偏移的映射 `ActualLayoutA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L533)

<a id="type-8c5bcbc1bd1cfd-828236"></a> 坐标步长 `ActualStrideA` 在此特化采用 `detail::TagToStrideA_t<ActualLayoutA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L534)

<a id="type-3d9721379b4ab9"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，前项的 else 分支，条件分支 (is_StrideA_Layout)`。

<a id="type-3d9721379b4ab9-65b5ff"></a> 坐标到存储偏移的映射 `ActualLayoutA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L533)

<a id="type-3d9721379b4ab9-828236"></a> 坐标步长 `ActualStrideA` 在此特化采用 `detail::TagToStrideA_t<ActualLayoutA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L534)

<a id="type-be95b4d344c31f"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，前项的 else 分支，条件分支 (is_StrideA_Layout)，前项的 else 分支`。

<a id="type-be95b4d344c31f-a73ea7"></a> 坐标步长 `ActualStrideA` 随 `CollectiveMainloop` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L551)

<a id="type-7690c289654237"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，前项的 else 分支，条件分支 (is_StrideA_Layout)，前项的 else 分支`。

<a id="type-7690c289654237-a73ea7"></a> 坐标步长 `ActualStrideA` 随 `CollectiveMainloop` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L539)

<a id="type-c1951268085ecc"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，前项的 else 分支，条件分支 (is_StrideA_Layout)，前项的 else 分支`。

<a id="type-c1951268085ecc-a73ea7"></a> 坐标步长 `ActualStrideA` 随 `CollectiveMainloop` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L539)

<a id="type-b96233fc06af8c"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，条件分支 (is_StrideB_Layout)`。

<a id="type-b96233fc06af8c-73efdc"></a> 坐标到存储偏移的映射 `ActualLayoutB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L530)

<a id="type-b96233fc06af8c-cb38f4"></a> 坐标步长 `ActualStrideB` 在此特化采用 `detail::TagToStrideB_t<ActualLayoutB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L531)

<a id="type-2623f9051bce8c"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，条件分支 (is_StrideB_Layout)`。

<a id="type-2623f9051bce8c-73efdc"></a> 坐标到存储偏移的映射 `ActualLayoutB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L518)

<a id="type-2623f9051bce8c-cb38f4"></a> 坐标步长 `ActualStrideB` 在此特化采用 `detail::TagToStrideB_t<ActualLayoutB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L519)

<a id="type-764e8bb808e2b1"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，条件分支 (is_StrideB_Layout)`。

<a id="type-764e8bb808e2b1-73efdc"></a> 坐标到存储偏移的映射 `ActualLayoutB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L518)

<a id="type-764e8bb808e2b1-cb38f4"></a> 坐标步长 `ActualStrideB` 在此特化采用 `detail::TagToStrideB_t<ActualLayoutB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L519)

<a id="type-31f54e79ddc766"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，条件分支 (is_StrideB_Layout)，前项的 else 分支`。

<a id="type-31f54e79ddc766-b2a9c0"></a> 坐标步长 `ActualStrideB` 随 `CollectiveMainloop` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L536)

<a id="type-2099640a49c336"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，条件分支 (is_StrideB_Layout)，前项的 else 分支`。

<a id="type-2099640a49c336-b2a9c0"></a> 坐标步长 `ActualStrideB` 随 `CollectiveMainloop` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L524)

<a id="type-89fc4cd54ffecd"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (arguments->generate_dequantized_AB)，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A)，条件分支 (is_StrideB_Layout)，前项的 else 分支`。

<a id="type-89fc4cd54ffecd-b2a9c0"></a> 坐标步长 `ActualStrideB` 随 `CollectiveMainloop` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L524)

<a id="type-2d63d92e1585b0"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A && is_StrideB_Layout)`。

<a id="type-2d63d92e1585b0-73efdc"></a> 坐标到存储偏移的映射 `ActualLayoutB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L585)

<a id="type-2d63d92e1585b0-cb38f4"></a> 坐标步长 `ActualStrideB` 在此特化采用 `detail::TagToStrideB_t<ActualLayoutB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L586)

<a id="type-2d63d92e1585b0-df76c1"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 随 `CollectiveMainloop` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L587)

<a id="type-ca7a03e2f9d769"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A && is_StrideB_Layout)`。

<a id="type-ca7a03e2f9d769-73efdc"></a> 坐标到存储偏移的映射 `ActualLayoutB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L573)

<a id="type-ca7a03e2f9d769-cb38f4"></a> 坐标步长 `ActualStrideB` 在此特化采用 `detail::TagToStrideB_t<ActualLayoutB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L574)

<a id="type-ca7a03e2f9d769-df76c1"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 随 `CollectiveMainloop` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L575)

<a id="type-7df86052b4e190"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (wider_operand == Sm90MixedInputWiderOperand::A && is_StrideB_Layout)`。

<a id="type-7df86052b4e190-73efdc"></a> 坐标到存储偏移的映射 `ActualLayoutB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L573)

<a id="type-7df86052b4e190-cb38f4"></a> 坐标步长 `ActualStrideB` 在此特化采用 `detail::TagToStrideB_t<ActualLayoutB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L574)

<a id="type-7df86052b4e190-df76c1"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 随 `CollectiveMainloop` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L575)

<a id="type-9ac847cdd93116"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (wider_operand == Sm90MixedInputWiderOperand::B && is_StrideA_Layout)`。

<a id="type-9ac847cdd93116-65b5ff"></a> 坐标到存储偏移的映射 `ActualLayoutA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L592)

<a id="type-9ac847cdd93116-828236"></a> 坐标步长 `ActualStrideA` 在此特化采用 `detail::TagToStrideA_t<ActualLayoutA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L593)

<a id="type-9ac847cdd93116-3976ee"></a> 坐标到存储偏移的映射 `LayoutA_Reordered` 随 `CollectiveMainloop` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L594)

<a id="type-210275c7846207"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (wider_operand == Sm90MixedInputWiderOperand::B && is_StrideA_Layout)`。

<a id="type-210275c7846207-65b5ff"></a> 坐标到存储偏移的映射 `ActualLayoutA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L580)

<a id="type-210275c7846207-828236"></a> 坐标步长 `ActualStrideA` 在此特化采用 `detail::TagToStrideA_t<ActualLayoutA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L581)

<a id="type-210275c7846207-3976ee"></a> 坐标到存储偏移的映射 `LayoutA_Reordered` 随 `CollectiveMainloop` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L582)

<a id="type-4b299ea326c362"></a> **`GemmUniversal3xOperation::update_arguments_`**。条件 `条件分支 (is_sm90_mixed_dtype_mainloop_(MainloopPolicy{}))，条件分支 (wider_operand == Sm90MixedInputWiderOperand::B && is_StrideA_Layout)`。

<a id="type-4b299ea326c362-65b5ff"></a> 坐标到存储偏移的映射 `ActualLayoutA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L580)

<a id="type-4b299ea326c362-828236"></a> 坐标步长 `ActualStrideA` 在此特化采用 `detail::TagToStrideA_t<ActualLayoutA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L581)

<a id="type-4b299ea326c362-3976ee"></a> 坐标到存储偏移的映射 `LayoutA_Reordered` 随 `CollectiveMainloop` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L582)

<a id="type-25b7085480a6e7"></a> **`GemmUniversalAdapter`**。

<a id="type-25b7085480a6e7-d9824d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GetUnderlyingKernel_t<GemmKernel_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L121)

<a id="type-25b7085480a6e7-536a34"></a> `ClusterShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename GemmKernel::DispatchPolicy::ClusterShape{}), size<1>(typename GemmKernel::DispatchPolicy::ClusterShape{}), size<2>(typename GemmKernel::DispatchPolicy::ClusterShape{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L161)

<a id="type-25b7085480a6e7-1493f4"></a> `InstructionShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<1>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<2>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L167)

<a id="type-25b7085480a6e7-5d419e"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<WarpsInMmaM, WarpsInMmaN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L182)

<a id="type-25b7085480a6e7-0b85af"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `GemmKernel::Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L635)

<a id="type-25b7085480a6e7-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L676)

<a id="type-25b7085480a6e7-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L677)

<a id="type-25b7085480a6e7-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L678)

<a id="type-25b7085480a6e7-9dd181"></a> 张量引用将元素 `ElementD` 与实际布局 `LayoutD` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L679)

<a id="type-0e03a14861659f"></a> **`GemmUniversalAdapter`**。

<a id="type-0e03a14861659f-d9824d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GetUnderlyingKernel_t<GemmKernel_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L121)

<a id="type-0e03a14861659f-536a34"></a> `ClusterShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename GemmKernel::DispatchPolicy::ClusterShape{}), size<1>(typename GemmKernel::DispatchPolicy::ClusterShape{}), size<2>(typename GemmKernel::DispatchPolicy::ClusterShape{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L161)

<a id="type-0e03a14861659f-1493f4"></a> `InstructionShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<1>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<2>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L167)

<a id="type-0e03a14861659f-5d419e"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<WarpsInMmaM, WarpsInMmaN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L182)

<a id="type-0e03a14861659f-0b85af"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `GemmKernel::Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L630)

<a id="type-0e03a14861659f-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L671)

<a id="type-0e03a14861659f-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L672)

<a id="type-0e03a14861659f-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L673)

<a id="type-0e03a14861659f-9dd181"></a> 张量引用将元素 `ElementD` 与实际布局 `LayoutD` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L674)

<a id="type-183978b41557ad"></a> **`GemmUniversalAdapter`**。

<a id="type-183978b41557ad-d9824d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GetUnderlyingKernel_t<GemmKernel_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L128)

<a id="type-183978b41557ad-536a34"></a> `ClusterShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename GemmKernel::DispatchPolicy::ClusterShape{}), size<1>(typename GemmKernel::DispatchPolicy::ClusterShape{}), size<2>(typename GemmKernel::DispatchPolicy::ClusterShape{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L168)

<a id="type-183978b41557ad-1493f4"></a> `InstructionShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<1>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<2>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L174)

<a id="type-183978b41557ad-5d419e"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<WarpsInMmaM, WarpsInMmaN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L189)

<a id="type-183978b41557ad-0b85af"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `GemmKernel::Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L647)

<a id="type-183978b41557ad-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L688)

<a id="type-183978b41557ad-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L689)

<a id="type-183978b41557ad-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L690)

<a id="type-183978b41557ad-9dd181"></a> 张量引用将元素 `ElementD` 与实际布局 `LayoutD` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L691)

<a id="type-638d05a19b805e"></a> **`GemmUniversalAdapter`**。

<a id="type-638d05a19b805e-d9824d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GetUnderlyingKernel_t<GemmKernel_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L128)

<a id="type-638d05a19b805e-536a34"></a> `ClusterShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename GemmKernel::DispatchPolicy::ClusterShape{}), size<1>(typename GemmKernel::DispatchPolicy::ClusterShape{}), size<2>(typename GemmKernel::DispatchPolicy::ClusterShape{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L168)

<a id="type-638d05a19b805e-1493f4"></a> `InstructionShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<1>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<2>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L174)

<a id="type-638d05a19b805e-5d419e"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<WarpsInMmaM, WarpsInMmaN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L189)

<a id="type-638d05a19b805e-0b85af"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `GemmKernel::Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L647)

<a id="type-638d05a19b805e-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L688)

<a id="type-638d05a19b805e-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L689)

<a id="type-638d05a19b805e-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L690)

<a id="type-638d05a19b805e-9dd181"></a> 张量引用将元素 `ElementD` 与实际布局 `LayoutD` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L691)

<a id="type-072edd212c4876"></a> **`GemmUniversalAdapter< GemmKernel_, cute::enable_if_t<gemm::detail::IsCutlass3GemmKernel<GemmKernel_>::value>>`**。

<a id="type-072edd212c4876-536a34"></a> `ClusterShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename GemmKernel::DispatchPolicy::ClusterShape{}), size<1>(typename GemmKernel::DispatchPolicy::ClusterShape{}), size<2>(typename GemmKernel::DispatchPolicy::ClusterShape{})>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L133)

<a id="type-072edd212c4876-1493f4"></a> `InstructionShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<1>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<2>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{})>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L139)

<a id="type-072edd212c4876-5d419e"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<WarpsInMmaM, WarpsInMmaN, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L154)

<a id="type-3364427621f7a8"></a> **`GemmUniversalAdapter< GemmKernel_, cute::enable_if_t<not gemm::detail::IsCutlass3GemmKernel<GemmKernel_>::value>>`**。

<a id="type-3364427621f7a8-0b85af"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `GemmKernel::Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L485)

<a id="type-3364427621f7a8-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L526)

<a id="type-3364427621f7a8-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L527)

<a id="type-3364427621f7a8-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L528)

<a id="type-3364427621f7a8-9dd181"></a> 张量引用将元素 `ElementD` 与实际布局 `LayoutD` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L529)

<a id="type-521435448dce3d"></a> **`GemmUniversalBase`**。

<a id="type-521435448dce3d-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_base.h#L79)

<a id="type-521435448dce3d-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_base.h#L84)

<a id="type-521435448dce3d-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_base.h#L89)

<a id="type-521435448dce3d-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_base.h#L90)

<a id="type-06f4e75698a56a"></a> **`GemmUniversalBase`**。

<a id="type-06f4e75698a56a-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/device/gemm_universal_base.h#L79)

<a id="type-06f4e75698a56a-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/device/gemm_universal_base.h#L84)

<a id="type-06f4e75698a56a-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/device/gemm_universal_base.h#L89)

<a id="type-06f4e75698a56a-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/device/gemm_universal_base.h#L90)

<a id="type-a9c1c745a6180c"></a> **`GemmUniversalBase`**。

<a id="type-a9c1c745a6180c-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_base.h#L81)

<a id="type-a9c1c745a6180c-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_base.h#L86)

<a id="type-a9c1c745a6180c-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_base.h#L91)

<a id="type-a9c1c745a6180c-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_base.h#L92)

<a id="type-2a947d561a0751"></a> **`GemmUniversalBase`**。

<a id="type-2a947d561a0751-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_base.h#L79)

<a id="type-2a947d561a0751-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_base.h#L84)

<a id="type-2a947d561a0751-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_base.h#L89)

<a id="type-2a947d561a0751-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_base.h#L90)

<a id="type-b616d9723240bf"></a> **`GemmUniversalBase`**。

<a id="type-b616d9723240bf-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_base.h#L80)

<a id="type-b616d9723240bf-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_base.h#L85)

<a id="type-b616d9723240bf-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_base.h#L90)

<a id="type-b616d9723240bf-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_base.h#L91)

<a id="type-94fb3d81f37119"></a> **`GemmUniversalBlockwise`**。

<a id="type-94fb3d81f37119-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_universal_blockwise.h#L67)

<a id="type-94fb3d81f37119-01bea6"></a> 张量引用将元素 `float` 与实际布局 `LayoutScale` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_universal_blockwise.h#L68)

<a id="type-65e395e527b8ca"></a> **`GemmUniversalStreamk`**。

<a id="type-65e395e527b8ca-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_universal_streamk.h#L82)

<a id="type-7544dda1e1cad6"></a> **`GemmUniversalStreamk`**。

<a id="type-7544dda1e1cad6-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/gemm_universal_streamk.h#L82)

<a id="type-b784954d10d99a"></a> **`GemmUniversalStreamk`**。

<a id="type-b784954d10d99a-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_universal_streamk.h#L82)

<a id="type-e5ff8b68d512be"></a> **`GemmUniversalStreamk`**。

<a id="type-e5ff8b68d512be-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_universal_streamk.h#L82)

<a id="type-6ab6218fb07b10"></a> **`GemmUniversalStreamkWithBroadcast`**。

<a id="type-6ab6218fb07b10-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L253)

<a id="type-6ab6218fb07b10-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L256)

<a id="type-6ab6218fb07b10-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L259)

<a id="type-6ab6218fb07b10-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L260)

<a id="type-a04a9235f18429"></a> **`GemmUniversalStreamkWithBroadcast`**。

<a id="type-a04a9235f18429-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L253)

<a id="type-a04a9235f18429-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L256)

<a id="type-a04a9235f18429-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L259)

<a id="type-a04a9235f18429-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L260)

<a id="type-4e40e679acaa52"></a> **`GemmUniversalStreamkWithBroadcast`**。

<a id="type-4e40e679acaa52-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L253)

<a id="type-4e40e679acaa52-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L256)

<a id="type-4e40e679acaa52-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L259)

<a id="type-4e40e679acaa52-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L260)

<a id="type-dd20456d7c5b23"></a> **`GemmUniversalStreamkWithBroadcast`**。

<a id="type-dd20456d7c5b23-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L253)

<a id="type-dd20456d7c5b23-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L256)

<a id="type-dd20456d7c5b23-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L259)

<a id="type-dd20456d7c5b23-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_streamk_with_broadcast.h#L260)

<a id="type-00ae64341930f5"></a> **`GemmUniversalWithAbsMax`**。

<a id="type-00ae64341930f5-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L271)

<a id="type-00ae64341930f5-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L274)

<a id="type-00ae64341930f5-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L277)

<a id="type-00ae64341930f5-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L278)

<a id="type-58ff133f154b0a"></a> **`GemmUniversalWithAbsMax`**。

<a id="type-58ff133f154b0a-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L271)

<a id="type-58ff133f154b0a-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L274)

<a id="type-58ff133f154b0a-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L277)

<a id="type-58ff133f154b0a-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L278)

<a id="type-ca858f75bca404"></a> **`GemmUniversalWithAbsMax`**。

<a id="type-ca858f75bca404-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L271)

<a id="type-ca858f75bca404-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L274)

<a id="type-ca858f75bca404-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L277)

<a id="type-ca858f75bca404-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_with_absmax.h#L278)

<a id="type-acba04ed8a6acc"></a> **`GemmUniversalWithBroadcast`**。

<a id="type-acba04ed8a6acc-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L253)

<a id="type-acba04ed8a6acc-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L256)

<a id="type-acba04ed8a6acc-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L259)

<a id="type-acba04ed8a6acc-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L260)

<a id="type-1bad3de95e2767"></a> **`GemmUniversalWithBroadcast`**。

<a id="type-1bad3de95e2767-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L253)

<a id="type-1bad3de95e2767-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L256)

<a id="type-1bad3de95e2767-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L259)

<a id="type-1bad3de95e2767-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L260)

<a id="type-82268cfdbff957"></a> **`GemmUniversalWithBroadcast`**。

<a id="type-82268cfdbff957-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L253)

<a id="type-82268cfdbff957-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L256)

<a id="type-82268cfdbff957-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L259)

<a id="type-82268cfdbff957-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L260)

<a id="type-95eff812784f9b"></a> **`GemmUniversalWithBroadcast`**。

<a id="type-95eff812784f9b-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L253)

<a id="type-95eff812784f9b-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L256)

<a id="type-95eff812784f9b-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L259)

<a id="type-95eff812784f9b-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_with_broadcast.h#L260)

<a id="type-05187d7d63cf66"></a> **`GemmWithEpilogueVisitorStreamk`**。

<a id="type-05187d7d63cf66-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_universal_with_visitor_streamk.h#L85)

<a id="type-f98d9900cfcee0"></a> **`GemmWithEpilogueVisitorStreamk`**。

<a id="type-f98d9900cfcee0-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_universal_with_visitor_streamk.h#L85)

<a id="type-cd1e76bca24b0e"></a> **`GemmWithEpilogueVisitorStreamk`**。

<a id="type-cd1e76bca24b0e-abb51e"></a> 累加器表示 `AccumulatorTile` 随 `Mma` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_universal_with_visitor_streamk.h#L85)

<a id="type-5e2d1a2f63c170"></a> **`GemmWithKReduction`**。

<a id="type-5e2d1a2f63c170-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_with_k_reduction.h#L277)

<a id="type-5e2d1a2f63c170-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_with_k_reduction.h#L280)

<a id="type-5e2d1a2f63c170-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_with_k_reduction.h#L283)

<a id="type-5e2d1a2f63c170-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_with_k_reduction.h#L284)

<a id="type-11b438f5f9f2a3"></a> **`GemmWithKReduction`**。

<a id="type-11b438f5f9f2a3-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_with_k_reduction.h#L277)

<a id="type-11b438f5f9f2a3-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_with_k_reduction.h#L280)

<a id="type-11b438f5f9f2a3-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_with_k_reduction.h#L283)

<a id="type-11b438f5f9f2a3-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_with_k_reduction.h#L284)

<a id="type-09017615474ccc"></a> **`GemmWithKReduction`**。

<a id="type-09017615474ccc-e974c6"></a> 坐标到存储偏移的映射 `LayoutGemmKReduction` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_with_k_reduction.h#L78)

<a id="type-fdc8fe83af398f"></a> **`GemmWithKReduction`**。

<a id="type-fdc8fe83af398f-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_with_k_reduction.h#L277)

<a id="type-fdc8fe83af398f-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_with_k_reduction.h#L280)

<a id="type-fdc8fe83af398f-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_with_k_reduction.h#L283)

<a id="type-fdc8fe83af398f-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_with_k_reduction.h#L284)

<a id="type-a5e4c834679d81"></a> **`GemmWithKReduction`**。

<a id="type-a5e4c834679d81-e974c6"></a> 坐标到存储偏移的映射 `LayoutGemmKReduction` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_with_k_reduction.h#L78)

<a id="type-1345849e70582d"></a> **`GemmWithKReduction`**。

<a id="type-1345849e70582d-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_with_k_reduction.h#L277)

<a id="type-1345849e70582d-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_with_k_reduction.h#L280)

<a id="type-1345849e70582d-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_with_k_reduction.h#L283)

<a id="type-1345849e70582d-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_with_k_reduction.h#L284)

<a id="type-20c997284e8957"></a> **`GemmWithKReduction`**。

<a id="type-20c997284e8957-e974c6"></a> 坐标到存储偏移的映射 `LayoutGemmKReduction` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_with_k_reduction.h#L78)

<a id="type-052eb54a9e7a3f"></a> **`GemmWithReductionReference`**。

<a id="type-052eb54a9e7a3f-26f9c5"></a> 元素或操作数表示 `ElementT` 随 `Gemm::GemmKernel::Epilogue` 的关联类型 `ElementTensor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L68)

<a id="type-3f3703409ce3f4"></a> **`GemmWithReductionReference`**。

<a id="type-3f3703409ce3f4-26f9c5"></a> 元素或操作数表示 `ElementT` 随 `Gemm::GemmKernel::Epilogue` 的关联类型 `ElementTensor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L68)

<a id="type-ce8a678a1c9ab3"></a> **`GemmWithReductionReference`**。

<a id="type-ce8a678a1c9ab3-26f9c5"></a> 元素或操作数表示 `ElementT` 随 `Gemm::GemmKernel::Epilogue` 的关联类型 `ElementTensor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L68)

<a id="type-9d174a6c8d9335"></a> **`Gemv`**。

<a id="type-9d174a6c8d9335-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/gemv.h#L106)

<a id="type-5f7612eedf33b8"></a> **`Gemv`**。

<a id="type-5f7612eedf33b8-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv.h#L106)

<a id="type-85911d71a75a68"></a> **`Gemv`**。

<a id="type-85911d71a75a68-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemv.h#L106)

<a id="type-0bedf7626930c5"></a> **`Gemv`**。

<a id="type-0bedf7626930c5-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv.h#L106)

<a id="type-479e358e988c23"></a> **`GemvBlockScaled`**。

<a id="type-479e358e988c23-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L121)

<a id="type-fc30ac77835db4"></a> **`GemvBlockScaled`**。

<a id="type-fc30ac77835db4-b51b96"></a> 张量引用将元素 `ElementA` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L121)

<a id="type-e16806b117bb99"></a> **`GeneralMatrix`**。

<a id="type-e16806b117bb99-c83777"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L1210)

<a id="type-77bd35ddd774e5"></a> **`GeneralMatrix`**。

<a id="type-77bd35ddd774e5-c83777"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L1220)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
