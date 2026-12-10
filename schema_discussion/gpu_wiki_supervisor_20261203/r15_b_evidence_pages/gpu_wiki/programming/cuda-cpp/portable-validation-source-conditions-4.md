# PORTABLE · 输入与测试条件（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-50e4b63f1d0df"></a> `CuTe_core / Logical_divide`。测试要求 `bool(stride(result) == make_stride( _1{}, make_stride(_64{},_128{})))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L241)

<a id="rule-d63540f3c7b33"></a> 测试要求 `compatible(layoutB, layout<0>(layoutR))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L55)

<a id="rule-2a6befbeaeb50"></a> 测试要求 `compatible(layoutB, layout<0>(layoutR))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L53)

<a id="rule-a1859a63f2724"></a> 测试要求 `compatible(layoutB, layout<0>(layoutR))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L55)

<a id="rule-0cbdc85ddc423"></a> 测试要求 `compatible(layoutB, layout<1>(layoutR))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_product.cpp#L51)

<a id="rule-ff40955c2d265"></a> 测试要求 `compatible(layoutB, layout<1>(layoutR))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_product.cpp#L51)

<a id="rule-b3ba8b180f87f"></a> 测试要求 `compatible(layoutB, layoutR)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/composition.cpp#L59)

<a id="rule-b6639386c9ce2"></a> 测试要求 `compatible(layoutB, layoutR)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/composition.cpp#L61)

<a id="rule-989e613a56707"></a> 测试要求 `compatible(layoutB, layoutR)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/composition.cpp#L61)

<a id="rule-ce8c153dc0f86"></a> `bfloat16_t / host_conversion`。测试要求 `cutlass::bfloat16_t() == 0.0_bf16` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L152)

<a id="rule-b98586c999155"></a> `bfloat16_t / host_conversion`。测试要求 `cutlass::bfloat16_t() == 0.0_bf16` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L152)

<a id="rule-74d64c0863904"></a> `bfloat16_t / host_conversion`。测试要求 `cutlass::bfloat16_t(7) == 7_bf16` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L155)

<a id="rule-bd902bb92d1e5"></a> `bfloat16_t / host_conversion`。测试要求 `cutlass::bfloat16_t(7) == 7_bf16` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L155)

<a id="rule-c080401a0a104"></a> `half_t / host_conversion`。测试要求 `cutlass::half_t() == 0.0_hf` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/half.cu#L60)

<a id="rule-bf068fc7501ec"></a> `half_t / host_conversion`。测试要求 `cutlass::half_t() == 0.0_hf` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/half.cu#L60)

<a id="rule-f596045857d5f"></a> `half_t / host_conversion`。测试要求 `cutlass::half_t(7) == 7_hf` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/half.cu#L63)

<a id="rule-9af22df83cf74"></a> `half_t / host_conversion`。测试要求 `cutlass::half_t(7) == 7_hf` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/half.cu#L63)

<a id="rule-85a6c9d8017b2"></a> `tfloat32_t / host_conversion`。测试要求 `cutlass::tfloat32_t() == 0.0_tf32` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tfloat32.cu#L61)

<a id="rule-51c8f1bdd8e0f"></a> `tfloat32_t / host_conversion`。测试要求 `cutlass::tfloat32_t() == 0.0_tf32` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tfloat32.cu#L61)

<a id="rule-179c33e9ebc99"></a> `tfloat32_t / host_conversion`。测试要求 `cutlass::tfloat32_t(7) == 7_tf32` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tfloat32.cu#L64)

<a id="rule-a3eda0f41dc27"></a> `tfloat32_t / host_conversion`。测试要求 `cutlass::tfloat32_t(7) == 7_tf32` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tfloat32.cu#L64)

<a id="rule-67f4ac3c18877"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(shape<0>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L191)

<a id="rule-61e2eb45a6eac"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(shape<0>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L205)

<a id="rule-b716772095fa3"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(shape<0>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L189)

<a id="rule-2aa1598ff1793"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(shape<0>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L203)

<a id="rule-b273b898fb99e"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(shape<0>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L191)

<a id="rule-fc82d6d7d0338"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(shape<0>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L205)

<a id="rule-309d00e297f40"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(shape<0>(result) == Int<48>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L226)

<a id="rule-4247f231febf4"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(shape<0>(result) == Int<48>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L224)

