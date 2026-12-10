# PORTABLE · 内核配置如何取值（81）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2eb956465077a"></a> `GenerateSM90_TensorOp_int8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L5608)

<a id="rule-b8199aba80735"></a> `GenerateSM90_TensorOp_int8_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L5608)

<a id="rule-e2e3d242892b3"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[0][1]` 取 `alignment_bits // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6033)

<a id="rule-46125aab68d75"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[0][1]` 取 `alignment_bits // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6050)

<a id="rule-956e9b824b4ed"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[0][1]` 取 `alignment_bits // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6050)

<a id="rule-f2ae9c774256d"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[0][1]` 取 `alignment_bits // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6050)

<a id="rule-93f3d54272528"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[0][1]` 取 `alignment_bits // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5953)

<a id="rule-f88fe68d10674"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[0][1]` 取 `alignment_bits // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6050)

<a id="rule-07893410c9c4a"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[0][1]` 取 `alignment_bits // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6050)

<a id="rule-036c6adf0996f"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[1][1]` 取 `alignment_bits // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6034)

<a id="rule-b545f3a34f161"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[1][1]` 取 `alignment_bits // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6051)

<a id="rule-55f11868551c7"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[1][1]` 取 `alignment_bits // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6051)

<a id="rule-ba7d6fb943fb3"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[1][1]` 取 `alignment_bits // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6051)

<a id="rule-057c9929bc2bb"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[1][1]` 取 `alignment_bits // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5954)

<a id="rule-2a31b01d6c2c3"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[1][1]` 取 `alignment_bits // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6051)

<a id="rule-810d33a9a91fc"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[1][1]` 取 `alignment_bits // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6051)

<a id="rule-9a025d5ea15eb"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[2][1]` 取 `alignment_bits // DataTypeSize[data_type['c_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6035)

<a id="rule-6dd69d66d5d14"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[2][1]` 取 `alignment_bits // DataTypeSize[data_type['c_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6052)

<a id="rule-5d2e24c3d8e2a"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[2][1]` 取 `alignment_bits // DataTypeSize[data_type['c_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6052)

<a id="rule-c6da7e25c96a5"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[2][1]` 取 `alignment_bits // DataTypeSize[data_type['c_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6052)

<a id="rule-981e4410f13ba"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[2][1]` 取 `alignment_bits // DataTypeSize[data_type['c_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5955)

<a id="rule-1053a51d11c10"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[2][1]` 取 `alignment_bits // DataTypeSize[data_type['c_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6052)

<a id="rule-949f5409ef827"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layout[2][1]` 取 `alignment_bits // DataTypeSize[data_type['c_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6052)

<a id="rule-8c2fa9ed35891"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L5972)

<a id="rule-23a343b48a16e"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L5989)

<a id="rule-b154821b4220c"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L5989)

<a id="rule-849034478e9c2"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L5989)

<a id="rule-903b0f3612a74"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5898)

<a id="rule-cfa8780799768"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L5989)

<a id="rule-86146e778accf"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 16]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L5989)

<a id="rule-bc39e77d549e9"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。对齐要求 `alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6032)

<a id="rule-18f6a9e91d576"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。对齐要求 `alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6049)

<a id="rule-82f3018970092"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。对齐要求 `alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6049)

<a id="rule-300625f33765a"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。对齐要求 `alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6049)

<a id="rule-57ceedc33b64d"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。对齐要求 `alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5952)

<a id="rule-2dd4b868b21a1"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。对齐要求 `alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6049)

<a id="rule-22d88784c835f"></a> `GenerateSM90_TensorOp_mixed_dtype_WGMMA_gemm`。对齐要求 `alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6049)

<a id="rule-a81557c2283f8"></a> `GetSmemSize.get_visitor_size`。对齐要求 `max_alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/smem_size_calculator.py#L155)

<a id="rule-0c774961d0b04"></a> `GetSmemSize.get_visitor_size`。对齐要求 `max_alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L270)

