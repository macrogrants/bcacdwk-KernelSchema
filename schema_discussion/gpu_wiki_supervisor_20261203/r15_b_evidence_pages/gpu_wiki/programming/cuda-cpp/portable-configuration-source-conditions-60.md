# PORTABLE · 内核配置如何取值（60）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1d2ee5d6fc5af"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9189)

<a id="rule-2c56ff8401be7"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9164)

<a id="rule-cf016bcae3252"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9189)

<a id="rule-e552b4893b6b4"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。几何形状 `shapes_1sm` 取 `[(128, 64, 64), (128, 128, 64), (128, 192, 64), (128, 256, 64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9179)

<a id="rule-8cc9838a9064b"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。几何形状 `shapes_1sm` 取 `[(128, 64, 64), (128, 128, 64), (128, 192, 64), (128, 256, 64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9131)

<a id="rule-69c0dfa1ac779"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。几何形状 `shapes_1sm` 取 `[(128, 64, 64), (128, 128, 64), (128, 192, 64), (128, 256, 64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9156)

<a id="rule-258f583b9a1b0"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。几何形状 `shapes_1sm` 取 `[(128, 64, 64), (128, 128, 64), (128, 192, 64), (128, 256, 64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9131)

<a id="rule-ec17660fca71d"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。几何形状 `shapes_1sm` 取 `[(128, 64, 64), (128, 128, 64), (128, 192, 64), (128, 256, 64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9156)

<a id="rule-1f7089d19b7f0"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9298)

<a id="rule-177f6e7fd4a29"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9250)

<a id="rule-e9e7133dd0e1a"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9275)

<a id="rule-c0c095dc6fc39"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9250)

<a id="rule-4486fd3b5246e"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9275)

<a id="rule-6a361f30b4ee8"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9175)

<a id="rule-a6cf91289a51e"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9127)

<a id="rule-5b15358639f4f"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9152)

<a id="rule-7d4fc0e5ea679"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9127)

<a id="rule-f545dad4acd34"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9152)

<a id="rule-8da1315804221"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8099)

<a id="rule-7dfd2b30966d9"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8218)

<a id="rule-3f67d1efed66b"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7936)

<a id="rule-5a5236fb0db2b"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8061)

<a id="rule-8f2e088f5d20d"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8265)

<a id="rule-d9a0c307e8c15"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8394)

<a id="rule-bb027d7b2b257"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8217)

<a id="rule-3f4c5ae52167e"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8346)

<a id="rule-f223085e6ac15"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8242)

<a id="rule-f30913716f8e1"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8371)

<a id="rule-800b5e6ac10f9"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8110)

<a id="rule-7b40cc550d1ac"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8229)

<a id="rule-dad6bf2aec521"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8217)

<a id="rule-45acdd753897a"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8346)

<a id="rule-42e73a183f6d8"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8242)

<a id="rule-79a97897b3f85"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8371)

<a id="rule-7ce59e5a1907f"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8032)

<a id="rule-af91b79169a64"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8156)

<a id="rule-db71cbd6e45e6"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8361)

<a id="rule-8e860f8e1ffc2"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8489)

<a id="rule-dd9ece40b9029"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8313)

<a id="rule-8eb0383c54929"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8441)

<a id="rule-f98533a345a11"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8338)

<a id="rule-294c2e8987380"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8466)

<a id="rule-61ca09b5476a4"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8195)

<a id="rule-0eebc1c7f339d"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8314)

<a id="rule-9c38d0acca8e2"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8313)

<a id="rule-90efcee67ca44"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8441)

<a id="rule-5d35e50f1f860"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8338)

<a id="rule-a8b47fa4db2cc"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8466)

<a id="rule-6be218b6397d7"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 32], [LayoutType.ColumnMajor, 32], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8003)

<a id="rule-efe9d4a9cd11e"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_1sm` 取 `[[128, 128, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8007)

<a id="rule-4ad90d6bd94d4"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_2sm` 取 `[[256, 128, 64], [256, 192, 64], [256, 256, 64]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8011)

<a id="rule-3fc33d328740e"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7900)

<a id="rule-510454ffd06e7"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8228)

<a id="rule-35a37f1ddaafc"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8180)

<a id="rule-9be39a4bfc081"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8205)

<a id="rule-21bbaff18ba46"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8180)

<a id="rule-57d6f99a83f16"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8205)

<a id="rule-aab4e61c4cc45"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7901)

<a id="rule-72e17226284bb"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8229)

<a id="rule-08450e64dbefb"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8181)

<a id="rule-2c7ff0c1a39b8"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8206)

<a id="rule-d16f2d6b5c460"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8181)

<a id="rule-e5a403cea35d6"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8206)

<a id="rule-54f9bef85c596"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7902)

<a id="rule-cb7958cab9c80"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8230)

<a id="rule-f8ff27975e970"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8182)

<a id="rule-8e3f78ca12eb0"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8207)

<a id="rule-b07ae9f7be773"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8182)

<a id="rule-a478f95f8a10e"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8207)

<a id="rule-3df9588c76c27"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7903)

<a id="rule-f5adf1487e532"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8231)

<a id="rule-1650eb972c1ec"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8183)

<a id="rule-2b2e3563d660f"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8208)

<a id="rule-2cefab58c0425"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8183)

<a id="rule-e9d81cfb9f605"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8208)

<a id="rule-ce144fb56a8c6"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7904)

<a id="rule-760b033ae4999"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8232)

<a id="rule-31591c99916b2"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8184)

<a id="rule-5829840e87d6e"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8209)

<a id="rule-c564711f87ba2"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8184)

<a id="rule-27969a6ce505c"></a> `GenerateSM100_TensorOp_fp4_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8209)

<a id="rule-6bd918e70bf27"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7508)

<a id="rule-d79b74c6a7366"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7485)

<a id="rule-715391644da21"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7485)

<a id="rule-60206d3b9c8ec"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7485)

<a id="rule-6ddecbc81029b"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7485)

<a id="rule-322277560f63c"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。tile 配置 `_sm100_epilogue_tile_n_divisibility` 取 `{(DataType.void, DataType.f16): 64, (DataType.void, DataType.bf16): 64}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7519)

<a id="rule-820f5ac6cebf4"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。tile 配置 `_sm100_epilogue_tile_n_divisibility` 取 `{(DataType.void, DataType.f16): 64, (DataType.void, DataType.bf16): 64}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7496)

<a id="rule-0355464352ec9"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。tile 配置 `_sm100_epilogue_tile_n_divisibility` 取 `{(DataType.void, DataType.f16): 64, (DataType.void, DataType.bf16): 64}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7496)

<a id="rule-28a55187ad19f"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。tile 配置 `filtered_tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7646)

<a id="rule-4d513c934e74b"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。tile 配置 `filtered_tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7623)

<a id="rule-155f9ee995546"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。tile 配置 `filtered_tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7623)

<a id="rule-a57ac9784dda1"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7525)

<a id="rule-aad67cee18f22"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7493)

<a id="rule-cb41648d5b330"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7502)

<a id="rule-69ab759941143"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7493)

<a id="rule-384c6cef26fb6"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7502)

<a id="rule-6fa2dd5c42238"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7510)

<a id="rule-68909945fe4e1"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7487)

<a id="rule-5a47df7adba19"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7487)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