<a id="rule-4de7be41d3140"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(shape<0>(result) == Int<48>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L226)

<a id="rule-7a3d30c0d3fa0"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<0>(result) == Int<1>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L192)

<a id="rule-8c1fb500ec84d"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<0>(result) == Int<1>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L206)

<a id="rule-ee51c027a48cb"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<0>(result) == Int<1>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L227)

<a id="rule-113dfaaa86c52"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<0>(result) == Int<1>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L190)

<a id="rule-44cf98dc5d628"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<0>(result) == Int<1>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L204)

<a id="rule-9a6b6087b23ac"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<0>(result) == Int<1>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L225)

<a id="rule-f6174d13171ef"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<0>(result) == Int<1>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L192)

<a id="rule-70446ed4fb8f7"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<0>(result) == Int<1>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L206)

<a id="rule-f15b82869ae5d"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<0>(result) == Int<1>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L227)

<a id="rule-85ec9ddb7fe96"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<1>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L194)

<a id="rule-000ce96b917bb"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<1>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L208)

<a id="rule-dd717ca29b58a"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<1>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L192)

<a id="rule-115929334ac9a"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<1>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L206)

<a id="rule-5687707acf6a2"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<1>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L194)

<a id="rule-a5d57bfe91bbc"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<1>(result) == Int<32>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L208)

<a id="rule-06f0e483fc275"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<1>(result) == Int<48>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L229)

<a id="rule-010487d481ccf"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<1>(result) == Int<48>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L227)

<a id="rule-a20eb2888c994"></a> `CuTe_core / Logical_divide`。测试要求 `decltype(stride<1>(result) == Int<48>{})::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L229)

<a id="rule-533eebb48dd51"></a> `CuTe_core / Compare_simple_2d_GenColMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L50)

<a id="rule-18f8f5d9fe0b7"></a> `CuTe_core / Compare_simple_2d_GenRowMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L73)

<a id="rule-c10b7a59e5b6f"></a> `CuTe_core / Compare_simple_3d_GenColMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L95)

<a id="rule-a623c08028add"></a> `CuTe_core / Compare_simple_3d_GenRowMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L117)

<a id="rule-5fba23dbef8be"></a> `CuTe_core / Compare_hierarchical_3d_GenColMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L139)

<a id="rule-a3e7365043854"></a> `CuTe_core / Compare_hierarchical_3d_GenRowMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L159)

<a id="rule-4021cac1eb815"></a> `CuTe_core / Compare_simple_2d_GenColMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L50)

<a id="rule-8f9cfb0bfdc79"></a> `CuTe_core / Compare_simple_2d_GenRowMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L73)

<a id="rule-1e07fd63c486c"></a> `CuTe_core / Compare_simple_3d_GenColMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L95)

<a id="rule-89dffa147fb1a"></a> `CuTe_core / Compare_simple_3d_GenRowMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L117)

<a id="rule-64ac264cec15e"></a> `CuTe_core / Compare_hierarchical_3d_GenColMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L139)

<a id="rule-acb611b55249b"></a> `CuTe_core / Compare_hierarchical_3d_GenRowMajor`。测试要求 `elem_less(coord_i, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L159)

<a id="rule-573521923aa48"></a> `CuTe_core / Compare_simple_2d_GenColMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L55)

<a id="rule-b59180303948a"></a> `CuTe_core / Compare_simple_2d_GenRowMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L77)

<a id="rule-5a32b1988f90c"></a> `CuTe_core / Compare_simple_3d_GenColMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L99)

<a id="rule-4ece3a09a82c0"></a> `CuTe_core / Compare_simple_3d_GenRowMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L121)

<a id="rule-3459a58891c30"></a> `CuTe_core / Compare_hierarchical_3d_GenColMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L143)

<a id="rule-25ffc2d24cd66"></a> `CuTe_core / Compare_hierarchical_3d_GenRowMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/compare.cpp#L163)

<a id="rule-300be47bbaaca"></a> `CuTe_core / Compare_simple_2d_GenColMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L55)

<a id="rule-17c4cff043a53"></a> `CuTe_core / Compare_simple_2d_GenRowMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L77)

<a id="rule-4c4a087439ad1"></a> `CuTe_core / Compare_simple_3d_GenColMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L99)