<a id="rule-cd9d8fb7750b3"></a> `GetSmemSize.get_visitor_size`。对齐要求 `max_alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L270)

<a id="rule-2147fb6f445d5"></a> `GetSmemSize.sm100_epilogue_tile`。tile 配置 `cta_tile` 取 `(tile_description.blackwell_threadblock_shape[0], tile_description.blackwell_threadblock_shape[1])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L155)

<a id="rule-e8fc5ba67c4a4"></a> `GetSmemSize.sm100_epilogue_tile`。tile 配置 `cta_tile` 取 `(tile_description.blackwell_threadblock_shape[0], tile_description.blackwell_threadblock_shape[1])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L155)

<a id="rule-1d21900142114"></a> `GetSmemSize.sm100_epilogue_tile`。tile 配置 `epilogue_tile_mn` 取 `(tile_m, tile_n_size)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L228)

<a id="rule-461a30c1d79b0"></a> `GetSmemSize.sm100_epilogue_tile`。tile 配置 `epilogue_tile_mn` 取 `(tile_m, tile_n_size)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L228)

<a id="rule-5bf00a7ae050f"></a> `GetSmemSize.sm100_epilogue_tile`。尺寸 `tile_n_size` 取 `N // WarpN * WarpN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L226)

<a id="rule-6dd5026be2a44"></a> `GetSmemSize.sm100_epilogue_tile`。尺寸 `tile_n_size` 取 `N // WarpN * WarpN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L226)

<a id="rule-11e9488ee425d"></a> `GetSmemSize.sm100_epilogue_tile`。分支 `tile_description.is_2sm`。tile 配置 `cta_tile` 取 `(cta_tile[0] // 2, cta_tile[1])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L159)

<a id="rule-ab4b9741c323d"></a> `GetSmemSize.sm100_epilogue_tile`。分支 `tile_description.is_2sm`。tile 配置 `cta_tile` 取 `(cta_tile[0] // 2, cta_tile[1])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L159)

<a id="rule-c44eeb164dc18"></a> `GetSmemSize.sm100_epilogue_tile`。分支 `tile_description.is_2sm and mma_tile[0] == 128`。warp 数 `tmem_warps` 取 `(2, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L162)

<a id="rule-651e8634e268c"></a> `GetSmemSize.sm100_epilogue_tile`。分支 `tile_description.is_2sm and mma_tile[0] == 128`。warp 数 `tmem_warps` 取 `(2, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L162)

<a id="rule-f2622217f0654"></a> `GetSmemSize.sm100_epilogue_tile`。分支 `非（self.dag_ir.has_node('C')）`。尺寸 `element_c_size` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L171)

<a id="rule-454f6d346c869"></a> `GetSmemSize.sm100_epilogue_tile`。分支 `非（self.dag_ir.has_node('C')）`。尺寸 `element_c_size` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L171)

<a id="rule-f8b19f19c4b4f"></a> `GetSmemSize.sm100_epilogue_tile`。分支 `非（tile_description.is_2sm and mma_tile[0] == 128）`。warp 数 `tmem_warps` 取 `(4, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L164)

<a id="rule-87136a1e18073"></a> `GetSmemSize.sm100_epilogue_tile`。分支 `非（tile_description.is_2sm and mma_tile[0] == 128）`。warp 数 `tmem_warps` 取 `(4, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L164)

<a id="rule-b3f28b4227e87"></a> `GetSmemSize.sm90_epilogue_tile`。流水级数 `stages_c` 取 `max(epi_tiles, stages_d + 1) if reuse_smem_c else epi_tiles`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/smem_size_calculator.py#L83)

<a id="rule-b4f4777fe67f2"></a> `GetSmemSize.sm90_epilogue_tile`。流水级数 `stages_c` 取 `max(epi_tiles, stages_d + 1) if reuse_smem_c else epi_tiles`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L88)

<a id="rule-901ec871ae2b2"></a> `GetSmemSize.sm90_epilogue_tile`。流水级数 `stages_c` 取 `max(epi_tiles, stages_d + 1) if reuse_smem_c else epi_tiles`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L88)

<a id="rule-f6cfd8c94984d"></a> `GetSmemSize.sm90_epilogue_tile`。流水级数 `stages_d` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/smem_size_calculator.py#L71)

<a id="rule-0847ace00aade"></a> `GetSmemSize.sm90_epilogue_tile`。流水级数 `stages_d` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L76)

<a id="rule-76701706bfa2b"></a> `GetSmemSize.sm90_epilogue_tile`。流水级数 `stages_d` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L76)

<a id="rule-44a5a95f70b8d"></a> `GetSmemSize.sm90_epilogue_tile`。分支 `schedule == cutlass_library.EpilogueScheduleType.TmaWarpSpecialized`。tile 配置 `epilogue_tile_mn` 取 `(64, 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/smem_size_calculator.py#L61)

<a id="rule-1a9ce708f1ad0"></a> `GetSmemSize.sm90_epilogue_tile`。分支 `schedule == cutlass_library.EpilogueScheduleType.TmaWarpSpecialized`。tile 配置 `epilogue_tile_mn` 取 `(epi_tile_m, epi_tile_n)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L67)

<a id="rule-b7883577a0477"></a> `GetSmemSize.sm90_epilogue_tile`。分支 `schedule == cutlass_library.EpilogueScheduleType.TmaWarpSpecialized`。tile 配置 `epilogue_tile_mn` 取 `(epi_tile_m, epi_tile_n)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L67)

<a id="rule-377f56b4b7e3d"></a> `GetSmemSize.sm90_epilogue_tile`。分支 `非（schedule == cutlass_library.EpilogueScheduleType.TmaWarpSpecialized）；schedule == cutlass_library.EpilogueScheduleType.TmaWarpSpecializedCooperative`。tile 配置 `epilogue_tile_mn` 取 `(epi_tile_m, epi_tile_n)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L71)

<a id="rule-63ad178925502"></a> `GetSmemSize.sm90_epilogue_tile`。分支 `非（schedule == cutlass_library.EpilogueScheduleType.TmaWarpSpecialized）；schedule == cutlass_library.EpilogueScheduleType.TmaWarpSpecializedCooperative`。tile 配置 `epilogue_tile_mn` 取 `(epi_tile_m, epi_tile_n)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L71)

