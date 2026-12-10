# PORTABLE · 内核配置如何取值（63）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a2aec86dc9c1f"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8782)

<a id="rule-8535a3ba64c1d"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9920)

<a id="rule-c9e6c288d68d0"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9872)

<a id="rule-1be429c9f9f40"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9897)

<a id="rule-cc07b098c4621"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8542)

<a id="rule-ce56ee11640ef"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9872)

<a id="rule-1e643c73a6fbd"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9897)

<a id="rule-0fa4e2af72960"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types_mixed[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8679)

<a id="rule-a63f58b9f825d"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types_mixed[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9817)

<a id="rule-b7bca13c493d7"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types_mixed[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9769)

<a id="rule-92ccae6d6fc4e"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types_mixed[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9794)

<a id="rule-8e544c0789fda"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types_mixed[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8444)

<a id="rule-1fdecd3e5cd7c"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types_mixed[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9769)

<a id="rule-8d15a40fc6ec2"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types_mixed[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9794)

<a id="rule-2a7ef3f752bf7"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8610)

<a id="rule-d918cec012f56"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9748)

<a id="rule-22e3a9e06e0a3"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9700)

<a id="rule-78136e3e27428"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9725)

<a id="rule-1143be707febe"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9700)

<a id="rule-1e2038a783741"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9725)

<a id="rule-f00e1270a0f6d"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8714)

<a id="rule-34f7ea2c7c9ef"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9852)

<a id="rule-57fa87c878f2c"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9804)

<a id="rule-a18355aa2a083"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9829)

<a id="rule-550cfa74b17f0"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9804)

<a id="rule-3f9baf19ed8fe"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9829)

<a id="rule-1e18b7afe71c9"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[2, 1, 1], [1, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7600)

<a id="rule-4a0f4960a368c"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7668)

<a id="rule-6cbc76c6a6538"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7522)

<a id="rule-36f3d35d62ef1"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7580)

<a id="rule-9b13dbf909694"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7849)

<a id="rule-3082e321bd604"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7907)

<a id="rule-1de866cc8a0e3"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7801)

<a id="rule-ee1baccc164ff"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7859)

<a id="rule-61a8e184cc485"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7826)

<a id="rule-89c375ba95b27"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7884)

<a id="rule-9ca61a9c7bff7"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7611)

<a id="rule-db0a6f489ade2"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7679)

<a id="rule-b067f99926e62"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7801)

<a id="rule-7e1e731b78fcd"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7859)

<a id="rule-264d7871bba1d"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7826)

<a id="rule-e1cb79dc0313e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7884)

<a id="rule-303f8f3dd0901"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7486)

<a id="rule-d3eaca06dab48"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7812)

<a id="rule-f791b53d76cc6"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7764)

<a id="rule-d30c2f52edcfd"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7789)

<a id="rule-70d1990048f63"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7526)

<a id="rule-6c2be0933da61"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7764)

<a id="rule-1a707c62f275f"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7789)

<a id="rule-7d796b717c9f3"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。尺寸 `instruction_sizes_1sm` 取 `[[128, 128, 32], [128, 256, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7530)

<a id="rule-4573f6fe6f1f5"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。尺寸 `instruction_sizes_2sm` 取 `[[256, 128, 32], [256, 256, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7537)

<a id="rule-6058e52e471b1"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7501)

<a id="rule-a0bc9db968ad6"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7827)

<a id="rule-f17d9cb527696"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7779)

<a id="rule-4da4cdd4601aa"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7804)

<a id="rule-35c6c235435ad"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7551)

<a id="rule-83c3e42b2f3a2"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7779)

<a id="rule-76418fabecea7"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7804)

<a id="rule-6afee580d3ae1"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7493)

<a id="rule-89a9e5a72a7fb"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7819)

<a id="rule-c08a6536d6bdb"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7771)

<a id="rule-e1fc4a09fa87e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7796)

<a id="rule-3a0ecee59918e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7771)

<a id="rule-798f4682f1e92"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7796)

<a id="rule-4fff790b9ed2c"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7494)

<a id="rule-bb518241fa886"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7820)

<a id="rule-76a5a4f20fb06"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7772)

<a id="rule-95aaef2bbccc8"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7797)

<a id="rule-a4b0615363750"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7772)

<a id="rule-ae2d9af02b545"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7797)

<a id="rule-5b2bb8422d77b"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7495)

<a id="rule-d6474987828a2"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7821)

<a id="rule-183fb5361b21f"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7773)

<a id="rule-e0ed827914a62"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7798)

<a id="rule-d6b18533edf2a"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7773)

<a id="rule-02183be2e1e35"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7798)

<a id="rule-ab97c10618b62"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7496)

<a id="rule-0c9db1600cc9e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7822)

<a id="rule-0476430d75871"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7774)

<a id="rule-d0f035359fc4c"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7799)

<a id="rule-79a23978cba8f"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7774)

<a id="rule-c7d4d05b15e59"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7799)

<a id="rule-b1f34407ae55b"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7497)

<a id="rule-1aa2680d82754"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7823)

<a id="rule-a49d7cb546123"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7775)

<a id="rule-789df7308efb3"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7800)

<a id="rule-065fcf287ce52"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7775)

<a id="rule-3165c201902f5"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7800)

<a id="rule-0b33a095eb852"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7822)

<a id="rule-caa9bd2681574"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7894)

<a id="rule-b5d3d2266ff03"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7705)

<a id="rule-5624e3b0dda71"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7778)

<a id="rule-000b6485f5cf8"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8033)

<a id="rule-a071d34bf34da"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8106)

<a id="rule-f57600cfeb09c"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7985)

<a id="rule-065c617232c57"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8058)

<a id="rule-930eb47c03c13"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8010)

<a id="rule-b2e358ca6d1c2"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8083)

<a id="rule-33ac61e1d1d62"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7833)

<a id="rule-00e5a66dbc133"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7905)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
