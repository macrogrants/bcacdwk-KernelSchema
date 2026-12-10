# PORTABLE · 内核配置如何取值（55）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8b4455fa97dd5"></a> `GemmWithKReduction`。A 的对齐常量 `kAlignmentA` 取 `AlignmentA`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_with_k_reduction.h#L175)

<a id="rule-08478e19b8d32"></a> `GemmWithKReduction`。B 的对齐常量 `kAlignmentB` 取 `AlignmentB`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_with_k_reduction.h#L176)

<a id="rule-e0bb53b8d5312"></a> `GemmWithKReduction`。B 的对齐常量 `kAlignmentB` 取 `AlignmentB`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_with_k_reduction.h#L176)

<a id="rule-497f5e3ecac26"></a> `GemmWithKReduction`。B 的对齐常量 `kAlignmentB` 取 `AlignmentB`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_with_k_reduction.h#L176)

<a id="rule-6913a8a6cd9ee"></a> `GemmWithKReduction`。B 的对齐常量 `kAlignmentB` 取 `AlignmentB`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_with_k_reduction.h#L176)

<a id="rule-f68718a9c9fcd"></a> `GemmWithKReduction`。C 的对齐常量 `kAlignmentC` 取 `EpilogueOutputOp::kCount`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_with_k_reduction.h#L177)

<a id="rule-f9265f6c5432b"></a> `GemmWithKReduction`。C 的对齐常量 `kAlignmentC` 取 `EpilogueOutputOp::kCount`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_with_k_reduction.h#L177)

<a id="rule-b048ee031cc3b"></a> `GemmWithKReduction`。C 的对齐常量 `kAlignmentC` 取 `EpilogueOutputOp::kCount`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_with_k_reduction.h#L177)

<a id="rule-701662567c9c6"></a> `GemmWithKReduction`。C 的对齐常量 `kAlignmentC` 取 `EpilogueOutputOp::kCount`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_with_k_reduction.h#L177)

<a id="rule-17c1bdc203221"></a> `GemmWithKReduction`。流水级数 `kStages` 取 `Stages`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_with_k_reduction.h#L174)

<a id="rule-459f64b8dc3fa"></a> `GemmWithKReduction`。流水级数 `kStages` 取 `Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_with_k_reduction.h#L174)

<a id="rule-33065144b2c6e"></a> `GemmWithKReduction`。流水级数 `kStages` 取 `Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_with_k_reduction.h#L174)

<a id="rule-67a4eefb81577"></a> `GemmWithKReduction`。流水级数 `kStages` 取 `Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_with_k_reduction.h#L174)

<a id="rule-effa7da41ad03"></a> `GemvBlockScaled`。共享内存配置 `kSmemPerStageA` 取 `kThreadCount * kElementsPerAccess / kPackedElementsA`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L182)

<a id="rule-35806b3decf99"></a> `GemvBlockScaled`。共享内存配置 `kSmemPerStageA` 取 `kThreadCount * kElementsPerAccess / kPackedElementsA`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L182)

<a id="rule-4678c41cbf413"></a> `GemvBlockScaled`。共享内存配置 `kSmemPerStageB` 取 `kThreadsPerRow * kElementsPerAccess / kPackedElementsB`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L184)

<a id="rule-8b6c9c4841fdc"></a> `GemvBlockScaled`。共享内存配置 `kSmemPerStageB` 取 `kThreadsPerRow * kElementsPerAccess / kPackedElementsB`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L184)

<a id="rule-3c95f5f0cf2bb"></a> `GemvBlockScaled`。流水级数 `kStageCount` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L176)

<a id="rule-4181224662737"></a> `GemvBlockScaled`。流水级数 `kStageCount` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L176)

<a id="rule-b8ba96862d15e"></a> `GemvBlockScaled`。线程布局 `kThreadCount` 取 `(kThreadCount_ <= 0) ? 128 : kThreadCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L170)

<a id="rule-c56931a2fecae"></a> `GemvBlockScaled`。线程布局 `kThreadCount` 取 `(kThreadCount_ <= 0) ? 128 : kThreadCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L170)

<a id="rule-10f3c8bfbbf1c"></a> `GemvBlockScaled`。线程数 `kThreadsPerCol` 取 `kThreadCount / kThreadsPerRow`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L174)

<a id="rule-8760f71895c23"></a> `GemvBlockScaled`。线程数 `kThreadsPerCol` 取 `kThreadCount / kThreadsPerRow`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L174)

<a id="rule-ae88d101c06f7"></a> `GemvEpilogueWithScalingFactor::operator()`。线程布局 `kThreadCount` 取 `kThreadsPerCol * kThreadsPerRow`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L85)

<a id="rule-9cd7788a46b2d"></a> `GemvEpilogueWithScalingFactor::operator()`。线程布局 `kThreadCount` 取 `kThreadsPerCol * kThreadsPerRow`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L85)

<a id="rule-ee6820df271c2"></a> `GemvEpilogueWithScalingFactor::operator()`。线程数 `kThreadsPerCol` 取 `ThreadShape::kM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L82)