<a id="rule-3ecae9783e450"></a> `GetSmemSize.sm90_epilogue_tile`。分支 `非（schedule == cutlass_library.EpilogueScheduleType.TmaWarpSpecialized）；schedule == cutlass_library.EpilogueScheduleType.TmaWarpSpecializedCooperative；tile_description.threadblock_shape[0] >= 128`。tile 配置 `epilogue_tile_mn` 取 `(128, 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/smem_size_calculator.py#L64)

<a id="rule-dda52a6e2520d"></a> `GetSmemSize.sm90_epilogue_tile`。分支 `非（schedule == cutlass_library.EpilogueScheduleType.TmaWarpSpecialized）；schedule == cutlass_library.EpilogueScheduleType.TmaWarpSpecializedCooperative；非（tile_description.threadblock_shape[0] >= 128）`。tile 配置 `epilogue_tile_mn` 取 `(64, 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/smem_size_calculator.py#L66)

<a id="rule-b3cd33ab06ab5"></a> `GlobalCoalescingBench.__init__`。线程数 `self.threads` 取 `warps_per_block * WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L821)

<a id="rule-e55cdca60708d"></a> `GlobalCoalescingBench.kernel`。warp 配置 `warp_global_i64` 取 `bidx.to(Int64) * Int64(self.warps_per_block) + warp_in_block.to(Int64)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L855)

<a id="rule-cf8644367baa5"></a> `GlobalCoalescingBench.kernel`。块配置 `warp_in_block` 取 `tidx >> 5`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L854)

<a id="rule-71c52b86d3d3f"></a> `GlobalCoalescingBench.kernel`。线程数 `mOut[bidx * self.threads + tidx]` 取 `acc0 + acc1 + acc2 + acc3`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L994)

<a id="rule-b746b93c22cff"></a> `GmemTile`。步幅 `kStride` 取 `kNumThreads * AccessType::kElements`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L134)

<a id="rule-64b5b1a9c3c01"></a> `GmemTile`。步幅 `kStride` 取 `kNumThreads * AccessType::kElements`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L134)

