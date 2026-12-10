# PORTABLE · 内核配置如何取值（66）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-602ac690d1b75"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11518)

<a id="rule-93eca84d1eed8"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11257)

<a id="rule-04cab67d404a2"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11528)

<a id="rule-23b0997149d8b"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11595)

<a id="rule-118ae6a83e348"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11301)

<a id="rule-81a4f15827e4e"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11562)

<a id="rule-0c6252fa88428"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11301)

<a id="rule-57d2d0e31c077"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11572)

<a id="rule-cce99782b1d1d"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11635)

<a id="rule-b07a82897061e"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11341)

<a id="rule-5176976a70b19"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11602)

<a id="rule-be437cab13117"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11341)

<a id="rule-3e54be9b0eca7"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11612)

<a id="rule-931e76fa22687"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11538)

<a id="rule-473d4c87bc7ae"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11244)

<a id="rule-e8a32f3a171ae"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11505)

<a id="rule-7d4c0097af3dd"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11244)

<a id="rule-ceedd1f96b9cb"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11515)

<a id="rule-8a5a9baaf08c3"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11542)

<a id="rule-44975acb91394"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11248)

<a id="rule-ac87e83c862b9"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11509)

<a id="rule-ba25d4aa7698e"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11248)

<a id="rule-e89652ce67ca0"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11519)

<a id="rule-cfc0f0c45bdb4"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 64, 256], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11546)

<a id="rule-ec8e223ba8daa"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 64, 256], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11252)

<a id="rule-1318a422c7c6b"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 64, 256], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11513)

<a id="rule-5d6f7a8333cd3"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 64, 256], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11252)

<a id="rule-9bf82b2d72a0a"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 64, 256], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11523)

<a id="rule-f81d4511e9637"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.SparseMxf8f6f4TmaWarpSpecializedAcc2x4Sm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11580)

<a id="rule-4bef70ac0bf0b"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.SparseMxf8f6f4TmaWarpSpecializedAcc2x4Sm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11286)

<a id="rule-0bf9d1c71c770"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.SparseMxf8f6f4TmaWarpSpecializedAcc2x4Sm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11547)

<a id="rule-f1035580e71b6"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.SparseMxf8f6f4TmaWarpSpecializedAcc2x4Sm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11286)

