# PORTABLE · 内核配置如何取值（65）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-018e3168dde5e"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_1sm` 取 `[[128, 128, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9309)

<a id="rule-3bce033b512a8"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_1sm` 取 `[[128, 128, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9284)

<a id="rule-db53c05fabb0b"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_1sm` 取 `[[128, 128, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9309)

<a id="rule-5b34b9ae9120b"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_2sm` 取 `[[256, 128, 96], [256, 192, 96], [256, 256, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8198)

<a id="rule-18d6969d3eb4c"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_2sm` 取 `[[256, 128, 96], [256, 192, 96], [256, 256, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9336)

<a id="rule-02eb0767f8ef2"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_2sm` 取 `[[256, 128, 96], [256, 192, 96], [256, 256, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9288)

<a id="rule-5bedca65d36f7"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_2sm` 取 `[[256, 128, 96], [256, 192, 96], [256, 256, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9313)

<a id="rule-c4ff9fb30cfe8"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_2sm` 取 `[[256, 128, 96], [256, 192, 96], [256, 256, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9288)

<a id="rule-73fb48ef93fc0"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_2sm` 取 `[[256, 128, 96], [256, 192, 96], [256, 256, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9313)

<a id="rule-6b2fad72f71bd"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8389)

<a id="rule-8b26e246065cf"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8536)

<a id="rule-d853eb895d9a8"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9527)

<a id="rule-3e123045a2871"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9674)

<a id="rule-6df23b78f6534"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9479)

<a id="rule-138e41c1af530"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9626)

<a id="rule-d4ba6298c7e24"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9504)

<a id="rule-62c8bbe39dd91"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9651)

<a id="rule-457cf84fed042"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9479)

<a id="rule-0ebdf49993df9"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9626)

<a id="rule-c8d68792e12e7"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9504)

<a id="rule-17b0a1d89c301"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。分支 `DataTypeSize[data_type['c_type']] == 0`。坐标布局 `layout[2][1]` 取 `256 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9651)

<a id="rule-8b9fed1ef2f72"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11664)

<a id="rule-37c7b611654c8"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11370)

<a id="rule-8d0b87973d059"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11631)

<a id="rule-d322026c0a656"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11370)

<a id="rule-8b1340a68db3b"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11641)

<a id="rule-6e80fef8aaf76"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11716)

<a id="rule-89b4422be5cd7"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11422)

<a id="rule-cd30abdf02cd9"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11683)

<a id="rule-a49fe198afa89"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11422)

<a id="rule-319a91ef933d5"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11693)

<a id="rule-befa8b3fca77b"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11770)

<a id="rule-ce76b232c18f9"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11476)

<a id="rule-d9f3397c2cdd5"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11737)

<a id="rule-2e12c96f5f821"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11476)

<a id="rule-d58e7f6d9a359"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11747)

<a id="rule-0c95b0519e371"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 64], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11650)

<a id="rule-65224fb050a1e"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 64], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11356)

<a id="rule-e1125392ac254"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 64], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11617)

<a id="rule-b2a0d102b3871"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 64], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11356)

<a id="rule-4fb1a1b08bd7f"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 64], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11627)

<a id="rule-3a95411018310"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11654)

<a id="rule-fc4ed08b6010b"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11360)

<a id="rule-1d71fdbbbe80c"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11621)

<a id="rule-dc482cd405ed3"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11360)

<a id="rule-62325f4cc2a76"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11631)

<a id="rule-5a5ee7e5c0236"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 64, 256], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11659)

<a id="rule-d0f9a5c8adeec"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 64, 256], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11365)

<a id="rule-f0ed477b3e21c"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 64, 256], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11626)

<a id="rule-57208a10f8ada"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 64, 256], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11365)

<a id="rule-88326baf124ff"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 64, 256], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11636)

<a id="rule-bb6c4541fa2e0"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120, KernelScheduleType.SparseMxf4TmaWarpSpecializedSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11699)

<a id="rule-f32ab1bbe279a"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120, KernelScheduleType.SparseMxf4TmaWarpSpecializedSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11405)

<a id="rule-19034c1d4b9b5"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120, KernelScheduleType.SparseMxf4TmaWarpSpecializedSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11666)

<a id="rule-35a10d47aafe9"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120, KernelScheduleType.SparseMxf4TmaWarpSpecializedSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11405)

<a id="rule-7854dd209edf1"></a> `GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120, KernelScheduleType.SparseMxf4TmaWarpSpecializedSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11676)

<a id="rule-bf513740e5a50"></a> `GenerateSM120_Sparse_TensorOp_gemm`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10153)

<a id="rule-fafc090dbe5d7"></a> `GenerateSM120_Sparse_TensorOp_gemm`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11791)

<a id="rule-9c91afcdf5802"></a> `GenerateSM120_Sparse_TensorOp_gemm`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11497)

<a id="rule-9d0aaf63b0713"></a> `GenerateSM120_Sparse_TensorOp_gemm`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11758)

<a id="rule-383dfdd1fe199"></a> `GenerateSM120_Sparse_TensorOp_gemm`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11497)

<a id="rule-ea31ed169efa2"></a> `GenerateSM120_Sparse_TensorOp_gemm`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11768)

<a id="rule-0030b56d53c29"></a> `GenerateSM120_Sparse_TensorOp_gemm`。tile 配置 `tile_descriptions_mxf8f6f4` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10194)

