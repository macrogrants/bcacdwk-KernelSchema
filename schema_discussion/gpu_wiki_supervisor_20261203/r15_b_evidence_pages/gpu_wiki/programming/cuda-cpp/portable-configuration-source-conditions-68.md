# PORTABLE · 内核配置如何取值（68）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-75d2e756b9ea8"></a> `GenerateSM60_Simt_DepthwiseConv2d`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1463)

<a id="rule-ddbf00ad89ad1"></a> `GenerateSM60_Simt_DepthwiseConv2d`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1463)

<a id="rule-bce5596349a30"></a> `GenerateSM60_Simt_DepthwiseConv2d`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1470)

<a id="rule-39af9a24d71c5"></a> `GenerateSM60_Simt_DepthwiseConv2d`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1463)

<a id="rule-d8ca34cbf87b4"></a> `GenerateSM60_Simt_DepthwiseConv2d`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1463)

<a id="rule-236c9e1d24899"></a> `GenerateSM60_Simt_DepthwiseConv2d`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1407)

<a id="rule-a8f1eb10c39d9"></a> `GenerateSM60_Simt_DepthwiseConv2d`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1407)

<a id="rule-4289bccc34ab7"></a> `GenerateSM60_Simt_DepthwiseConv2d`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1407)

<a id="rule-9428d980da562"></a> `GenerateSM60_Simt_DepthwiseConv2d`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1407)

<a id="rule-c8f098451ff51"></a> `GenerateSM60_Simt_DepthwiseConv2d`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1414)

<a id="rule-47b6a0517cec4"></a> `GenerateSM60_Simt_DepthwiseConv2d`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1407)

<a id="rule-cc3f3bc08dd33"></a> `GenerateSM60_Simt_DepthwiseConv2d`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1407)

<a id="rule-7bd1cbf89c01f"></a> `GenerateSM60_Simt_DepthwiseConv2d`。步幅 `strides` 取 `[[-1, -1], [1, 1], [2, 2]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1414)

<a id="rule-a066a1fb0b757"></a> `GenerateSM60_Simt_DepthwiseConv2d`。步幅 `strides` 取 `[[-1, -1], [1, 1], [2, 2]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1414)

<a id="rule-bd8b9af6c6c7f"></a> `GenerateSM60_Simt_DepthwiseConv2d`。步幅 `strides` 取 `[[-1, -1], [1, 1], [2, 2]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1414)

<a id="rule-00bd3b188c127"></a> `GenerateSM60_Simt_DepthwiseConv2d`。步幅 `strides` 取 `[[-1, -1], [1, 1], [2, 2]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1414)

<a id="rule-aec439922b9d2"></a> `GenerateSM60_Simt_DepthwiseConv2d`。步幅 `strides` 取 `[[-1, -1], [1, 1], [2, 2]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1421)

<a id="rule-f52221c345e24"></a> `GenerateSM60_Simt_DepthwiseConv2d`。步幅 `strides` 取 `[[-1, -1], [1, 1], [2, 2]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1414)

<a id="rule-9f7bd8a9ab1b2"></a> `GenerateSM60_Simt_DepthwiseConv2d`。步幅 `strides` 取 `[[-1, -1], [1, 1], [2, 2]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1414)

<a id="rule-999a0df9ff605"></a> `GenerateSM61_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1495)

<a id="rule-4f2672d299ed6"></a> `GenerateSM61_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1495)

<a id="rule-f5eba136d7394"></a> `GenerateSM61_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1495)

<a id="rule-8164e2b97df09"></a> `GenerateSM61_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1495)

<a id="rule-dea078b659de1"></a> `GenerateSM61_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1502)

<a id="rule-bde14bcbffc9a"></a> `GenerateSM61_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1495)

<a id="rule-dcc4cf379e2fe"></a> `GenerateSM61_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1495)

