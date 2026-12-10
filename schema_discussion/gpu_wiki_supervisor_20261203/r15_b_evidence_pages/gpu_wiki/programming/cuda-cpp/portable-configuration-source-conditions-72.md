# PORTABLE · 内核配置如何取值（72）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c34ac928b8473"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2645)

<a id="rule-624276259ee25"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2652)

<a id="rule-b8591c111dff8"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2645)

<a id="rule-9e31d7796fba7"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2645)

<a id="rule-f68272e1831e0"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[16, 8, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2689)

<a id="rule-ad80b523bbcbe"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[16, 8, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2689)

<a id="rule-c67de2132d1af"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[16, 8, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2689)

<a id="rule-f472e10d33808"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[16, 8, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2689)

<a id="rule-95d7645ece3f6"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[16, 8, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2696)

<a id="rule-b7302ec5f1b63"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[16, 8, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2689)

<a id="rule-c6f5794ade179"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[16, 8, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2689)

<a id="rule-dd9a9450ad683"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。分支 `DataTypeSize[op.C.element] == 16 and op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2735)

<a id="rule-79b6d45038d60"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。分支 `DataTypeSize[op.C.element] == 16 and op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2735)

<a id="rule-c37f5dbd6d6ab"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。分支 `DataTypeSize[op.C.element] == 16 and op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2735)

<a id="rule-2d2f4d5a4bfe1"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。分支 `DataTypeSize[op.C.element] == 16 and op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2735)

<a id="rule-dddfacf6840f9"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。分支 `DataTypeSize[op.C.element] == 16 and op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2742)

<a id="rule-b5fbea9164ba4"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。分支 `DataTypeSize[op.C.element] == 16 and op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2735)

<a id="rule-3fc0ca4a59637"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_a`。分支 `DataTypeSize[op.C.element] == 16 and op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2735)

<a id="rule-5c5af47a388e2"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2743)

<a id="rule-c896f531959b6"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2743)

<a id="rule-db12f1a02a3f3"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2743)

<a id="rule-5c180974a4a36"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2743)

<a id="rule-8f9148410c8c6"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2750)

<a id="rule-37cd3b7b7d52f"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2743)

<a id="rule-5bf5235137071"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2743)

<a id="rule-e5b30720b6a1e"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[8, 16, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2786)

<a id="rule-0cbb3f7f0761c"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[8, 16, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2786)

<a id="rule-86ba30979cf56"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[8, 16, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2786)

<a id="rule-5d06bce231028"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[8, 16, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2786)

<a id="rule-fb1a10121d9a8"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[8, 16, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2793)

<a id="rule-59b7309a20a96"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[8, 16, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2786)

<a id="rule-a967e9526032f"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[8, 16, 8]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2786)

<a id="rule-14c9a0632d013"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2839)

<a id="rule-77b77a40c2e42"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2839)

<a id="rule-f7fd79c0e3388"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2839)

<a id="rule-ec912bba64901"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2839)

<a id="rule-490f3c1a1307b"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2846)

<a id="rule-113adaeaf6293"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2839)

<a id="rule-2007b0ad573aa"></a> `GenerateSM80_TensorOp_16816_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] <= 32`。对齐要求 `op.C.alignment` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2839)

<a id="rule-28585d62a8c23"></a> `GenerateSM80_TensorOp_168256`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3395)

<a id="rule-a5babb8887874"></a> `GenerateSM80_TensorOp_168256`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3395)

<a id="rule-0e8070b4cc42d"></a> `GenerateSM80_TensorOp_168256`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3395)

<a id="rule-065feb6b3de1b"></a> `GenerateSM80_TensorOp_168256`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3395)

<a id="rule-233e200404302"></a> `GenerateSM80_TensorOp_168256`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3402)

<a id="rule-62ce2f8f333a3"></a> `GenerateSM80_TensorOp_168256`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3395)

<a id="rule-3c0776bd35a74"></a> `GenerateSM80_TensorOp_168256`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3395)

<a id="rule-0e407d7bd133a"></a> `GenerateSM80_TensorOp_168256`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3418)

<a id="rule-ae9558f1b23a6"></a> `GenerateSM80_TensorOp_168256`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3418)

<a id="rule-56bae2408b34d"></a> `GenerateSM80_TensorOp_168256`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3418)

<a id="rule-8b303792bce55"></a> `GenerateSM80_TensorOp_168256`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3418)

<a id="rule-000dd9680c413"></a> `GenerateSM80_TensorOp_168256`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3425)

<a id="rule-13ee3d9240cfc"></a> `GenerateSM80_TensorOp_168256`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3418)

<a id="rule-53378f7f10616"></a> `GenerateSM80_TensorOp_168256`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3418)

<a id="rule-c3eac04c439e3"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3198)

<a id="rule-c736f8d529aea"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3198)

<a id="rule-8f1c4b9f86229"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3198)

<a id="rule-82f8f9d2e0a20"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3198)

<a id="rule-093712ad0a703"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3205)

<a id="rule-7fb858af033ee"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3198)

<a id="rule-6dba5b3ec7d90"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3198)

<a id="rule-abec02c802458"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3159)

<a id="rule-dbe1cea458203"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3159)

<a id="rule-a9a023f7593b7"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3159)

<a id="rule-0f582ffc530ca"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3159)

<a id="rule-def753aa17575"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3166)

<a id="rule-c61437975e078"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3159)

<a id="rule-1da20b7a1206a"></a> `GenerateSM80_TensorOp_16832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3159)

<a id="rule-1098aa2d060c1"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3179)

<a id="rule-3b03e3e38d29b"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3179)

<a id="rule-8e09b369421d3"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3179)

<a id="rule-10c77648a3bdb"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3179)

<a id="rule-40ec1ca8ae141"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3186)

<a id="rule-53a4086eb6c9d"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3179)

<a id="rule-841bc116b1ac0"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3179)

<a id="rule-246c1471c7309"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3204)

<a id="rule-0cdfd9e9bbc99"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3204)

<a id="rule-7f72de6dd5569"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3204)

<a id="rule-c6fb89ff848a1"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3204)

<a id="rule-5f362fef39e14"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3211)

<a id="rule-05776229f8794"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3204)

<a id="rule-589fe07e7e085"></a> `GenerateSM80_TensorOp_16832_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3204)

<a id="rule-e86d4a1a6ed34"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2905)

<a id="rule-e94747f760484"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2905)

<a id="rule-fe055089fe4fd"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2905)

<a id="rule-7370bd26b6a15"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2905)

<a id="rule-c2f94283e7701"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2912)

<a id="rule-8623628d0f7cc"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2905)

<a id="rule-6ef9730c5a198"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2905)

<a id="rule-ceecdc19096e7"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2847)

<a id="rule-602be2a9dfa8d"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2847)

<a id="rule-715c536cd516d"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2847)

<a id="rule-b618f9541ec03"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2847)

<a id="rule-3fb363c39f1d4"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2854)

<a id="rule-a8af44296172c"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2847)

<a id="rule-465c6d2824a5d"></a> `GenerateSM80_TensorOp_16832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2847)

<a id="rule-5b2125ec943c8"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2869)

<a id="rule-a7ea28d47d84e"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2869)

<a id="rule-da5622ddcc809"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2869)

<a id="rule-20b818610f116"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2869)

<a id="rule-8c8d46b02029d"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2876)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