<a id="rule-00d4ea1cf0e78"></a> `GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.SparseMxf8f6f4TmaWarpSpecializedAcc2x4Sm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11557)

<a id="rule-33ee8913b1056"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9983)

<a id="rule-cbeb2b24a5d24"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11370)

<a id="rule-6966cbd7b41e3"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11081)

<a id="rule-514c2ef3e80f4"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11337)

<a id="rule-6bb9959dc2c74"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11081)

<a id="rule-638960206ee68"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11347)

<a id="rule-5bd17c356e839"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10047)

<a id="rule-434cf0071d958"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11435)

<a id="rule-2e01c63499a19"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11145)

<a id="rule-3881321f177b3"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11402)

<a id="rule-f04c69386a3ee"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11145)

<a id="rule-bd265b85261cc"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11412)

<a id="rule-e75a74ebc1913"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10132)

<a id="rule-fb98c3d5b3d15"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11524)

<a id="rule-a33d3f62ae5f0"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11230)

<a id="rule-83692e61eac59"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11491)

<a id="rule-b2bf3db59d175"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11230)

<a id="rule-1d5f7bd290df6"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11501)

<a id="rule-f80d3533f3e21"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9964)

<a id="rule-0d268cf9da8e3"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11343)

<a id="rule-7b12ac3fc90c1"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11062)

<a id="rule-032f6cd5640e9"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11318)

<a id="rule-4a1f61f7fd4b7"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11062)

<a id="rule-2b03ec658408a"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11320)

<a id="rule-b2f9a1d616d37"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9968)

<a id="rule-65c833ac6e113"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11347)

<a id="rule-072dc5c88d8d7"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11066)

<a id="rule-a82a4927dc38b"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11322)

<a id="rule-bb6808f2ddf9b"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11066)

<a id="rule-4dcc8c7f043f6"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11324)

<a id="rule-6692397ba8ec0"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_cooperative` 取 `[[128, 128, 128], [128, 128, 256], [256, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9972)

<a id="rule-64711e40e4519"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_cooperative` 取 `[[128, 128, 128], [128, 128, 256], [256, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11070)

<a id="rule-8fb95b7a0652b"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_cooperative` 取 `[[128, 128, 128], [128, 128, 256], [256, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11326)

<a id="rule-797964e7ac2c0"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_cooperative` 取 `[[128, 128, 128], [128, 128, 256], [256, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11070)

<a id="rule-9488739d97121"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_cooperative` 取 `[[128, 32, 128], [128, 32, 256], [128, 64, 128], [128, 64, 256], [128, 128, 128], [128, 128, 256], [256, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11351)

<a id="rule-059027648adc5"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_cooperative` 取 `[[128, 32, 128], [128, 32, 256], [128, 64, 128], [128, 64, 256], [128, 128, 128], [128, 128, 256], [256, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11328)

<a id="rule-4045c50b378cd"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_pingpong` 取 `[[128, 128, 128], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9978)

<a id="rule-a507320c34aa9"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_pingpong` 取 `[[128, 128, 128], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11076)

<a id="rule-5927ab1a18ab8"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_pingpong` 取 `[[128, 128, 128], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11332)

<a id="rule-f9713adfd2784"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_pingpong` 取 `[[128, 128, 128], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11076)

<a id="rule-93743819425bd"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_pingpong` 取 `[[128, 32, 128], [128, 32, 256], [128, 64, 128], [128, 64, 256], [128, 128, 128], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11361)

<a id="rule-f44659147a85b"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes_pingpong` 取 `[[128, 32, 128], [128, 32, 256], [128, 64, 128], [128, 64, 256], [128, 128, 128], [128, 128, 256]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11338)

<a id="rule-8c1ec5250a7b5"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `tile_sizes_pingpong if is_pingpong(kernel_schedule) else tile_sizes_cooperative`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10048)

<a id="rule-ee2e02da396d1"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `tile_sizes_pingpong if is_pingpong(kernel_schedule) else tile_sizes_cooperative`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11437)

<a id="rule-3388d7c676def"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `tile_sizes_pingpong if is_pingpong(kernel_schedule) else tile_sizes_cooperative`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11146)

<a id="rule-84ab4bb146af6"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `tile_sizes_pingpong if is_pingpong(kernel_schedule) else tile_sizes_cooperative`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11404)

<a id="rule-4362bbd7e1a79"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `tile_sizes_pingpong if is_pingpong(kernel_schedule) else tile_sizes_cooperative`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11146)

<a id="rule-fe878c416fd9f"></a> `GenerateSM120_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `tile_sizes_pingpong if is_pingpong(kernel_schedule) else tile_sizes_cooperative`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11414)

<a id="rule-5aba80696412d"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10283)

<a id="rule-1e3cc24348566"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11921)

<a id="rule-d99296eb5ea79"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11627)

<a id="rule-591a9e4194ed3"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11888)

<a id="rule-3758062583204"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11627)

<a id="rule-4d115c8a972bf"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11898)

<a id="rule-99ef1527db752"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10324)

<a id="rule-f34c809f0620e"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11962)

<a id="rule-ed8dc2cf9f293"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11668)

<a id="rule-11959e80ea117"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11929)

<a id="rule-62daac5dc96c7"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11668)

<a id="rule-3e60c9f2af0bf"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11939)

<a id="rule-2bf92b1a8d54a"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `cooperative_tile_sizes` 取 `[[128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10253)

<a id="rule-fc782193a807b"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `cooperative_tile_sizes` 取 `[[128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11891)

<a id="rule-363235bb83652"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `cooperative_tile_sizes` 取 `[[128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11597)

<a id="rule-fd93f67263a12"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `cooperative_tile_sizes` 取 `[[128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11858)

<a id="rule-9a86f3e797409"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `cooperative_tile_sizes` 取 `[[128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11597)

<a id="rule-e23cb666c6a69"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `cooperative_tile_sizes` 取 `[[128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11868)

<a id="rule-a2a26ce3ffaac"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10287)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