<a id="rule-1bd66ec90f6cf"></a> `GemvEpilogueWithScalingFactor::operator()`。线程数 `kThreadsPerCol` 取 `ThreadShape::kM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L82)

<a id="rule-15885c1cedb36"></a> `GemvEpilogueWithScalingFactor::operator()`。线程数 `kThreadsPerRow` 取 `ThreadShape::kN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L84)

<a id="rule-8ce83d1dacb40"></a> `GemvEpilogueWithScalingFactor::operator()`。线程数 `kThreadsPerRow` 取 `ThreadShape::kN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L84)

<a id="rule-f3664f7b7deb2"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8984)

<a id="rule-b1f13ba37370c"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9015)

<a id="rule-824f2ed8b2d37"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10124)

<a id="rule-193babc75e2f1"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10155)

<a id="rule-040f2ec4596c9"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10076)

<a id="rule-a85042b7d5132"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10107)

<a id="rule-280fe6da41b7b"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10101)

<a id="rule-b53d8a7f05794"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10132)

<a id="rule-658d56ea4817d"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10076)

<a id="rule-f90406c6540a2"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10107)

<a id="rule-7c09f30d7add2"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10101)

<a id="rule-6246dd05565dc"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10132)

<a id="rule-41510afd45db9"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9003)

<a id="rule-bebecd3723c26"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9034)

<a id="rule-5a1d1f7f69725"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10143)

<a id="rule-1a2fed5e4d5bc"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10174)

<a id="rule-f8196984f461c"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10095)

<a id="rule-3fc0aa7b5e844"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10126)

<a id="rule-ee13c7fb51558"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10120)

<a id="rule-487245d46b21c"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10151)

<a id="rule-b1e31c86b632e"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10095)

<a id="rule-aacf5016a4b42"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10126)

<a id="rule-a77e35af7ad64"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10120)

<a id="rule-8f35f5e1e259b"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10151)

<a id="rule-f7ac4d950f0ed"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8921)

<a id="rule-1fc27b2bc3968"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10060)

<a id="rule-0e79123122743"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10012)

<a id="rule-63f7040809c50"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10037)

<a id="rule-39a0f530bcb6c"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10012)

<a id="rule-e39309c18c97a"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10037)

<a id="rule-cc4e210a93f63"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8931)

<a id="rule-bed986140494f"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10071)

<a id="rule-98eec1c7d97de"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10023)

<a id="rule-3c8b9ad895d4e"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10048)

<a id="rule-0e875b6a52280"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10023)

<a id="rule-13c6637646dce"></a> `GenerateSM100_SparseTensorOp_16b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10048)

<a id="rule-ba1ee4acbf688"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8856)

<a id="rule-0774a19ad73dd"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8887)

<a id="rule-42180936a301a"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9995)

<a id="rule-664a9f79df2fa"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10026)

<a id="rule-a4f04c033f1e6"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9947)

<a id="rule-1a56555df1daa"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9978)

<a id="rule-013c4f4d82df4"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9972)

<a id="rule-d61f1bf8da66a"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10003)

<a id="rule-2396810fadb06"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9947)

<a id="rule-2ce79042c0b34"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9978)

<a id="rule-c8c73216052ee"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9972)

<a id="rule-a1096fbf9366f"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10003)

<a id="rule-c596e63eac157"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8875)

<a id="rule-4c8ab2772407c"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8906)

<a id="rule-2ac5fbbe22855"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10014)

<a id="rule-01b3fff05f40f"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10045)

<a id="rule-f42eda0544362"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9966)

<a id="rule-0ee91ff4fa622"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9997)

<a id="rule-3adf32b447868"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9991)

<a id="rule-2c225046d49ae"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10022)

<a id="rule-ea2faf19e7329"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9966)

<a id="rule-a31271f3fec8a"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9997)

<a id="rule-58430eb27651e"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9991)

<a id="rule-9fbc9ca53ce82"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10022)

<a id="rule-0d68a1ce30575"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8793)

<a id="rule-360ea49ea5736"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9931)

<a id="rule-50d45b330aee2"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9883)

<a id="rule-999611404a1f9"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9908)

<a id="rule-1c1c7722dd223"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9883)

<a id="rule-e0308d9e31e66"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9908)

<a id="rule-831351fed7f0f"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8803)

<a id="rule-1e77b15424725"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9942)

<a id="rule-9ffc6495322a6"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9894)

<a id="rule-79a517d8354b9"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9919)

<a id="rule-a23ed54326346"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9894)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