<a id="rule-ed03d882860ea"></a> `GroupGEMMBlockWiseFp8Config`。tile 配置 `kTileK` 取 `kTileK_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L119)

<a id="rule-f0d888e193e0e"></a> `GroupGEMMBlockWiseFp8Config`。tile 配置 `kTileM` 取 `kTileM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L117)

<a id="rule-e3153db72e833"></a> `GroupGEMMBlockWiseFp8Config`。tile 配置 `kTileN` 取 `kTileN_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L118)

<a id="rule-992cf4b522a52"></a> `GroupGEMMBlockWiseFp8Config`。tile 配置 `kTileS` 取 `kTileS_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L120)

<a id="rule-39412fa55f350"></a> `GroupGEMMBlockWiseFp8Config`。参与组或分组 `kWarpgroupM` 取 `kWarpgroupM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L122)

<a id="rule-ac187d0701f22"></a> `GroupGEMMBlockWiseFp8Config`。参与组或分组 `kWarpgroupN` 取 `kWarpgroupN_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L123)

<a id="rule-43282311bc7a3"></a> `GroupGEMMFp8Config`。tile 配置 `kTileK` 取 `kTileK_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L72)

<a id="rule-1c4a10aad9daf"></a> `GroupGEMMFp8Config`。tile 配置 `kTileM` 取 `kTileM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L70)

<a id="rule-356f2d187eebb"></a> `GroupGEMMFp8Config`。tile 配置 `kTileN` 取 `kTileN_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L71)

<a id="rule-04b410c4a72d4"></a> `GroupGEMMFp8Config`。参与组或分组 `kWarpgroupM` 取 `kWarpgroupM_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L74)

<a id="rule-9a0bd2d0ec77a"></a> `GroupGEMMFp8Config`。参与组或分组 `kWarpgroupN` 取 `kWarpgroupN_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L75)

<a id="rule-7c9ebf72d2ea2"></a> `GroupedBlockScaledGemmUniversal3xOperation`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L479)

<a id="rule-9a4b0d0d37b2d"></a> `GroupedBlockScaledGemmUniversal3xOperation`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/grouped_gemm_operation_3x.hpp#L479)

<a id="rule-30f774bd2d28a"></a> `GroupedBlockScaledGemmUniversal3xOperation`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L479)

<a id="rule-ace439222afeb"></a> `GroupedBlockScaledGemmUniversal3xOperation`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/grouped_gemm_operation_3x.hpp#L369)

<a id="rule-30957927d30c0"></a> `GroupedBlockScaledGemmUniversal3xOperation`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L479)

<a id="rule-bc5d5a2deb5f0"></a> `HostCollectiveEpilogue`。scale factor 配置 `IsFfma2Kernel` 取 `cute::is_same_v<ScheduleType, cutlass::gemm::KernelMultistage>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1887)

<a id="rule-db7c3ece9393d"></a> `HostCollectiveEpilogue`。scale factor 配置 `IsFfma2Kernel` 取 `cute::is_same_v<ScheduleType, cutlass::gemm::KernelMultistage>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1887)

<a id="rule-23674fd9da01d"></a> `HostCollectiveEpilogue`。scale factor 配置 `IsFfma2Kernel` 取 `cute::is_same_v<ScheduleType, cutlass::gemm::KernelMultistage>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1887)

<a id="rule-9fa5b83ef6fc4"></a> `HostCollectiveEpilogue`。scale factor 配置 `IsFfma2Kernel` 取 `cute::is_same_v<ScheduleType, cutlass::gemm::KernelMultistage>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1382)

<a id="rule-8865472fc3d50"></a> `HostCollectiveEpilogue`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1896)

<a id="rule-ef7fb95d42d87"></a> `HostCollectiveEpilogue`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1896)

<a id="rule-c339cde281006"></a> `HostCollectiveEpilogue`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1896)

<a id="rule-745e3a9337be5"></a> `HostCollectiveEpilogue`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1391)

<a id="rule-e69c2436182ad"></a> `HostCollectiveEpilogue`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1179)

<a id="rule-7a0b948410903"></a> `HostCollectiveEpilogue`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1109)

<a id="rule-8c473f7fccd3d"></a> `HostCollectiveEpilogue`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1179)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