<a id="rule-ee71fba4bb06f"></a> `CuTe_core / Compare_simple_3d_GenRowMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L121)

<a id="rule-b17299c7d9913"></a> `CuTe_core / Compare_hierarchical_3d_GenColMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L143)

<a id="rule-d93958f78a158"></a> `CuTe_core / Compare_hierarchical_3d_GenRowMajor`。测试要求 `elem_less(coord_j, shape(layout))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compare.cpp#L163)

<a id="rule-f79ff1c6cdf82"></a> 测试要求 `equal` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L125)

<a id="rule-64adecd5c395e"></a> 测试要求 `equal` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L125)

<a id="rule-f97da269a01ee"></a> 测试要求 `equal` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L138)

<a id="rule-ca97259563e52"></a> 测试要求 `equal` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L138)

<a id="rule-cc2ee3a24afa6"></a> 测试要求 `evenly_divides(layoutA, layoutR)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/domain_distribute.cpp#L57)

<a id="rule-357b5f2e69ca8"></a> 测试要求 `evenly_divides(layoutA, layoutR)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/domain_distribute.cpp#L57)

<a id="rule-9ea4f630a203e"></a> 测试要求 `evenly_divides(layoutB, size(layoutR))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/domain_distribute.cpp#L56)

<a id="rule-434812a49da5d"></a> 测试要求 `evenly_divides(layoutB, size(layoutR))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/domain_distribute.cpp#L56)

<a id="rule-45e022677fbc9"></a> `Epilogue_thread_linear_combination / device_side_f16_f32_value`。测试要求 `expected == got` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination.cu#L81)

<a id="rule-d485fb6469126"></a> `Epilogue_thread_linear_combination / device_side_f16_f32_ptr`。测试要求 `expected == got` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination.cu#L125)

<a id="rule-04cffb4afa4fd"></a> `Epilogue_thread_linear_combination_gelu / device_side_f16_f16_ptr`。测试要求 `expected == got` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination.cu#L163)

<a id="rule-34033fcf47311"></a> `Epilogue_thread_linear_combination_gelu_taylor / device_side_f16_f16_ptr`。测试要求 `expected == got` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/linear_combination.cu#L200)

<a id="rule-a6e457598ad20"></a> `Epilogue_thread_linear_combination / device_side_f16_f32_value`。测试要求 `expected == got` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination.cu#L81)

<a id="rule-1ab3b6110c626"></a> `Epilogue_thread_linear_combination / device_side_f16_f32_ptr`。测试要求 `expected == got` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination.cu#L125)

<a id="rule-c13100ca3428d"></a> `Epilogue_thread_linear_combination_gelu / device_side_f16_f16_ptr`。测试要求 `expected == got` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination.cu#L163)

<a id="rule-3cdff2a4c69eb"></a> `Epilogue_thread_linear_combination_gelu_taylor / device_side_f16_f16_ptr`。测试要求 `expected == got` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/linear_combination.cu#L200)

<a id="rule-cb87c91d38515"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_2d_d, tuple_2d_d) == 80` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L187)

<a id="rule-e9c24adf8d1d0"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_2d_d, tuple_2d_d) == 80` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L187)

<a id="rule-399990c1d5f7c"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_2d_d, tuple_2d_d) == 80` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L187)

<a id="rule-42f15431bac80"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_2d_m, tuple_2d_m) == 80` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L190)

<a id="rule-7e9cf784f728c"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_2d_m, tuple_2d_m) == 80` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L190)

<a id="rule-39a993e4fbafc"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_2d_m, tuple_2d_m) == 80` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L190)

<a id="rule-82762812652a9"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3d_d, tuple_3d_d) == 84` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L198)

<a id="rule-8c10fd49672a6"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3d_d, tuple_3d_d) == 84` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L198)

<a id="rule-50878529121d1"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3d_d, tuple_3d_d) == 84` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L198)

<a id="rule-05d47c0600aa9"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3d_m, tuple_3d_m) == 84` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L201)

<a id="rule-c0fba487d9f17"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3d_m, tuple_3d_m) == 84` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L201)

<a id="rule-a83244581c8c4"></a> `CuTe_core / Tuple`。测试要求 `inner_product(tuple_3d_m, tuple_3d_m) == 84` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L201)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