<a id="rule-5ddf7bfe3fab4"></a> `GenerateSM120_Sparse_TensorOp_gemm`。tile 配置 `tile_descriptions_mxf8f6f4` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11832)

<a id="rule-709cef52cf96a"></a> `GenerateSM120_Sparse_TensorOp_gemm`。tile 配置 `tile_descriptions_mxf8f6f4` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11538)

<a id="rule-73af2e4853753"></a> `GenerateSM120_Sparse_TensorOp_gemm`。tile 配置 `tile_descriptions_mxf8f6f4` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11799)

<a id="rule-61d14325432cf"></a> `GenerateSM120_Sparse_TensorOp_gemm`。tile 配置 `tile_descriptions_mxf8f6f4` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11538)

<a id="rule-34abe4a5f2b48"></a> `GenerateSM120_Sparse_TensorOp_gemm`。tile 配置 `tile_descriptions_mxf8f6f4` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11809)

<a id="rule-6fd44a2c11309"></a> `GenerateSM120_Sparse_TensorOp_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 256], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10145)

<a id="rule-4c6e561c96384"></a> `GenerateSM120_Sparse_TensorOp_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 256], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11783)

<a id="rule-89e9b750a8ed2"></a> `GenerateSM120_Sparse_TensorOp_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 256], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11489)

<a id="rule-b8e49740baf8d"></a> `GenerateSM120_Sparse_TensorOp_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 256], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11750)

<a id="rule-9e0783b79df25"></a> `GenerateSM120_Sparse_TensorOp_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 256], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11489)

<a id="rule-9ec52d3570731"></a> `GenerateSM120_Sparse_TensorOp_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 256], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11760)

<a id="rule-fab6a8315aed1"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `instruction_sizes_mxf8f6f4` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10159)

<a id="rule-a1c7799bca705"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `instruction_sizes_mxf8f6f4` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11797)

<a id="rule-d736f07aa7ed6"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `instruction_sizes_mxf8f6f4` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11503)

<a id="rule-3cc782123dad1"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `instruction_sizes_mxf8f6f4` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11764)

<a id="rule-4c2c60dbaf065"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `instruction_sizes_mxf8f6f4` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11503)

<a id="rule-8ac7d249ad13d"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `instruction_sizes_mxf8f6f4` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11774)

<a id="rule-ebb6d253ae744"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `tile_sizes` 取 `[[128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10149)

<a id="rule-80e0cb8c76a9e"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `tile_sizes` 取 `[[128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11787)

<a id="rule-ae68255d46096"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `tile_sizes` 取 `[[128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11493)

<a id="rule-f8692a2fa41c0"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `tile_sizes` 取 `[[128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11754)

<a id="rule-7bcd198a3ff23"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `tile_sizes` 取 `[[128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11493)

<a id="rule-f5063e0bd824e"></a> `GenerateSM120_Sparse_TensorOp_gemm`。尺寸 `tile_sizes` 取 `[[128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11764)

<a id="rule-c788c60ef9ff8"></a> `GenerateSM120_Sparse_TensorOp_gemm`。计数 `warp_count` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10155)

<a id="rule-54d9b7131bb45"></a> `GenerateSM120_Sparse_TensorOp_gemm`。计数 `warp_count` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11793)

<a id="rule-a8b3c9999e572"></a> `GenerateSM120_Sparse_TensorOp_gemm`。计数 `warp_count` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11499)

<a id="rule-d8cddea919657"></a> `GenerateSM120_Sparse_TensorOp_gemm`。计数 `warp_count` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11760)

<a id="rule-f72c7bd9f085d"></a> `GenerateSM120_Sparse_TensorOp_gemm`。计数 `warp_count` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11499)

<a id="rule-d29bc4dd643c6"></a> `GenerateSM120_Sparse_TensorOp_gemm`。计数 `warp_count` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11770)

<a id="rule-758f96bb73ea9"></a> `GenerateSM120_Sparse_TensorOp_gemm`。调度 `kernel_schedules` 取 `[KernelScheduleType.F8f6f4SparseTmaWarpSpecializedCooperativeSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10177)

<a id="rule-e37a5855442f8"></a> `GenerateSM120_Sparse_TensorOp_gemm`。调度 `kernel_schedules` 取 `[KernelScheduleType.F8f6f4SparseTmaWarpSpecializedCooperativeSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11815)

<a id="rule-d4adb58e17c5e"></a> `GenerateSM120_Sparse_TensorOp_gemm`。调度 `kernel_schedules` 取 `[KernelScheduleType.F8f6f4SparseTmaWarpSpecializedCooperativeSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11521)

<a id="rule-914dc42077b24"></a> `GenerateSM120_Sparse_TensorOp_gemm`。调度 `kernel_schedules` 取 `[KernelScheduleType.F8f6f4SparseTmaWarpSpecializedCooperativeSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11782)

<a id="rule-5940a93bc1620"></a> `GenerateSM120_Sparse_TensorOp_gemm`。调度 `kernel_schedules` 取 `[KernelScheduleType.F8f6f4SparseTmaWarpSpecializedCooperativeSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11521)

<a id="rule-0a34d55085d68"></a> `GenerateSM120_Sparse_TensorOp_gemm`。调度 `kernel_schedules` 取 `[KernelScheduleType.F8f6f4SparseTmaWarpSpecializedCooperativeSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11792)

<a id="rule-3e0d08c4f94c1"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11551)

<a id="rule-d0ce01cb8bc67"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11257)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