<a id="rule-c61715ee4ad1a"></a> `GenerateSM70_PlanarComplexTensorOp_884`。tile 配置 `tile_descriptions` 取 `[TileDescription([64, 64, 32], 2, [2, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1644)

<a id="rule-67f824bfa05f3"></a> `GenerateSM70_PlanarComplexTensorOp_884`。tile 配置 `tile_descriptions` 取 `[TileDescription([64, 64, 32], 2, [2, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1644)

<a id="rule-8f0f7eda0be7c"></a> `GenerateSM70_PlanarComplexTensorOp_884`。tile 配置 `tile_descriptions` 取 `[TileDescription([64, 64, 32], 2, [2, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1644)

<a id="rule-7fc26e56b7ecb"></a> `GenerateSM70_PlanarComplexTensorOp_884`。tile 配置 `tile_descriptions` 取 `[TileDescription([64, 64, 32], 2, [2, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1644)

<a id="rule-18c71254b176c"></a> `GenerateSM70_PlanarComplexTensorOp_884`。tile 配置 `tile_descriptions` 取 `[TileDescription([64, 64, 32], 2, [2, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1651)

<a id="rule-bc6609643cd51"></a> `GenerateSM70_PlanarComplexTensorOp_884`。tile 配置 `tile_descriptions` 取 `[TileDescription([64, 64, 32], 2, [2, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1644)

<a id="rule-56f77a4e0af41"></a> `GenerateSM70_PlanarComplexTensorOp_884`。tile 配置 `tile_descriptions` 取 `[TileDescription([64, 64, 32], 2, [2, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1644)

<a id="rule-5e13cb3c0db18"></a> `GenerateSM70_PlanarComplexTensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1641)

<a id="rule-9162843d0db98"></a> `GenerateSM70_PlanarComplexTensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1641)

<a id="rule-c45dd483ef98d"></a> `GenerateSM70_PlanarComplexTensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1641)

<a id="rule-7695882e09b10"></a> `GenerateSM70_PlanarComplexTensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1641)

<a id="rule-0012629a13d24"></a> `GenerateSM70_PlanarComplexTensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1648)

<a id="rule-a30533a60632f"></a> `GenerateSM70_PlanarComplexTensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1641)

<a id="rule-909d26bcd965b"></a> `GenerateSM70_PlanarComplexTensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1641)

<a id="rule-9fe674ed86300"></a> `GenerateSM70_TensorOp_884`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1587)

<a id="rule-82055dff57869"></a> `GenerateSM70_TensorOp_884`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1587)

<a id="rule-d17d701d69416"></a> `GenerateSM70_TensorOp_884`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1587)

<a id="rule-2c69a67564df9"></a> `GenerateSM70_TensorOp_884`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1587)

<a id="rule-d65fe7ff38470"></a> `GenerateSM70_TensorOp_884`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1594)

<a id="rule-6280b6bc463f2"></a> `GenerateSM70_TensorOp_884`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1587)

<a id="rule-67725eabf7683"></a> `GenerateSM70_TensorOp_884`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1587)

<a id="rule-a551a7dffa5e5"></a> `GenerateSM70_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1563)

<a id="rule-9b1341f0dc3c4"></a> `GenerateSM70_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1563)

<a id="rule-648c6c58bb168"></a> `GenerateSM70_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1563)

<a id="rule-4b0edf676f9ec"></a> `GenerateSM70_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1563)

<a id="rule-4fc601d76eb87"></a> `GenerateSM70_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1570)

<a id="rule-b7cc0671cec47"></a> `GenerateSM70_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1563)

<a id="rule-d7e35a3c81b12"></a> `GenerateSM70_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1563)

<a id="rule-eddf3656f232c"></a> `GenerateSM70_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1698)

<a id="rule-0fd6a60acedba"></a> `GenerateSM70_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1698)

<a id="rule-6b2e136cf810c"></a> `GenerateSM70_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1698)

<a id="rule-a488ddcfda5ad"></a> `GenerateSM70_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1698)

<a id="rule-def7d20cba677"></a> `GenerateSM70_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1705)

<a id="rule-9654bcfcef455"></a> `GenerateSM70_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1698)

<a id="rule-3f7e9126df487"></a> `GenerateSM70_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1698)

<a id="rule-d6fd28fd51756"></a> `GenerateSM75_PlanarComplexTensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1901)

<a id="rule-bc02081a44025"></a> `GenerateSM75_PlanarComplexTensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1901)

<a id="rule-2df50abe55208"></a> `GenerateSM75_PlanarComplexTensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1901)

<a id="rule-8e0f5d29da70b"></a> `GenerateSM75_PlanarComplexTensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1901)

<a id="rule-e9c8c1197e0c9"></a> `GenerateSM75_PlanarComplexTensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1908)

<a id="rule-a89263760a99a"></a> `GenerateSM75_PlanarComplexTensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1901)

<a id="rule-2c0a7b17367e2"></a> `GenerateSM75_PlanarComplexTensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1901)

<a id="rule-b72b1df7d037e"></a> `GenerateSM75_Simt_complex`。tile 配置 `tile_descriptions` 取 `[TileDescription([128, 128, 8], 5, [4, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2355)

<a id="rule-3209f0ef26b22"></a> `GenerateSM75_Simt_complex`。tile 配置 `tile_descriptions` 取 `[TileDescription([128, 128, 8], 5, [4, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2355)

<a id="rule-81009fdadadbb"></a> `GenerateSM75_Simt_complex`。tile 配置 `tile_descriptions` 取 `[TileDescription([128, 128, 8], 5, [4, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2355)

<a id="rule-8148da9f6eb4a"></a> `GenerateSM75_Simt_complex`。tile 配置 `tile_descriptions` 取 `[TileDescription([128, 128, 8], 5, [4, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2355)

<a id="rule-23707e5ed69b1"></a> `GenerateSM75_Simt_complex`。tile 配置 `tile_descriptions` 取 `[TileDescription([128, 128, 8], 5, [4, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2362)

<a id="rule-b2cf95e935b75"></a> `GenerateSM75_Simt_complex`。tile 配置 `tile_descriptions` 取 `[TileDescription([128, 128, 8], 5, [4, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2355)

<a id="rule-b7b0f4a83883c"></a> `GenerateSM75_Simt_complex`。tile 配置 `tile_descriptions` 取 `[TileDescription([128, 128, 8], 5, [4, 2, 1], math_inst, min_cc, max_cc)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2355)

<a id="rule-c3e7e1964df91"></a> `GenerateSM75_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2372)

<a id="rule-6fb7208763f67"></a> `GenerateSM75_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2372)

<a id="rule-85342b71e824e"></a> `GenerateSM75_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2372)

<a id="rule-64569d041c63e"></a> `GenerateSM75_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2372)

<a id="rule-8186614e8616a"></a> `GenerateSM75_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2379)

<a id="rule-0a333c052bf38"></a> `GenerateSM75_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2372)

<a id="rule-4c71a80f010ba"></a> `GenerateSM75_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2372)

<a id="rule-6a0fe7df93fcb"></a> `GenerateSM75_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2352)

<a id="rule-311d0a9770040"></a> `GenerateSM75_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2352)

<a id="rule-b61c9642ec301"></a> `GenerateSM75_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2352)

<a id="rule-9e08c8a1c733f"></a> `GenerateSM75_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2352)

<a id="rule-2c5ec9e052bb5"></a> `GenerateSM75_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2359)

<a id="rule-627b26e43798c"></a> `GenerateSM75_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2352)

<a id="rule-c50529ccac503"></a> `GenerateSM75_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2352)

<a id="rule-c61fc84fa56c1"></a> `GenerateSM75_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1841)

<a id="rule-7717837e4e46f"></a> `GenerateSM75_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1841)

<a id="rule-4952dd290739f"></a> `GenerateSM75_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1841)

<a id="rule-139e8ea0fc2b1"></a> `GenerateSM75_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1841)

<a id="rule-1a936578ec187"></a> `GenerateSM75_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1848)

<a id="rule-57b76550ecb24"></a> `GenerateSM75_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1841)

<a id="rule-466f1f8784448"></a> `GenerateSM75_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1841)

<a id="rule-131461ea6a5c9"></a> `GenerateSM75_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1816)

<a id="rule-3811a4c1b4b67"></a> `GenerateSM75_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1816)

<a id="rule-f67eb3fa2f4a8"></a> `GenerateSM75_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1816)

<a id="rule-7e5d49a23adb7"></a> `GenerateSM75_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1816)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
